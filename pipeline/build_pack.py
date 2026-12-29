"""Step 3: build build/pack/corpus.sqlite (+ figures/, chunks.jsonl for embedding) from the parsed sources.

Schema (read-only on the device; the app's Swift `CorpusDB` mirrors it):
  meta(key, value)                         pack facts + ranking config (JSON values)
  document(id, family, title_no, part, name, short_name, edition_label, effective_date, published_date,
           up_to_date_as_of, last_amended, source_url, source_sha256, chapter, subchapter, sort)
  source_file(doc_id, url, sha256, bytes, last_modified, fetched)       provenance of every file
  node(id, doc_id, parent_id, kind, key, label, heading, title, sort, status, status_note, depth, prev_key, next_key)
  block(id, node_id, seq, path, label, label_len, level, kind, box, text, styles, table_id, figure_id)
  tbl(id, node_id, number, title, caption, header_rows, cells, header_source, header_note)
  figure(id, node_id, number, title, alt, file, width, height, source_url, source_sha256)
  xref(block_id, start, end, kind, target_key, target_path, resolved)  offsets = Unicode scalars in block.text
  term(id, source, term, term_norm, node_key, path)
  term_span(block_id, start, end, term_id)
  chunk(id, node_id, doc_id, key, citation, path, kind, block_first, block_last, heading, context, text)
  chunk_fts  FTS5 external-content over chunk(heading, context, text)
  synonym(phrase, terms, cites)
  pathways, pathway_span, pathway_vectors   curated pathways (SPEC-2 §5; pipeline/pathways.py). The compiler fails the
                                            build on any §5.3 violation. Packs without them still open (schema 1).

Verbatim rule: block.text is source text (whitespace-collapsed). chunk.text is "\n".join(block.text) for its
blocks (checked by qa.py and by the app's fixed-text guard test). Table/figure chunks carry search text only;
the app renders tables and figures from tbl/figure, never from chunk.text.
"""
from __future__ import annotations

import json
import re
import sqlite3
import subprocess
import sys
from collections import Counter
from html import unescape
from pathlib import Path

import common as C
import pathways as PW
import patches

PATCH_EDITION_OK = False  # set in main(): heading patches apply only to the edition they were verified against

FTS_PREFIX = "3"  # "lighter" FTS5: one prefix index (spike used '2 3 4'); measured in reports/pack_metrics.json
LEAD_MARK = re.compile(r"^(?:\((?:[a-zA-Z]{1,5}|\d{1,3})\))+")


def trunc(s: str, n: int) -> str:
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


# ---------------------------------------------------------------- eCFR markup -> style spans
TAG = re.compile(r"</?(i|b|sup|sub)>")


def markup_spans(markup: str, text: str) -> list | None:
    """Turn '<i>Night</i> means…' into style spans over `text`. Returns None if the plain text derived from the
    markup does not equal the block text (then the block is shown unstyled)."""
    out, spans, open_ = [], [], {}
    pos = 0
    pending = False
    n = 0
    for m in list(TAG.finditer(markup)) + [None]:
        seg = unescape(markup[pos: m.start() if m else len(markup)])
        for ch in seg:
            if ch.isspace():
                pending = n > 0
                continue
            if pending:
                out.append(" ")
                n += 1
                pending = False
            out.append(ch)
            n += 1
        if m is None:
            break
        pos = m.end()
        st = m.group(1)
        if m.group(0).startswith("</"):
            s0 = open_.pop(st, None)
            if s0 is not None and n > s0:
                spans.append([s0, n, st])
        else:
            open_[st] = n + (1 if pending else 0)
    return spans if "".join(out) == text else None


# ---------------------------------------------------------------- figures
def encode_figures(images: list[dict], src_dir: Path | None = None) -> dict:
    """Re-encode AIM figures: max 1600 px; palette PNG when that is lossless, else WebP q85. SVG -> rsvg-convert first."""
    from PIL import Image
    fig_dir = C.PACK / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    maxpx = C.CONFIG["figures"]["max_px"]
    out = {}
    tmp = C.BUILD / "tmp-fig"
    tmp.mkdir(exist_ok=True)
    for im in images:
        src = (src_dir or C.DATA / "aim" / "images") / im["file"]
        stem = Path(im["file"]).stem
        done = [p for p in (fig_dir / f"{stem}.png", fig_dir / f"{stem}.webp") if p.exists()]
        dst = done[0] if done else None
        if dst is None:
            p = src
            if src.suffix.lower() == ".svg":
                p = tmp / f"{stem}.png"
                subprocess.run(["rsvg-convert", "-w", str(maxpx), "-b", "white", "-o", str(p), str(src)], check=True)
            img = Image.open(p)
            img.load()
            if img.mode in ("RGBA", "LA", "P"):
                bg = Image.new("RGB", img.size, "white")
                rgba = img.convert("RGBA")
                bg.paste(rgba, mask=rgba.split()[-1])
                img = bg
            else:
                img = img.convert("RGB")
            if max(img.size) > maxpx:
                img.thumbnail((maxpx, maxpx), Image.LANCZOS)
            colors = img.getcolors(256)
            if colors is not None:  # <= 256 colours: palette PNG is lossless
                dst = fig_dir / f"{stem}.png"
                img = img.quantize(colors=len(colors), method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
                img.save(dst, optimize=True)
            else:  # continuous-tone art: WebP q85 (about 5x smaller than PNG; iOS decodes WebP natively)
                dst = fig_dir / f"{stem}.webp"
                img.save(dst, "WEBP", quality=85, method=6)
        with Image.open(dst) as d:
            out[im["src"]] = {"file": f"figures/{dst.name}", "width": d.size[0], "height": d.size[1],
                              "url": im["url"], "sha256": im["sha256"], "bytes": dst.stat().st_size}
    return out


# ---------------------------------------------------------------- builder
class Builder:
    def __init__(self, con: sqlite3.Connection):
        self.con = con
        self.node_id = 0
        self.block_id = 0
        self.chunks: list[dict] = []
        self.blocks_by_node: dict[int, list[dict]] = {}
        self.key_to_node: dict[str, int] = {}
        self.paths_by_key: dict[str, set] = {}
        self.unit_order: dict[str, list[str]] = {}
        self.pending_xrefs: list[tuple] = []
        self.tables = 0
        self.figures = 0
        self.stats = Counter()
        self.amended: dict[str, str] = {}  # section key -> last amended (pathway rule 9)

    def node(self, doc, parent, kind, key, label, heading, title, sort, status="active", note="", depth=0) -> int:
        self.node_id += 1
        self.con.execute("INSERT INTO node(id,doc_id,parent_id,kind,key,label,heading,title,sort,status,status_note,depth)"
                         " VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                         (self.node_id, doc, parent, kind, key, label, heading, title, sort, status, note, depth))
        if key:
            assert key not in self.key_to_node, key
            self.key_to_node[key] = self.node_id
            self.unit_order.setdefault(doc, []).append(key)
        return self.node_id

    def block(self, node_id, seq, b: dict, table_id=None, figure_id=None) -> int:
        self.block_id += 1
        text = b["text"]
        label_len = 0
        if b.get("family") == "CFR" and b["kind"] == "para":
            m = LEAD_MARK.match(text)
            label_len = m.end() if m else 0
        styles = b.get("styles") or None
        self.con.execute("INSERT INTO block VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                         (self.block_id, node_id, seq, b["path"], b.get("label", ""), label_len, b.get("level", 0),
                          b["kind"], b.get("box", ""), text, json.dumps(styles) if styles else None, table_id, figure_id))
        rec = {"id": self.block_id, "seq": seq, **b}
        self.blocks_by_node.setdefault(node_id, []).append(rec)
        return self.block_id

    def table(self, node_id, t: dict, header_source="html", note="") -> int:
        self.tables += 1
        self.con.execute("INSERT INTO tbl VALUES (?,?,?,?,?,?,?,?,?)",
                         (self.tables, node_id, t.get("number", ""), t.get("title", ""), t.get("caption", ""),
                          t["header_rows"], json.dumps(t["rows"], ensure_ascii=False), header_source, note))
        return self.tables

    def figure(self, node_id, f: dict, enc: dict | None, more: list[dict] | None = None) -> int:
        """`more`: further images of a multi-image figure, in source order ([{file, width, height}])."""
        self.figures += 1
        self.con.execute("INSERT INTO figure VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                         (self.figures, node_id, f.get("number", ""), f.get("title", ""), f.get("alt", ""),
                          enc["file"] if enc else None, enc["width"] if enc else 0, enc["height"] if enc else 0,
                          enc["url"] if enc else None, enc["sha256"] if enc else None,
                          json.dumps(more) if more else None))
        return self.figures

    def chunk(self, node_id, doc, key, citation, path, kind, blocks: list[dict], heading, context, text=None):
        t = text if text is not None else "\n".join(b["text"] for b in blocks)
        if not t.strip():
            return
        self.chunks.append({"node_id": node_id, "doc": doc, "key": key, "citation": citation, "path": path,
                            "kind": kind, "block_first": blocks[0]["seq"] if blocks else None,
                            "block_last": blocks[-1]["seq"] if blocks else None,
                            "heading": heading, "context": context, "text": t})


SCHEMA = """
PRAGMA page_size=4096;
CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE document(id TEXT PRIMARY KEY, family TEXT NOT NULL, title_no INTEGER, part TEXT, name TEXT NOT NULL,
  short_name TEXT NOT NULL, edition_label TEXT NOT NULL, effective_date TEXT, published_date TEXT, up_to_date_as_of TEXT,
  last_amended TEXT, source_url TEXT, source_sha256 TEXT, chapter TEXT, subchapter TEXT, sort INTEGER NOT NULL);
CREATE TABLE source_file(doc_id TEXT NOT NULL, url TEXT NOT NULL, sha256 TEXT NOT NULL, bytes INTEGER, last_modified TEXT, fetched TEXT);
CREATE TABLE node(id INTEGER PRIMARY KEY, doc_id TEXT NOT NULL, parent_id INTEGER, kind TEXT NOT NULL, key TEXT UNIQUE,
  label TEXT NOT NULL, heading TEXT NOT NULL, title TEXT NOT NULL, sort INTEGER NOT NULL, status TEXT NOT NULL,
  status_note TEXT NOT NULL, depth INTEGER NOT NULL, prev_key TEXT, next_key TEXT);
CREATE INDEX node_parent ON node(parent_id, sort);
CREATE INDEX node_doc ON node(doc_id, sort);
CREATE TABLE block(id INTEGER PRIMARY KEY, node_id INTEGER NOT NULL, seq INTEGER NOT NULL, path TEXT NOT NULL,
  label TEXT NOT NULL, label_len INTEGER NOT NULL, level INTEGER NOT NULL, kind TEXT NOT NULL, box TEXT NOT NULL,
  text TEXT NOT NULL, styles TEXT, table_id INTEGER, figure_id INTEGER);
CREATE INDEX block_node ON block(node_id, seq);
CREATE TABLE tbl(id INTEGER PRIMARY KEY, node_id INTEGER NOT NULL, number TEXT NOT NULL, title TEXT NOT NULL,
  caption TEXT NOT NULL, header_rows INTEGER NOT NULL, cells TEXT NOT NULL, header_source TEXT NOT NULL, header_note TEXT NOT NULL);
CREATE TABLE figure(id INTEGER PRIMARY KEY, node_id INTEGER NOT NULL, number TEXT NOT NULL, title TEXT NOT NULL,
  alt TEXT NOT NULL, file TEXT, width INTEGER, height INTEGER, source_url TEXT, source_sha256 TEXT, more_files TEXT);
CREATE TABLE xref(block_id INTEGER NOT NULL, start INTEGER NOT NULL, end INTEGER NOT NULL, kind TEXT NOT NULL,
  target_key TEXT NOT NULL, target_path TEXT NOT NULL, resolved INTEGER NOT NULL);
CREATE INDEX xref_block ON xref(block_id);
CREATE TABLE term(id INTEGER PRIMARY KEY, source TEXT NOT NULL, term TEXT NOT NULL, term_norm TEXT NOT NULL,
  node_key TEXT NOT NULL, path TEXT NOT NULL);
CREATE INDEX term_norm ON term(term_norm);
CREATE TABLE term_span(block_id INTEGER NOT NULL, start INTEGER NOT NULL, end INTEGER NOT NULL, term_id INTEGER NOT NULL);
CREATE INDEX term_span_block ON term_span(block_id);
CREATE TABLE chunk(id INTEGER PRIMARY KEY, node_id INTEGER NOT NULL, doc_id TEXT NOT NULL, key TEXT NOT NULL,
  citation TEXT NOT NULL, path TEXT NOT NULL, kind TEXT NOT NULL, block_first INTEGER, block_last INTEGER,
  heading TEXT NOT NULL, context TEXT NOT NULL, text TEXT NOT NULL);
CREATE INDEX chunk_node ON chunk(node_id);
CREATE INDEX chunk_key ON chunk(key);
CREATE TABLE synonym(phrase TEXT PRIMARY KEY, terms TEXT NOT NULL, cites TEXT NOT NULL, parts TEXT NOT NULL DEFAULT '[]');
CREATE TABLE study_list(cert TEXT NOT NULL, ord INTEGER NOT NULL, doc_id TEXT NOT NULL, node_label TEXT NOT NULL);
"""


def fmt_date(iso: str | None) -> str:
    if not iso:
        return ""
    y, m, d = iso[:10].split("-")
    return f"{int(m)}/{int(d)}/{y}"


def us_to_iso(us: str) -> str:
    m, d, y = us.split("/")
    y = int(y)
    y = y + 2000 if y < 100 else y
    return f"{y:04d}-{int(m):02d}-{int(d):02d}"


def section_sort_key(num: str):
    m = re.match(r"^(\d+)\.(\d+)([a-z]?)", num)
    return (int(m.group(1)), int(m.group(2)), m.group(3)) if m else (10**6, 0, num)


def build_cfr(B: Builder, sources: dict, figs: dict) -> None:
    pdir = C.DATA / "parsed" / "ecfr"
    docs = sorted((C.read_json(p) for p in pdir.glob("*.json")), key=lambda d: (d["title"], int(d["part"])))
    for di, doc in enumerate(docs):
        title, part = doc["title"], doc["part"]
        doc_id = f"{title}CFR{part}"
        src = doc["source"]
        name = re.sub(r"^PART\s+\d+\s*[—-]\s*", "", doc["heading"]).strip()
        # a removal is an amendment too: Part 93's last change was removing §93.101 and §93.103 (BUG-49)
        last_amended = max([s["last_amended"] or "" for s in doc["sections"]]
                           + [r["date"] or "" for r in doc.get("removed_sections", [])], default="") \
            or src.get("latest_amendment_date")
        B.con.execute("INSERT INTO document VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                      (doc_id, "CFR", title, part, name, f"{title} CFR Part {part}",
                       f"eCFR · up to date as of {fmt_date(src['date'])}", src["date"], None, src["date"],
                       last_amended, src["url"], src["sha256"], doc["chapter"], doc["subchapter"], di))
        B.con.execute("INSERT INTO source_file VALUES (?,?,?,?,?,?)",
                      (doc_id, src["url"], src["sha256"], src["bytes"], src.get("last_modified"), src.get("fetched")))
        part_crumb = f"{title} CFR Part {part} — {trunc(name.title(), 80)}"
        subparts: dict[str, int] = {}
        groups: dict[tuple, int] = {}
        sort = 0
        for s in doc["sections"]:
            sort += 1
            parent = None
            if s["subpart"]:
                if s["subpart"] not in subparts:
                    hd = s["subpart_heading"]
                    lab = re.match(r"^(Subpart\s+[^\s—–-]+)", hd)
                    subparts[s["subpart"]] = B.node(doc_id, None, "subpart", None, lab.group(1) if lab else f"Subpart {s['subpart']}",
                                                    hd, re.sub(r"^Subpart\s+\S+\s*[—-]\s*", "", hd), sort, depth=0)
                parent = subparts[s["subpart"]]
            if s["subjgroup"]:
                g = (s["subpart"], s["subjgroup"])
                if g not in groups:
                    groups[g] = B.node(doc_id, parent, "group", None, "", s["subjgroup"], s["subjgroup"], sort,
                                       depth=1 if parent else 0)
                parent = groups[g]
            depth = (1 if s["subpart"] else 0) + (1 if s["subjgroup"] else 0)
            if s["type"] == "section":
                label = f"§ {s['number']}"
                ttl = re.sub(r"^§+\s*[\d.a-z]+\s*", "", s["heading"]).strip()
            else:
                label = s["number"]
                ttl = s["heading"]
            nid = B.node(doc_id, parent, "section" if s["type"] == "section" else "appendix", s["key"], label,
                         s["heading"], ttl, sort, s["status"], "", depth)
            B.paths_by_key[s["key"]] = set()
            if s.get("last_amended"):
                B.amended[s["key"]] = s["last_amended"]
            crumbs = [part_crumb] + ([trunc(s["subpart_heading"], 100)] if s["subpart"] else []) + [s["heading"]]
            text_by_path: dict[str, str] = {}
            seq = 0
            group: list[dict] = []

            def flush():
                if not group:
                    return
                path = group[0]["path"]
                toks = re.findall(r"\[[^\]]+\]|\([^)]+\)", path)
                anc = [trunc(text_by_path[a], 220) for a in ("".join(toks[:i]) for i in range(1, len(toks))) if a in text_by_path]
                B.chunk(nid, doc_id, s["key"], f"{s['key']}{path}", path, "regulation", list(group), s["heading"],
                        " › ".join(crumbs + anc))
                group.clear()
            images_after: dict[int, list] = {}
            for im in s.get("images", []):
                images_after.setdefault(im["after_block"], []).append(im)

            def add_images(at: int, path: str, level: int) -> None:
                nonlocal seq
                for im in images_after.get(at, []):
                    seq += 1
                    fid = B.figure(nid, {"number": "", "title": "", "alt": ""}, figs.get(im["src"]))
                    B.block(nid, seq, {"path": path, "label": "", "level": level, "kind": "figure", "text": "",
                                       "family": "CFR"}, figure_id=fid)
                    flush()

            add_images(-1, "", 0)
            for bi, b in enumerate(s["blocks"]):
                b = dict(b, family="CFR")
                if b["kind"] in ("para", "cont", "heading", "note", "cita"):
                    sp = markup_spans(b.get("markup", ""), b["text"]) if b.get("markup") else None
                    if b.get("markup") and sp is None:
                        B.stats["style_mismatch"] += 1
                    b["styles"] = sp or None
                tid = None
                if b["kind"] == "table":
                    t = s["tables"][b["table_index"]]
                    tid = B.table(nid, t)
                seq += 1
                bid = B.block(nid, seq, b, table_id=tid)
                rec = B.blocks_by_node[nid][-1]
                B.paths_by_key[s["key"]].add(b["path"])
                if b["kind"] in ("para", "cont", "heading"):
                    text_by_path.setdefault(b["path"], b["text"])
                    if b["kind"] == "para" or not group or group[-1]["path"] != b["path"] or group[-1]["seq"] != seq - 1:
                        flush()
                    group.append(rec)
                else:
                    flush()
                for x in b.get("xrefs", []):
                    B.pending_xrefs.append((bid, x))
                add_images(bi, b["path"], b.get("level", 0))
                if b["kind"] == "table":
                    t = s["tables"][b["table_index"]]
                    rows = [" | ".join(c["t"] for c in r if c["t"]) for r in t["rows"]]
                    B.chunk(nid, doc_id, s["key"], f"{s['key']}{b['path']} (table)", b["path"], "table", [rec],
                            s["heading"], " › ".join(crumbs) + (f" › {t['caption']}" if t["caption"] else ""),
                            text="\n".join(r for r in rows if r))
            flush()
            if s["pointer_only"]:
                notes = [r for r in B.blocks_by_node.get(nid, []) if r["kind"] in ("note", "cita")]
                if notes:
                    B.chunk(nid, doc_id, s["key"], s["key"], "", "regulation", notes[:3], s["heading"], " › ".join(crumbs))
        for r in doc["removed_sections"]:
            sort += 1
            key = f"{title} CFR {r['number']}"
            if key in B.key_to_node:
                continue
            B.node(doc_id, None, "section", key, f"§ {r['number']}", r["heading"] or f"§ {r['number']}",
                   re.sub(r"^§+\s*[\d.a-z]+\s*", "", r["heading"] or "").strip(), sort, "removed", r["date"], 0)
            B.paths_by_key[key] = set()
        # defined terms (1.1 only: DOC-5 tap-to-define)
        if (title, part) == (14, "1"):
            for s in doc["sections"]:
                if s["number"] == "1.1":
                    for t in s["defined_terms"]:
                        B.con.execute("INSERT INTO term(source,term,term_norm,node_key,path) VALUES (?,?,?,?,?)",
                                      ("14 CFR 1.1", t["term"], t["term"].lower(), s["key"], t["path"]))


def aim_chapter_label(ch: str) -> tuple[str, str]:
    m = re.match(r"^(Chapter\s+\d+)\.?\s*(.*)$", ch)
    return (m.group(1), m.group(2)) if m else (ch, ch)


def map_img(ref: str, figs: dict) -> str:
    """"./images/x.png|alt" -> "figures/x.webp|alt" (the re-encoded pack file)."""
    src, _, alt = ref.partition("|")
    enc = figs.get(src)
    B_STATS["inline_images"] += 1
    if not enc:
        B_STATS["inline_images_missing"] += 1
        return f"{src}|{alt}"
    return f"{enc['file']}|{alt}"


B_STATS = {"inline_images": 0, "inline_images_missing": 0}


def build_unit_blocks(B: Builder, nid: int, u: dict, figs: dict, family: str) -> list[dict]:
    seq = 0
    for b in u["blocks"]:
        b = dict(b, family=family)
        if b.get("styles"):
            b["styles"] = [[s0, e0, "img:" + map_img(st[4:], figs)] if st.startswith("img:") else [s0, e0, st]
                           for s0, e0, st in b["styles"]]
        tid = fid = None
        if b["kind"] == "table":
            t = dict(u["tables"][b["table_index"]])
            t["rows"] = [[dict(c, im=[[o, map_img(r, figs)] for o, r in c["im"]]) if c.get("im") else c for c in row]
                         for row in t["rows"]]
            hs, note = "html", ""
            if family == "AIM" and PATCH_EDITION_OK:
                t, hs, note = patches.apply(t, u["key"])
            tid = B.table(nid, t, hs, note)
        if b["kind"] == "figure":
            f = u["figures"][b["figure_index"]]
            enc = figs.get(f["srcs"][0]) if f["srcs"] else None
            more = [{"file": figs[x]["file"], "width": figs[x]["width"], "height": figs[x]["height"]}
                    for x in f["srcs"][1:] if x in figs]
            fid = B.figure(nid, f, enc, more)
            b["text"] = ""
        seq += 1
        bid = B.block(nid, seq, b, table_id=tid, figure_id=fid)
        B.paths_by_key.setdefault(u["key"], set()).add(b["path"])
        for s0, e0, href in b.get("links", []):
            B.pending_xrefs.append((bid, {"kind": "aimhref", "href": href, "start": s0, "end": e0, "text": b["text"][s0:e0]}))
        if family == "AIM":
            for m in CFR_IN_AIM_RE.finditer(b["text"]):
                B.pending_xrefs.append((bid, {"kind": "aimcfr", "part": m.group(1), "sec": m.group(2),
                                              "para": re.sub(r"\s", "", m.group(3) or ""), "start": m.start(), "end": m.end()}))
    return B.blocks_by_node.get(nid, [])


CFR_IN_AIM_RE = re.compile(r"(?:14\s*CFR\s*(?:[Ss]ection|[Ss]ec\.|§)?\s*|§\s?)(\d{1,4})\.(\d{1,4})((?:\s?\([a-zA-Z0-9]{1,5}\))*)")


def build_aim(B: Builder, sources: dict, figs: dict, sort0: int) -> None:
    aim = C.read_json(C.DATA / "parsed" / "aim.json")
    src = sources["aim"]
    ed = src["aim_edition"]
    eff = us_to_iso(ed["effective"]) if ed else None
    change = ed.get("change", "") if ed else ""
    label = f"AIM Change {change} · effective {fmt_date(eff)}" if change and change != "Basic" else f"AIM Basic · effective {fmt_date(eff)}"
    B.con.execute("INSERT INTO document VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                  ("AIM", "AIM", None, None, "Aeronautical Information Manual", "AIM", label, eff, None, None, None,
                   src["aim_index_url"], C.sha256_bytes(json.dumps([p["sha256"] for p in src["aim_pages"]]).encode()),
                   "", "", sort0))
    for pg in src["aim_pages"]:
        B.con.execute("INSERT INTO source_file VALUES (?,?,?,?,?,?)",
                      ("AIM", pg["url"], pg["sha256"], pg["bytes"], pg.get("last_modified"), pg.get("fetched")))
    for im in src["images"]:
        B.con.execute("INSERT INTO source_file VALUES (?,?,?,?,?,?)", ("AIM", im["url"], im["sha256"], im["bytes"], None, None))
    chapters: dict[str, int] = {}
    sections: dict[tuple, int] = {}
    sort = 0
    for u in aim:
        sort += 1
        ch_lab, ch_title = aim_chapter_label(u["chapter"]) if u["chapter"] != "Appendices" else ("Appendices", "Appendices")
        if u["chapter"] not in chapters:
            chapters[u["chapter"]] = B.node("AIM", None, "chapter", None, ch_lab, u["chapter"], ch_title, sort, depth=0)
        parent = chapters[u["chapter"]]
        if u["chapter"] != "Appendices":
            sk = (u["chapter"], u["section"])
            if sk not in sections:
                m = re.match(r"^(Section\s+\d+)\.?\s*(.*)$", u["section"])
                sections[sk] = B.node("AIM", parent, "aimsection", None, m.group(1) if m else u["section"], u["section"],
                                      m.group(2) if m else u["section"], sort, depth=1)
            parent = sections[sk]
        nid = B.node("AIM", parent, "paragraph", u["key"], u["para"], f"{u['para']}. {u['title']}", u["title"], sort,
                     depth=2 if u["chapter"] != "Appendices" else 1)
        blocks = build_unit_blocks(B, nid, u, figs, "AIM")
        crumbs = ["AIM", u["chapter"], u["section"], f"{u['para']}. {u['title']}"]
        lead: dict[str, str] = {}
        groups: list[list[dict]] = []
        for b in blocks:
            if b["kind"] in ("table", "figure"):
                continue
            if b["kind"] == "item" or not groups or groups[-1][-1]["path"] != b["path"] or groups[-1][-1]["seq"] != b["seq"] - 1:
                groups.append([])
            groups[-1].append(b)
            if b["kind"] == "item":
                lead.setdefault(b["path"], b["text"])
        for g in groups:
            path = g[0]["path"]
            toks = path.split(".") if path else []
            anc = [trunc(lead[".".join(toks[:i])], 200) for i in range(1, len(toks)) if ".".join(toks[:i]) in lead]
            B.chunk(nid, "AIM", u["key"], u["key"] + ("" if not path else " " + "".join(toks)), path, "aim", g,
                    u["title"], " › ".join(crumbs + anc))
        for b in blocks:
            if b["kind"] == "table":
                t = u["tables"][b["table_index"]]
                if PATCH_EDITION_OK:
                    t = patches.apply(t, u["key"])[0]
                rows = [" | ".join(c["t"].replace("\n", "; ") for c in r if c["t"]) for r in t["rows"]]
                B.chunk(nid, "AIM", u["key"], f"{u['key']} {t['number']}".strip(), b["path"], "table", [b], u["title"],
                        " › ".join(crumbs + [f"{t['number']} {t['title']}".strip()]), text="\n".join(r for r in rows if r))
            elif b["kind"] == "figure":
                f = u["figures"][b["figure_index"]]
                cap = f"{f['number']} {f['title']}".strip()
                if cap:
                    B.chunk(nid, "AIM", u["key"], f"{u['key']} {f['number']}".strip(), b["path"], "figure", [b], u["title"],
                            " › ".join(crumbs), text=cap)


def build_pcg(B: Builder, sources: dict, figs: dict, sort0: int) -> None:
    pcg = C.read_json(C.DATA / "parsed" / "pcg.json")
    src = sources["aim"]
    ed = src["pcg_edition"]
    eff = us_to_iso(ed["effective"]) if ed else None
    change = ed.get("change", "") if ed else ""
    label = f"P/CG Change {change} · effective {fmt_date(eff)}" if change and change != "Basic" else f"P/CG Basic · effective {fmt_date(eff)}"
    B.con.execute("INSERT INTO document VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                  ("PCG", "PCG", None, None, "Pilot/Controller Glossary", "P/CG", label, eff, None, None, None,
                   src["pcg_index_url"], C.sha256_bytes(json.dumps([p["sha256"] for p in src["pcg_pages"]]).encode()),
                   "", "", sort0))
    for pg in src["pcg_pages"]:
        B.con.execute("INSERT INTO source_file VALUES (?,?,?,?,?,?)",
                      ("PCG", pg["url"], pg["sha256"], pg["bytes"], pg.get("last_modified"), pg.get("fetched")))
    letters: dict[str, int] = {}
    sort = 0
    for t in pcg:
        sort += 1
        if t["letter"] not in letters:
            letters[t["letter"]] = B.node("PCG", None, "letter", None, t["letter"], t["letter"], t["letter"], sort, depth=0)
        nid = B.node("PCG", letters[t["letter"]], "term", t["key"], t["term"], t["term"], t["term"], sort, depth=1)
        blocks = build_unit_blocks(B, nid, t, figs, "PCG")
        B.con.execute("INSERT INTO term(source,term,term_norm,node_key,path) VALUES (?,?,?,?,?)",
                      ("P/CG", t["term"], t["term"].lower(), t["key"], ""))
        text_blocks = [b for b in blocks if b["kind"] not in ("table", "figure")]
        if text_blocks:
            B.chunk(nid, "PCG", t["key"], t["key"], "", "glossary", text_blocks, t["term"], "Pilot/Controller Glossary")
        for b in blocks:
            if b["kind"] == "see":
                m = re.match(r"^See\s+(?:ICAO term\s+)?(.+?)\.?$", b["text"])
                if m:
                    B.pending_xrefs.append((b["id"], {"kind": "pcgsee", "term": ("ICAO term " if "ICAO term" in b["text"][:20] else "") + m.group(1),
                                                      "start": m.start(1), "end": m.end(1)}))


AIM_PARA_TEXT_RE = re.compile(r"(\d{1,2})[-\u2212](\d{1,2})[-\u2212](\d{1,3})")   # link text "4-6-9" / "4−6−9"


def resolve_xrefs(B: Builder) -> dict:
    stats = Counter()
    pcg_terms = {k[5:].upper(): k for k in B.key_to_node if k.startswith("P/CG ")}
    in_corpus_parts = {(int(t), str(p)) for t, ps in C.CONFIG["ecfr"]["parts"].items() for p in ps}
    rows = []
    for bid, x in B.pending_xrefs:
        k = x["kind"]
        if k in ("section", "para"):
            key = x.get("key") or f"{x['title']} CFR {x['section']}"
            part = x["section"].split(".")[0]
            if key in B.key_to_node:
                paths = B.paths_by_key.get(key, set())
                para = x["para"]
                ok = not para or para in paths or any(p.startswith(para) for p in paths)
                if not ok and para:
                    # inside an appendix numbered section, "paragraph (d)(1) of this section" means that section's
                    # (d)(1), whose path is "Section 4(d)(1)" (BUG-38)
                    src = B.con.execute("SELECT path FROM block WHERE id = ?", (bid,)).fetchone()
                    sm = re.match(r"^Section \d+[A-Za-z]?", src[0] if src else "")
                    if sm and any(p.startswith(sm.group(0) + para) for p in paths):
                        para, ok = sm.group(0) + para, True
                rows.append((bid, x["start"], x["end"], "cfr", key, para if ok else "", 1))
                stats[f"{k}_resolved" if ok else f"{k}_para_missing"] += 1
            elif (x["title"], part) in in_corpus_parts:
                stats[f"{k}_section_missing"] += 1
            else:
                rows.append((bid, x["start"], x["end"], "cfr", key, x["para"], 0))
                stats[f"{k}_out_of_corpus"] += 1
        elif k == "part":
            ok = (x["title"], x["part"]) in in_corpus_parts
            rows.append((bid, x["start"], x["end"], "part", f"part:{x['title']}:{x['part']}", "", 1 if ok else 0))
            stats["part_in_corpus" if ok else "part_out_of_corpus"] += 1
        elif k == "aimhref":
            key = C.aim_anchor_key(x["href"])
            numbered = AIM_PARA_TEXT_RE.fullmatch(x.get("text", "").strip())
            if numbered:
                stats["aim_numbered_links"] += 1
            if key and key in B.key_to_node:
                rows.append((bid, x["start"], x["end"], "aim", key, "", 1))
                stats["aim_resolved"] += 1
                if numbered and key != "AIM " + "-".join(str(int(g)) for g in numbered.groups()):
                    stats["aim_numbered_mismatch"] += 1
            else:
                stats["aim_other_anchor"] += 1
                if numbered:
                    stats["aim_numbered_unresolved"] += 1
        elif k == "aimcfr":
            t = 49 if x["part"] in {str(p) for p in C.CONFIG["ecfr"]["parts"]["49"]} else 14
            key = f"{t} CFR {x['part']}.{x['sec']}"
            if key in B.key_to_node:
                para = x["para"]
                have = B.paths_by_key.get(key, set())
                if para and not any(p.startswith(para) for p in have):
                    # the AIM sometimes capitalises paragraph letters ("91.183(B)"): match case-insensitively,
                    # else link to the section itself
                    para = next((p for p in sorted(have) if p.lower() == para.lower()), "")
                    stats["aim_cfr_para_casefold" if para else "aim_cfr_para_missing"] += 1
                rows.append((bid, x["start"], x["end"], "cfr", key, para, 1))
                stats["aim_cfr_resolved"] += 1
            elif (t, x["part"]) in in_corpus_parts:
                stats["aim_cfr_section_missing"] += 1
            else:
                rows.append((bid, x["start"], x["end"], "cfr", key, x["para"], 0))
                stats["aim_cfr_out_of_corpus"] += 1
        elif k == "pcgsee":
            t = x["term"].upper().rstrip(" .-")
            icao = t.startswith("ICAO TERM ")
            base_t = t[len("ICAO TERM "):] if icao else t
            target = (pcg_terms.get(base_t + " [ICAO]") if icao else None) or pcg_terms.get(base_t) or next(
                (v for k2, v in sorted(pcg_terms.items()) if k2.startswith(base_t + " (")), None)
            if target:
                rows.append((bid, x["start"], x["end"], "pcg", target, "", 1))
                stats["pcg_see_resolved"] += 1
            else:
                stats["pcg_see_unresolved"] += 1
    B.con.executemany("INSERT INTO xref VALUES (?,?,?,?,?,?,?)", rows)
    return dict(stats)


def term_spans(B: Builder) -> int:
    """First occurrence per readable unit of each defined term (DESIGN 6.4: so 'night' doesn't underline a page).
    §1.1 terms in CFR text; multi-word P/CG terms in AIM and P/CG text. Never overlaps a cross-reference."""
    terms = B.con.execute("SELECT id, source, term, node_key FROM term").fetchall()
    def rx(items):
        items = sorted(items, key=lambda t: -len(t[2]))
        alts = "|".join(re.escape(t[2]) for t in items)
        return re.compile(rf"(?<![\w-])(?:{alts})(?![\w-])", re.I), {t[2].lower(): t for t in items}
    cfr_terms = [t for t in terms if t[1] == "14 CFR 1.1" and len(t[2]) >= 3]
    pcg_terms = [t for t in terms if t[1] == "P/CG" and " " in t[2] and "[" not in t[2] and len(t[2]) >= 5]
    cfr_rx, cfr_map = rx(cfr_terms)
    pcg_rx, pcg_map = rx(pcg_terms)
    xr: dict[int, list] = {}
    for bid, s, e in B.con.execute("SELECT block_id, start, end FROM xref"):
        xr.setdefault(bid, []).append((s, e))
    rows = []
    for node_id, blocks in B.blocks_by_node.items():
        fam = blocks[0].get("family")
        key = B.con.execute("SELECT key FROM node WHERE id=?", (node_id,)).fetchone()[0]
        if key == "14 CFR 1.1":
            continue
        rxm = (cfr_rx, cfr_map) if fam == "CFR" else (pcg_rx, pcg_map)
        seen = set()
        for b in blocks:
            if b["kind"] in ("table", "figure", "cita", "entry"):
                continue
            for m in rxm[0].finditer(b["text"]):
                t = rxm[1].get(m.group(0).lower())
                if not t or t[0] in seen or t[3] == key:
                    continue
                if any(not (m.end() <= s or m.start() >= e) for s, e in xr.get(b["id"], [])):
                    continue
                seen.add(t[0])
                rows.append((b["id"], m.start(), m.end(), t[0]))
    B.con.executemany("INSERT INTO term_span VALUES (?,?,?,?)", rows)
    return len(rows)


def study_lists(B: Builder) -> int:
    lists = json.loads((C.PIPE / "study_lists.json").read_text())
    rows = []
    for cert, targets in lists.items():
        if cert.startswith("_"):
            continue
        for i, t in enumerate(targets):
            doc, _, sub = t.partition(":")
            if not B.con.execute("SELECT 1 FROM document WHERE id=?", (doc,)).fetchone():
                raise SystemExit(f"study list {cert}: unknown document {doc}")
            label = ""
            if sub:
                label = sub if doc == "AIM" else f"Subpart {sub}"
                if not B.con.execute("SELECT 1 FROM node WHERE doc_id=? AND label=?", (doc, label)).fetchone():
                    raise SystemExit(f"study list {cert}: no {label} in {doc}")
            rows.append((cert, i, doc, label))
    B.con.executemany("INSERT INTO study_list VALUES (?,?,?,?)", rows)
    return len(rows)


def pending_amendments(B: Builder, sources: dict) -> dict:
    """Federal Register final rules not yet in our text (effective after the title's eCFR up-to-date date: pending, or
    in effect but not yet consolidated) that amend sections IN the corpus (UPD-4 for CFR). Verbatim amendatory text
    only; it is shown as a preview and never applied to the regulation text."""
    keys = {k for (k,) in B.con.execute("SELECT key FROM node WHERE key IS NOT NULL")}
    out, dropped = [], []
    for r in sources.get("fr", {}).get("rules", []):
        secs = [k for k in r["sections"] if k in keys]
        if not secs:
            dropped.append(r["document_number"])
            continue
        out.append({k: r[k] for k in ("document_number", "title", "action", "citation", "publication_date", "effective_on",
                                      "html_url", "xml_url", "xml_sha256", "parts", "regtext")} | {"sections": secs})
    return {"_doc": "Federal Register amendatory text (verbatim; not consolidated). Shown as a preview on the listed sections.",
            "queried_effective_gte": sources.get("fr", {}).get("queried_effective_gte"),
            "queried_effective_gte_by_title": sources.get("fr", {}).get("queried_effective_gte_by_title"), "rules": out,
            "dropped_no_corpus_sections": dropped}


def main() -> None:
    global PATCH_EDITION_OK
    sources = C.read_json(C.DATA / "sources.json")
    PATCH_EDITION_OK = patches.edition_matches(sources["aim"].get("aim_edition", {}))
    C.PACK.mkdir(parents=True, exist_ok=True)
    (C.PACK / ".keep").touch()
    db = C.PACK / "corpus.sqlite"
    db.unlink(missing_ok=True)
    con = sqlite3.connect(db)
    con.executescript(SCHEMA)
    B = Builder(con)
    print("figures…", flush=True)
    figs = encode_figures(sources["aim"]["images"])
    figs.update(encode_figures(sources["ecfr"].get("images", []), C.DATA / "ecfr" / "images"))
    build_cfr(B, sources, figs)
    n_docs = con.execute("SELECT COUNT(*) FROM document").fetchone()[0]
    build_aim(B, sources, figs, n_docs)
    build_pcg(B, sources, figs, n_docs + 1)
    n_study = study_lists(B)
    amend = pending_amendments(B, sources)
    C.write_json(C.PACK / "amendments.json", amend)
    xstats = resolve_xrefs(B)
    nspans = term_spans(B)
    # prev/next per document in reading order
    for doc, keys in B.unit_order.items():
        con.executemany("UPDATE node SET prev_key=?, next_key=? WHERE key=?",
                        [(keys[i - 1] if i else None, keys[i + 1] if i + 1 < len(keys) else None, k) for i, k in enumerate(keys)])
    for i, c in enumerate(B.chunks):
        c["id"] = i
    con.executemany("INSERT INTO chunk VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                    [(c["id"], c["node_id"], c["doc"], c["key"], c["citation"], c["path"], c["kind"], c["block_first"],
                      c["block_last"], c["heading"], c["context"], c["text"]) for c in B.chunks])
    syn = json.loads((C.PIPE / "synonyms.json").read_text())
    # synonyms.json spells the boost list "cite" (packs before v3 read "cites" and so shipped no boosts)
    con.executemany("INSERT INTO synonym VALUES (?,?,?,?)",
                    [(k, json.dumps(v.get("terms", [])), json.dumps(v.get("cite", v.get("cites", []))), json.dumps(v.get("parts", [])))
                     for k, v in syn.items() if not k.startswith("_")])
    con.commit()
    print("pathways…", flush=True)
    pw = PW.compile_into(con, amended=B.amended)  # SystemExit (build fails) on any SPEC-2 §5.3 violation
    C.write_json(C.REPORTS / "pathways.json", pw)
    size_no_fts = db.stat().st_size
    con.executescript(f"""
    CREATE VIRTUAL TABLE chunk_fts USING fts5(heading, context, text, content='chunk', content_rowid='id',
        tokenize='porter unicode61 remove_diacritics 2 separators ''⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻''', prefix='{FTS_PREFIX}');
    INSERT INTO chunk_fts(rowid, heading, context, text) SELECT id, heading, context, text FROM chunk;
    INSERT INTO chunk_fts(chunk_fts) VALUES('optimize');
    """)
    con.commit()
    con.execute("VACUUM")
    con.close()
    with open(C.BUILD / "data" / "chunks.jsonl", "w") as f:
        for c in B.chunks:
            f.write(json.dumps({"id": c["id"], "key": c["key"], "kind": c["kind"], "context": c["context"], "text": c["text"]},
                               ensure_ascii=False) + "\n")
    stats = {"chunks": len(B.chunks), "by_kind": dict(Counter(f"{c['doc'][:3]}/{c['kind']}" for c in B.chunks)),
             "nodes": B.node_id, "blocks": B.block_id, "tables": B.tables, "figures": B.figures,
             "units": len(B.key_to_node), "term_spans": nspans, "xrefs": xstats, "style_mismatch": B.stats["style_mismatch"], **B_STATS,
             "db_bytes_no_fts": size_no_fts, "db_bytes": db.stat().st_size, "fts_prefix": FTS_PREFIX,
             "figure_bytes": sum(v["bytes"] for v in figs.values()), "figure_files": len(figs),
             "study_list_rows": n_study, "pending_amendments": len(amend["rules"]),
             "pending_dropped_no_corpus_sections": amend["dropped_no_corpus_sections"], "table_patches_applied": PATCH_EDITION_OK,
             "pathways": pw["pathways"], "pathway_spans": pw["spans"], "pathways_needs_recheck": pw["needs_recheck"]}
    C.write_json(C.REPORTS / "pack_metrics.json", stats)
    print(json.dumps(stats, indent=1))


if __name__ == "__main__":
    sys.exit(main())
