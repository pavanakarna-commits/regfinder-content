"""QA gate G4b: every word and number of the source is in the pack, in source order, unchanged.

Independent of the parsers on purpose: it reads the raw eCFR XML and FAA HTML with the standard library's event parser and
its own rules, and compares with the finished corpus.sqlite (blocks, table cells, captions, figure titles, headings).
G4 drops white space and folds superscripts, so it can't see "11/4" for 1 1/4, "123.4001" for 123.400 with footnote 1, or
"based onnumber of". This does:

  numbers   the sequence of number tokens per section, paragraph, or glossary term. "1 1/4" is 1 then 1/4; "123.400¹" is
            123.400 then the mark ¹; "10⁻⁵" is 10 then ⁻⁵.
  words     the sequence of white-space separated words: a lost line break or a glued mark changes a word.
  tables    every cell's row, column, merged width and height, and text, on the grid the source's own spans give.
  markup    raised or lowered text, tags and typeface codes this file has no rule for are findings. The parsers may have no
            rule either, and then both sides would agree on a wrong text ("105" for 10 with a raised 5).

  python pipeline/fidelity.py [--pack DIR]     exit 1 on any difference; report in build/reports/fidelity.json
"""
from __future__ import annotations

import difflib
import json
import re
import sqlite3
import sys
from html.parser import HTMLParser
from pathlib import Path

import common as C

UP = dict(zip("0123456789+-\u2212\u2013", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁻"))
NUMBER = re.compile(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+|\d+(?:[.,:/]\d+)*|[¼½¾⅓⅔⅛⅜⅝⅞]")
INLINE = {"i", "b", "em", "strong", "u", "a", "span", "e", "su", "sup", "sub", "fr", "dfn", "ac", "code", "cite", "q", "small",
          "ph", "font", "abbr", "math", "img", "ftref", "x"}
VOID = {"br", "img", "hr", "input", "meta", "link", "wbr", "source", "col"}
HIDDEN = {"sr-only", "usa-sr-only", "visually-hidden"}
SKIP = {"script", "style", "nav", "footer", "header", "button"}
# Every tag and GPO typeface code in today's sources, and plain ones of the same families. Anything else must be looked at and
# given a rule (here and in the parsers, if it changes what the text says) before a pack can pass.
# Lowered text: this gate compares its characters. Its style in the pack is one of two named mappings, checked by old_apps.py
# (G13): "sub" for a fraction's denominator, "i" (italic) for everything else, such as V-speeds.
KNOWN_E = {"01", "03", "04", "9145", "51", "52", "53", "54"}
KNOWN_XML = set("""appro auth br caption cita div div5 div6 div7 div8 div9 e ecfr ednote effdnot em extract fp fp-1 fp-2 fp-dash
 fp1 fp1-2 fr ftnt ftref hd1 hd2 hd3 head hed i img note p p2 pspace secauth source strong su sub sup table tbody td tfoot th
 thead tr xref""".split())
KNOWN_HTML = set("""a article aside b blockquote br caption col colgroup dd dfn div dl dt em figcaption figure h1 h2 h3 h4 h5 h6 hr
 i img li ol p section span strong sub sup table tbody td tfoot th thead tr u ul""".split())
SHIFTED = re.compile(r"vertical-align\s*:\s*(?!top|middle|bottom|baseline|inherit)|baseline-shift", re.I)
SHIFTED_CLASS = re.compile(r"(?i)(^|[-_])(sup|super|superscript|sub|subscript)$")


def unknown_shift(chars: list[tuple[str, str]]) -> list[str]:
    """Raised or lowered runs that aren't one of the forms the pack has a rule for."""
    out, i = [], 0
    while i < len(chars):
        j = i
        while j < len(chars) and chars[j][1] == chars[i][1]:
            j += 1
        kind, run = chars[i][1], "".join(c for c, _ in chars[i:j]).strip()
        before = "".join(c for c, _ in chars[max(0, i - 12):i])
        after = "".join(c for c, _ in chars[j:j + 3]).lstrip()
        ok = True
        if kind == "up" and run:
            ok = bool(re.fullmatch(r"\d+(?:[\s,]+\d+)*|[+\-\u2212\u2013]\d+", run)                  # marks, exponent
                      or (re.fullmatch(r"\d+\s*[/\u2044]", run) and after[:1].isdecimal())           # numerator with its slash
                      or (run in ("st", "nd", "rd", "th") and before[-1:].isdecimal()))              # 53rd
        elif kind == "down" and run:
            ok = (run[0].isalpha()                                                                   # Vso
                  or (run[0].isdecimal() and (before.rstrip()[-1:] in ("/", "\u2044")                # denominator
                                              or not before[-1:].isdecimal())))                      # N1, SO2; not 10 with a lowered 5
        if not ok:
            out.append(f"{'raised' if kind == 'up' else 'lowered'} {run!r} after {before!r}")
        i = j
    return out


def canonical(chars: list[tuple[str, str]]) -> str:
    """(character, "n" | "up" | "down" | "fr") -> text as the pack must print it. Numerators and denominators are ordinary
    digits with a slash, apart from a whole number before them; other superscript digits are superscript characters."""
    out: list[str] = []
    i = 0
    while i < len(chars):
        ch, k = chars[i]
        if k != "up":
            if k == "fr" and chars[i - 1:i] and chars[i - 1][1] != "fr" and chars[i - 1][0].isdecimal():
                out.append(" ")  # GPO <FR>1/2</FR> right after a whole number
            out.append("/" if ch == "\u2044" else ch)
            i += 1
            continue
        j = i
        while j < len(chars) and chars[j][1] == "up":
            j += 1
        run = "".join(c for c, _ in chars[i:j])
        m = j
        while m < len(chars) and chars[m][0].isspace() and chars[m][0] != "\n":
            m += 1
        slashed = run.rstrip()[-1:] in ("/", "\u2044")
        if not slashed and m < len(chars) and chars[m][0] in "/\u2044":
            m += 1
            while m < len(chars) and chars[m][0].isspace() and chars[m][0] != "\n":
                m += 1
            slashed = True
        num = run.strip().rstrip("/\u2044").strip()
        if slashed and num.isdecimal() and m < len(chars) and chars[m][0].isdecimal():
            if not run[0].isspace() and out and out[-1].isdecimal():
                out.append(" ")
            out.append(run.replace("\u2044", "/"))
        elif re.fullmatch(r"[\s\d,+\-\u2212\u2013]+", run) and re.search(r"\d", run):
            out.append("".join(UP.get(c, c) for c in run))
        else:
            out.append(run)
        i = j
    return "".join(out)


class Source(HTMLParser):
    """Text of one raw file as units {key: canonical text}, in order."""

    def __init__(self, unit_of, start: str | None = None, xml: bool = False):
        super().__init__(convert_charrefs=True)
        self.unit_of, self.start, self.xml = unit_of, start, xml
        self.units: list[tuple[str, list]] = []
        self.stack: list[tuple[str, str, bool]] = []  # tag, up/down kind, hidden
        self.fields: dict[int, bool] = {}
        self.unknown: list[str] = []
        self.tables: list[tuple[str, list]] = []  # (unit, rows of [colspan, rowspan, first char, last char, unit index])
        self.cell: list | None = None

    def known(self, tag, a, cls) -> None:
        at = self.units[-1][0] if self.units else "?"
        if tag not in (KNOWN_XML if self.xml else KNOWN_HTML):
            self.unknown.append(f"{at}: tag <{tag}>")
        if self.xml and tag == "e" and a.get("t") not in KNOWN_E:
            self.unknown.append(f"{at}: typeface code <E T={a.get('t')!r}>")
        if tag not in ("sup", "sub") and (SHIFTED.search(a.get("style") or "") or any(SHIFTED_CLASS.search(c) for c in cls)):
            self.unknown.append(f"{at}: raised or lowered by style: <{tag} style={a.get('style')!r} class={a.get('class')!r}>")

    def end_cell(self) -> None:
        if self.cell is not None:
            self.cell[3] = len(self.units[self.cell[4]][1])
            self.cell = None

    def table_tag(self, tag, a) -> None:
        if tag in ("table", "tr", "td", "th"):
            self.end_cell()
        if tag == "table":
            self.tables.append((self.units[-1][0], []))
        elif tag == "tr" and self.tables:
            self.tables[-1][1].append([])
        elif tag in ("td", "th") and self.tables and self.tables[-1][1]:
            n = len(self.units[-1][1])
            self.cell = [int(a.get("colspan") or 1), int(a.get("rowspan") or 1), n, n, len(self.units) - 1]
            self.tables[-1][1][-1].append(self.cell)

    def table_grids(self) -> list[tuple[str, list]]:
        return [(k, grid([[(cs, rs, canonical(self.units[u][1][i:j])) for cs, rs, i, j, u in r] for r in rows]))
                for k, rows in self.tables]

    def put(self, s: str, kind: str = "n") -> None:
        if self.units:
            self.units[-1][1].extend((c, kind) for c in s)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = set((a.get("class") or "").split())
        kind, hid = (self.stack[-1][1], self.stack[-1][2]) if self.stack else ("n", self.start is not None)
        outer = kind
        if tag == self.start:
            hid = False
        if tag in ("sup", "su") or (self.xml and tag == "e" and a.get("t") in ("51", "53")):
            kind = "up"
        elif tag == "sub" or (self.xml and tag == "e" and a.get("t") in ("52", "54")):
            kind = "down"
        elif self.xml and tag == "fr":
            kind = "fr"
        hid = hid or bool(HIDDEN & cls) or (not self.xml and tag in SKIP)
        key = self.unit_of(tag, a, cls)
        if key is not None:
            self.units.append((key, []))
        if not hid:
            self.known(tag, a, cls)
            if outer in ("up", "down") and kind != outer:
                self.unknown.append(f"{self.units[-1][0] if self.units else '?'}: <{tag}> inside {outer} text")
            if self.units:
                self.table_tag(tag, a)
        if tag not in INLINE:
            self.put("\n")
        if tag not in VOID:
            # a caption's number and title are two fields of the pack ("TBL 4−1", "Flight Rules")
            self.stack.append((tag, kind, hid))
            self.fields[len(self.stack)] = bool({"tbl-number", "fig-number"} & cls)

    def handle_startendtag(self, tag, attrs):
        if not (self.stack[-1][2] if self.stack else self.start is not None):
            a = dict(attrs)
            self.known(tag, a, set((a.get("class") or "").split()))
            if tag in ("td", "th", "tr") and self.units:
                self.table_tag(tag, a)
                self.end_cell()
        if tag not in INLINE:
            self.put("\n")

    def handle_endtag(self, tag):
        if not any(t == tag for t, _, _ in self.stack):
            return
        if tag in ("td", "th", "tr", "table"):
            self.end_cell()
        field = self.fields.get(len(self.stack))
        while self.stack.pop()[0] != tag:
            pass
        if tag not in INLINE or field:
            self.put("\n")

    def handle_data(self, data):
        kind, hid = (self.stack[-1][1], self.stack[-1][2]) if self.stack else ("n", self.start is not None)
        if not hid:
            self.put(re.sub(r"\s", " ", data), kind)

    def text(self) -> list[tuple[str, str]]:
        return [(k, canonical(cs)) for k, cs in self.units]

    def unknown_markup(self) -> list[str]:
        return self.unknown + [f"{k}: {x}" for k, cs in self.units for x in unknown_shift(cs)]


def grid(rows: list[list[tuple[int, int, str]]]) -> list[tuple[int, int, int, int, str]]:
    """Rows of (colspan, rowspan, text) -> (row, column, rowspan, colspan, text): a cell takes the first column that no cell
    from a row above still covers, as in HTML."""
    out, taken = [], set()
    for r, cells in enumerate(rows):
        c = 0
        for cs, rs, t in cells:
            while (r, c) in taken:
                c += 1
            taken |= {(r + i, c + j) for i in range(max(rs, 1)) for j in range(max(cs, 1))}
            out.append((r, c, rs, cs, " ".join(t.split())))
    return out


def drop_blank(g: list, rows: list[int]) -> list:
    """The grid without the listed rows; a row with text or a merged cell in or over it stays."""
    for r in sorted(rows, reverse=True):
        if not any(t for r0, _, _, _, t in g if r0 == r) and not any(r0 <= r < r0 + rs and rs > 1 for r0, _, rs, _, _ in g):
            g = [(r0 - (r0 > r), c, rs, cs, t) for r0, c, rs, cs, t in g if r0 != r]
    return g


def table_diffs(src: list[tuple[str, list]], pack: dict[str, list[list]], blank_rows: dict[str, list[int]] | None = None
                ) -> tuple[list[dict], int]:
    """Every source table's cells against the pack's, per unit in order. `blank_rows`: spacer rows that a reviewed table patch
    drops ({unit: rows}). Returns (findings, cells compared)."""
    by: dict[str, list[list]] = {}
    for k, g in src:
        by.setdefault(k, []).append(g)
    out, n = [], 0
    for k in list(by) + [k for k in pack if k not in by]:
        a, b = by.get(k, []), pack.get(k, [])
        if len(a) != len(b):
            out.append({"unit": k, "tables": {"source": len(a), "pack": len(b)}})
        for i, (s, p) in enumerate(zip(a, b)):
            n += len(s)
            if s != p and blank_rows and k in blank_rows:
                s = drop_blank(s, blank_rows[k])
            if s != p:
                only_s, only_p = [c for c in s if c not in p], [c for c in p if c not in s]
                out.append({"unit": k, "table": i + 1, "cells": "row, column, rowspan, colspan, text",
                            "source": only_s[:4], "pack": only_p[:4], "differ": max(len(only_s), len(only_p), 1)})
    return out, n


def source_units(src: dict, tables: list | None = None, unknown: list | None = None) -> list[tuple[str, str]]:
    """Every unit's text; also collects the tables' cells and the markup this checker has no rule for."""
    out: list[tuple[str, str]] = []

    def done(s: Source) -> list[tuple[str, str]]:
        s.close()
        if tables is not None:
            tables.extend(s.table_grids())
        if unknown is not None:
            unknown.extend(s.unknown_markup())
        return s.text()
    for p in src["ecfr"]["parts"]:
        t, part = p["title"], p["part"]

        def unit(tag, a, cls, t=t, part=part):
            if tag in ("div8", "div9"):
                return f"{t} CFR {a['n']}" if a.get("type") == "SECTION" else f"{t} CFR Part {part}, {a['n']}"
            return f"-{t} CFR {part} {tag}" if tag in ("div5", "div6", "div7") else None  # part, subpart, group headings
        s = Source(unit, xml=True)
        s.feed((C.DATA / "ecfr" / "raw" / f"{t}-{part}.xml").read_text(encoding="utf-8"))
        out += done(s)
    for pg in src["aim"]["aim_pages"]:
        raw = (C.DATA / "aim" / "raw" / pg["file"]).read_text(encoding="utf-8")
        app = re.match(r"appendix_(\d+)", pg["file"])

        def unit(tag, a, cls, app=app):
            if tag == "h4" and "paragraph-title" in cls:
                return "AIM " + (a.get("id") or "?")
            if app and tag == "article":
                return f"AIM Appendix {app.group(1)}"
            return f"-{pg['file']}" if tag == "article" else None
        s = Source(unit, start="article")
        s.feed(raw)
        out += done(s)
    for pg in src["aim"]["pcg_pages"]:
        letter = re.search(r"glossary-([a-z])\.html", pg["url"]).group(1).upper()
        n = [0]

        def unit(tag, a, cls, letter=letter, n=n):
            if tag == "p" and "glossary-term-entry" in cls:
                n[0] += 1
                return f"P/CG {letter} {n[0]}"
            return f"-pcg {letter}" if tag == "article" else None
        s = Source(unit, start="article")
        s.feed((C.DATA / "aim" / "raw" / pg["file"]).read_text(encoding="utf-8"))
        out += done(s)
    return out


def pack_units(con) -> dict[str, tuple[str, str]]:
    """{unit: (node key, text)}; glossary terms are numbered per letter, as in the source pages."""
    tbl = {}
    for i, num, title, cap, cells in con.execute("SELECT id, number, title, caption, cells FROM tbl"):
        tbl[i] = "\n".join([f"{num or ''} {title or ''}", cap or ""] + [c["t"] for r in json.loads(cells) for c in r])
    fig = {i: f"{n or ''} {t or ''}" for i, n, t in con.execute("SELECT id, number, title FROM figure")}
    text: dict[int, list[str]] = {}
    for nid, kind, label, t, tid, fid in con.execute("SELECT node_id, kind, label, text, table_id, figure_id FROM block ORDER BY node_id, seq"):
        text.setdefault(nid, []).append(tbl[tid] if tid else fig[fid] if fid else (f"{label}\n{t}" if kind == "box" else t))
    out, n = {}, {}
    for nid, kind, key, heading, term in con.execute("SELECT id, kind, key, heading, title FROM node WHERE status != 'removed' ORDER BY sort, id"):
        if kind not in ("section", "appendix", "paragraph", "term"):
            continue
        body = "\n".join(text.get(nid, []))
        if kind == "term":
            letter = con.execute("SELECT p.key, p.label FROM node p JOIN node c ON c.parent_id = p.id WHERE c.id=?", (nid,)).fetchone()
            le = re.search(r"([A-Z])\s*$", letter[1] or letter[0]).group(1)
            n[le] = n.get(le, 0) + 1
            out[f"P/CG {le} {n[le]}"] = (key, body)
        else:
            # "Appendix 1." is our label: the FAA page has only the title
            out[key] = (key, f"{re.sub(r'^Appendix [0-9]+[.] ', '', heading) if key.startswith('AIM App') else heading}\n{body}")
    return out


def pack_tables(con) -> dict[str, list[list]]:
    """{unit: its tables' cells on the grid}, in block order; the glossary has none."""
    out: dict[str, list[list]] = {}
    for key, cells in con.execute("SELECT n.key, t.cells FROM block b JOIN node n ON n.id = b.node_id JOIN tbl t ON t.id = b.table_id "
                                  "WHERE n.status != 'removed' ORDER BY n.sort, n.id, b.seq"):
        out.setdefault(key, []).append(grid([[(c["cs"], c["rs"], c["t"]) for c in r] for r in json.loads(cells)]))
    return out


def diffs(a: list[str], b: list[str]) -> list[dict]:
    return [{"source": a[i1:i2], "pack": b[j1:j2], "after": " ".join(a[max(0, i1 - 6):i1])}
            for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op != "equal"]


def check(con) -> dict:
    tables, unknown = [], []
    src = source_units(C.read_json(C.DATA / "sources.json"), tables, unknown)
    pack = pack_units(con)
    findings, numbers, words, seen = [], 0, 0, set()
    for key, stext in src:
        if key.startswith("-"):
            continue  # headings above section level: they are node headings, compared by the structure gates
        seen.add(key)
        node, ptext = pack.get(key, (key, ""))
        if key not in pack:
            findings.append({"unit": key, "missing_in_pack": True})
            continue
        sn, pn = NUMBER.findall(stext), NUMBER.findall(ptext)
        sw, pw = stext.split(), ptext.split()
        numbers += len(sn)
        words += len(sw)
        if sn != pn:
            findings.append({"unit": node, "numbers": diffs(sn, pn)})
        if sw != pw:
            findings.append({"unit": node, "words": diffs(sw, pw)})
    extra = [v[0] for k, v in pack.items() if k not in seen and v[1].strip()]
    patches = json.loads((Path(__file__).parent / "table_patches.json").read_text())["tables"]
    tf, cells = table_diffs(tables, pack_tables(con), {e["key"]: e["drop_blank_rows"] for e in patches if e.get("drop_blank_rows")})
    findings += tf
    return {"pass": not findings and not extra and not unknown, "units": len(seen), "numbers_compared": numbers, "words_compared": words,
            "tables": len(tables), "cells_compared": cells, "findings": findings, "unknown_markup": unknown, "not_in_source": extra}


def main() -> None:
    pack = Path(sys.argv[sys.argv.index("--pack") + 1]) if "--pack" in sys.argv else C.PACK
    r = check(sqlite3.connect(f"file:{(pack / 'corpus.sqlite').resolve()}?mode=ro", uri=True))
    C.write_json(C.REPORTS / "fidelity.json", r)
    print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in r.items()}))
    for f in r["findings"][:20] + r["unknown_markup"][:20]:
        print(" ", json.dumps(f, ensure_ascii=False)[:400])
    sys.exit(0 if r["pass"] else 1)


if __name__ == "__main__":
    main()
