"""Curated pathways (SPEC-2 §5, engine C): validate pathways/P*.json against the pack and compile them into corpus.sqlite.

Source format: SPEC-2 §5.2 (one JSON file per pathway, file name = id). The compiler enforces every rule in §5.3 and
FAILS the pack build on any violation (build_pack.py calls `compile_into`). It writes, inside the signed corpus:

  pathways(id, version, kind, title, sort, needs_recheck, recheck_keys, checked_by, checked_at, checked_pack,
           cfi_reviewed, graph)                 graph = the compiled JSON the app renders (sub-pathways expanded)
  pathway_span(id, pathway_id, node_id, cite, key, path, block_id, cell_row, cell_col, start, end,
               start_utf16, end_utf16, start_utf8, end_utf8, text)
                                                offsets into block.text (or the table cell's text): Unicode scalars
                                                (like every other pack offset), UTF-16 and UTF-8. Never hand-written.
  pathway_vectors(id, pathway_id, kind, text, scale, vec)   int8 gte-small vectors of each question and title
                                                (calibrate.py `embed_into`; cosine = scale * dot(vec, query))
  meta pathway_schema = "1", pathway_routing = {"threshold", "margin", ...}   (calibrate.py)

Format clarifications (also in SPEC-2 §5.2):
  - decision nodes hold their alternatives in `anyOf`; members are ordinary nodes that do NOT appear in `edges` and are
    not sub-pathways (the decision node stands in the chain).
  - subpathway nodes name the pathway in `pathway` ("ref" is accepted too). Expanded node ids are "<node>/<child>",
    e.g. "S1/M1"; startAt and flags may use them.
  - startAt entries are milestone ids, or {"id", "label", "holds"} to name the chip ("Private + IR") and the start
    rule level(s) it matches: a string or a list of levels from HOLDS. Compiled as "holds" (the first level builds 1-5
    know, LEGACY_HOLDS) plus "holdsAlso" (every other level, e.g. "sport", "military"): builds 1-5 decode "holds" into
    a closed enum, so a new value there would drop the whole pathway; they ignore "holdsAlso".
  - rule 4's 60 % cap applies to paragraphs whose body is longer than SHORT_PARAGRAPH_WORDS words: a one-line
    requirement ("Be at least 18 years of age;") can only be highlighted whole. A span under SPAN_MIN_WORDS words is
    allowed only when it is the WHOLE paragraph body ("Altimeter.", "In-flight fire;"; Lead M2c J5), so a short list
    item can be highlighted; the app's runtime check applies the same rule (PathwayRules.spanLengthOK).
  - rule 7: a decimal with a leading zero ("0.04") isn't citation-like (no section or Part number starts with "0.");
    Lead M2c. Same pattern in Swift (PathwayRules.citeLike).
  - composed summary <= SUMMARY_MAX_WORDS words per basis view (SPEC-2 §5.1, Lead 2026-12-23), counted like the app:
    the sentences AnswerLayout composes for the full view (a sub-pathway's own summary once instead of its members'
    sentences; without one only its headline nodes' sentences), joined with spaces and split on spaces.
  - rule 6: spelled-out numbers are normalised on both sides, except the summary word "one" (a pronoun far more often
    than a count); numbers inside citation-like text ("Part 61", "61.109", which rule 7 governs) aren't counted.
  - training basis (owner, 2026-12-23): a node may carry "basis": "61" | "141" (or a list). Untagged nodes apply to
    every basis. A pathway whose expanded graph has any tagged node gets a "Training under" chip; its bases are the
    optional top-level "bases" plus every tag, and must include "61" (the default view). Every basis VIEW (the graph
    with the other basis's nodes and their edges removed) is validated on its own: rule 5 (acyclic, connected,
    anyOf >= 2) and rule 6 (grounding against the ancestors in that view); every startAt id must be in >= 1 view.
    A basis tag on a subpathway node applies to all of its expanded nodes.
  - ledger pathways (zero to hero, stage 2): optional top-level "form": "ledger"; every node with "optional": true then
    needs "when" (<= WHEN_MAX characters, "Night solo"), which other pathways may give too. Its numbers must be in the
    node's own spans.
  - "endorsements": ["A.3"] on a cited node names FAA sample endorsements (AC 61-65, pipeline/endorsements.json). Never
    a node's only support: the node also cites a section that the endorsement's own title names. The list ships as meta
    "endorsements". App contract: docs/ENDORSEMENT-DATA.md in the app repo. Old builds ignore all of these fields.

Usage:
  python pipeline/pathways.py check   [--pathways DIR] (--corpus FILE | --fetch prod|dev)   validate only
  python pipeline/pathways.py compile [--pathways DIR] --pack DIR [--packversion N]          into an existing pack
"""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import endorsements as EN  # noqa: E402

SCHEMA_VERSION = 1
SHORT_PARAGRAPH_WORDS = 25
SPAN_MIN_WORDS, SPAN_MAX_WORDS = 3, 60
LABEL_MAX = 60
WHEN_MAX = 40
FORMS = {"ledger"}
ENDORSEMENTS_MAX = 4
NODE_KINDS = {"milestone", "requirement", "limit", "decision", "subpathway", "outOfScope"}
CITED_KINDS = {"milestone", "requirement", "limit"}
PATHWAY_KINDS = {"journey", "topic"}
BASES = ("61", "141")
LEGACY_HOLDS = ["none", "student", "private", "instrument", "commercial", "cfi", "atp"]  # builds 1-5's StartLevel enum
HOLDS = LEGACY_HOLDS + ["sport", "military"]  # M2c: P33 "Sport pilot"; P30 "Military pilot" (Lead J30-1)
# a start level with no chip of its own in a pathway falls back to these (same table in Swift StartLevel.fallbacks):
# a military helicopter pilot is P27's "FAA commercial helicopter + IR" start, but P30's "Military pilot"
START_FALLBACKS = {"military": ["commercial"]}
SUMMARY_MAX_WORDS = 200
ID_RX = re.compile(r"^[A-Z]\d{2}$")
NODE_ID_RX = re.compile(r"^[A-Za-z][A-Za-z0-9_-]{0,15}$")

# Fixed lines (the app has the same table: Sources/Models/Pathway.swift `FixedText`)
FIXED_TEXTS = {
    "airlineHiring": "Airline hiring requirements aren't regulations and aren't covered.",
    "notInCorpus": "This isn't in the regulations RegFinder carries.",
}

# rule 8: LEG-2 + SPEC-2 additions (labels, summaries, fixed texts, flag notes)
BANNED = [r"\bofficial\b", r"\bFAA[- ]approved\b", r"\bapproved by the FAA\b", r"\bcertified\b", r"\byou are legal\b",
          r"\bguaranteed?\b", r"\bcertified by\b"]
BANNED_RX = re.compile("|".join(BANNED), re.I)
# rule 7: citation-like strings
# (a decimal with a leading zero, "0.04", isn't one: Lead M2c; Swift PathwayRules.citeLike is the same pattern)
CITE_LIKE = r"§+\s*[\d.()a-zA-Z]*|\b(?!0\.)\d+\.\d+[a-z]?\b|\bPart\s+\d+\b|\bAIM\s+\d[\d-]*"
CITE_LIKE_RX = re.compile(CITE_LIKE, re.I)

CREATE = """
CREATE TABLE IF NOT EXISTS pathways(id TEXT PRIMARY KEY, version INTEGER NOT NULL, kind TEXT NOT NULL, title TEXT NOT NULL,
  sort INTEGER NOT NULL, needs_recheck INTEGER NOT NULL, recheck_keys TEXT NOT NULL, checked_by TEXT, checked_at TEXT,
  checked_pack INTEGER, cfi_reviewed INTEGER NOT NULL, graph TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS pathway_span(id INTEGER PRIMARY KEY, pathway_id TEXT NOT NULL, node_id TEXT NOT NULL,
  cite INTEGER NOT NULL, key TEXT NOT NULL, path TEXT NOT NULL, block_id INTEGER NOT NULL, cell_row INTEGER, cell_col INTEGER,
  start INTEGER NOT NULL, end INTEGER NOT NULL, start_utf16 INTEGER NOT NULL, end_utf16 INTEGER NOT NULL,
  start_utf8 INTEGER NOT NULL, end_utf8 INTEGER NOT NULL, text TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS pathway_span_pw ON pathway_span(pathway_id, node_id);
CREATE TABLE IF NOT EXISTS pathway_vectors(id INTEGER PRIMARY KEY, pathway_id TEXT NOT NULL, kind TEXT NOT NULL,
  text TEXT NOT NULL, scale REAL NOT NULL, vec BLOB NOT NULL);
"""


# ---------------------------------------------------------------- numbers (rule 6)
_UNITS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
          "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}
_WORD_RX = re.compile(r"\b(" + "|".join(list(_TENS) + _UNITS[::-1]) + r")(?:[- ](" + "|".join(_UNITS[1:10]) + r"))?"
                      r"(?:\s+(hundred|thousand))?\b", re.I)
_DIGITS_RX = re.compile(r"\d[\d,]*(?:\.\d+)?")


def numbers(text: str, skip_one: bool = False) -> set[str]:
    """Every number in `text` as a canonical digit string: "1,500" -> "1500", "65th" -> "65", "Forty" -> "40",
    "twenty-four" -> "24", "three hundred" -> "300". `skip_one`: ignore the word "one" (summary side)."""
    out = set()
    for m in _DIGITS_RX.finditer(text):
        s = m.group(0).rstrip(",").replace(",", "")
        if s.endswith(".0"):
            s = s[:-2]
        out.add(s)
    for m in _WORD_RX.finditer(text):
        w = m.group(1).lower()
        if skip_one and w == "one" and not m.group(2) and not m.group(3):
            continue
        n = _TENS.get(w, _UNITS.index(w) if w in _UNITS else 0)
        if m.group(2):
            n += _UNITS.index(m.group(2).lower())
        if m.group(3):
            n *= 100 if m.group(3).lower() == "hundred" else 1000
        out.add(str(n))
    return out


def utf16_len(s: str) -> int:
    return len(s.encode("utf-16-le")) // 2


# ---------------------------------------------------------------- corpus access
class Corpus:
    def __init__(self, con: sqlite3.Connection):
        self.con = con
        self.docs = {r[0] for r in con.execute("SELECT id FROM document")}

    def node(self, key: str):
        return self.con.execute("SELECT id, doc_id, status FROM node WHERE key=?", (key,)).fetchone()

    def blocks(self, node_id: int, path: str) -> list[tuple]:
        return self.con.execute("SELECT id, kind, text, table_id, label_len FROM block WHERE node_id=? AND path=? ORDER BY seq",
                                (node_id, path)).fetchall()

    def cells(self, table_id: int) -> list[list[dict]]:
        r = self.con.execute("SELECT cells FROM tbl WHERE id=?", (table_id,)).fetchone()
        return json.loads(r[0]) if r else []


# ---------------------------------------------------------------- compile
@dataclass
class Result:
    compiled: list[dict] = field(default_factory=list)
    spans: list[tuple] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    endorsements: dict | None = None    # meta "endorsements", when a compiled node uses one


def load_sources(directory: Path) -> tuple[dict[str, dict], list[str]]:
    out, errs = {}, []
    for p in sorted(directory.glob("*.json")):
        try:
            src = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            errs.append(f"{p.name}: not valid JSON ({e})")
            continue
        pid = src.get("id") if isinstance(src, dict) else None
        if pid != p.stem:
            errs.append(f"{p.name}: id {pid!r} doesn't match the file name")
            continue
        out[pid] = src
    return out, errs


def _text_rules(where: str, text: str, own_cites: list[tuple[str, str]], errs: list[str]) -> None:
    """Rules 7 and 8 for studio text (labels, summaries)."""
    if m := BANNED_RX.search(text):
        errs.append(f"{where}: banned phrase {m.group(0)!r} (rule 8)")
    for m in CITE_LIKE_RX.finditer(text):
        s = m.group(0).strip()
        if not _cite_matches(s, own_cites):
            errs.append(f"{where}: citation-like text {s!r} that isn't a citation on this node (rule 7)")


def _cite_matches(s: str, cites: list[tuple[str, str]]) -> bool:
    nums = re.findall(r"\d+(?:\.\d+[a-z]?)?(?:-\d+-\d+)?", s)
    if not nums:
        return False
    for n in nums:
        ok = False
        for key, _path in cites:
            sec = key.split(" ")[-1]
            if "." in n and (sec == n or sec.startswith(n + "(")):
                ok = True
            elif "." not in n and "-" not in n and (m := re.match(r"^\d+ CFR (?:Part )?(\d+)\b", key)) and m.group(1) == n:
                ok = True  # "Part 121" with a 121.x cite (or a Part 121 appendix) on the node
            elif "-" in n and key == f"AIM {n}":
                ok = True
        if not ok:
            return False
    return True


def _words(s: str) -> int:
    return len(s.split())


def span_length_ok(text: str, body: str | None) -> bool:
    """Rule 4 span length (Swift: PathwayRules.spanLengthOK): 3-60 words, or fewer than 3 when the span is the whole
    paragraph body (`body` = `_paragraph_body`; only needed for short spans). Words = whitespace-separated tokens."""
    nw = _words(text)
    if SPAN_MIN_WORDS <= nw <= SPAN_MAX_WORDS:
        return True
    return 0 < nw < SPAN_MIN_WORDS and body is not None and text == body


def summary_word_count(texts: list[str]) -> int:
    """Words of a composed summary as the app counts them (Swift PathwayRules.wordCount): the sentences joined with
    single spaces, split on spaces, empty pieces dropped."""
    return len([w for w in " ".join(texts).split(" ") if w])


HEADLINE_KINDS = {"milestone", "decision", "outOfScope"}


def composed_summary(nodes: dict[str, dict], groups: dict[str, dict], view_ids) -> list[str]:
    """The sentences the app's AnswerLayout composes for a full basis view (no start chip), in any order: a node inside a
    sub-pathway with its own summary contributes that summary once (the outermost such group); otherwise a node's own
    summary, except a requirement/limit inside a sub-pathway without one (only headline nodes join)."""
    out, seen = [], set()
    for nid in view_ids:
        n = nodes[nid]
        gp = n.get("groupPath") or []
        grp = next((g for g in gp if (groups.get(g) or {}).get("summary")), None)
        if grp is not None:
            if grp not in seen:
                seen.add(grp)
                out.append(groups[grp]["summary"])
        elif n.get("summary") and (not gp or n.get("kind") in HEADLINE_KINDS):
            out.append(n["summary"])
    return out


def _resolve_span(cor: Corpus, pid: str, nid: str, ci: int, key: str, path: str, span: dict, node_row) -> tuple:
    """Rule 2 + 3: the span is a byte-exact substring of exactly one place (a block with that path, or a table cell in
    it). Returns (block_id, row, col, start, end, container_text) or raises ValueError with the reason."""
    text = span.get("text")
    if not isinstance(text, str) or not text:
        raise ValueError("span has no text")
    occ = span.get("occurrence")
    if occ is not None and (not isinstance(occ, int) or occ < 1):
        raise ValueError(f"occurrence must be a positive integer, got {occ!r}")
    hits = []
    blocks = cor.blocks(node_row[0], path)
    if not blocks:
        raise ValueError(f"no paragraph {path or '(section text)'} in {key}")
    for bid, kind, btext, table_id, _ll in blocks:
        if kind in ("figure",):
            continue
        if table_id is not None:
            for ri, row in enumerate(cor.cells(table_id)):
                for cj, cell in enumerate(row):
                    t = cell.get("t", "")
                    i = t.find(text)
                    while i >= 0:
                        hits.append((bid, ri, cj, i, i + len(text), t))
                        i = t.find(text, i + 1)
            continue
        i = btext.find(text)
        while i >= 0:
            hits.append((bid, None, None, i, i + len(text), btext))
            i = btext.find(text, i + 1)
    if not hits:
        raise ValueError(f"not an exact substring of {key} {path} (rule 2; byte-exact, no normalisation)")
    if occ is None and len(hits) > 1:
        raise ValueError(f"occurs {len(hits)} times in {key} {path}; give occurrence: n (rule 3)")
    if occ is not None and occ > len(hits):
        raise ValueError(f"occurrence {occ} but it occurs {len(hits)} times in {key} {path} (rule 3)")
    return hits[(occ or 1) - 1]


def _paragraph_body(cor: Corpus, node_id: int, path: str) -> str:
    parts = []
    for _bid, kind, text, table_id, ll in cor.blocks(node_id, path):
        if table_id is not None:
            parts += [c.get("t", "") for row in cor.cells(table_id) for c in row]
        elif kind not in ("figure", "note", "cita"):
            parts.append(text[ll:].strip() if ll else text)
    return " ".join(p for p in parts if p)


def _expand(pid: str, sources: dict[str, dict], errs: list[str], stack: tuple = (),
            groups: dict[str, dict] | None = None) -> tuple[list[dict], list[list[str]]] | None:
    """Nodes and edges with every subpathway node replaced by the referenced pathway (ids prefixed "<node>/").
    Each expanded node carries `groupPath`, the ids of the sub-pathway nodes it sits in (outermost first); `groups`
    collects, per sub-pathway node id, its label, the referenced pathway, its own `summary` and `optional`."""
    if groups is None:
        groups = {}
    src = sources[pid]
    nodes_in = src.get("nodes") or []
    edges_in = [list(e) for e in (src.get("edges") or []) if isinstance(e, (list, tuple)) and len(e) == 2]
    nodes: list[dict] = []
    edges: list[list[str]] = []
    repl: dict[str, tuple[list[str], list[str]]] = {}
    for n in nodes_in:
        if not isinstance(n, dict):
            continue
        if n.get("kind") != "subpathway":
            nodes.append(dict(n))
            continue
        ref = n.get("pathway") or n.get("ref")
        if ref not in sources:
            errs.append(f"{pid} node {n.get('id')}: sub-pathway {ref!r} doesn't exist (unresolved sub-pathway)")
            return None
        if ref in stack + (pid,):
            errs.append(f"{pid} node {n.get('id')}: sub-pathway cycle {' -> '.join(stack + (pid, ref))}")
            return None
        inner: dict[str, dict] = {}
        sub = _expand(ref, sources, errs, stack + (pid,), inner)
        if sub is None:
            return None
        snodes, sedges = sub
        pre = f"{n['id']}/"
        groups[n["id"]] = {"id": n["id"], "label": n.get("label") or sources[ref].get("title"), "pathway": ref,
                           **({"summary": n["summary"]} if n.get("summary") else {}),
                           **({"optional": True} if n.get("optional") is True else {}),
                           **({"when": n["when"]} if n.get("optional") is True and n.get("when") else {})}
        for gid, g in inner.items():
            groups[pre + gid] = dict(g, id=pre + gid)
        members = {m for s in snodes for m in (s.get("anyOf") or [])}
        has_in = {b for _a, b in sedges}
        has_out = {a for a, _b in sedges}
        ids = [s["id"] for s in snodes]
        roots = [i for i in ids if i not in has_in and i not in members]
        exits = _exits(snodes, sedges, members)
        for s in snodes:
            c = dict(s, id=pre + s["id"], group=s.get("group") or n.get("label") or sources[ref].get("title"),
                     groupPath=[n["id"]] + [pre + g for g in s.get("groupPath", [])])
            if n.get("basis") is not None:
                outer = _basis_set(n.get("basis"))
                inner = _basis_set(s.get("basis"))
                c["basis"] = sorted((outer & inner) if inner else outer)
            if c.get("anyOf"):
                c["anyOf"] = [pre + m for m in c["anyOf"]]
            nodes.append(c)
        edges += [[pre + a, pre + b] for a, b in sedges]
        repl[n["id"]] = ([pre + r for r in roots], [pre + x for x in exits])
    for a, b in edges_in:
        srcs = repl[a][1] if a in repl else [a]
        dsts = repl[b][0] if b in repl else [b]
        edges += [[x, y] for x in srcs for y in dsts]
    # an explicit edge from an expanded id (e.g. ["S24/M0", "A"]) may repeat one the expansion made: keep one
    seen: set[tuple[str, str]] = set()
    edges = [e for e in edges if (e[0], e[1]) not in seen and not seen.add((e[0], e[1]))]
    return nodes, edges


def _exits(snodes: list[dict], sedges: list[list[str]], members: set[str]) -> list[str]:
    """Where the parent's next node attaches when it follows a sub-pathway: the child's final milestone(s), i.e. the
    milestones/decisions with no milestone or decision after them. Never a limit or requirement hanging off the last
    milestone (QA 2026-12-23: P26's A hung off P24's limits R2 and L1). A child without milestones exits from its
    leaves that aren't limits."""
    kind = {s["id"]: s.get("kind") for s in snodes}
    succ: dict[str, list[str]] = {}
    for a, b in sedges:
        succ.setdefault(a, []).append(b)
    chain = [i for i in kind if kind[i] in ("milestone", "decision") and i not in members]

    def reaches_chain(start: str) -> bool:
        seen, todo = set(), list(succ.get(start, []))
        while todo:
            x = todo.pop()
            if x in seen:
                continue
            seen.add(x)
            if x in chain:
                return True
            todo += succ.get(x, [])
        return False

    final = [i for i in chain if not reaches_chain(i)]
    if final:
        return final
    has_out = {a for a, _b in sedges}
    leaves = [i for i in kind if i not in has_out and i not in members]
    return [i for i in leaves if kind[i] not in ("limit", "outOfScope")] or leaves


def _basis_set(v) -> set[str]:
    if v is None:
        return set()
    return {v} if isinstance(v, str) else set(v) if isinstance(v, list) else {"?"}


def _view(nodes: dict[str, dict], edges: list[list[str]], basis: str | None) -> tuple[dict[str, dict], list[list[str]]]:
    """The graph a user sees with the "Training under" chip on `basis` (None = no basis variants)."""
    if basis is None:
        return nodes, edges
    keep = {i: dict(n) for i, n in nodes.items() if not _basis_set(n.get("basis")) or basis in _basis_set(n.get("basis"))}
    for n in keep.values():
        if n.get("anyOf"):
            n["anyOf"] = [m for m in n["anyOf"] if m in keep]
    return keep, [e for e in edges if e[0] in keep and e[1] in keep]


def _graph_rules(pid: str, nodes: dict[str, dict], edges: list[list[str]], errs: list[str]) -> dict[str, set[str]]:
    """Rule 5. Returns each node's ancestors (edges + decision membership)."""
    preds: dict[str, set[str]] = {n: set() for n in nodes}
    succ: dict[str, set[str]] = {n: set() for n in nodes}
    for a, b in edges:
        if a not in nodes or b not in nodes:
            errs.append(f"{pid}: edge {a} -> {b} names a node that doesn't exist (rule 5)")
            continue
        if a == b:
            errs.append(f"{pid}: edge {a} -> {a} is a self-loop (rule 5)")
            continue
        if nodes[a].get("kind") == "limit" and nodes[b].get("kind") in ("milestone", "decision"):
            # a limit annotates the milestone before it; the next step follows that milestone, not its limit (QA
            # 2026-12-23: P26's A hung off P24's limits). A limit may lead to a requirement (P19: lapsed -> IPC only).
            errs.append(f"{pid}: edge {a} -> {b} leaves a limit; the next {nodes[b].get('kind')} must follow the milestone "
                        f"the limit belongs to (rule 5)")
        preds[b].add(a)
        succ[a].add(b)
    member_of: dict[str, str] = {}
    for n in nodes.values():
        if n.get("kind") == "decision":
            for m in n.get("anyOf") or []:
                if m in member_of:
                    errs.append(f"{pid}: node {m} is an alternative in two decisions (rule 5)")
                member_of[m] = n["id"]
    for m, d in member_of.items():
        if m in nodes and (preds[m] or succ[m]):
            errs.append(f"{pid}: {m} is an alternative of {d} and must not appear in edges (the decision stands in the chain)")
    # acyclic (Kahn) over edges + decision -> member
    links = {n: set(succ[n]) for n in nodes}
    for m, d in member_of.items():
        if m in nodes:
            links[d].add(m)
    indeg = {n: 0 for n in nodes}
    for a, bs in links.items():
        for b in bs:
            indeg[b] += 1
    order, todo = [], [n for n, d in indeg.items() if d == 0]
    while todo:
        n = todo.pop()
        order.append(n)
        for b in links[n]:
            indeg[b] -= 1
            if indeg[b] == 0:
                todo.append(b)
    if len(order) != len(nodes):
        errs.append(f"{pid}: the graph has a cycle through {sorted(n for n, d in indeg.items() if d > 0)} (rule 5)")
        return {n: set() for n in nodes}
    # connected (undirected)
    und = {n: set() for n in nodes}
    for a, bs in links.items():
        for b in bs:
            und[a].add(b)
            und[b].add(a)
    seen, stack = set(), [next(iter(nodes))] if nodes else []
    while stack:
        n = stack.pop()
        if n in seen:
            continue
        seen.add(n)
        stack += list(und[n] - seen)
    if len(seen) != len(nodes):
        errs.append(f"{pid}: the graph isn't connected; unreachable: {sorted(set(nodes) - seen)} (rule 5)")
    anc: dict[str, set[str]] = {}
    for n in order:
        a = set()
        for p in preds[n]:
            a |= {p} | anc[p]
        if n in member_of:
            d = member_of[n]
            a |= {d} | anc.get(d, set())
        anc[n] = a
    return anc


def _ledger_rules(where: str, n: dict, ledger: bool, listed: dict[str, dict], errs: list[str]) -> None:
    """`when` and `endorsements` on one source or expanded node (the shape; `when` grounding is in compile_one)."""
    w = n.get("when")
    if w is None:
        if ledger and n.get("optional") is True:
            errs.append(f"{where}: an optional node of a ledger pathway needs \"when\"")
    elif n.get("optional") is not True:
        errs.append(f"{where}: \"when\" is only for optional nodes")
    elif not isinstance(w, str) or not w.strip() or w != w.strip():
        errs.append(f"{where}: \"when\" must be a non-empty string")
    elif len(w) > WHEN_MAX or w[0].islower() or w.endswith("."):
        errs.append(f"{where}: \"when\" {w!r} must start with a capital, have no full stop and at most {WHEN_MAX} characters")
    if "endorsements" not in n:
        return
    ends = n["endorsements"]
    if not isinstance(ends, list) or not 1 <= len(ends) <= ENDORSEMENTS_MAX or not all(isinstance(x, str) for x in ends) \
            or len(set(ends)) != len(ends):
        errs.append(f"{where}: endorsements must be 1-{ENDORSEMENTS_MAX} different numbers")
        return
    keys = {c.get("key") for c in n.get("cites") or [] if isinstance(c, dict) and c.get("spans")}
    if n.get("kind") not in CITED_KINDS or not keys:
        errs.append(f"{where}: an endorsement can't be a node's only support; the node needs a regulation citation")
        return
    secs = {k.split(" ")[-1] for k in keys if isinstance(k, str)}
    for e in ends:
        if e not in listed:
            errs.append(f"{where}: endorsement {e} isn't in the AC 61-65 list")
        elif not secs & set(re.findall(r"\d+\.\d+[a-z]?", listed[e]["title"])):
            errs.append(f"{where}: endorsement {e} ({listed[e]['title']}) is for a section this node doesn't cite")


def compile_one(pid: str, sources: dict[str, dict], cor: Corpus, amended: dict[str, str], res: Result, sort: int,
                listed: dict[str, dict] | None = None) -> None:
    listed = listed or {}
    src = sources[pid]
    errs: list[str] = []
    if not ID_RX.match(pid):
        errs.append(f"{pid}: id must be a letter and two digits (P01…P99)")
    if not isinstance(src.get("version"), int) or src["version"] < 1:
        errs.append(f"{pid}: version must be a positive integer")
    if src.get("kind") not in PATHWAY_KINDS:
        errs.append(f"{pid}: kind must be journey or topic")
    title = src.get("title")
    if not isinstance(title, str) or not title.strip():
        errs.append(f"{pid}: title is missing")
    qs = src.get("questions")
    if not isinstance(qs, list) or not qs or not all(isinstance(q, str) and q.strip() for q in qs):
        errs.append(f"{pid}: questions must be a non-empty list of strings (the router needs them)")
        qs = []
    elif len({q.strip().lower() for q in qs}) != len(qs):
        errs.append(f"{pid}: duplicate questions")
    raw_nodes = src.get("nodes")
    if not isinstance(raw_nodes, list) or not raw_nodes:
        errs.append(f"{pid}: nodes must be a non-empty list")
        res.errors += errs
        return
    ids = [n.get("id") for n in raw_nodes if isinstance(n, dict)]
    for n in raw_nodes:
        if not isinstance(n, dict) or not isinstance(n.get("id"), str) or not NODE_ID_RX.match(n["id"]):
            errs.append(f"{pid}: node id {n.get('id') if isinstance(n, dict) else n!r} must match {NODE_ID_RX.pattern}")
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        errs.append(f"{pid}: duplicate node ids {sorted(dupes)}")
    for e in src.get("edges") or []:
        if not (isinstance(e, (list, tuple)) and len(e) == 2 and all(isinstance(x, str) for x in e)):
            errs.append(f"{pid}: edge {e!r} must be [from, to]")
    for n in raw_nodes:
        if isinstance(n, dict) and n.get("kind") == "decision":
            for m in n.get("anyOf") or []:
                mn = next((x for x in raw_nodes if isinstance(x, dict) and x.get("id") == m), None)
                if mn is not None and mn.get("kind") == "subpathway":
                    errs.append(f"{pid}: {m} is a sub-pathway and can't be an alternative of {n['id']}; wrap it in its own pathway chain")
    if errs:
        res.errors += errs
        return
    for n in raw_nodes:
        if isinstance(n, dict) and "optional" in n and not isinstance(n["optional"], bool):
            errs.append(f"{pid} node {n.get('id')}: optional must be true or false")
        if isinstance(n, dict) and n.get("summary") is not None and n.get("kind") == "subpathway" \
                and (not isinstance(n["summary"], str) or not n["summary"].strip()):
            errs.append(f"{pid} node {n.get('id')}: a sub-pathway summary must be a non-empty string")
    auth = src.get("authoring")
    if not isinstance(auth, dict) or not isinstance(auth.get("by"), str) or not isinstance(auth.get("at"), str) \
            or not re.match(r"^\d{4}-\d{2}-\d{2}$", auth.get("at") or ""):
        errs.append(f"{pid}: authoring needs by and at (YYYY-MM-DD)")
        auth = {}
    else:
        if "packVersion" in auth and not (isinstance(auth["packVersion"], int) and auth["packVersion"] >= 1):
            errs.append(f"{pid}: authoring.packVersion must be the pack number the spans were copied from")
        if "sourceEdition" in auth and not (isinstance(auth["sourceEdition"], str) and auth["sourceEdition"].strip()):
            errs.append(f"{pid}: authoring.sourceEdition must be the edition label (e.g. 'eCFR Title 14, up to date as of 12/21/2026')")
        if "packVersion" not in auth or "sourceEdition" not in auth:
            res.warnings.append(f"{pid}: authoring.packVersion / sourceEdition missing (which text the spans were copied from)")
    form = src.get("form")
    if form is not None and form not in FORMS:
        errs.append(f"{pid}: form must be one of {sorted(FORMS)} when present")
    for n in raw_nodes:
        if n.get("kind") == "subpathway":
            _ledger_rules(f"{pid} node {n.get('id')}", n, form == "ledger", listed, errs)
    if errs:
        res.errors += errs
        return
    groups: dict[str, dict] = {}
    exp = _expand(pid, sources, errs, groups=groups)
    if exp is None:
        res.errors += errs
        return
    nodes_l, edges = exp
    nodes = {n["id"]: n for n in nodes_l}
    spans_out: list[tuple] = []
    node_spans: dict[str, list[str]] = {}
    cited_keys: set[str] = set()
    compiled_nodes = []
    for n in nodes_l:
        nid, kind = n["id"], n.get("kind")
        where = f"{pid} node {nid}"
        if kind not in NODE_KINDS:
            errs.append(f"{where}: kind {kind!r} isn't one of {sorted(NODE_KINDS)}")
            continue
        label = n.get("label")
        if not isinstance(label, str) or not label.strip():
            errs.append(f"{where}: label is missing")
            label = ""
        elif len(label) > LABEL_MAX:
            errs.append(f"{where}: label is {len(label)} characters (max {LABEL_MAX})")
        summary = n.get("summary")
        if summary is not None and (not isinstance(summary, str) or not summary.strip()):
            errs.append(f"{where}: summary must be a non-empty string when present")
            summary = None
        cites = n.get("cites") or []
        own = [(c.get("key", ""), c.get("path", "")) for c in cites if isinstance(c, dict)]
        if kind == "decision":
            own = [(c.get("key", ""), c.get("path", "")) for m in n.get("anyOf") or [] for c in nodes.get(m, {}).get("cites") or []]
        _text_rules(f"{where} label", label, own, errs)
        if summary:
            _text_rules(f"{where} summary", summary, own, errs)
        out = {"id": nid, "kind": kind, "label": label}
        if summary:
            out["summary"] = summary
        if n.get("group"):
            out["group"] = n["group"]
        if n.get("groupPath"):
            out["groupPath"] = n["groupPath"]
        if n.get("optional") is True:
            out["optional"] = True
        _ledger_rules(where, n, form == "ledger", listed, errs)
        if isinstance(n.get("when"), str):
            _text_rules(f"{where} when", n["when"], own, errs)
            out["when"] = n["when"]
        if isinstance(n.get("endorsements"), list):
            out["endorsements"] = list(n["endorsements"])
        if kind in CITED_KINDS:
            if not cites:
                errs.append(f"{where}: a {kind} needs at least one citation")
        elif cites:
            errs.append(f"{where}: a {kind} node has no citations")
            cites = []
        if kind == "decision":
            members = n.get("anyOf")
            if not isinstance(members, list) or len(members) < 2:
                errs.append(f"{where}: anyOf needs at least 2 alternatives (rule 5)")
            else:
                for m in members:
                    if m not in nodes:
                        errs.append(f"{where}: anyOf member {m} doesn't exist (rule 5)")
                out["anyOf"] = list(members)
        if kind == "outOfScope":
            ft = n.get("fixedText")
            if ft not in FIXED_TEXTS:
                errs.append(f"{where}: fixedText must be one of {sorted(FIXED_TEXTS)}")
            else:
                out["fixedText"] = ft
                if m := BANNED_RX.search(FIXED_TEXTS[ft]):
                    errs.append(f"{where}: fixed text has banned phrase {m.group(0)!r} (rule 8)")
        out_cites = []
        para_spans: dict[tuple, list[int]] = {}
        for ci, c in enumerate(cites):
            cw = f"{where} cite {ci + 1}"
            if not isinstance(c, dict) or not isinstance(c.get("key"), str) or not isinstance(c.get("path", ""), str):
                errs.append(f"{cw}: needs key and path")
                continue
            key, path = c["key"], c.get("path", "")
            row = cor.node(key)
            if row is None:
                errs.append(f"{cw}: {key} isn't in the pack (rule 1)")
                continue
            if row[2] != "active":
                errs.append(f"{cw}: {key} is {row[2]}, not active (rule 1)")
                continue
            if row[1] not in cor.docs:
                errs.append(f"{cw}: {key} isn't in a document in the pack (rule 1)")
                continue
            spans = c.get("spans")
            if not isinstance(spans, list) or not 1 <= len(spans) <= 3:
                errs.append(f"{cw}: needs 1-3 spans")
                continue
            cited_keys.add(key)
            ids_out = []
            for si, sp in enumerate(spans):
                sw = f"{cw} span {si + 1}"
                if not isinstance(sp, dict):
                    errs.append(f"{sw}: must be an object with text")
                    continue
                try:
                    bid, r, col, s0, e0, container = _resolve_span(cor, pid, nid, ci, key, path, sp, row)
                except ValueError as e:
                    errs.append(f"{sw} {sp.get('text', '')[:60]!r}: {e}")
                    continue
                nw = _words(sp["text"])
                short = nw < SPAN_MIN_WORDS
                if not span_length_ok(sp["text"], _paragraph_body(cor, row[0], path) if short else None):
                    errs.append(f"{sw}: {nw} words; a span is {SPAN_MIN_WORDS}-{SPAN_MAX_WORDS} words, or a whole paragraph "
                                f"under {SPAN_MIN_WORDS} words (rule 4)")
                pre = container[:s0]
                sid = len(res.spans) + len(spans_out) + 1
                spans_out.append((sid, pid, nid, ci, key, path, bid, r, col, s0, e0, utf16_len(pre),
                                  utf16_len(pre) + utf16_len(sp["text"]), len(pre.encode()),
                                  len(pre.encode()) + len(sp["text"].encode()), sp["text"]))
                ids_out.append(sid)
                para_spans.setdefault((key, path, row[0]), []).append(len(sp["text"]))
                node_spans.setdefault(nid, []).append(sp["text"])
            out_cites.append({"key": key, "path": path, "spans": ids_out})
        for (key, path, node_id), lens in para_spans.items():
            body = _paragraph_body(cor, node_id, path)
            if _words(body) > SHORT_PARAGRAPH_WORDS and sum(lens) > 0.6 * len(body):
                errs.append(f"{where}: spans cover {sum(lens) / max(1, len(body)):.0%} of {key} {path}; at most 60% "
                            f"(rule 4; paragraphs of <= {SHORT_PARAGRAPH_WORDS} words are exempt)")
        if out_cites:
            out["cites"] = out_cites
        if out.get("when"):
            have = set().union(set(), *(numbers(t) for t in node_spans.get(nid, [])))
            if missing := sorted(numbers(CITE_LIKE_RX.sub(" ", out["when"]), skip_one=True) - have):
                errs.append(f"{where}: \"when\" number(s) {missing} aren't in a span of this node (rule 6)")
        compiled_nodes.append(out)
    flags = []
    for f in src.get("flags") or []:
        if not isinstance(f, dict) or f.get("node") not in nodes:
            errs.append(f"{pid}: flag {f!r} names a node that doesn't exist")
            continue
        if f.get("kind") != "interpretation" or not isinstance(f.get("note"), str) or not f["note"].strip():
            errs.append(f"{pid}: flag on {f['node']} needs kind interpretation and a note")
            continue
        if m := BANNED_RX.search(f["note"]):
            errs.append(f"{pid}: flag note on {f['node']} has banned phrase {m.group(0)!r} (rule 8)")
        flags.append({"node": f["node"], "kind": "interpretation", "note": f["note"]})
    # training basis
    tagged = set()
    for n in nodes.values():
        b = _basis_set(n.get("basis"))
        if b - set(BASES):
            errs.append(f"{pid} node {n['id']}: basis must be one of {list(BASES)}")
        tagged |= b & set(BASES)
    declared = src.get("bases")
    if declared is not None and (not isinstance(declared, list) or set(declared) - set(BASES)):
        errs.append(f"{pid}: bases must be a list drawn from {list(BASES)}")
        declared = []
    bases = sorted(set(declared or []) | tagged, key=BASES.index)
    if bases and "61" not in bases:
        errs.append(f"{pid}: a pathway with basis variants must have a Part 61 view (the default)")
    if len(bases) == 1:
        errs.append(f"{pid}: basis variants need at least two bases (got only Part {bases[0]})")
    views = bases if len(bases) > 1 else [None]
    raw_start = src.get("startAt") or []
    start_seen: set[str] = set()
    for view in views:
        vnodes, vedges = _view(nodes, edges, view)
        tag = f" [Part {view} view]" if view else ""
        verrs: list[str] = []
        if not vnodes:
            errs.append(f"{pid}{tag}: no nodes in this view")
            continue
        anc = _graph_rules(pid, vnodes, vedges, verrs)
        for n in compiled_nodes:
            if n["id"] in vnodes and n.get("kind") == "decision" and len(vnodes[n["id"]].get("anyOf") or []) < 2:
                verrs.append(f"{pid}: decision {n['id']} has fewer than 2 alternatives (rule 5)")
        for s0 in raw_start:
            sid = s0.get("id") if isinstance(s0, dict) else s0
            if sid in vnodes:
                start_seen.add(sid)
        # grounding (rule 6) in this view
        for n in compiled_nodes:
            if not n.get("summary") or n["id"] not in vnodes:
                continue
            own = list(node_spans.get(n["id"], []))
            for m in vnodes[n["id"]].get("anyOf") or []:
                own += node_spans.get(m, [])
            for a in anc.get(n["id"], set()):
                own += node_spans.get(a, [])
            have = set().union(*(numbers(t) for t in own)) if own else set()
            missing = sorted(numbers(CITE_LIKE_RX.sub(" ", n["summary"]), skip_one=True) - have, key=lambda x: (len(x), x))
            if missing:
                verrs.append(f"{pid} node {n['id']}: summary number(s) {missing} aren't in a span of this node or its ancestors (rule 6)")
        # a sub-pathway's own summary replaces its members' summaries: grounded in the members' spans and the
        # ancestors of any member, in this view
        for gid, g in groups.items():
            if not g.get("summary"):
                continue
            members = [i for i in vnodes if gid in (nodes[i].get("groupPath") or [])]
            if not members:
                continue
            own = [t for i in members for t in node_spans.get(i, [])]
            for i in members:
                for a in anc.get(i, set()):
                    own += node_spans.get(a, [])
            have = set().union(*(numbers(t) for t in own)) if own else set()
            missing = sorted(numbers(CITE_LIKE_RX.sub(" ", g["summary"]), skip_one=True) - have, key=lambda x: (len(x), x))
            if missing:
                verrs.append(f"{pid} sub-pathway {gid}: summary number(s) {missing} aren't in a span of its nodes or their ancestors (rule 6)")
        # the composed summary of this view (SPEC-2 §5.1): at most SUMMARY_MAX_WORDS words
        words = summary_word_count(composed_summary(nodes, groups, vnodes))
        if words > SUMMARY_MAX_WORDS:
            verrs.append(f"{pid}: composed summary is {words} words; at most {SUMMARY_MAX_WORDS} per basis view (SPEC-2 §5.1)")
        errs += [e + tag for e in verrs]
    for gid, g in groups.items():
        if g.get("summary"):
            gcites = [(c.get("key", ""), c.get("path", "")) for i, n in nodes.items() if gid in (n.get("groupPath") or [])
                      for c in n.get("cites") or [] if isinstance(c, dict)]
            _text_rules(f"{pid} sub-pathway {gid} summary", g["summary"], gcites, errs)
    # startAt (rule 5)
    start = []
    for s0 in raw_start:
        sid = s0.get("id") if isinstance(s0, dict) else s0
        if sid not in nodes:
            errs.append(f"{pid}: startAt {sid!r} doesn't exist (rule 5)")
            continue
        if nodes[sid].get("kind") not in ("milestone", "decision"):
            errs.append(f"{pid}: startAt {sid} is a {nodes[sid].get('kind')}, not a milestone or decision")
            continue
        if sid not in start_seen:
            errs.append(f"{pid}: startAt {sid} isn't in any basis view")
        entry = {"id": sid}
        if isinstance(s0, dict):
            if s0.get("label"):
                entry["label"] = s0["label"]
                _text_rules(f"{pid} startAt {sid} label", s0["label"], [], errs)
            if s0.get("holds") is not None:
                lv = s0["holds"] if isinstance(s0["holds"], list) else [s0["holds"]]
                if not lv or any(x not in HOLDS for x in lv) or len(set(lv)) != len(lv):
                    errs.append(f"{pid}: startAt {sid} holds must be one of {HOLDS} (or a list of them)")
                else:
                    legacy = next((x for x in lv if x in LEGACY_HOLDS), None)
                    if legacy is not None:
                        entry["holds"] = legacy
                    if rest := [x for x in lv if x != legacy]:
                        entry["holdsAlso"] = rest
        start.append(entry)
    for n in compiled_nodes:
        b = _basis_set(nodes[n["id"]].get("basis")) & set(BASES)
        if b:
            n["basis"] = sorted(b, key=BASES.index)
    if errs:
        res.errors += errs
        return
    # rule 9: a cited section amended after the pathway was checked (or never checked) needs a re-check
    check = src.get("check") or {}
    checked_at = check.get("at") if isinstance(check.get("at"), str) and re.match(r"^\d{4}-\d{2}-\d{2}$", check.get("at", "")) else None
    # recheck_keys = sections whose text changed since the check (the app marks those nodes "Text changed…"); a pathway
    # never checked ships amber too, but none of its text "changed"
    recheck = [] if checked_at is None else sorted(k for k in cited_keys if (amended.get(k) or "") > checked_at)
    if checked_at is None:
        res.warnings.append(f"{pid}: not checked yet (check.at missing): ships as Needs re-check")
    elif recheck:
        res.warnings.append(f"{pid}: cited sections amended since the check on {checked_at}: {recheck} (rule 9)")
    graph = {"id": pid, "version": src["version"], "kind": src["kind"], "title": title, "questions": qs,
             "bases": bases if len(bases) > 1 else [], "startAt": start, "nodes": compiled_nodes, "edges": edges, "flags": flags,
             "groups": list(groups.values()), **({"form": form} if form else {}),
             "authoring": {k: auth[k] for k in ("by", "at", "packVersion", "sourceEdition") if k in auth}}
    res.compiled.append({"id": pid, "version": src["version"], "kind": src["kind"], "title": title, "sort": sort,
                         "needs_recheck": 1 if recheck or checked_at is None else 0, "recheck_keys": json.dumps(recheck),
                         "checked_by": check.get("by"), "checked_at": checked_at,
                         "checked_pack": check.get("packVersion") if isinstance(check.get("packVersion"), int) else None,
                         "cfi_reviewed": 1 if check.get("cfiReviewed") is True else 0, "graph": graph})
    res.spans += spans_out


def compile_all(con: sqlite3.Connection, sources: dict[str, dict], amended: dict[str, str] | None = None,
                endorsements: dict | None = None) -> Result:
    """`endorsements`: the AC 61-65 list (default: pipeline/endorsements.json)."""
    res = Result()
    cor = Corpus(con)
    data = EN.load() if endorsements is None else endorsements
    if bad := EN.validate(data):
        res.errors += bad
        return res
    listed = {it["id"]: it for it in data["items"]}
    for i, pid in enumerate(sorted(sources)):
        compile_one(pid, sources, cor, amended or {}, res, i, listed)
    used = {e for c in res.compiled for n in c["graph"]["nodes"] for e in n.get("endorsements", [])}
    if used:
        res.endorsements = EN.packed(data)
        if unused := [i for i in listed if i not in used]:
            res.warnings.append(f"endorsements: in the list but on no node: {unused}")
        if res.endorsements["source"]["newerEdition"]:
            res.warnings.append(f"endorsements: {data['source']['doc']} may have been replaced (weekly check); re-verify the numbers")
    # renumber spans densely in compile order (ids are only referenced from graph JSON of the same build)
    return res


def write(con: sqlite3.Connection, res: Result) -> None:
    con.executescript(CREATE)
    con.execute("DELETE FROM pathways")
    con.execute("DELETE FROM pathway_span")
    con.execute("DELETE FROM pathway_vectors")
    con.executemany("INSERT INTO pathways VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                    [(c["id"], c["version"], c["kind"], c["title"], c["sort"], c["needs_recheck"], c["recheck_keys"],
                      c["checked_by"], c["checked_at"], c["checked_pack"], c["cfi_reviewed"],
                      json.dumps(c["graph"], ensure_ascii=False, sort_keys=True)) for c in res.compiled])
    con.executemany("INSERT INTO pathway_span VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", res.spans)
    con.execute("INSERT OR REPLACE INTO meta VALUES ('pathway_schema', ?)", (str(SCHEMA_VERSION),))
    con.execute("DELETE FROM meta WHERE key='endorsements'")
    if res.endorsements:
        con.execute("INSERT INTO meta VALUES ('endorsements', ?)",
                    (json.dumps(res.endorsements, ensure_ascii=False, sort_keys=True),))
    con.commit()


def report(res: Result) -> dict:
    return {"pathways": len(res.compiled), "spans": len(res.spans), "errors": res.errors, "warnings": res.warnings,
            "needs_recheck": [c["id"] for c in res.compiled if c["needs_recheck"]],
            "ids": [c["id"] for c in res.compiled]}


def default_dir() -> Path:
    for d in (ROOT / "pathways", ROOT / "content-repo" / "pathways"):
        if d.is_dir():
            return d
    return ROOT / "pathways"


def compile_into(con: sqlite3.Connection, directory: Path | None = None, amended: dict[str, str] | None = None) -> dict:
    """build_pack.py: compile every pathway into the open pack, or raise SystemExit listing every violation."""
    d = directory or default_dir()
    sources, errs = load_sources(d) if d.is_dir() else ({}, [])
    res = compile_all(con, sources, amended) if not errs else Result(errors=errs)
    if res.errors:
        raise SystemExit("pathway compiler: %d violation(s); the pack build fails:\n  " % len(res.errors)
                         + "\n  ".join(res.errors))
    write(con, res)
    return report(res)


def verify_pack(con: sqlite3.Connection) -> dict:
    """The runtime check (SPEC-2 §5.4), in Python, on the final pack bytes: every stored span's offsets give exactly its
    text (scalar, UTF-16 and UTF-8), every span id in a graph exists, and every pathway has its question vectors."""
    if not con.execute("SELECT 1 FROM sqlite_master WHERE name='pathways'").fetchone():
        return {"pathways": 0, "spans": 0, "bad": [], "missing_vectors": []}
    bad = []
    row = con.execute("SELECT value FROM meta WHERE key='endorsements'").fetchone()
    listed = {it["id"] for it in json.loads(row[0])["items"]} if row else set()
    cells: dict[int, list] = {}
    rows = con.execute("SELECT s.id, s.pathway_id, s.block_id, s.cell_row, s.cell_col, s.start, s.end, s.start_utf16, "
                       "s.end_utf16, s.start_utf8, s.end_utf8, s.text, b.text, b.table_id FROM pathway_span s "
                       "LEFT JOIN block b ON b.id = s.block_id").fetchall()
    for sid, pid, bid, r, c, a, z, a16, z16, a8, z8, text, btext, tid in rows:
        if btext is None:
            bad.append(f"{pid} span {sid}: block {bid} missing")
            continue
        container = btext
        if r is not None:
            if tid not in cells:
                cells[tid] = json.loads(con.execute("SELECT cells FROM tbl WHERE id=?", (tid,)).fetchone()[0])
            try:
                container = cells[tid][r][c]["t"]
            except (IndexError, KeyError, TypeError):
                bad.append(f"{pid} span {sid}: cell {r},{c} missing")
                continue
        u16, u8 = container.encode("utf-16-le"), container.encode()
        if (container[a:z] != text or u16[2 * a16:2 * z16].decode("utf-16-le", "replace") != text
                or u8[a8:z8].decode("utf-8", "replace") != text):
            bad.append(f"{pid} span {sid}: offsets don't give the stored text")
    ids = {r[0] for r in rows}
    for pid, graph in con.execute("SELECT id, graph FROM pathways"):
        for n in json.loads(graph)["nodes"]:
            bad += [f"{pid} node {n['id']}: endorsement {e} isn't in the pack's list" for e in n.get("endorsements", []) if e not in listed]
            for cite in n.get("cites", []):
                bad += [f"{pid} node {n['id']}: span {x} not stored" for x in cite["spans"] if x not in ids]
    have_vec = {r[0] for r in con.execute("SELECT DISTINCT pathway_id FROM pathway_vectors")}
    pids = [r[0] for r in con.execute("SELECT id FROM pathways")]
    return {"pathways": len(pids), "spans": len(rows), "bad": bad, "missing_vectors": [p for p in pids if p not in have_vec]}


# ---------------------------------------------------------------- reference router (SPEC-2 §6.1; Swift: PathwayRouter)
# QA BUG-98/105: helicopter words for the military start rule and the P27 tier cap. An Apache is the AH-64 unless it's
# the Piper PA-23 twin or a place; "chinook", "seahawk" and "apache" on their own (no service word) are a wind, a
# football team or a tribe, so they need an aviation word next to them; a designator (UH-60, CH-47, AH-64) or Black
# Hawk is enough alone. Same strings in Swift (PathwayRouter).
APACHE_RX = r"(?<!piper )(?<!piper's )(?<!pa-23 )(?<!pa23 )\bapaches?\b(?! junction)"
HELI_DESIGNATOR_RX = r"\b(?:uh|hh|mh|sh|ah|ch|th|oh)-?\d{1,3}[a-z]?\b|\bblack[- ]?hawks?\b"
HELI_TYPE_RX = HELI_DESIGNATOR_RX + r"|" + APACHE_RX
HELI_WORD_RX = (r"\b(?:helicopters?|helos?|heli|rotary(?:[- ]wing)?\b(?! clubs?| engines?)|rotorcraft|"
                r"chinooks?\b(?! winds?)|seahawks?\b(?! fans?))|" + HELI_TYPE_RX)
MILITARY_RX = (r"\b(?:military|army|navy|air force|marines?|coast guard|ex-navy|ex-army)\b.*(?:" + HELI_WORD_RX + r")"
               r"|(?:\b(?:helicopters?|helos?|heli|rotary[- ]wing)\b|" + HELI_TYPE_RX + r").*\bmilitary\b"
               r"|" + HELI_DESIGNATOR_RX +
               r"|\b(?:flew|fly|flies|flying|flown|pilot of|pilot on|from) (?:the |an? )?(?:(?:chinook|seahawk)s?\b|"
               + APACHE_RX + r")"
               r"|(?:\b(?:chinook|seahawk)s?\b|" + APACHE_RX + r") (?:pilots?|helicopters?|aviators?|crew|gunships?)\b")
# QA BUG-97/105: fixed-wing (and tiltrotor) military flying. P27 is the helicopter route, so it opens only when the
# question names a helicopter (HELI_WORD_RX: helicopter, helo, rotary, rotorcraft or a helicopter type); otherwise its
# match is at most a card. The fixed-wing list names why ("navy P-8", "Osprey"); a question naming neither, "navy pilot
# transitioning to the airlines", is capped too.
FIXED_WING_RX = (r"\b(?:fixed[- ]?wing|airplanes?|aeroplanes?|fighters?|tankers?|bombers?|airlifters?|jets?|"
                 r"tilt[- ]?rotors?|hercules|globemaster|poseidon|stratotanker|(?:super )?hornets?|hawkeyes?|orions?|"
                 r"ospreys?|growlers?|prowlers?|warthogs?|raptors?|greyhounds?|"
                 r"p-?3c?|p-?8a?|[akmeh]?c-?130[a-z]?|kc-?135|kc-?46|kc-?10|c-?5|c-?17|c-?12|c-?21|c-?26|c-?37|c-?40|"
                 r"c-?2a?|e-?2[cd]?|e-?3|e-?6|ea-?18g?|ea-?6b?|[cm]?v-?22b?|b-?1b?|b-?2|b-?52|f-?15|f-?16|f-?18|"
                 r"f/a-?18[a-f]?|f-?22|f-?35|a-?10|t-?6|t-?34|t-?38|t-?44|t-?45|t-?1a?|u-?2|u-?28)\b")
HELICOPTER_ONLY_PATHWAYS = ("P27",)


def _norm(question: str) -> str:
    """Lowercase, straight apostrophes, single spaces (a newline or no-break space is a space: QA BUG-98)."""
    return re.sub(r"\s+", " ", question.lower().replace("’", "'"))


def names_helicopter(question: str) -> bool:
    """The question names a helicopter: helicopter, helo, rotary, rotorcraft or a helicopter type (QA BUG-105)."""
    return re.search(HELI_WORD_RX, _norm(question)) is not None


def fixed_wing_only(question: str) -> bool:
    """QA BUG-97: the question names fixed-wing or tiltrotor (military) flying and no helicopter."""
    return re.search(FIXED_WING_RX, _norm(question)) is not None and not names_helicopter(question)


def cap_reason(question: str, match: str | None) -> str | None:
    """Why a helicopter-only pathway (P27) can't open for this question, or None: "fixed-wing" (QA BUG-97) or
    "no helicopter" (QA BUG-105). P27 opens only when the question names a helicopter."""
    if match not in HELICOPTER_ONLY_PATHWAYS or names_helicopter(question):
        return None
    return "fixed-wing" if fixed_wing_only(question) else "no helicopter"


def capped_to_card(question: str, match: str | None) -> bool:
    """QA BUG-97/105: a helicopter-only pathway is at most a card unless the question names a helicopter."""
    return cap_reason(question, match) is not None


START_RULES = [  # (level, pattern) — first match wins; same list in Sources/Services/PathwayRouter.swift
    ("none", r"\bfrom (?:zero|scratch|nothing)\b|\bnew (?:student|pilot)\b|\bno (?:experience|certificate|ratings?)\b|\bnever flown\b"),
    # a military helicopter pilot: "military" = P30's "Military pilot" (so P30 keeps its 61.73(b)(3) conversion steps;
    # Lead J30-1), and through START_FALLBACKS P27's "FAA commercial helicopter + IR" (PATHWAY-GOLD PG-002, PG-008-012).
    # A military helicopter type says it too (PG-012 "transitioning from Apache"; "UH-60"); never a Piper Apache / PA-23,
    # Apache Junction, chinook winds, a Seahawks fan (QA BUG-98) or a bare "Apache" (QA BUG-105): MILITARY_RX.
    ("military", MILITARY_RX),
    ("atp", r"\b(?:i (?:have|hold)|i'?m an?|i am an?|already (?:have|hold)|with (?:my|an?)) (?:my |an? )?(?:atp|airline transport)\b"),
    ("cfi", r"\b(?:i (?:have|hold)|i'?m an?|i am an?|already (?:have|hold)|with (?:my|an?)) (?:my |an? )?(?:cfi|flight instructor)\b"),
    ("commercial", r"\b(?:i (?:have|hold)|i'?m an?|i am an?|already (?:have|hold)|with (?:my|an?)) (?:my |an? )?commercial\b"),
    ("instrument", r"\b(?:i (?:have|hold)|i'?m|i am|already (?:have|hold)|with (?:my|an?)) (?:my |an? )?(?:private (?:pilot )?(?:certificate )?(?:and|with|\+) (?:an? |my )?(?:instrument|ir)\b|instrument[- ]rated|ifr[- ]rated)"),
    ("private", r"\b(?:i (?:have|hold)|i'?m an?|i am an?|already (?:have|hold)|with (?:my|an?)) (?:my |an? )?(?:private|ppl)\b"),
    # M2c: a sport pilot (P33's "Sport pilot" chip)
    ("sport", r"\b(?:i (?:have|hold)|i'?m an?|i am an?|already (?:have|hold)|with (?:my|an?)) (?:my |an? )?(?:light[- ])?sport (?:pilot|certificate|license|licence)\b"),
    ("student", r"\b(?:i'?m an?|i am an?|as an?) student\b|\bstudent pilot certificate\b|\bjust soloed\b|\bstudent (?:pilot )?(?:who )?(?:just )?soloed\b"),
]
OUT_OF_SCOPE_RULES = [  # (rule, pattern), first match wins; same list in Swift (PathwayRouter.outOfScopeRules)
    # Hiring / pay / school questions (SPEC-2 J11): the hiring line, and a chart only at or above employer_bar. Clearly
    # matching wording only (QA BUG-56): "for hire", "pay for the fuel", "flight school" alone are regulatory.
    ("airlineHiring", r"\b(?:get|gets|getting|got|be|being) hired\b|\bhiring (?:minimums|requirements|process|"
                      r"standards|criteria)\b|\b(?:airlines?|regionals?|majors?|carriers?) (?:are |is )?hiring\b|"
                      r"\bhir(?:e|es|ing) (?:me|pilots|first officers|captains|cfis)\b|\b(?:is|are) .{0,30}\bhiring\b|"
                      r"\bnew hires?\b|\b(?:at|upon) hire\b|\bairline(?:'s|s)? (?:minimums|requirements|requires?|"
                      r"want|have)\b|\b(?:best|which|good|top|cheapest|choose|choosing|pick|picking) (?:an? |"
                      r"the )?flight schools?\b|\bflight schools? (?:costs?|prices?|reviews?|rankings?|good|any good|"
                      r"worth it|reputable)\b|\bcadet programs?\b|\b(?:starting|first[- ]year|pilot|captain|"
                      r"first officer|airline) (?:pay|salary|salaries)\b|\bpay (?:scale|rates?)\b|\bpays? (?:pilots|"
                      r"first officers|captains)\b|\bhow much (?:do|does|will) .{0,40}\bmake\b|\bsalary\b|"
                      r"\binterview\b|\b(?:four-year|college) degree\b|\b(?:delta air ?lines|united airlines|"
                      r"american airlines|american eagle|southwest airlines|alaska airlines|spirit airlines|"
                      r"frontier airlines|hawaiian airlines|piedmont airlines|psa airlines|sun country airlines|"
                      r"republic airways|endeavor air|envoy air|ups airlines|jetblue|skywest|fedex|netjets|"
                      r"allegiant)(?:'s)? (?:requires?|wants?|looks? for|expects?|minimums|requirements)\b|"
                      r"^(?!.*\b(?:class (?:[a-g]|alpha|bravo|charlie|delta|echo|golf)|airspace|ceilings?|vfr|radio|"
                      r"alpha|bravo|charlie|echo|foxtrot|clearance|cleared|taxi|taxiway|tower|ramp|uncontrolled|"
                      r"hold short|runways?|intersection)\b).*\b(?:(?:united|southwest|spirit|frontier|republic|"
                      r"envoy)(?:'s)? (?:requires?|wants?|looks? for|expects?|minimums|requirements)|"
                      r"delta's (?:requires?|wants?|looks? for|expects?|minimums|requirements)|delta (?:requires?|"
                      r"wants?|looks? for|expects?))\b"),
    # Material that isn't in the corpus: guidance and testing material (ACS/PTS, ACs, 8900.1, interpretations, test prep,
    # handbooks, oral exams, the questions on the recreational drone TRUST test: M2c PN-341; the AIM covers TRUST itself),
    # apps, and other transport modes (QA BUG-66). "knowledge test" alone is regulatory, and so
    # are the oral as part of the practical test, a CDL for BasicMed and a truck-towed glider (QA BUG-75).
    ("notInCorpus", r"\bacs\b|airman certification standards?|\bpts\b|practical test standards|\bac \d{2,3}-\d|"
                    r"advisory circular|\border 8900|\b8900\.1\b|chief counsel|\b(?:legal|faa) interpretations?\b|"
                    r"\binterpretation letters?\b|\binterpretations? (?:say|says|said)\b|\bfoi (?:oral|content|topics|"
                    r"study|book|questions|material)\b|\blearning theory\b|fundamentals of instructing (?:content|"
                    r"topics|book|handbook)|\b(?:knowledge|written|trust) (?:test|exam) (?:questions|answers|topics|content|"
                    r"study|prep|bank)\b|\bquestion bank\b|\bquestions (?:are )?(?:on|in) the\b.{0,40}\b(?:written|"
                    r"knowledge|oral|trust (?:test|exam))\b|^(?!.*\b(?:practical test|checkride)).*\boral (?:exam|test)\b|\btest prep\b|"
                    r"passing score|\btask list\b|\bphak\b|pilot's handbook of aeronautical knowledge|\bafh\b|"
                    r"(?<!operating )(?<!owner's )\bhandbooks?\b|\bforeflight\b|\bgarmin pilot\b|\bmyflightbook\b|"
                    r"\blogten\b|\bfltplan\b|\btrain conductors?\b|\brailroads?\b|\blocomotives?\b|"
                    r"^(?!.*\b(?:basicmed|basic med|medical)\b).*(?:\bcdl\b|\bcommercial driver's licen[cs]e\b)|"
                    r"\btrucks?\b(?![- ]tow)|\btrucking\b"),
    # An employer only named (QA BUG-71): the hiring line alongside, the normal tiers apply, so "military helicopter
    # pilot to Delta" still gets its chart. Checked last: hiring wording above wins. Airline names only as airline names
    # (QA BUG-72): full names, "<name> pilots", or a bare name after employer wording ("fly for", "pilot at/to", "like"),
    # never "United States", "American registered", "delta wing", "run-ups", "Hawaiian islands", "Piedmont Triad".
    # Pilots say "Delta" for Class D (QA BUG-77): with class letters, airspace, ceiling, VFR, radio, a phonetic letter or
    # taxiway/tower words (clearance, taxi, tower, ramp, uncontrolled, hold short, runway, intersection; QA BUG-78)
    # in the question a bare name is never an airline, nor before a place ("Delta Junction", "Southwest Florida
    # International"); "American" counts only at the end of a clause ("to American", "American as a first officer").
    ("employerNamed", r"\b(?:delta air ?lines|united airlines|american airlines|american eagle|southwest airlines|"
                      r"alaska airlines|spirit airlines|frontier airlines|hawaiian airlines|piedmont airlines|"
                      r"psa airlines|sun country airlines|republic airways|endeavor air|envoy air|ups airlines|"
                      r"jetblue|skywest|fedex|netjets|allegiant)\b|^(?!.*\b(?:class (?:[a-g]|alpha|bravo|charlie|"
                      r"delta|echo|golf)|airspace|ceilings?|vfr|radio|alpha|bravo|charlie|echo|foxtrot|clearance|"
                      r"cleared|taxi|taxiway|tower|ramp|uncontrolled|hold short|runways?|"
                      r"intersection)\b).*\b(?:(?:delta|united|southwest|spirit|frontier|ups) (?:pilots?|captains?|"
                      r"first officers?)\b|(?:delta|united|southwest|spirit|frontier|republic|envoy)'s\b|(?:(?:fly|"
                      r"flying|flies|flew|work|working|works|worked) (?:for|at)|(?:pilots?|captains?|first officers?|"
                      r"jobs?|careers?|positions?) (?:at|for|with|to)|hired (?:at|by)|(?:apply|applying|"
                      r"applied) (?:to|at|for)|joins?|joining|(?:get|getting|go|going|move|moving|switch|switching|"
                      r"transition|transitioning|path|pathway|route) to|like|such as) (?:(?:delta|united|southwest|"
                      r"spirit|frontier|republic|envoy|ups|sun country)\b(?! (?:states|kingdom|nations|arab|wings?|"
                      r"airspace|islands?|airports?|soil|territory|citizens?|citizenship|registered|registry|made|"
                      r"built|aircraft|licen[cs]es?|certificates?|of|junction|international|regional|municipal|county|"
                      r"field|airfield|executive|florida|georgia|oregon|texas|arizona|alaska|samoa|class|area|"
                      r"ceilings?|requirements?|rules|minimums|weather|tower|approach|corridor|transition)\b)|"
                      r"american(?=\s*(?:$|[,.?!;:)])|\s+(?:and|or|as|after|someday|one day|eventually|but|so|if|when|"
                      r"now|soon|later|next|what|how|which|do|does|can|should|is)\b)))"),
]


def start_hint(question: str) -> str | None:
    q = _norm(question)
    for level, pat in START_RULES:
        if re.search(pat, q):
            return level
    return None


def start_levels(entry: dict) -> list[str]:
    """The start levels a compiled startAt entry matches: "holds" (a level builds 1-5 know) plus "holdsAlso"."""
    return ([entry["holds"]] if entry.get("holds") else []) + list(entry.get("holdsAlso") or [])


def start_point(level: str | None, graph: dict) -> dict | None:
    """The chip a start level preselects in a compiled pathway (Swift PathwayRouter.startPoint): the first entry that
    holds the level, else the first that holds one of its START_FALLBACKS; None = no preselection (the first chip).
    "From nothing" never picks a chip that also holds `military` (QA BUG-99: P30's "Military pilot" holds none only so
    builds 1-5 can read it): a zero-time veteran isn't told he is a military pilot."""
    if level is None:
        return None
    for lv in [level] + START_FALLBACKS.get(level, []):
        for e in graph.get("startAt") or []:
            if lv in start_levels(e) and not (lv == "none" and "military" in start_levels(e)):
                return e
    return None


def out_of_scope(question: str) -> str | None:
    q = question.lower().replace("’", "'")
    for ft, pat in OUT_OF_SCOPE_RULES:
        if re.search(pat, q):
            return ft
    return None


def route(scores: dict[str, float], threshold: float, margin: float) -> tuple[str | None, list[str]]:
    """scores: pathway id -> best cosine over its questions and title. Returns (match or None, near matches <= 2)."""
    ranked = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
    if not ranked:
        return None, []
    top, s1 = ranked[0]
    s2 = ranked[1][1] if len(ranked) > 1 else -1.0
    if s1 >= threshold and s1 - s2 >= margin:
        return top, []
    return None, [p for p, s in ranked[:2] if s >= threshold - 0.05]


def route_question(question: str, scores: dict[str, float], routing: dict) -> tuple[str | None, list[str], str | None]:
    """The whole routing decision (SPEC-2 §6.1, J11), mirrored by the app's PathwayRouter.route(question:):
    - guidance/testing material that isn't in the corpus (ACS, ACs, 8900.1, interpretations): no chart, notInCorpus line;
    - hiring/pay/school questions: the hiring line, and a chart only for a strong match (score >= employer_bar);
    - an employer only named ("military helicopter pilot to Delta"): the hiring line alongside, threshold + margin as usual
      (QA BUG-71);
    - otherwise threshold + margin."""
    oos = out_of_scope(question)
    if oos == "notInCorpus":
        return None, [], oos
    m, near = route(scores, routing["threshold"], routing["margin"])
    if oos == "airlineHiring" and m is not None and scores[m] < routing.get("employer_bar", 1.0):
        return None, near, oos
    return m, near, oos


def route_tier(question: str, scores: dict[str, float], routing: dict) -> tuple[str | None, str | None, list[str], str | None]:
    """SPEC-2 §6.1 two tiers (Lead 2026-12-23): `route_question`'s match is "open" (the chart opens, the results one tap
    back) when its score >= open_threshold and its lead over the second pathway >= open_margin, else "card" (a
    "Checked pathway" card above the results); a helicopter-only pathway is at most a card unless the question names a
    helicopter (QA BUG-97/105). Returns (match, tier, near, out-of-scope rule)."""
    m, near, oos = route_question(question, scores, routing)
    if m is None:
        return None, None, near, oos
    others = [v for k, v in scores.items() if k != m]
    lead = scores[m] - (max(others) if others else -1.0)
    ot, om = routing.get("open_threshold"), routing.get("open_margin")
    tier = "open" if ot is not None and om is not None and scores[m] >= ot and lead >= om else "card"
    if tier == "open" and capped_to_card(question, m):  # QA BUG-97/105
        tier = "card"
    return m, tier, near, oos


def best_scores(con: sqlite3.Connection, qv) -> dict[str, float]:
    import numpy as np
    out: dict[str, float] = {}
    for pid, scale, blob in con.execute("SELECT pathway_id, scale, vec FROM pathway_vectors"):
        v = np.frombuffer(blob, dtype=np.int8).astype(np.float32)
        s = float(scale * (v @ qv))
        out[pid] = max(out.get(pid, -1.0), s)
    return out


def embed_into(con: sqlite3.Connection, embed) -> int:
    """Embeds every pathway question and title (query-style, like the app's encoder) into pathway_vectors."""
    import numpy as np
    con.executescript(CREATE)
    con.execute("DELETE FROM pathway_vectors")
    rows = []
    for pid, title, graph in con.execute("SELECT id, title, graph FROM pathways ORDER BY sort").fetchall():
        g = json.loads(graph)
        for kind, text in [("title", title)] + [("question", q) for q in g["questions"]]:
            v = embed(text).astype(np.float32)
            m = float(np.abs(v).max()) or 1.0
            scale = m / 127.0
            q = np.clip(np.rint(v / scale), -127, 127).astype(np.int8)
            rows.append((pid, kind, text, scale, q.tobytes()))
    con.executemany("INSERT INTO pathway_vectors(pathway_id, kind, text, scale, vec) VALUES (?,?,?,?,?)", rows)
    con.commit()
    return len(rows)


NO_EMPLOYER_CHART = 1.01  # above any cosine score
DEFAULT_ROUTING = {"employer_bar": 0.95, "threshold": 0.92, "margin": 0.012, "open_threshold": 0.98, "open_margin": 0.05}

# Two tiers (Lead 2026-12-23, SPEC-2 §6.1), both calibrated on the dev splits only:
CARD_V1_MAX = 0.05            # share of v1 search gold (dev) questions allowed an unrelated match (card or open)
CARD_MARGINS = (0.012, 0.016, 0.02, 0.025, 0.03)  # never 0: at margin 0 the held-out wrong cards doubled (PM, 18/88)
OPEN_MARGINS = (0.03, 0.04, 0.05, 0.06, 0.08, 0.10)  # open: zero unrelated opens on any dev set, lead >= 0.03
OPEN_HEADROOM = 0.01  # conservative open tier (Lead, M2c round 2): every dev row that must not open stays this far away


def _headroom(unsafe: list[tuple[float, float]], ot: float, om: float) -> float:
    """How far the open tier (open_threshold ot, open_margin om) is from opening the nearest unsafe dev row (score,
    lead): a row opens iff score >= ot and lead >= om, so its distance is max(ot - score, om - lead); negative = it opens.
    No unsafe rows -> 1.0."""
    return min((max(ot - t, om - lead) for t, lead in unsafe), default=1.0)


def _pick_open(unsafe: list[tuple[float, float]], good: list[tuple[float, float]], thresholds: list[float],
               margins) -> tuple[int, float, float, float]:
    """(dev opens, open margin, open threshold, headroom). Per margin: the thresholds whose headroom >= OPEN_HEADROOM
    (an upper range: headroom only grows with the threshold), the most `good` rows (score, lead) they open, and the
    middle of the thresholds that open that many. Across margins: the most opens, then the larger headroom at that
    middle, then the larger margin. 1.01 is always a candidate, so something is always picked."""
    best = None
    for om in margins:
        ok = [t for t in thresholds if _headroom(unsafe, t, om) >= OPEN_HEADROOM - 1e-9]  # fp: 0.94 - 0.93
        if not ok:
            continue
        opens = {t: sum(s >= t and lead >= om for s, lead in good) for t in ok}
        n = max(opens.values())
        ot = _midpoint([t for t, v in opens.items() if v == n])
        cand = (n, round(_headroom(unsafe, ot, om), 5), om, ot)
        best = cand if best is None or cand[:3] > best[:3] else best
    assert best is not None, "pass 1.01 among the thresholds"
    n, hr, om, ot = best
    return n, om, ot, hr


def _midpoint(feasible: list[float]) -> float:
    """The middle of the threshold range that gives the best result: robust on both sides (and to fp rounding)."""
    return round((min(feasible) + max(feasible)) / 2, 5)


def _cuts(scores) -> list[float]:
    """Candidate thresholds between consecutive distinct scores (never on one: fp rounding can't flip a row)."""
    v = sorted(set(scores))
    if not v:
        return []
    return [round(v[0] - 0.0005, 5)] + [round((a + b) / 2, 5) for a, b in zip(v, v[1:])] + [round(v[-1] + 0.0005, 5)]


def _leaks(con: sqlite3.Connection, rows: list[dict], at: float = 0.85) -> set[str]:
    """Gold rows that are (near-)copies of a pathway routing question: their scores say nothing about routing."""
    import difflib

    def norm(t: str) -> str:
        return re.sub(r"[^a-z0-9 ]", "", t.lower()).strip()
    qs = [norm(q) for (g,) in con.execute("SELECT graph FROM pathways") for q in json.loads(g)["questions"]]
    return {r.get("id", r["q"]) for r in rows
            if any(difflib.SequenceMatcher(None, norm(r["q"]), q).ratio() > at for q in qs)}


def calibrate(con: sqlite3.Connection, embed, gold_path: Path | None, v1_gold_path: Path | None = None,
              keep: dict | None = None) -> dict:
    """The two routing tiers (SPEC-2 §6.1, §9) on the DEV splits only; defaults without a pathway gold set.

    Card tier (threshold, margin >= 0.012): at most CARD_V1_MAX of the v1 search gold dev questions may match a pathway
    that cites none of their expected sections (unless the pathway gold's `v1_related` lists that pathway for the row: a
    pathway built to answer that very question, PATHWAY-GOLD v4); within that, route as many pathway dev positives as possible to their
    pathway (or one the row's `accepts` lists: two pathways genuinely answer it, PATHWAY-GOLD v4.2), then reject as many dev negatives as possible, then prefer the larger margin.
    Open tier (open_threshold >= threshold, open_margin >= 0.03): zero unrelated opens on the v1 dev questions, zero
    wrong opens on the pathway dev positives and zero opens on the dev negatives, with every such row at least
    OPEN_HEADROOM (0.01) away from opening (score below open_threshold or lead below open_margin by that much:
    conservative, Lead round 2); within that, open as many dev positives as possible, then the larger headroom, then
    the larger margin.
    Both thresholds are the middle of the range that achieves the best result, unless `keep` (the routing of the pack
    being rebuilt) still achieves that best result and every gate: then its tier stays put, so a re-calibration that
    doesn't need to move a threshold doesn't. Held-out rows are scored and reported, never used to choose.
    Hiring questions keep their bar (route_question)."""
    cfg = dict(DEFAULT_ROUTING, calibrated_on="defaults (no pathway gold set)")
    ids = {r[0] for r in con.execute("SELECT id FROM pathways")}
    gold = json.loads(gold_path.read_text()) if gold_path and gold_path.exists() else None
    rep: dict = {}
    if gold and ids:
        pos = [g for g in gold.get("positives", []) if g.get("pathway") in ids]
        neg = gold.get("negatives", [])
        v1 = json.loads(v1_gold_path.read_text())["positives"] if v1_gold_path and v1_gold_path.exists() else []
        sc_p = [(g, best_scores(con, embed(g["q"]))) for g in pos]
        sc_n = [(g, best_scores(con, embed(g["q"]))) for g in neg]
        # open negatives (PATHWAY-GOLD v4.3, QA BUG-97): questions that may get their pathway's card but never open it
        sc_o = [(g, best_scores(con, embed(g["q"]))) for g in gold.get("open_negatives", []) if g.get("pathway") in ids]
        sc_v = [(g, best_scores(con, embed(g["q"]))) for g in v1]

        def split(rows, name):
            return [x for x in rows if x[0].get("split", "dev") == name]
        dev_p, dev_n, dev_v = split(sc_p, "dev"), split(sc_n, "dev"), split(sc_v, "dev")
        dev_o = split(sc_o, "dev")
        cites: dict[str, set[str]] = {}
        for pid, graph in con.execute("SELECT id, graph FROM pathways"):
            cites[pid] = {c["key"] for n in json.loads(graph)["nodes"] for c in (n.get("cites") or [])}

        related = {k: set(v) for k, v in gold.get("v1_related", {}).items()}

        def unrelated(g, m) -> bool:
            return m is not None and m not in related.get(g.get("id", ""), set()) \
                and not (cites.get(m, set()) & set(g.get("expected", [])))

        def tiers(rows, r):
            return [(g, *route_tier(g["q"], sc, r)[:2]) for g, sc in rows]

        def right(g, m) -> bool:  # the row's pathway, or one its "accepts" lists (PATHWAY-GOLD v4.2)
            return m is not None and (m == g["pathway"] or m in g.get("accepts", ()))

        # employer bar: just below the weakest dev positive the hiring rule fires on; none (the usual case since BUG-71
        # moved bare employer names to their own rule) -> hiring questions never get a chart
        emp = [sc.get(g["pathway"], 0) for g, sc in dev_p if out_of_scope(g["q"]) == "airlineHiring"]
        bar = round(min(emp) - 0.001, 4) if emp else NO_EMPLOYER_CHART
        tops = _cuts(max(sc.values()) for _, sc in dev_p + dev_n + dev_v if sc)
        if dev_p and tops:
            # 1. card tier
            res: dict[float, dict[float, tuple]] = {}
            for mg in CARD_MARGINS:
                for thr in tops:
                    r = {"threshold": thr, "margin": mg, "employer_bar": max(bar, thr)}
                    if dev_v and sum(unrelated(g, m) for g, m, _ in tiers(dev_v, r)) > CARD_V1_MAX * len(dev_v):
                        continue
                    ok_p = sum(right(g, m) for g, m, _ in tiers(dev_p, r))
                    ok_n = sum(m is None for g, m, _ in tiers(dev_n, r))
                    res.setdefault(mg, {})[thr] = (ok_p, ok_n)
            if res:
                best = max((v, mg) for mg, d in res.items() for v in d.values())
                (want, mg) = best
                thr = _midpoint([t for t, v in res[mg].items() if v == want])
                if keep and keep.get("margin") == mg and "threshold" in keep:
                    k = {"threshold": keep["threshold"], "margin": mg, "employer_bar": max(bar, keep["threshold"])}
                    v1_ok = not dev_v or sum(unrelated(g, m) for g, m, _ in tiers(dev_v, k)) <= CARD_V1_MAX * len(dev_v)
                    got = (sum(right(g, m) for g, m, _ in tiers(dev_p, k)), sum(m is None for g, m, _ in tiers(dev_n, k)))
                    if v1_ok and got == want:
                        thr = keep["threshold"]
                card = {"threshold": thr, "margin": mg, "employer_bar": max(bar, thr)}
            else:  # nothing meets the v1 cap: the strictest card
                card = {"threshold": tops[-1], "margin": CARD_MARGINS[-1], "employer_bar": max(bar, tops[-1])}
            # 2. open tier, on top of the card tier
            # unsafe = dev rows whose card match would be a wrong open: (score, lead) of that match
            def score_lead(sc, m):
                others = [v for k, v in sc.items() if k != m]
                return sc[m], sc[m] - (max(others) if others else -1.0)
            # (a capped match can't open whatever the thresholds: QA BUG-97)
            unsafe, good = [], []
            for kind, rows in (("v", dev_v), ("p", dev_p), ("n", dev_n), ("o", dev_o)):
                for g, sc in rows:
                    m = route_question(g["q"], sc, card)[0]
                    if m is None or capped_to_card(g["q"], m):
                        continue
                    wrong = unrelated(g, m) if kind == "v" else (not right(g, m) if kind == "p" else
                                                                 (m == g["pathway"] if kind == "o" else True))
                    if kind == "o" and not wrong:
                        continue
                    if wrong:
                        unsafe.append(score_lead(sc, m))
                    elif kind == "p":
                        good.append(score_lead(sc, m))
            ok, om, ot, hr = _pick_open(unsafe, good, [t for t in tops if t >= card["threshold"]] + [1.01],
                                        sorted({max(om, card["margin"]) for om in OPEN_MARGINS}))
            if keep and keep.get("open_margin") == om and keep.get("open_threshold") is not None \
                    and keep["open_threshold"] >= card["threshold"]:
                kt = keep["open_threshold"]
                khr = _headroom(unsafe, kt, om)
                if khr >= OPEN_HEADROOM - 1e-9 and sum(t >= kt and ld >= om for t, ld in good) == ok:
                    ot, hr = kt, round(khr, 5)
            rep_open = {"open_headroom": hr, "open_headroom_min": OPEN_HEADROOM}
            cfg = dict(card, open_threshold=ot, open_margin=om,
                       calibrated_on="pathway + v1 gold dev splits: card <= 5% unrelated, open 0 unrelated, headroom >= 0.01")

        def tally(rows, kind):
            out = {"n": len(rows), "open": 0, "card": 0, "open_wrong": 0, "card_wrong": 0, "misses": []}
            for g, m, t in tiers(rows, cfg):
                if kind == "pos":
                    good = right(g, m)
                    if m is not None:
                        out[t if good else t + "_wrong"] += 1
                    if not good:
                        out["misses"].append(f"{g.get('id', '')} -> {m or 'none'}" + (f" ({t})" if t else ""))
                elif kind == "neg":
                    if m is not None:
                        out[t] += 1
                        out["misses"].append(f"{g.get('id', '')} -> {m} ({t})")
                else:
                    if m is not None:
                        out[t + ("_wrong" if unrelated(g, m) else "")] += 1
            if kind == "pos":
                out["ok"] = out["open"] + out["card"]
            elif kind == "neg":
                out["ok"] = out["n"] - out["open"] - out["card"]
            else:  # v1: open/card = on-topic matches, *_wrong = unrelated
                out.pop("misses")
            return out
        leaked = _leaks(con, [g for g, _ in dev_p + dev_n])
        rep = {"dev_routing": tally(dev_p, "pos"), "holdout_routing": tally(split(sc_p, "holdout"), "pos"),
               "dev_negatives": tally(dev_n, "neg"), "holdout_negatives": tally(split(sc_n, "holdout"), "neg"),
               "open_negatives": {"n": len(sc_o), "opened": sorted(g["id"] for g, m, t in tiers(sc_o, cfg)
                                                                    if t == "open" and m == g["pathway"])},
               "dev_routing_unleaked": tally([x for x in dev_p if x[0].get("id") not in leaked], "pos"),
               "dev_leaked": sorted(leaked),
               "gold_sha256": __import__("hashlib").sha256(gold_path.read_bytes()).hexdigest(),
               **(rep_open if dev_p and tops else {})}
        if sc_v:
            rep["v1_dev"] = tally(dev_v, "v1")
            rep["v1_holdout"] = tally(split(sc_v, "holdout"), "v1")
    keys = ("threshold", "margin", "employer_bar", "open_threshold", "open_margin", "calibrated_on")
    con.execute("INSERT OR REPLACE INTO meta VALUES ('pathway_routing', ?)", (json.dumps({k: cfg[k] for k in keys}, sort_keys=True),))
    con.commit()
    return {**cfg, **rep}


# ---------------------------------------------------------------- CLI
def _fetch_corpus(channel: str, out: Path) -> Path:
    """Downloads only corpus.sqlite of the published pack and checks it against the signed index and manifest."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import base64
    import hashlib
    import urllib.request
    import zlib
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    base = "https://pavanakarna-commits.github.io/regfinder-content"
    sub = "v1" if channel == "prod" else "dev/v1"

    def get(u):
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "regfinder-build"}), timeout=300) as r:
            return r.read()
    swift = (ROOT / "Sources/Support" / ("PackKeys.swift" if channel == "prod" else "PackKeysDev.swift")).read_text()
    keys = dict(zip(re.findall(r'(?:productionKeyID|backupKeyID|keyID) = "([^"]+)"', swift),
                    re.findall(r'(?:productionPublicKey|backupPublicKey|publicKey) = "([^"]+)"', swift)))
    body, sig = get(f"{base}/{sub}/manifest.json"), get(f"{base}/{sub}/manifest.sig")
    idx = json.loads(body)
    key = Ed25519PublicKey.from_public_bytes(base64.b64decode(keys[idx["signing_key_id"]]))
    key.verify(base64.b64decode(sig), body)
    cur = idx["current"]
    mb, sb = get(cur["manifest"]["url"]), get(cur["signature"]["url"])
    key.verify(base64.b64decode(sb), mb)
    want = next(f for f in json.loads(mb)["files"] if f["name"] == "corpus.sqlite")
    r = next(f for f in cur["files"] if f["name"] == "corpus.sqlite")
    raw = get(r["url"])
    data = zlib.decompress(raw, -15) if r.get("encoding") == "deflate" else raw
    if hashlib.sha256(data).hexdigest() != want["sha256"]:
        raise SystemExit("corpus.sqlite doesn't match the signed manifest")
    out.write_bytes(data)
    return out


def summary_lines(compiled: dict, routing: dict | None = None) -> list[str]:
    lines = [f"pathways compiled: {compiled['pathways']} ({compiled['spans']} spans); errors: {len(compiled.get('errors', []))}; "
             f"needs re-check: {', '.join(compiled['needs_recheck']) or 'none'}"]
    if routing:
        lines.append(f"routing card >= {routing.get('threshold')} lead {routing.get('margin')}; open >= {routing.get('open_threshold')} "
                     f"lead {routing.get('open_margin')} ({routing.get('calibrated_on', 'n/a')})")
        for k in ("dev_routing", "holdout_routing", "dev_negatives", "holdout_negatives"):
            if k in routing:
                r = routing[k]
                lines.append(f"{k.replace('_', ' ')}: {r['ok']}/{r['n']} (open {r['open']}, card {r['card']})")
        for k in ("v1_dev", "v1_holdout"):
            if k in routing:
                r = routing[k]
                lines.append(f"{k.replace('_', ' ')}: unrelated cards {r['card_wrong']}, unrelated opens {r['open_wrong']} of {r['n']}")
    lines += [f"ERROR {e}" for e in compiled.get("errors", [])[:50]]
    lines += [f"warning: {w}" for w in compiled.get("warnings", [])]
    return lines


def _write_summary(lines: list[str], path: str | None) -> None:
    print("\n".join(lines))
    if path:
        with open(path, "a") as f:
            f.write("### Pathways\n" + "".join(f"- {l}\n" for l in lines))


def main(argv: list[str] | None = None) -> int:
    import os
    if argv is None:
        argv = sys.argv[1:]
    if argv[:1] == ["summary"]:  # CI: pathways.py summary build/reports
        d = Path(argv[1] if len(argv) > 1 else "build/reports")
        comp = json.loads((d / "pathways.json").read_text()) if (d / "pathways.json").exists() else \
            {"pathways": 0, "spans": 0, "needs_recheck": []}
        rout = json.loads((d / "pathway_routing.json").read_text()) if (d / "pathway_routing.json").exists() else None
        _write_summary(summary_lines(comp, rout), os.environ.get("GITHUB_STEP_SUMMARY"))
        return 0
    ap = argparse.ArgumentParser(description="Validate / compile curated pathways (SPEC-2 §5)")
    ap.add_argument("cmd", choices=("check", "compile"))
    ap.add_argument("--pathways", type=Path, default=None)
    ap.add_argument("--corpus", type=Path)
    ap.add_argument("--fetch", choices=("prod", "dev"))
    ap.add_argument("--pack", type=Path)
    ap.add_argument("--report", type=Path)
    ap.add_argument("--summary", help="append a markdown summary to this file (GitHub step summary)")
    a = ap.parse_args(argv)
    d = a.pathways or default_dir()
    sources, errs = load_sources(d) if d.is_dir() else ({}, [f"no pathway folder at {d}"])
    if a.cmd == "check":
        corpus = a.corpus
        if a.fetch:
            corpus = _fetch_corpus(a.fetch, Path(__import__("tempfile").mkdtemp()) / "corpus.sqlite")
        if corpus is None:
            ap.error("check needs --corpus FILE or --fetch prod|dev")
        con = sqlite3.connect(f"file:{corpus}?mode=ro", uri=True)
        res = compile_all(con, sources) if not errs else Result(errors=errs)
        con.close()
        if a.fetch:
            import shutil
            shutil.rmtree(corpus.parent, ignore_errors=True)
    else:
        if a.pack is None:
            ap.error("compile needs --pack DIR")
        con = sqlite3.connect(a.pack / "corpus.sqlite")
        manifest = a.pack / "manifest.json"
        amended = {c["key"]: c["amended"] for c in json.loads(manifest.read_text()).get("changes", [])} if manifest.exists() else {}
        res = compile_all(con, sources, amended) if not errs else Result(errors=errs)
        if not res.errors:
            write(con, res)
    rep = report(res)
    if a.report:
        a.report.write_text(json.dumps(rep, indent=1))
    for e in rep["errors"]:
        print("ERROR", e)
    for w in rep["warnings"]:
        print("WARN ", w)
    print(json.dumps({k: rep[k] for k in ("pathways", "spans", "needs_recheck")}))
    if a.summary:
        _write_summary(summary_lines(rep), a.summary)
    return 1 if rep["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
