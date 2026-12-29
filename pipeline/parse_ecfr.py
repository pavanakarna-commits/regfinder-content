"""Step 2a: parse eCFR full-part XML into structured JSON (ported from the spike, research/spike/scripts).

Input : build/data/ecfr/raw/*.xml + versions-*.json + structure-*.json, build/data/sources.json
Output: build/data/parsed/ecfr/<title>-<part>.json, build/reports/ecfr_metrics.json

Per section: key ("14 CFR 91.155"), heading, subpart / subject group, status (active | reserved),
blocks [{path "(c)(1)(i)", label, level, kind, text, markup, xrefs[{start,end,...}]}] in document order,
tables (with colspan/rowspan), images, defined terms (definition sections such as 1.1), last amended date.
Removed sections (in the version history, no longer in the text) are kept as status "removed" (DOC-6).

Text rule: block text = the source element's text with whitespace collapsed (common.norm_ws), after inline_text.fix_xml
has written out what the source says only in markup (mixed fractions, superscripts, line breaks). Nothing else.
"""
from __future__ import annotations

import json
import re
from collections import Counter

from lxml import etree

import common as C
import inline_text

ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii", "xiii", "xiv",
         "xv", "xvi", "xvii", "xviii", "xix", "xx", "xxi", "xxii", "xxiii", "xxiv", "xxv", "xxvi",
         "xxvii", "xxviii", "xxix", "xxx"]
LOWER = [chr(c) for c in range(ord("a"), ord("z") + 1)] + ["aa", "bb", "cc", "dd", "ee", "ff", "gg", "hh"]
UPPER = [c.upper() for c in LOWER]
DIGITS = [str(i) for i in range(1, 200)]
# CFR paragraph levels: 1 (a), 2 (1), 3 (i), 4 (A), 5 (<I>1</I>), 6 (<I>i</I>)
SEQ = {1: LOWER, 2: DIGITS, 3: ROMAN, 4: UPPER, 5: DIGITS, 6: ROMAN}
APPX_SECTION_RE = re.compile(r"^(?:<i>)?(?:Section\s+)?(\d{1,2}[A-Za-z]?)\.(?:</i>)?\s+")  # appendix "4. " / "<i>Section 1.</i> "
BLOCK_CHILDREN = ("hed", "p", "pspace", "fp")  # inside notes and extracts: separate lines in the source
NOTE_TAGS = ("NOTE", "EDNOTE", "EFFDNOT", "SECAUTH", "FTNT", "APPRO", "XREF", "AUTH", "SOURCE", "CITA")


def escape(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def inline_markup(el) -> str:
    """Minimal verbatim markup: keep <i>, <b>, <sup>, <sub>; everything else becomes its text."""
    parts = [escape(el.text or "")]
    for ch in el:
        tag = ch.tag.lower() if isinstance(ch.tag, str) else ""
        inner = inline_markup(ch)
        if tag == "e" and ch.get("T") in inline_text.E_SUB:
            parts.append(f"<sub>{inner}</sub>")
        elif tag in ("i", "em", "e"):
            parts.append(f"<i>{inner}</i>")
        elif tag in ("strong", "b"):
            parts.append(f"<b>{inner}</b>")
        elif tag in ("sup", "su"):
            parts.append(f"<sup>{inner}</sup>")
        elif tag == "sub":
            parts.append(f"<sub>{inner}</sub>")
        else:
            parts.append(inner)
            if tag in BLOCK_CHILDREN:
                parts.append(" ")
        parts.append(escape(ch.tail or ""))
    return "".join(parts)


def plain(el) -> str:
    """Text of an element. Block-level children (a note's HED and P) end with a space: they are separate lines in the
    source, and gluing them gave "Editorial Note:For the text…" (BUG-39)."""
    return C.norm_ws(_plain(el))


def _plain(el) -> str:
    out = [el.text or ""]
    for ch in el:
        out.append(_plain(ch) if isinstance(ch.tag, str) else "")  # not normalised yet: "V<I>s </I>is" keeps its space
        if isinstance(ch.tag, str) and ch.tag.lower() in BLOCK_CHILDREN:
            out.append(" ")
        out.append(ch.tail or "")
    return "".join(out)


# ---------------------------------------------------------------- paragraph hierarchy (spike, unchanged)
MARK_RE = re.compile(r"^\s*\((?:<i>)?([a-zA-Z]{1,7}|\d{1,3})(?:</i>)?\)")  # 7: roman "(xxviii)" (BUG-46)


def candidate_levels(tok: str, italic: bool) -> list[int]:
    out = []
    if italic:
        if tok.isdigit():
            out.append(5)
        if tok in ROMAN:
            out.append(6)
        return out
    if tok.isdigit():
        out.append(2)
    if tok in LOWER:
        out.append(1)
    if tok in ROMAN:
        out.append(3)
    if tok in UPPER:
        out.append(4)
    return out


class Hierarchy:
    """Places paragraph markers. eCFR XML does not mark depth and '(i)' is both a letter (level 1) and a
    roman numeral (level 3): the sequence rules decide (61.113(i) BasicMed vs 61.113(h)(1)(i))."""

    def __init__(self) -> None:
        self.stack: list[tuple[int, str]] = []
        self.prev_ends_colon = False
        self.irregular = 0
        self.term = ""
        self.term_prefix: list[tuple[int, str]] = []
        self.prefix = ""  # appendix "Section N" (BUG-38)
        self.term_list = False  # the current definition owns an (a), (b)… list
        self.next_tok = ""  # the next paragraph's first marker, to tell letter (i) from roman (i) (BUG-46)

    def place(self, tok: str, italic: bool) -> int | None:
        cands = candidate_levels(tok, italic)
        if not cands:
            return None
        depth = self.stack[-1][0] if self.stack else 0
        options = []
        for lvl in cands:
            seq = SEQ[lvl]
            cur = next((t for l, t in self.stack if l == lvl), None)
            if cur is not None and tok in seq and cur in seq and seq.index(tok) == seq.index(cur) + 1:
                options.append(("next", lvl))
            elif cur is None and lvl > depth and tok == seq[0]:
                options.append(("new", lvl))
        if len(options) > 1 and self.next_tok:
            # "(i)" after "(h)(6)": letter (i) or roman (i)? The next marker decides: "(ii)" means roman, "(j)" letter
            follows = [o for o in options if tok in SEQ[o[1]] and SEQ[o[1]].index(tok) + 1 < len(SEQ[o[1]])
                       and SEQ[o[1]][SEQ[o[1]].index(tok) + 1] == self.next_tok]
            if len(follows) == 1:
                options = follows
        if not options:
            restarts = [("restart", l) for l in cands if tok == SEQ[l][0]]
            gaps = [("gap", l) for l in cands if l <= depth + 1]
            options = restarts or gaps
            if not options:
                return None
            self.irregular += 1
        if len(options) > 1:
            news = [o for o in options if o[0] == "new"]
            nexts = sorted((o for o in options if o[0] == "next"), key=lambda o: -o[1])
            pick = news[0] if (news and self.prev_ends_colon) else (nexts[0] if nexts else news[0])
        else:
            pick = options[0]
        lvl = pick[1]
        if self.term and self.term_prefix and lvl <= self.term_prefix[-1][0]:
            self.term, self.stack = "", list(self.term_prefix)
            self.term_prefix = []
        elif self.term and not self.term_prefix and lvl == 1:
            # a definition ending in ":" followed by "(a)" owns that list ("RVSM Group Aircraft. … conditions:" (a) (b)
            # (c), Part 91 Appendix G); otherwise a level-1 paragraph ends the definitions
            if tok == SEQ[1][0] and self.prev_ends_colon:
                self.term_list = True
            elif not self.term_list:
                self.term = ""
        self.stack = [(l, t) for l, t in self.stack if l < lvl] + [(lvl, tok)]
        return lvl

    def path(self) -> str:
        if self.term:
            pre = "".join(f"({t})" for _, t in self.term_prefix)
            return self.prefix + pre + f"[{self.term}]" + "".join(f"({t})" for _, t in self.stack)
        return self.prefix + "".join(f"({t})" for _, t in self.stack)

    def level(self) -> int:
        return len(self.stack) + (1 if self.term else 0)


def split_markers(markup: str):
    marks = []
    rest = markup
    while True:
        m = MARK_RE.match(rest)
        if not m:
            break
        italic = "<i>" in m.group(0)
        marks.append((m.group(1), italic))
        rest = rest[m.end():]
        # an inline italic heading, then the next marker: "(a) <i>Privileges</i>—(1) <i>General.</i>" (BUG-37: the em
        # dash between them hid "(1)", so "(i)" below became "(a)(i)")
        h = re.match(r"^\s*<i>[^<]{1,200}</i>\s*[\u2014\u2013-]?\s*(?=\()", rest)
        if h and MARK_RE.match(rest[h.end():]):
            rest = rest[h.end():]
            continue
        if not MARK_RE.match(rest.lstrip()):
            break
    return marks


# ---------------------------------------------------------------- cross references (with offsets into block text)
SECT_RE = re.compile(r"§§?\s*((?:\d+[a-z]?\.\d+[a-z]?(?:\([a-zA-Z0-9]+\))*(?:\s*(?:,|and|or|through)\s*)?)+)")
ONE_SECT_RE = re.compile(r"(\d+[a-z]?)\.(\d+[a-z]?)((?:\([a-zA-Z0-9]+\))*)")
PART_RE = re.compile(r"\b[Pp]arts?\s+(\d+)(?:\s+of\s+(this chapter|this title|title\s+(\d+)))?")
PARA_RE = re.compile(r"\bparagraphs?\s+((?:\([a-zA-Z0-9]+\))+)(?:[^.;§]{0,40}?)\s+of this section")


def extract_xrefs(text: str, title: int, cur_section: str) -> list[dict]:
    refs = []
    for m in SECT_RE.finditer(text):
        base = m.start(1)
        for s in ONE_SECT_RE.finditer(m.group(1)):
            refs.append({"kind": "section", "title": title, "section": f"{s.group(1)}.{s.group(2)}",
                         "para": s.group(3) or "", "start": base + s.start(), "end": base + s.end()})
    for m in PART_RE.finditer(text):
        t = int(m.group(3)) if m.group(3) else title
        if m.group(2) and m.group(2).startswith("title") and not m.group(3):
            continue
        refs.append({"kind": "part", "title": t, "part": m.group(1), "start": m.start(), "end": m.start(1) + len(m.group(1))})
    for m in PARA_RE.finditer(text):
        refs.append({"kind": "para", "title": title, "section": cur_section, "para": m.group(1),
                     "start": m.start(1), "end": m.end(1)})
    # drop overlaps (keep the first / longest)
    refs.sort(key=lambda r: (r["start"], -(r["end"] - r["start"])))
    out, last_end = [], -1
    for r in refs:
        if r["start"] >= last_end:
            out.append(r)
            last_end = r["end"]
    return out


# ---------------------------------------------------------------- tables / images
def parse_table(tbl) -> dict:
    rows = []
    for tr in tbl.iter("TR"):
        cells = []
        for c in tr:
            if c.tag not in ("TD", "TH"):
                continue
            cells.append({"t": plain(c), "h": c.tag == "TH",
                          "cs": int(c.get("colspan") or 1), "rs": int(c.get("rowspan") or 1)})
        rows.append(cells)
    header_rows = 0
    for r in rows:
        if r and all(c["h"] for c in r):
            header_rows += 1
        else:
            break
    caption = tbl.find(".//CAPTION")
    return {"caption": plain(caption) if caption is not None else "", "rows": rows, "header_rows": header_rows}


def is_body(tag: str) -> bool:
    return tag in ("P", "P2", "FP") or tag.startswith(("FP-", "FP1", "P-"))


def parse_section(div, title: int, part: str, ctx: dict) -> dict:
    n = div.get("N")
    typ = div.get("TYPE").lower()
    head_el = div.find("HEAD")
    heading = plain(head_el) if head_el is not None else ""
    key = f"{title} CFR {n}" if typ == "section" else f"{title} CFR Part {part}, {n}"
    sec = {"title": title, "part": part, "type": typ, "number": n, "key": key, "heading": heading,
           "subpart": ctx["subpart"], "subpart_heading": ctx["subpart_heading"], "subjgroup": ctx["subjgroup"],
           "status": "reserved" if "[reserved" in heading.lower() else "active",
           "blocks": [], "tables": [], "images": [], "defined_terms": []}
    h = Hierarchy()
    unresolved = 0
    children = []
    for el in div:
        if isinstance(el.tag, str) and el.tag == "EXTRACT":
            children.extend(el)
        else:
            children.append(el)
    src_bits = []  # independent source text for the exact-text gate (everything except HEAD and tables)
    first_marks = []
    for el in children:
        m = MARK_RE.match(C.norm_ws(inline_markup(el))) if isinstance(el.tag, str) and is_body(el.tag) and (
            el.tag.startswith("P") or typ == "section") else None
        first_marks.append(m.group(1) if m else "")
    for ci, el in enumerate(children):
        upcoming = next((t for t in first_marks[ci + 1:] if t), "")
        tag = el.tag if isinstance(el.tag, str) else ""
        if tag == "HEAD" or not tag:
            continue
        has_table = tag == "TABLE" or el.find(".//TABLE") is not None
        if not has_table:
            src_bits.append("".join(el.itertext()))
        if is_body(tag):
            mk = C.norm_ws(inline_markup(el))
            # BUG-38: an appendix paragraph that opens a numbered section ("4. <i>General.</i> (a) …", "<i>Section 1.</i>
            # …") restarts the numbering under "Section 4"; a marker right after the title is that section's first
            am = APPX_SECTION_RE.match(mk) if typ != "section" and tag == "P" else None
            if am:
                h = Hierarchy()
                h.prefix = f"Section {am.group(1)}"
                rest = mk[am.end():]
                tt = re.match(r"^<i>[^<]{1,200}</i>\s*[\u2014\u2013-]?\s*", rest)
                body = rest[tt.end():] if tt else rest
                bm = MARK_RE.match(body)
                if not bm or not candidate_levels(bm.group(1), "<i>" in bm.group(0)):
                    # a title in several runs: "Systems (<i>INS</i>). (a) …"; the first marker follows its full stop
                    fm = re.search(r"(?:\.|</i>|[\u2014\u2013])\s*(?=\((?:a|1)\)\s)", rest[:300])
                    body = rest[fm.end():] if fm else body
                h.next_tok = upcoming
                for tok, italic in split_markers(body):
                    if h.place(tok, italic) is None:
                        unresolved += 1
                txt = plain(el)
                sec["blocks"].append({"path": h.path(), "label": h.path(), "level": h.level(), "kind": "para",
                                      "text": txt, "markup": mk})
                h.prev_ends_colon = txt.rstrip().endswith((":", "—", "-"))
                for img in el.iter("img"):
                    sec["images"].append({"src": img.get("src"), "after_block": len(sec["blocks"]) - 1})
                continue
            dm = re.match(r"^<i>([^<]{1,120}?)[,:.]?</i>", mk)
            # a definition: a leading italic term and no marker. The verb pattern starts a definitions list; once in
            # one, every leading italic term is a new term, whatever the verb ("NACp specifies…", "… has the same
            # meaning…", BUG-48), so a term never inherits the previous term's path
            if tag == "P" and dm and not MARK_RE.match(mk) and (h.term or "means" in mk[:300] or plain(el).endswith(":")
                                                               or "includes" in mk[:300] or " is " in mk[:300]):
                if not h.term:
                    h.term_prefix = [x for x in h.stack if x[0] == 1][:1]
                h.stack = []
                h.term_list = False
                h.term = C.norm_ws(dm.group(1)).rstrip(",:.")
                sec["defined_terms"].append({"term": h.term, "path": h.path()})
            txt = plain(el)
            # in a section, FP ("flush paragraph") can carry a marker too: §121.432 "<FP>(c) Except for pilot line
            # checks…" (BUG-47). Not in appendices: Part 65 App. A's FP lists number "(1)…(a)…(i)" (BUG-51, open)
            marks = split_markers(mk) if tag.startswith("P") or (tag.startswith("FP") and typ == "section") else []
            h.next_tok = upcoming
            placed = False
            for tok, italic in marks:
                if h.place(tok, italic) is None:
                    unresolved += 1
                else:
                    placed = True
            if h.term and not placed and sec["defined_terms"] and sec["defined_terms"][-1]["term"] == h.term:
                placed = True  # the definition paragraph itself carries the term label
            sec["blocks"].append({"path": h.path(), "label": h.path() if placed else "", "level": h.level(),
                                  "kind": "para" if placed else "cont", "text": txt, "markup": mk})
            h.prev_ends_colon = txt.rstrip().endswith((":", "—", "-"))
            # a numbered lead-in at the very end of a paragraph: "(e) … rating. (1) For an airplane category—single
            # engine class rating:" (§61.157(e)). This block keeps its path; the list below goes under (e)(1).
            tm = re.search(r"[.;]\s+\((\d{1,3})\)\s[^()]{1,160}:$", txt) if placed else None
            if tm and h.place(tm.group(1), False) is None:
                unresolved += 1
        elif has_table:
            for tbl in el.iter("TABLE"):
                t = parse_table(tbl)
                t["after_block"] = len(sec["blocks"]) - 1
                t["path"] = h.path()
                sec["tables"].append(t)
                sec["blocks"].append({"path": h.path(), "label": "", "level": h.level(), "kind": "table",
                                      "text": "", "markup": "", "table_index": len(sec["tables"]) - 1})
        elif tag in ("HD1", "HD2", "HD3"):
            sm = re.match(r"^Section\s+(\d+[A-Za-z]?)\b", plain(el), re.I) if typ != "section" else None
            if sm:
                # BUG-38: an appendix "Section 2. Aircraft Approval" restarts the paragraph numbering; its paragraphs
                # are "Section 2(b)(1)" (how the FAA cites appendix paragraphs), so paths don't repeat
                h = Hierarchy()
                h.prefix = f"Section {sm.group(1)}"
            sec["blocks"].append({"path": h.path(), "label": "", "level": h.level(), "kind": "heading",
                                  "text": plain(el), "markup": C.norm_ws(inline_markup(el))})
        elif tag in NOTE_TAGS or tag in ("NOTE", "EXTRACT"):
            t = plain(el)
            if t:
                sec["blocks"].append({"path": h.path(), "label": "", "level": h.level(),
                                      "kind": "cita" if tag == "CITA" else "note", "text": t,
                                      "markup": C.norm_ws(inline_markup(el))})
        else:
            t = plain(el)
            if t:
                sec["blocks"].append({"path": h.path(), "label": "", "level": h.level(), "kind": "note",
                                      "text": t, "markup": C.norm_ws(inline_markup(el))})
        for img in el.iter("img"):
            sec["images"].append({"src": img.get("src"), "after_block": len(sec["blocks"]) - 1})
    sec["unresolved_markers"] = unresolved
    sec["irregular_markers"] = h.irregular
    body = [b for b in sec["blocks"] if b["kind"] in ("para", "cont", "heading")]
    sec["empty"] = not body and not sec["tables"] and not sec["images"]
    sec["pointer_only"] = sec["empty"] and any(b["text"] for b in sec["blocks"])
    for b in sec["blocks"]:
        b["xrefs"] = extract_xrefs(b["text"], title, n) if b["kind"] in ("para", "cont", "note") else []
        for r in b["xrefs"]:
            if r["kind"] == "para":
                r["key"] = key  # "paragraph (b) of this section" -> this unit (sections and appendices)
    sec["source_text"] = C.norm_ws(" ".join(src_bits))
    return sec


def walk(root, title: int):
    part = root.get("N")
    out = []

    def rec(node, ctx):
        for ch in node:
            if not isinstance(ch.tag, str):
                continue
            t = ch.get("TYPE", "")
            hd = ch.find("HEAD")
            if ch.tag == "DIV6" or t == "SUBPART":
                rec(ch, {"subpart": ch.get("N"), "subpart_heading": plain(hd) if hd is not None else "", "subjgroup": ""})
            elif ch.tag == "DIV7":
                rec(ch, ctx | {"subjgroup": plain(hd) if hd is not None else ""})
            elif ch.tag in ("DIV8", "DIV9"):
                out.append(parse_section(ch, title, part, ctx))
    rec(root, {"subpart": "", "subpart_heading": "", "subjgroup": ""})
    return out


def structure_index(title: str) -> dict:
    """part -> {chapter, subchapter, sections:set, reserved:set} from the eCFR structure API (independent of the XML)."""
    s = json.loads((C.DATA / "ecfr" / "raw" / f"structure-{title}.json").read_text())
    out: dict[str, dict] = {}

    def rec(n, chapter, subchapter, part):
        typ = n.get("type")
        if typ == "chapter":
            chapter = n.get("label", "").strip()
        if typ == "subchapter":
            subchapter = n.get("label", "").strip()
        if typ == "part":
            part = n["identifier"]
            out[part] = {"chapter": chapter, "subchapter": subchapter, "sections": set(), "appendices": set(), "reserved": set()}
        if part and typ == "section":
            out[part]["sections"].add(n["identifier"])
            if n.get("reserved"):
                out[part]["reserved"].add(n["identifier"])
        if part and typ == "appendix":
            out[part]["appendices"].add(n.get("label_description", ""))
        for c in n.get("children", []) or []:
            rec(c, chapter, subchapter, part)
    rec(s, "", "", None)
    return out


def main() -> None:
    src = C.read_json(C.DATA / "sources.json")["ecfr"]
    out_dir = C.DATA / "parsed" / "ecfr"
    out_dir.mkdir(parents=True, exist_ok=True)
    structs = {t: structure_index(t) for t in src["titles"]}
    metrics = {"parts": [], "totals": Counter()}
    for p in src["parts"]:
        title, part = p["title"], p["part"]
        raw = C.DATA / "ecfr" / "raw"
        root = etree.fromstring((raw / f"{title}-{part}.xml").read_bytes())
        inline_text.fix_xml(root)
        secs = walk(root, title)
        vers = json.loads((raw / f"versions-{title}-{part}.json").read_text())["content_versions"]
        by_id: dict[str, list] = {}
        for v in vers:
            by_id.setdefault(v["identifier"], []).append(v)
        present = {s["number"] for s in secs}
        removed = []
        for ident, hist in by_id.items():
            last = max(hist, key=lambda v: v["date"])
            if last.get("removed") and ident not in present and last["date"] <= p["date"] and re.match(r"^\d+\.\d+", ident):
                removed.append({"number": ident, "date": last["date"], "heading": last.get("name", "")})
        for s in secs:
            hist = by_id.get(s["number"], [])
            past = [v for v in hist if v["date"] <= p["date"]]
            s["last_amended"] = max((v["amendment_date"] for v in past), default=None)
        st = structs[str(title)].get(part, {})
        doc = {"title": title, "part": part, "heading": plain(root.find("HEAD")),
               "chapter": st.get("chapter", ""), "subchapter": st.get("subchapter", ""),
               "source": p, "removed_sections": sorted(removed, key=lambda r: r["number"]), "sections": secs}
        (out_dir / f"{title}-{part}.json").write_text(json.dumps(doc, ensure_ascii=False))
        xml_secs = {s["number"] for s in secs if s["type"] == "section"}
        m = {"title": title, "part": part,
             "sections": len(xml_secs), "appendices": sum(1 for s in secs if s["type"] != "section"),
             "structure_sections": len(st.get("sections", ())),
             "structure_missing_in_xml": sorted(st.get("sections", set()) - xml_secs),
             "xml_missing_in_structure": sorted(xml_secs - st.get("sections", set())),
             "reserved": sum(1 for s in secs if s["status"] == "reserved"),
             "removed": len(removed),
             "empty_not_reserved": [s["number"] for s in secs if s["empty"] and s["status"] != "reserved" and not s["pointer_only"]],
             "pointer_only": [s["number"] for s in secs if s["pointer_only"]],
             "irregular_markers": sum(s["irregular_markers"] for s in secs),
             "unresolved_markers": sum(s["unresolved_markers"] for s in secs),
             "defined_terms": sum(len(s["defined_terms"]) for s in secs),
             "blocks": sum(len(s["blocks"]) for s in secs),
             "tables": sum(len(s["tables"]) for s in secs), "images": sum(len(s["images"]) for s in secs)}
        metrics["parts"].append(m)
        for k in ("sections", "appendices", "reserved", "removed", "irregular_markers", "unresolved_markers",
                  "defined_terms", "blocks", "tables", "images"):
            metrics["totals"][k] += m[k]
        print(f"{title}-{part}: secs={m['sections']} (structure {m['structure_sections']}) app={m['appendices']} "
              f"tables={m['tables']} removed={m['removed']} unres={m['unresolved_markers']}", flush=True)
    metrics["totals"] = dict(metrics["totals"])
    C.write_json(C.REPORTS / "ecfr_metrics.json", metrics)
    print(json.dumps(metrics["totals"]))


if __name__ == "__main__":
    main()
