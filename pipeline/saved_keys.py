"""BUG-95 gate: what builds 1.0.0 (1)-(5) will do with saved items when this pack replaces the previous prod pack.

Those builds don't read `key_map`. They keep every saved key that still exists. Builds 4-5 follow a missing key by
harmless key rewrites (SavedKeyResolver rule 2), and build 5 also follows a missing highlight by its quote with 24
scalars of context agreeing on both sides. This module ports that rule (as QA's qa/scripts/saved_key_attack.py does in
the app repo), tries every highlight those builds could hold on each changed unit (P/CG: every 2-15 word window and
the whole block; AIM: 3-, 6- and 10-word windows and the whole block, as QA did), and compares with the key map:

  legacy_wrong   a missing key that builds 4-5 move where the map doesn't (another term or paragraph, or anywhere
                 when the map has no entry): the user's note re-attached to different text.
  reused_key     the map moves or retires a key that still exists in the new pack: builds 1-5 open the new,
                 different unit for items saved on the old one.

Every finding must be reviewed and listed in pipeline/saved_keys_reviewed.json (baseline pack, finding, old key,
target, why it is acceptable), or the gate fails (exit 1). Fixing a finding needs an app change or a different pack,
never an edit to the map to agree with the old rule.

  python pipeline/saved_keys.py [--prev DIR] [--pack DIR]     -> build/reports/saved_keys.json
"""
from __future__ import annotations

import bisect
import json
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

import common as C
from keymap import fold, fold_text

STORED, CTX, MIN_QUOTE = 32, 24, 12
REVIEWED = C.PIPE / "saved_keys_reviewed.json"
WINDOWS = {"PCG": range(2, 16), "AIM": (3, 6, 10)}


def arg(name: str, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


# --- port of SavedKeyResolver rule 2 (build 5) --------------------------------------------------------------------------
class Index:
    """SavedKeyResolver.Index.resolve: folded key, completed parenthesis, dash qualifier, glued definition."""

    def __init__(self, keys):
        self.keys = set(keys)
        self.by = defaultdict(list)
        for k in keys:
            self.by[fold(k)].append(k)
        self.sorted = sorted((fold(k), k) for k in keys)
        self.folds = [f for f, _ in self.sorted]

    def with_prefix(self, p):
        i = bisect.bisect_left(self.folds, p)
        out = []
        while i < len(self.sorted) and self.sorted[i][0].startswith(p):
            out.append(self.sorted[i][1])
            i += 1
        return out

    def resolve(self, missing):
        m = fold(missing)
        if len(m) < 3:
            return None
        same = self.by.get(m, [])
        if len(same) == 1:
            return same[0]
        if same or len(m) < 8:
            return None
        if m.count("(") - m.count(")") > 0:
            c = self.with_prefix(m)
            if len(c) == 1:
                return c[0]
        q = self.with_prefix(m + " -")
        if len(q) == 1:
            return q[0]
        for i, ch in enumerate(missing):
            if ord(ch) in (0x2D, 0x2010, 0x2011, 0x2012, 0x2013, 0x2014):
                if any(c.islower() for c in missing[i + 1:]):
                    head = fold(missing[:i])
                    t = self.by.get(head, [])
                    if len(t) == 1 and len(head) >= 8:
                        return t[0]
                break
        return None


class Doc:
    """One document's blocks, folded and laid end to end (SavedKeyResolver.FoldedDocument)."""

    def __init__(self, rows):
        self.blocks = [(k, fold_text(t).encode()) for k, t in rows]
        self.big = b"\0".join(b for _, b in self.blocks)
        self.starts, pos = [], 0
        for _, b in self.blocks:
            self.starts.append(pos)
            pos += len(b) + 1


def side(stored, before):
    f = fold_text(stored)
    if len(stored) < STORED:
        return f.encode(), True
    return (f[-CTX:] if before else f[:CTX]).encode(), False


def agrees(sd, actual, before):
    s, edge = sd
    if edge:
        return actual.strip(b" ") == s.strip(b" ")
    if len(actual) >= len(s):
        return actual.endswith(s) if before else actual.startswith(s)
    return s.endswith(actual) if before else s.startswith(actual)


def follow_quote(quote, prefix, suffix, doc):
    """SavedKeyResolver.unit(containing:prefix:suffix:in:): the one unit holding the quote with its context, or None."""
    fq = fold_text(quote)
    if len(fq.strip(" ")) < MIN_QUOTE:
        return None
    q = fq.encode()
    pre, suf = side(prefix, True), side(suffix, False)
    found = None
    at = doc.big.find(q)
    while at >= 0:
        bi = bisect.bisect_right(doc.starts, at) - 1
        k, b = doc.blocks[bi]
        off = at - doc.starts[bi]
        if off + len(q) <= len(b) and agrees(pre, b[:off], True) and agrees(suf, b[off + len(q):], False):
            if found is not None and found != k:
                return None
            found = k
        at = doc.big.find(q, at + 1)
    return found


def highlights(text, sizes):
    """(quote, prefix, suffix) the Reader would store, for every word window of the given sizes, plus the whole block."""
    w, starts, pos = text.split(), [], 0
    for x in w:
        i = text.index(x, pos)
        starts.append(i)
        pos = i + len(x)
    for n in sizes:
        for i in range(len(w) - n + 1):
            a, z = starts[i], starts[i + n - 1] + len(w[i + n - 1])
            yield text[a:z], text[max(0, a - STORED):a], text[z:z + STORED]
    yield text, "", ""


# --- the gate ----------------------------------------------------------------------------------------------------------
def block_rows(db, docs=("AIM", "PCG")):
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    q = ",".join("?" * len(docs))
    rows = defaultdict(list)
    for doc, k, t in con.execute(f"SELECT n.doc_id, n.key, b.text FROM node n JOIN block b ON b.node_id=n.id "
                                 f"WHERE n.doc_id IN ({q}) AND n.key IS NOT NULL ORDER BY n.id, b.seq", docs):
        rows[doc].append((k, t))
    keys = [k for (k,) in con.execute("SELECT key FROM node WHERE key IS NOT NULL")]
    con.close()
    return rows, keys


def findings(old_db, new_db, key_map: dict) -> tuple[list[dict], dict]:
    old_rows, _ = block_rows(old_db)
    new_rows, new_keys = block_rows(new_db)
    idx = Index(new_keys)
    out, stats = [], Counter()
    docs: dict[str, Doc] = {}
    for doc, rws in old_rows.items():
        texts = defaultdict(list)
        for k, t in rws:
            texts[k].append(t)
        for k, ts in texts.items():
            if k in idx.keys:
                if k in key_map and key_map[k] != k:
                    out.append({"finding": "reused_key", "old": k, "map_to": key_map[k], "legacy_to": k,
                                "detail": "builds 1-5 keep the key and open the new unit"})
                continue
            want = key_map.get(k)
            r = idx.resolve(k)
            if r is not None:
                stats["rewrite_agrees" if r == want else "rewrite_differs"] += 1
                if r != want:
                    out.append({"finding": "legacy_wrong", "old": k, "map_to": want, "legacy_to": r, "rule": "rewrite",
                                "detail": "every saved item (bookmarks, history, highlights) follows the rewrite"})
                continue
            if doc not in docs:
                docs[doc] = Doc(new_rows[doc])
            moved = defaultdict(list)
            for t in ts:
                for q, pre, suf in highlights(t, WINDOWS.get(doc, (3, 6, 10))):
                    to = follow_quote(q, pre, suf, docs[doc])
                    stats["highlights_tried"] += 1
                    if to is None:
                        stats["highlights_stay"] += 1
                    elif to == want:
                        stats["highlights_agree"] += 1
                    else:
                        moved[to].append(q)
            for to, qs in sorted(moved.items(), key=lambda x: -len(x[1])):
                stats["highlights_wrong"] += len(qs)
                out.append({"finding": "legacy_wrong", "old": k, "map_to": want, "legacy_to": to, "rule": "quote",
                            "highlights": len(qs), "example": qs[0][:120]})
    return out, dict(stats)


def reviewed_keys(baseline: int) -> set[tuple]:
    if not REVIEWED.exists():
        return set()
    r = json.loads(REVIEWED.read_text())
    return {(e["finding"], e["old"], e.get("legacy_to"), e.get("map_to")) for e in r.get("reviewed", [])
            if int(e["baseline_pack"]) == baseline and e.get("why")}


def main() -> int:
    prev = Path(arg("--prev", str(C.BUILD / "prev")))
    pack = Path(arg("--pack", str(C.PACK)))
    rep_p = C.REPORTS / "saved_keys.json"
    step_p = C.REPORTS / "key_map_step.json"
    if not (prev / "corpus.sqlite").exists() or not step_p.exists():
        C.write_json(rep_p, {"pass": True, "skipped": "no previous pack"})
        print("saved-keys gate: no previous pack, nothing to check")
        return 0
    step = json.loads(step_p.read_text())
    fs, stats = findings(prev / "corpus.sqlite", pack / "corpus.sqlite", step["map"])
    ok = reviewed_keys(step["from"])
    for f in fs:
        f["reviewed"] = (f["finding"], f["old"], f.get("legacy_to"), f.get("map_to")) in ok
    open_ = [f for f in fs if not f["reviewed"]]
    rep = {"pass": not open_, "baseline_pack": step["from"], "map_entries": len(step["map"]), "stats": stats,
           "findings": fs, "unreviewed": len(open_)}
    C.write_json(rep_p, rep)
    print(json.dumps({k: rep[k] for k in ("pass", "baseline_pack", "map_entries", "stats", "unreviewed")}, indent=1))
    for f in open_:
        print(f"  UNREVIEWED {f['finding']}: {f['old']!r} -> legacy {f['legacy_to']!r}, map {f['map_to']!r}"
              + (f" ({f['highlights']} highlights, e.g. {f['example'][:60]!r})" if f.get("highlights") else ""))
    if open_:
        print(f"review each finding and list it in {REVIEWED.relative_to(C.ROOT)} (baseline_pack {step['from']})")
    return 0 if not open_ else 1


if __name__ == "__main__":
    sys.exit(main())
