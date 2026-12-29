"""QA gate G4b: every word and number of the source is in the pack, in source order, unchanged.

Independent of the parsers on purpose: it reads the raw eCFR XML and FAA HTML with the standard library's event parser and
its own rules, and compares with the finished corpus.sqlite (blocks, table cells, captions, figure titles, headings).
G4 drops white space and folds superscripts, so it can't see "11/4" for 1 1/4, "123.4001" for 123.400 with footnote 1, or
"based onnumber of". This does:

  numbers   the sequence of number tokens per section, paragraph, or glossary term. "1 1/4" is 1 then 1/4; "123.400¹" is
            123.400 then the mark ¹; "10⁻⁵" is 10 then ⁻⁵.
  words     the sequence of white-space separated words: a lost line break or a glued mark changes a word.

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

    def put(self, s: str, kind: str = "n") -> None:
        if self.units:
            self.units[-1][1].extend((c, kind) for c in s)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = set((a.get("class") or "").split())
        kind, hid = (self.stack[-1][1], self.stack[-1][2]) if self.stack else ("n", self.start is not None)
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
        if tag not in INLINE:
            self.put("\n")
        if tag not in VOID:
            # a caption's number and title are two fields of the pack ("TBL 4−1", "Flight Rules")
            self.stack.append((tag, kind, hid))
            self.fields[len(self.stack)] = bool({"tbl-number", "fig-number"} & cls)

    def handle_startendtag(self, tag, attrs):
        if tag not in INLINE:
            self.put("\n")

    def handle_endtag(self, tag):
        if not any(t == tag for t, _, _ in self.stack):
            return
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


def source_units(src: dict) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    for p in src["ecfr"]["parts"]:
        t, part = p["title"], p["part"]

        def unit(tag, a, cls, t=t, part=part):
            if tag in ("div8", "div9"):
                return f"{t} CFR {a['n']}" if a.get("type") == "SECTION" else f"{t} CFR Part {part}, {a['n']}"
            return f"-{t} CFR {part} {tag}" if tag in ("div5", "div6", "div7") else None  # part, subpart, group headings
        s = Source(unit, xml=True)
        s.feed((C.DATA / "ecfr" / "raw" / f"{t}-{part}.xml").read_text(encoding="utf-8"))
        s.close()
        out += s.text()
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
        s.close()
        out += s.text()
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
        s.close()
        out += s.text()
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


def diffs(a: list[str], b: list[str]) -> list[dict]:
    return [{"source": a[i1:i2], "pack": b[j1:j2], "after": " ".join(a[max(0, i1 - 6):i1])}
            for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op != "equal"]


def check(con) -> dict:
    src = source_units(C.read_json(C.DATA / "sources.json"))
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
    return {"pass": not findings and not extra, "units": len(seen), "numbers_compared": numbers, "words_compared": words,
            "findings": findings, "not_in_source": extra}


def main() -> None:
    pack = Path(sys.argv[sys.argv.index("--pack") + 1]) if "--pack" in sys.argv else C.PACK
    r = check(sqlite3.connect(f"file:{(pack / 'corpus.sqlite').resolve()}?mode=ro", uri=True))
    C.write_json(C.REPORTS / "fidelity.json", r)
    print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in r.items()}))
    for f in r["findings"][:20]:
        print(" ", json.dumps(f, ensure_ascii=False)[:400])
    sys.exit(0 if r["pass"] else 1)


if __name__ == "__main__":
    main()
