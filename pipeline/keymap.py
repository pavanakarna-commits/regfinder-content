"""BUG-95: an explicit old-key -> new-key map between two packs (P/CG term renames, AIM paragraph renumbering).

The app keys saved items (highlights, notes, bookmarks, history) by unit key: "AIM 5-4-7", "P/CG BACK-TAXI". A new
edition can rename a P/CG term or renumber AIM paragraphs, and a renumbered paragraph can REUSE a key (old 5-4-7 is now
5-4-8 and 5-4-7 is a different paragraph). Only the pipeline sees both editions, so it publishes the map in the pack
manifest (optional field `key_map`, see sign.py) and the app follows it instead of guessing from quotes.

Conservative by design ("when in doubt, don't move"): an entry is written only when the evidence is unambiguous.
Anything uncertain is left out, and the app shows the item as "Not in this edition" with its text kept.

Per old AIM/P/CG unit, in order:
  same      the key is in the new pack and still names the same unit -> no entry.
              P/CG: the key is the term name, so the same key is the same term (except "(2)"-numbered duplicates,
              which shift when a same-named term is added: those must also keep their text).
              AIM: same title (unique, or with some text in common), or similar text, or similar title + some text.
  rewrite   P/CG only: exactly one new key equals it once dashes, case and spacing are folded (BACK‐TAXI -> BACK-TAXI).
  move      exactly one new unit that is not the continuation of another old unit holds (nearly) the same text:
            word-3-gram Jaccard >= MOVE_JACCARD, a MARGIN over the runner-up on both sides (the target's best old
            match is this unit, by the same margin), and the unit is long enough to be distinctive (MIN_SHINGLES).
            AIM also: identical title, unique in both editions, plus TITLE_MOVE_JACCARD of the text.
  merge     the whole unit (>= MERGE_CONTAIN of its 3-grams) is inside exactly one new unit and in no other (new or
            old) unit beyond MERGE_OTHER, and the target's predecessor did not already hold it (it GAINED the text:
            pack 17's mis-split "Types of icing are" -> pack 18's ICING).
  retired   the key is in the new pack but names a different unit, and none of the above found the old one -> null.
            (Without the entry the app would silently open the new, unrelated paragraph.)
  (none)    the key is gone and nothing is certain -> no entry -> "Not in this edition".

The map is applied as ONE simultaneous lookup per step (5-4-7 -> 5-4-8 and 5-4-8 -> 5-4-9 in the same step do not
chain).

Usage:
  python pipeline/keymap.py diff OLD.sqlite NEW.sqlite [--out FILE]     map + per-key evidence report (JSON)
  python pipeline/keymap.py step --prev DIR [--pack DIR]                build/reports/key_map_step.json for sign.py
                                                                        (DIR holds the previous prod pack's
                                                                        corpus.sqlite + manifest.json, prevpack.py)
  python pipeline/keymap.py attack DB [--docs AIM,PCG]                  stress test on one pack (see attack())
"""
from __future__ import annotations

import json
import re
import sqlite3
import sys
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import common as C

FORMAT = 1                 # key_map format in the manifest; bump only for changes older readers must not misread
DOCS = ("AIM", "PCG")
N = 3                      # word n-grams
MIN_SHINGLES = 8           # fewer 3-grams (about 10 words) is too generic to place by text
MOVE_JACCARD = 0.75
MARGIN = 0.25
TITLE_MOVE_JACCARD = 0.4
SAME_JACCARD = 0.5
SAME_TITLE = 0.5
MERGE_CONTAIN = 0.9
MERGE_OTHER = 0.5
GAIN_MAX = 0.5
COMMON_POSTING = 60        # 3-grams in more units than this don't propose candidates (they still count in scores)
DUP_SUFFIX = re.compile(r" \(\d+\)$")


# --- folding: the same rules as the app's SavedKeyResolver.foldText ---------------------------------------------------
def fold_text(s: str, leading_space: bool = True) -> str:
    out = []
    last = not leading_space
    for ch in unicodedata.normalize("NFKC", s):
        o = ord(ch)
        if 0x2010 <= o <= 0x2015 or o in (0x2212, 0xFE58, 0xFE63, 0xFF0D):
            out.append("-")
            last = False
        elif o in (0xAD, 0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF):
            continue
        elif o in (0x2018, 0x2019, 0x2BC):
            out.append("'")
            last = False
        elif ch.isspace():
            if not last:
                out.append(" ")
            last = True
        else:
            out.append(ch)
            last = False
    return "".join(out).upper()


def fold(key: str) -> str:
    return fold_text(key, False).strip(" ")


WORD = re.compile(r"\w+")


def words(s: str) -> list[str]:
    return WORD.findall(fold_text(s))


def shingles(toks: list[str]) -> frozenset:
    if len(toks) < N:
        return frozenset([tuple(toks)]) if toks else frozenset()
    return frozenset(tuple(toks[i:i + N]) for i in range(len(toks) - N + 1))


def jaccard(a: frozenset, b: frozenset) -> float:
    if not a and not b:
        return 1.0
    i = len(a & b)
    return i / (len(a) + len(b) - i) if i else 0.0


def containment(a: frozenset, b: frozenset) -> float:
    """How much of a is in b."""
    return len(a & b) / len(a) if a else 0.0


def title_sim(a: str, b: str) -> float:
    if fold(a) == fold(b):
        return 1.0
    x, y = set(words(a)), set(words(b))
    return len(x & y) / len(x | y) if x | y else 0.0


# --- units -------------------------------------------------------------------------------------------------------------
@dataclass
class Unit:
    key: str
    doc: str
    title: str
    text: str
    sh: frozenset = field(default=frozenset(), repr=False)

    def __post_init__(self):
        self.sh = shingles(words(self.text))


def load_units(db: str | Path, docs=DOCS) -> dict[str, Unit]:
    """AIM paragraphs and P/CG terms of a pack: block text in reading order, plus table cell text and figure captions
    (AIM 7-1-28 is tables only)."""
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    q = ",".join("?" * len(docs))
    nodes = {nid: (key, doc, title) for nid, key, doc, title in con.execute(
        f"SELECT id, key, doc_id, title FROM node WHERE key IS NOT NULL AND doc_id IN ({q})", docs)}
    tbl = {i: c for i, c in con.execute("SELECT id, cells FROM tbl")}
    fig = {i: f"{n} {t} {a}" for i, n, t, a in con.execute("SELECT id, number, title, alt FROM figure")}
    parts: dict[int, list[str]] = defaultdict(list)
    for nid, text, tid, fid in con.execute("SELECT node_id, text, table_id, figure_id FROM block ORDER BY node_id, seq"):
        if nid not in nodes:
            continue
        if text:
            parts[nid].append(text)
        if tid is not None and tid in tbl:
            parts[nid].extend(c["t"] for row in json.loads(tbl[tid]) for c in row if c.get("t"))
        if fid is not None and fid in fig:
            parts[nid].append(fig[fid])
    con.close()
    return {key: Unit(key, doc, title, "\n".join(parts.get(nid, []))) for nid, (key, doc, title) in nodes.items()}


class Side:
    """One pack's units with an inverted 3-gram index per document."""

    def __init__(self, units: dict[str, Unit]):
        self.units = units
        self.index: dict[str, dict[tuple, list[str]]] = defaultdict(lambda: defaultdict(list))
        self.by_fold: dict[str, list[str]] = defaultdict(list)
        self.titles: dict[str, Counter] = defaultdict(Counter)
        for k, u in units.items():
            for s in u.sh:
                self.index[u.doc][s].append(k)
            self.by_fold[fold(k)].append(k)
            self.titles[u.doc][fold(u.title)] += 1

    def candidates(self, u: Unit, hidden: frozenset = frozenset()) -> list[str]:
        idx = self.index[u.doc]
        hits: Counter = Counter()
        for s in u.sh:
            post = idx.get(s, ())
            if len(post) <= COMMON_POSTING:
                hits.update(post)
        if not hits:  # only common 3-grams: fall back to all of them
            for s in u.sh:
                hits.update(idx.get(s, ()))
        return [k for k in hits if k not in hidden]

    def unique_title(self, u: Unit) -> bool:
        return self.titles[u.doc][fold(u.title)] == 1


def same_unit(o: Unit, n: Unit, old: Side) -> bool:
    if o.doc == "PCG":
        if not DUP_SUFFIX.search(o.key):
            return True
        return jaccard(o.sh, n.sh) >= SAME_JACCARD
    j = jaccard(o.sh, n.sh)
    if fold(o.title) == fold(n.title) and (old.unique_title(o) or j >= 0.25):
        return True
    return j >= SAME_JACCARD or (title_sim(o.title, n.title) >= SAME_TITLE and j >= 0.25)


# --- the diff ----------------------------------------------------------------------------------------------------------
def diff(old: Side, new: Side, only: list[str] | None = None, hidden: frozenset = frozenset(),
         identity: bool = True, predecessors: dict[str, str] | None = None) -> tuple[dict, list[dict]]:
    """-> (map {old key: new key | None}, evidence rows). `only`, `hidden`, `identity=False` and `predecessors` exist
    for attack(): evaluate some keys, pretend some new units don't exist, pretend every key was renamed."""
    nu = {k: u for k, u in new.units.items() if k not in hidden}
    same = set()
    if identity:
        same = {k for k, o in old.units.items() if k in nu and same_unit(o, nu[k], old)}
    changed = [k for k in (only if only is not None else old.units) if k not in same]
    rows, out = [], {}
    scores: dict[str, list[tuple[float, float, str]]] = {}
    for k in changed:
        u = old.units[k]
        sc = []
        for c in new.candidates(u, hidden):
            cu = nu[c]
            sc.append((jaccard(u.sh, cu.sh), containment(u.sh, cu.sh), c))
        sc.sort(reverse=True)
        scores[k] = sc

    def eligible(c: str) -> bool:
        return c not in same  # c continues the old unit with the same key

    # moves (one-to-one, mutual)
    moves: dict[str, tuple[str, str, float, float]] = {}
    for k in changed:
        u = old.units[k]
        el = [(j, ct, c) for j, ct, c in scores[k] if eligible(c)]
        if not el or len(u.sh) < MIN_SHINGLES:
            continue
        j, _, c = el[0]
        second = el[1][0] if len(el) > 1 else 0.0
        how = None
        if j >= MOVE_JACCARD and j - second >= MARGIN:
            how = "text"
        elif (u.doc == "AIM" and fold(u.title) == fold(nu[c].title) and old.unique_title(u) and new.unique_title(nu[c])
              and j >= TITLE_MOVE_JACCARD and j - second >= MARGIN / 2):
            how = "title"
        if how is None:
            continue
        # mutual: c's best old match is u, by the same margin (no other old unit is about as close to c)
        rivals = [jaccard(old.units[v].sh, nu[c].sh) for v in old.candidates(nu[c]) if v != k]
        if rivals and max(rivals) > j - (MARGIN if how == "text" else MARGIN / 2):
            continue
        moves[k] = (c, how, j, second)
    pred = dict(predecessors or {})
    pred.update({c: k for k, (c, *_r) in moves.items()})
    pred.update({k: k for k in same})

    for k in changed:
        u = old.units[k]
        row = {"old": k, "doc": u.doc, "title": u.title, "in_new": k in nu, "shingles": len(u.sh),
               "best": scores[k][0][2] if scores[k] else None,
               "best_jaccard": round(scores[k][0][0], 3) if scores[k] else 0.0,
               "best_containment": round(max((ct for _, ct, _ in scores[k]), default=0.0), 3)}
        target, why = None, None
        if k in moves:
            target, how, j, second = moves[k]
            why = f"move:{how}"
            row.update(jaccard=round(j, 3), runner_up=round(second, 3))
        elif u.doc == "PCG" and k not in nu:
            f = [x for x in new.by_fold.get(fold(k), []) if x not in hidden]
            if len(f) == 1 and f[0] not in old.units:
                target, why = f[0], "rewrite"
        if target is None and len(u.sh) >= MIN_SHINGLES:
            inside = [(ct, c) for _, ct, c in scores[k] if ct >= MERGE_OTHER]
            if len(inside) == 1 and inside[0][0] >= MERGE_CONTAIN:
                c = inside[0][1]
                distinct = all(containment(u.sh, old.units[v].sh) < MERGE_OTHER for v in old.candidates(u) if v != k)
                p = pred.get(c)
                gained = p is None or containment(u.sh, old.units[p].sh) < GAIN_MAX
                if distinct and gained:
                    target, why = c, "merge"
                else:
                    row["merge_rejected"] = "not distinctive in the old pack" if not distinct else f"{p} already held it"
        if target is None and k in nu:
            why = "retired"
        row["to"], row["why"] = target, why or "uncertain"
        if why:
            out[k] = target
        rows.append(row)
    return out, rows


# --- commands ----------------------------------------------------------------------------------------------------------
def arg(name: str, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def units_digest(db) -> str:
    """SHA-256 over the AIM/P/CG keys and texts of a pack: ties a key map step to the pack it was computed for (sign.py
    rewrites meta and VACUUMs corpus.sqlite, so the file hash changes; the units don't)."""
    import hashlib
    h = hashlib.sha256()
    for k, u in sorted(load_units(db).items()):
        h.update(f"{k}\x00{u.title}\x00{u.text}\x01".encode())
    return h.hexdigest()


def compute(old_db, new_db) -> tuple[dict, list[dict], dict]:
    old, new = Side(load_units(old_db)), Side(load_units(new_db))
    m, rows = diff(old, new)
    summary = {"old_units": len(old.units), "new_units": len(new.units), "changed": len(rows),
               "entries": len(m), "by_why": dict(Counter(r["why"] for r in rows))}
    return m, rows, summary


def cmd_diff() -> int:
    m, rows, summary = compute(sys.argv[2], sys.argv[3])
    rep = {"summary": summary, "map": m, "evidence": rows}
    if arg("--out"):
        C.write_json(Path(arg("--out")), rep)
    print(json.dumps(summary, indent=1))
    for r in rows:
        if r["why"] != "uncertain":
            print(f"  {r['why']:<10} {r['old']!r} -> {r['to']!r}")
    return 0


def cmd_step() -> int:
    """The new step of the key map (sign.py adds `to` and appends it to the previous pack's steps)."""
    prev = Path(arg("--prev", str(C.BUILD / "prev")))
    pack = Path(arg("--pack", str(C.PACK)))
    out = C.REPORTS / "key_map_step.json"
    if not (prev / "corpus.sqlite").exists():
        print(f"no previous pack at {prev}: no key map step")
        out.unlink(missing_ok=True)
        return 0
    pm = json.loads((prev / "manifest.json").read_text())
    m, rows, summary = compute(prev / "corpus.sqlite", pack / "corpus.sqlite")
    step = {"from": int(pm["pack_version"]), "map": m, "previous_steps": (pm.get("key_map") or {}).get("steps", []),
            "previous_format": (pm.get("key_map") or {}).get("format"), "units_digest": units_digest(pack / "corpus.sqlite")}
    C.write_json(out, step)
    C.write_json(C.REPORTS / "key_map_report.json", {"from": step["from"], "summary": summary, "map": m, "evidence": rows})
    print(json.dumps({"from": step["from"], **summary}, indent=1))
    return 0


def manifest_field(step_file: Path, version: int, db: Path | None = None) -> dict | None:
    """The manifest's `key_map`: {format, baseline, steps}. `baseline` is the pack this one was diffed against (publish.py
    refuses a prod pack whose baseline isn't the channel's current pack); `steps` are the previous pack's steps plus this
    one if it maps anything. None (no previous pack) = omit the field. With `db`, refuses a step computed for different
    units (a stale build/reports/key_map_step.json)."""
    if not step_file.exists():
        return None
    s = json.loads(step_file.read_text())
    if db is not None and s.get("units_digest") != units_digest(db):
        raise SystemExit(f"{step_file.name} was computed for another pack: run keymap.py step again")
    if s.get("previous_format") not in (None, FORMAT):
        raise SystemExit(f"previous pack's key_map format {s['previous_format']} is not {FORMAT}")
    if s["from"] >= version:
        raise SystemExit(f"key map step from pack {s['from']} to {version}: the new pack must be newer")
    steps = [x for x in s.get("previous_steps", []) if x["to"] <= s["from"]]
    if s["map"]:
        steps.append({"from": s["from"], "to": version, "map": s["map"]})
    return {"format": FORMAT, "baseline": s["from"], "steps": steps}


def attack(db, docs=DOCS) -> dict:
    """Stress test on one pack, harder than QA's leave-one-out (BUG-95): pretend the next edition RENAMES EVERY key and
    drops unit u. Every other unit should be followed to itself; u's true home is gone, so any entry for u is wrong.
    (A plain leave-one-out can't produce a move at all: every candidate continues its own old key.)"""
    units = load_units(db, docs)
    side = Side(units)
    base, _ = diff(side, side, identity=False)
    pred = {v: k for k, v in base.items() if v}
    followed = sum(1 for k, v in base.items() if v == k)
    wrong_base = {k: v for k, v in base.items() if v not in (k, None)}
    wrong, why = [], Counter()
    for u in units:
        p = {c: k for c, k in pred.items() if k != u and c != u}
        m, rows = diff(side, side, only=[u], hidden=frozenset([u]), identity=False, predecessors=p)
        if m.get(u):
            wrong.append((u, m[u], rows[0]["why"]))
            why[rows[0]["why"]] += 1
    return {"units": len(units), "renamed_followed_to_self": followed, "renamed_wrong": wrong_base,
            "dropped_units_tried": len(units), "dropped_moved_wrongly": len(wrong), "by_why": dict(why),
            "examples": wrong[:20]}


def cmd_attack() -> int:
    docs = tuple((arg("--docs") or ",".join(DOCS)).split(","))
    print(json.dumps(attack(sys.argv[2], docs), indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit({"diff": cmd_diff, "step": cmd_step, "attack": cmd_attack}[sys.argv[1]]())
