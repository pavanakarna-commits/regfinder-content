"""Python reference implementation of RegFinder search (the spike's search.py on the pack schema).

The app's Swift `SearchEngine` mirrors this step for step; calibrate.py uses it to set the weak-match threshold and
to produce a per-query reference the Swift eval can be compared with. Everything returned is a pointer to verbatim
corpus text (chunk ids / unit keys). Nothing is generated.
"""
from __future__ import annotations

import json
import re
import sqlite3
import struct
from functools import cached_property

import numpy as np

import common as C

T49 = {str(p) for p in C.CONFIG["ecfr"]["parts"]["49"]}
STOP = set("""a an and are as at be by can do does for from has have how i if in into is it its me my
of on or so that the their them then there these this to was what when where which who why will with
would you your should could may might must need needs get am im i'm ok much many any some about""".split())

# Ranking configuration shipped in the pack (meta 'ranking'); weak threshold filled in by calibrate.py.
RANKING = {
    # w_keyword 0.75 and ga "related" 0.95: 2026-12-09 grid on the gold set's DEV split (DECISIONS)
    "rrf_k": 60, "candidates": 100, "w_keyword": 0.75, "w_dense": 1.0, "w_cite": 1.0,
    "bm25_weights": [4.0, 1.5, 1.0],
    "coverage_weight": 0.15,
    "weak_threshold": None,
    "profiles": {
        "ga": {"core": ["1", "61", "68", "91", "830", "1552"],
               "related": ["43", "45", "47", "48", "65", "67", "71", "73", "93", "95", "97", "99", "101", "103", "105", "107", "141"],
               "w": {"core": 1.0, "related": 0.95, "other": 0.6, "AIM": 1.0, "PCG": 0.9}},
        "remote": {"core": ["1", "107", "89", "48", "830"],
                   "related": ["91", "71", "73", "99", "101", "61"],
                   "w": {"core": 1.0, "related": 0.85, "other": 0.6, "AIM": 1.0, "PCG": 0.9}},
        "airline": {"core": ["1", "61", "91", "117", "119", "121", "135", "830", "1552"],
                    "related": ["43", "65", "67", "71", "73", "93", "95", "97", "99", "125", "142"],
                    "w": {"core": 1.0, "related": 0.85, "other": 0.7, "AIM": 1.0, "PCG": 0.9}},
        "all": {"core": [], "related": [], "w": {"core": 1.0, "related": 1.0, "other": 1.0, "AIM": 1.0, "PCG": 1.0}},
    },
    "certificate_profile": {"student": "ga", "sport": "ga", "recreational": "ga", "private": "ga", "instrument": "ga",
                            "commercial": "ga", "cfi": "ga", "cfii": "ga", "mei": "ga", "ground": "ga",
                            "atp": "airline", "remote": "remote"},
}


class Corpus:
    def __init__(self, pack=C.PACK):
        self.con = sqlite3.connect(f"file:{pack / 'corpus.sqlite'}?mode=ro", uri=True)
        with open(pack / "vectors.bin", "rb") as f:
            magic, n, dim, _ = struct.unpack("<4sIII", f.read(16))
            assert magic == b"RFV1"
            self.scale = np.frombuffer(f.read(4 * n), dtype="<f4").astype(np.float32)
            self.Q = np.frombuffer(f.read(n * dim), dtype=np.int8).reshape(n, dim)
        self.E = self.Q.astype(np.float32) * self.scale[:, None]
        rows = self.con.execute("SELECT id, key, doc_id FROM chunk ORDER BY id").fetchall()
        self.keys = [r[1] for r in rows]
        self.docs = [r[2] for r in rows]

    @cached_property
    def chunk_part(self) -> list[str]:
        out = []
        for k, d in zip(self.keys, self.docs):
            if d in ("AIM", "PCG"):
                out.append(d)
            else:
                m = re.match(r"^\d+ CFR (?:Part )?(\d+)", k)
                out.append(m.group(1))
        return out

    @cached_property
    def unit_paths(self) -> dict[str, set]:
        out: dict[str, set] = {}
        for key, path in self.con.execute("SELECT n.key, b.path FROM node n LEFT JOIN block b ON b.node_id=n.id WHERE n.key IS NOT NULL"):
            out.setdefault(key, set())
            if path is not None:
                out[key].add(path)
        return out

    @cached_property
    def synonyms(self) -> list[tuple[str, list, list, list]]:
        try:
            rows = self.con.execute("SELECT phrase, terms, cites, parts FROM synonym ORDER BY rowid").fetchall()
        except sqlite3.OperationalError:   # packs before the parts column
            rows = [(p, t, c, "[]") for p, t, c in self.con.execute("SELECT phrase, terms, cites FROM synonym ORDER BY rowid")]
        return [(p, json.loads(t), json.loads(c), json.loads(ps)) for p, t, c, ps in rows]

    @cached_property
    def defined(self) -> dict:
        return {(k, t.lower()): p for k, t, p in self.con.execute("SELECT node_key, term, path FROM term WHERE source='14 CFR 1.1'")}


# ------------------------------------------------------------------ citation jump (KW-3)
# paragraph tokens up to 7 characters: 14 CFR 91.1705(h)(2)(xxviii) and Part 43 App. A (b)(1)(xxviii) (Swift: CitationParser)
CFR_RE = re.compile(
    r"^(?:(?P<title>14|49)\s*c\.?\s*f\.?\s*r\.?\s*)?(?:far\s*|far/aim\s*)?(?:§§?|sec(?:tion)?\.?)?\s*"
    r"(?P<part>\d{1,4})\.(?P<sec>\d{1,4}[a-z]?)\s*(?P<para>(?:\(\s*[a-zA-Z0-9]{1,7}\s*\)\s*)*)"
    r"(?P<bare>(?:[a-z]\d{0,2}|\d{1,2})(?=\s*$))?\s*(?P<rest>.*)$", re.I)
PART_RE = re.compile(r"^(?:(?P<title>14|49)\s*c\.?\s*f\.?\s*r\.?\s*)?(?:far\s*)?part\s*(?P<part>\d{1,4})"
                     r"(?:\s*,?\s*subpart\s*(?P<sub>[a-z]{1,2}))?\s*$", re.I)
AIM_RE = re.compile(r"^(?:(?P<aim>aim)\s*(?:para(?:graph)?\.?\s*)?)?(?P<c>\d{1,2})\s*-\s*(?P<s>\d{1,2})\s*-\s*(?P<p>\d{1,3})"
                    r"\s*(?P<sub>(?:[a-z]|\d{1,2}|\([a-z0-9]{1,2}\))(?:\s*(?:[a-z]|\d{1,2}|\([a-z0-9]{1,2}\)))*)?\s*$", re.I)
PCG_RE = re.compile(r"^(?:p\s*/\s*c\s*g|pcg|pilot\s*/?\s*controller\s+glossary)\s*[:\-]?\s+(?P<term>.+)$", re.I)
HYPHENS = dict.fromkeys(map(ord, "‐‑‒–—−"), "-")  # incl. U+2212, which the AIM HTML uses from the 12/24/2026 edition


def parse_citation(cp: Corpus, q: str) -> dict | None:
    s = q.strip().translate(HYPHENS)
    idx = cp.unit_paths
    if m := PCG_RE.match(s):
        term = m.group("term").strip().upper()
        keys = [k for k in idx if k.startswith("P/CG ")]

        def nk(k: str) -> str:
            return k[5:].upper().translate(HYPHENS).rstrip(" -:")
        exact = [k for k in keys if nk(k) == term]
        pref = sorted((k for k in keys if nk(k).startswith(term)), key=lambda k: (len(k), k))
        hit = exact or pref
        return {"kind": "pcg", "target": hit[0] if hit else None, "path": ""}
    if m := AIM_RE.match(s):
        key = f"AIM {int(m.group('c'))}-{int(m.group('s'))}-{int(m.group('p'))}"
        sub = re.findall(r"[a-z]|\d{1,2}", (m.group("sub") or "").lower())
        path = ".".join(sub)
        e = idx.get(key)
        return {"kind": "aim", "target": key if e is not None else None, "path": path,
                "path_found": e is not None and (not path or path in e)}
    if m := PART_RE.match(s):
        part = m.group("part")
        title = m.group("title") or ("49" if part in T49 else "14")
        ok = any(k.startswith(f"{title} CFR {part}.") for k in idx)
        return {"kind": "part", "target": f"part:{title}:{part}" if ok else None, "path": "", "subpart": m.group("sub")}
    if m := CFR_RE.match(s):
        part, sec = m.group("part"), m.group("sec").lower()
        title = m.group("title") or ("49" if part in T49 else "14")
        key = f"{title} CFR {part}.{sec}"
        para0 = ""
        if key not in idx and re.match(r"^\d+[a-z]$", sec):
            key, sec = f"{title} CFR {part}.{sec[:-1]}", sec[:-1]
            para0 = f"({m.group('sec')[-1].lower()})"
        para = para0 + re.sub(r"\s+", "", m.group("para") or "")
        if m.group("bare"):
            para += "".join(f"({x})" for x in re.findall(r"[a-z]|\d+", m.group("bare").lower()))
        e = idx.get(key)
        res = {"kind": "cfr", "target": key if e is not None else None, "path": para, "path_found": None,
               "missing": None if e is not None else key}
        rest = (m.group("rest") or "").strip().lower()
        if e is not None and rest:
            dt = cp.defined.get((key, rest))
            if dt:
                res["path"], res["path_found"] = dt, True
                return res
            return None  # "what is 91.155" style text after a citation -> search instead
        if e is not None and para:
            res["path_found"] = para in e or any(p.startswith(para) for p in e)
        return res
    return None


# ------------------------------------------------------------------ query building
def norm_query(q: str) -> str:
    return " " + re.sub(r"[^\w/\- ]", " ", q.lower()) + " "


def expand(cp: Corpus, q: str) -> tuple[str, list[str]]:
    ql = norm_query(q)
    extra, cites = [], []
    for k, terms, cs, _ in cp.synonyms:
        if f" {k} " in ql:
            extra += terms
            cites += cs
    return (q + " " + " ".join(extra)).strip(), cites


def fts_quote(tok: str) -> str:
    return '"' + tok.replace('"', '""') + '"'


def keyword_query(q: str) -> str:
    """Keyword syntax -> FTS5: "phrases", AND/OR/NOT, -term, trailing * wildcard, implicit AND, last token prefix."""
    toks = re.findall(r'"[^"]+"|\(|\)|[^\s()]+', q)
    out = []
    for i, t in enumerate(toks):
        if t in ("AND", "OR", "NOT", "(", ")"):
            out.append(t)
        elif t.startswith('"'):
            out.append(fts_quote(t.strip('"')))
        else:
            neg = t.startswith("-") and len(t) > 1
            star = t.endswith("*")
            w = re.sub(r"[^\w.\-/]", "", t.lstrip("-").rstrip("*"))
            if not w:
                continue
            last = i == len(toks) - 1
            term = fts_quote(w) + ("*" if star or last else "")
            out.append(("NOT " + term) if neg else term)
    # FTS5 operators are binary: drop operators with no left operand
    while out and (out[0] in ("AND", "OR", "NOT") or out[0].startswith("NOT ")):
        out.pop(0)
    return " ".join(out)


def nl_query(q: str) -> str:
    seen = []
    for w in re.findall(r"[A-Za-z0-9][A-Za-z0-9.\-/]*", q.lower()):
        if w not in STOP and len(w) > 1 and w not in seen:
            seen.append(w)
    return " OR ".join(fts_quote(w) for w in seen)


def bm25(cp: Corpus, fts: str, k: int) -> list[tuple[int, float]]:
    if not fts:
        return []
    w = RANKING["bm25_weights"]
    try:
        rows = cp.con.execute(
            f"SELECT rowid, bm25(chunk_fts, {w[0]}, {w[1]}, {w[2]}) AS s FROM chunk_fts WHERE chunk_fts MATCH ? "
            "ORDER BY s LIMIT ?", (fts, k)).fetchall()
    except sqlite3.OperationalError:
        return []
    return [(r[0], -r[1]) for r in rows]


def dense(cp: Corpus, qv: np.ndarray, k: int) -> list[tuple[int, float]]:
    s = cp.E @ qv.astype(np.float32)
    idx = np.argsort(-s, kind="stable")[:k]
    return [(int(i), float(s[i])) for i in idx]


def cite_list(cp: Corpus, cites: list[str]) -> list[tuple[int, float]]:
    out = []
    for c in cites:
        if c.startswith("part:"):
            _, t, p = c.split(":")
            pref = f"{t} CFR {p}."
            ids = [i for i, k in enumerate(cp.keys) if k.startswith(pref)][:1]
        else:
            ids = [i for i, k in enumerate(cp.keys) if k == c][:1]
        out += [(i, 1.0) for i in ids]
    return out


def rrf(lists, weights, k):
    sc: dict[int, float] = {}
    for lst, w in zip(lists, weights):
        for r, (cid, _) in enumerate(lst):
            sc[cid] = sc.get(cid, 0.0) + w / (k + r + 1)
    return sorted(sc.items(), key=lambda x: -x[1])


PART_MENTION = re.compile(r"\bpart\s*(\d{1,4})\b", re.I)


def asked_parts(cp: Corpus, q: str) -> set[str]:
    """Parts the question names ("a Part 135 pilot") or implies through a synonym's `parts` ("airline" -> 121, 117):
    the certificate profile never down-weights what the user asked about."""
    ql = norm_query(q)
    out = set(PART_MENTION.findall(q))
    for k, _, _, ps in cp.synonyms:
        if ps and f" {k} " in ql:
            out |= set(ps)
    return out


def profile_weight(cp: Corpus, cid: int, prof: dict, asked: set[str] = frozenset()) -> float:
    part = cp.chunk_part[cid]
    if part in ("AIM", "PCG"):
        return prof["w"][part]
    if part in prof["core"] or part in asked:
        return prof["w"]["core"]
    if part in prof["related"]:
        return prof["w"]["related"]
    return prof["w"]["other"]


def stem(w: str) -> str:
    for suf in ("ing", "ed", "es", "s"):
        if len(w) > 4 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def coverage(cp: Corpus, q: str, cids: list[int]) -> float:
    words = {stem(w) for w in re.findall(r"[a-z0-9][a-z0-9\-]*", q.lower()) if w not in STOP and len(w) > 2}
    if not words:
        return 0.0
    best = 0.0
    for cid in cids:
        row = cp.con.execute("SELECT heading||' '||context||' '||text FROM chunk WHERE id=?", (cid,)).fetchone()
        toks = {stem(t) for t in re.findall(r"[a-z0-9][a-z0-9\-]*", row[0].lower())}
        best = max(best, len(words & toks) / len(words))
    return best


RESULT_SET = 50


def search(cp: Corpus, q: str, embed, profile: str = "ga") -> dict:
    """Hybrid search. embed(text) -> L2-normalised np.ndarray. Returns ranked unit keys + weak-match features."""
    qq, cites = expand(cp, q)
    n = RANKING["candidates"]
    b = bm25(cp, nl_query(qq), n)
    qv = embed(qq)
    d = dense(cp, qv, n)
    lists, weights = [b, d], [RANKING["w_keyword"], RANKING["w_dense"]]
    cl = cite_list(cp, cites)
    if cl:
        lists.append(cl)
        weights.append(RANKING["w_cite"])
    fused = rrf(lists, weights, RANKING["rrf_k"])
    prof = RANKING["profiles"][profile]
    # A1.2: the result SET (top 50 sections) comes from the unweighted score; the profile only re-orders it
    base = sorted(fused, key=lambda x: -x[1])
    keep, seen0 = set(), set()
    for c, _ in base:
        k = cp.keys[c]
        if k not in seen0:
            seen0.add(k)
            if len(keep) < RESULT_SET:
                keep.add(k)
    asked = asked_parts(cp, q)
    ranked = sorted(((c, s * profile_weight(cp, c, prof, asked)) for c, s in base), key=lambda x: -x[1])
    ranked = [(c, s) for c, s in ranked if cp.keys[c] in keep]
    seen, sections = set(), []
    for cid, s in ranked:
        k = cp.keys[cid]
        if k not in seen:
            seen.add(k)
            sections.append((k, s, cid))
    cos_top = d[0][1] if d else 0.0
    cov = coverage(cp, q, [c for c, _ in d[:3]])
    return {"sections": sections, "cos_top": cos_top, "cov3": cov,
            "weak_score": cos_top + RANKING["coverage_weight"] * cov}
