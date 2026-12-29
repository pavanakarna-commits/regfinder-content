"""Step 2b: parse the FAA AIM HTML edition + Pilot/Controller Glossary (ported from the spike).

Input : build/data/aim/raw/*.html, build/data/sources.json
Output: build/data/parsed/aim.json, build/data/parsed/pcg.json, build/reports/aim_metrics.json

AIM model: chapter > section > paragraph (h4 id "5-4-5") > labelled sub-paragraphs from nested <ol>.
Labels come from the <ol> level class (FAA atc-lists.css generates them; they are not in the text):
  level-one a.  level-two 1.  level-three (a)  level-four (1)  level-five [a]  level-six [1]

Text rule: a block's text is the source text with whitespace collapsed; block-level element boundaries inside
a block become a line break. Inline styles (<em>, <strong>, <sup>, <sub>) and links (<a class="xref">) are
kept as spans over that text. inline_text.fix_html first writes out what the source says only in markup (mixed fractions,
superscript marks). Nothing else is added or reworded.
"""
from __future__ import annotations

import re
import string
from collections import Counter

from bs4 import BeautifulSoup, NavigableString, Tag

import common as C
import inline_text

LEVELS = {"level-one": (1, "alpha", "{}."), "level-two": (2, "dec", "{}."),
          "level-three": (3, "alpha", "({})"), "level-four": (4, "dec", "({})"),
          "level-five": (5, "alpha", "[{}]"), "level-six": (6, "dec", "[{}]")}
BLOCK_TAGS = {"p", "div", "li", "br", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "dt", "dd", "blockquote", "pre"}
STYLE = {"em": "i", "i": "i", "strong": "b", "b": "b", "sup": "sup", "sub": "sub", "u": "u"}
SKIP_IN_TEXT = ("ol", "ul", "aside", "table", "figure")
CFR_IN_AIM = re.compile(r"14\s*CFR\s*(?:[Ss]ection|[Ss]ec\.|§|[Pp]art)?\s*(\d+)(?:\.(\d+)((?:\s?\([a-zA-Z0-9]+\))*))?")
HIDDEN = {"sr-only", "usa-sr-only", "visually-hidden"}
IMG = "\ue000"  # internal marker for an inline image (symbol in running text or a table cell)
SECT_SIGN = re.compile(r"§\s?(\d+)\.(\d+)((?:\([a-zA-Z0-9]+\))*)")
HARD = " "  # internal marker for a block-level break before normalisation


class Runs:
    """Collects (text, styles, link) runs, then normalises whitespace across them."""

    def __init__(self) -> None:
        self.runs: list[tuple[str, frozenset, str | None]] = []
        self.imgs: list[tuple[str, str]] = []

    def add(self, s: str, styles=frozenset(), link=None) -> None:
        if s:
            self.runs.append((s, styles, link))

    def walk(self, node, styles=frozenset(), link=None, skip=SKIP_IN_TEXT, skip_div_tables=True) -> None:
        for ch in node.children:
            if isinstance(ch, NavigableString):
                if type(ch).__name__ in ("Comment", "Doctype"):
                    continue
                self.add(str(ch), styles, link)
                continue
            if not isinstance(ch, Tag):
                continue
            cls = ch.get("class") or []
            if ch.name in skip or (skip_div_tables and ch.name == "div" and "table-scroll-box" in cls):
                continue
            if HIDDEN & set(cls):
                continue  # screen-reader-only web furniture ("(opens in new tab)"), not visible source text
            if ch.name == "br":
                self.add(HARD)
                continue
            if ch.name == "img":
                src = ch.get("src") or ""
                if src and "BlankFooter" not in src:
                    self.add(IMG)
                    self.imgs.append((src, C.norm_ws(ch.get("alt") or "")))
                continue
            blk = ch.name in BLOCK_TAGS
            if blk:
                self.add(HARD)
            st = styles | {STYLE[ch.name]} if ch.name in STYLE else styles
            ln = link
            if ch.name == "a" and "xref" in cls and ch.get("href"):
                ln = ch.get("href")
            self.walk(ch, st, ln, skip, skip_div_tables)
            if blk:
                self.add(HARD)

    def result(self) -> tuple[str, list, list]:
        """-> (text, style spans [[start,end,style]], link spans [[start,end,href]]) with offsets in code points."""
        out: list[str] = []
        spans_s: list[list] = []
        spans_l: list[list] = []
        pending_ws = ""  # "" | " " | "\n"
        n = 0
        marks: list[tuple[int, bool, str, str]] = []
        for s, styles, link in self.runs:
            for ch in s:
                if ch == IMG:
                    src, alt = self.imgs[len(marks)]
                    marks.append((n, bool(pending_ws), src, alt))
                    continue
                if ch == HARD:
                    pending_ws = "\n" if n else ""
                    continue
                if ch.isspace():
                    if n and pending_ws != "\n":
                        pending_ws = " "
                    continue
                if pending_ws:
                    out.append(pending_ws)
                    n += 1
                    pending_ws = ""
                out.append(ch)
                for st in sorted(styles):  # a fixed order, so the same source gives the same pack
                    if spans_s and spans_s[-1][2] == st and spans_s[-1][1] >= n - 1:
                        spans_s[-1][1] = n + 1
                    else:
                        spans_s.append([n, n + 1, st])
                if link:
                    if spans_l and spans_l[-1][2] == link and spans_l[-1][1] >= n - 1:
                        spans_l[-1][1] = n + 1
                    else:
                        spans_l.append([n, n + 1, link])
                n += 1
        text = "".join(out)
        # inline images are zero-width spans "img:<src>|<alt>" (the text itself is untouched); an image that followed
        # whitespace sits after the space that was emitted for it
        for at, pend, src, alt in marks:
            pos = min(at + (1 if pend and at < len(text) and text[at] in " \n" else 0), len(text))
            spans_s.append([pos, pos, f"img:{src}|{alt}"])
        return text, spans_s, spans_l


class Shim:
    """A fake parent so Runs.walk can extract text from a run of sibling nodes."""

    def __init__(self, nodes: list) -> None:
        self.children = nodes


def rich(node, **kw) -> tuple[str, list, list]:
    r = Runs()
    r.walk(node, **kw)
    return r.result()


def label_for(ol: Tag, idx: int) -> tuple[int, str, str]:
    cls = next((c for c in ol.get("class", []) if c in LEVELS), None)
    if cls is None:
        return 0, str(idx + 1), f"{idx + 1}."
    lvl, kind, fmt = LEVELS[cls]
    n = idx + int(ol.get("start", 1)) - 1
    tok = string.ascii_lowercase[n] if kind == "alpha" and n < 26 else str(n + 1)
    return lvl, tok, fmt.format(tok)


def parse_table(t: Tag) -> dict:
    cap = t.find("caption")
    num = cap.find("span", class_="tbl-number") if cap else None
    ttl = cap.find("span", class_="tbl-title") if cap else None
    rows = []
    for tr in t.find_all("tr"):
        cells = []
        for c in tr.find_all(["td", "th"]):
            txt, sp, _ = rich(c, skip=(), skip_div_tables=False)
            cell = {"t": txt, "h": c.name == "th" or (tr.parent and tr.parent.name == "thead"),
                    "cs": int(c.get("colspan") or 1), "rs": int(c.get("rowspan") or 1)}
            im = [[a, st[4:]] for a, _, st in sp if st.startswith("img:")]
            if im:
                cell["im"] = im
            cells.append(cell)
        rows.append(cells)
    header_rows = 0
    for r in rows:
        if r and all(c["h"] for c in r):
            header_rows += 1
        else:
            break
    if header_rows == 0 and rows and not any(c["t"] for c in rows[0]):
        header_rows = 1  # FAA HTML with an empty first row where the column titles belong (flagged by QA)
    return {"number": C.norm_ws(num.get_text()) if num else "", "title": C.norm_ws(ttl.get_text()) if ttl else "",
            "rows": rows, "header_rows": header_rows}


def in_table_within(el: Tag, top: Tag) -> bool:
    """True if `el` sits inside a <table> that is itself inside `top` (a table cell of a figure printed as a table)."""
    for p in el.parents:
        if p is top or p is None:
            return False
        if p.name == "table":
            return True
    return False


def figure_images(f: Tag) -> list[Tag]:
    """A figure's own images: <img> outside any table in it. From the 12/24/2026 edition some figures are printed as
    HTML tables with seals in their cells (FIG 7−1−22/23: FAA and NOAA logos in the first row). Those are table-cell
    images, kept in the cells; they are not the figure (QA BUG-82: the FAA seal was shown full width as the figure)."""
    return [i for i in f.find_all("img") if i.get("src") and not in_table_within(i, f)]


def parse_figure(f: Tag, page_url: str) -> dict:
    num = f.find("span", class_="fig-number")
    ttl = f.find("span", class_="fig-title")
    own = figure_images(f)
    imgs = [i.get("src") for i in own]
    alt = next((i.get("alt") for i in own if i.get("alt")), "")
    return {"number": C.norm_ws(num.get_text()) if num else "", "title": C.norm_ws(ttl.get_text()) if ttl else "",
            "srcs": imgs, "alt": C.norm_ws(alt or "")}


def aside_kind(a: Tag) -> tuple[str, str]:
    bt = a.find(class_="block-title")
    lab = C.norm_ws(bt.get_text()) if bt else ""
    return (lab.rstrip("-‐–−:").strip() or "BOX"), lab   # "NOTE-" (Change 3) / "NOTE−" (U+2212, Basic 12/24/2026)


class Unit:
    """An AIM paragraph (or appendix page) or a P/CG term: ordered blocks + tables + figures."""

    def __init__(self, key: str, **meta):
        self.key = key
        self.meta = meta
        self.blocks: list[dict] = []
        self.tables: list[dict] = []
        self.figures: list[dict] = []

    def add(self, path: list[str], kind: str, node: Tag | None = None, label: str = "", level: int = 0,
            text_triplet=None, keep_empty: bool = False, **extra) -> None:
        text, styles, links = text_triplet if text_triplet else rich(node)
        if not text and not keep_empty and kind not in ("table", "figure"):
            # an image-only paragraph (e.g. the moon-phase images after FIG 10-2-2): each image becomes a figure
            for _, _, st in styles:
                if st.startswith("img:"):
                    src, _, alt = st[4:].partition("|")
                    self.figures.append({"number": "", "title": "", "srcs": [src], "alt": alt})
                    self.blocks.append({"path": ".".join(path), "label": "", "level": level, "kind": "figure", "text": "",
                                        "styles": [], "links": [], "figure_index": len(self.figures) - 1})
            return
        if text or kind in ("table", "figure") or keep_empty:
            self.blocks.append({"path": ".".join(path), "label": label, "level": level, "kind": kind,
                                "text": text, "styles": styles, "links": links, **extra})

    @staticmethod
    def pieces(container: Tag) -> list:
        """Children in source order: runs of inline/text content (lists of nodes) and structural tags (ol, ul, aside,
        table, figure, table boxes) that become their own blocks. Keeps text that follows a NOTE box after it."""
        out: list = []
        run: list = []
        for sub in container.children:
            # a wrapper div around a list/table/box (12/24/2026 edition: <div class="p"><ol>… inside a NOTE, AIM 4-4-14)
            # is structural too, or rich() would skip the list inside it and its text would be lost
            structural = isinstance(sub, Tag) and (sub.name in SKIP_IN_TEXT or
                                                   (sub.name == "div" and ("table-scroll-box" in (sub.get("class") or [])
                                                                           or sub.find(list(SKIP_IN_TEXT)) is not None)))
            if structural:
                if run:
                    out.append(run)
                    run = []
                out.append(sub)
            else:
                run.append(sub)
        if run:
            out.append(run)
        return out

    def add_container(self, container: Tag, path: list[str], kind: str, label: str, level: int, page_url: str,
                      in_box: str, keep_empty: bool = False, **extra) -> None:
        """First text run = the labelled block; later runs = unlabelled continuation blocks, in source order."""
        first = True
        pieces = self.pieces(container)
        if not pieces or not isinstance(pieces[0], list):
            pieces.insert(0, [])
        for pc in pieces:
            if isinstance(pc, list):
                trip = rich(Shim(pc))
                if first:
                    self.add(path, kind, None, label, level, text_triplet=trip, keep_empty=keep_empty, **extra)
                    first = False
                else:
                    self.add(path, "boxitem" if in_box else "cont", None, "", level, text_triplet=trip,
                             **({"box": in_box} if in_box else {}))
            else:
                self.collect(pc, path, level + (1 if kind == "box" else 0), page_url, in_box)

    def collect(self, ch: Tag, path: list[str], level: int, page_url: str, in_box: str = "") -> None:
        cls = ch.get("class") or []
        if ch.name == "ol":
            for i, li in enumerate(ch.find_all("li", recursive=False)):
                lvl, tok, lab = label_for(ch, i)
                # a numbered list inside a NOTE/EXAMPLE box is part of the box, not a citable sub-paragraph
                p = path if in_box else path + [tok]
                self.add_container(li, p, "boxitem" if in_box else "item", lab, level + 1, page_url, in_box,
                                   **({"box": in_box} if in_box else {}))
        elif ch.name == "ul":
            for li in ch.find_all("li", recursive=False):
                self.add_container(li, path, "bullet", "•", level + 1, page_url, in_box, **({"box": in_box} if in_box else {}))
        elif ch.name == "aside":
            kind, lab = aside_kind(ch)
            body = ch.find(class_="block-content") or ch
            self.add_container(body, path, "box", lab, level, page_url, kind, keep_empty=True, box=kind)
        elif ch.name == "table":
            t = parse_table(ch)
            self.tables.append(t)
            self.add(path, "table", None, "", level, text_triplet=("", [], []), table_index=len(self.tables) - 1)
        elif ch.name == "figure":
            f = parse_figure(ch, page_url)
            tables = [t for t in ch.find_all("table") if t.find_parent("table") is None]
            captioned = bool(f["srcs"] or not tables)
            if captioned:
                self.figures.append(f)
                cap = (f["number"] + " " + f["title"]).strip()
                self.add(path, "figure", None, "", level, text_triplet=(cap, [], []), figure_index=len(self.figures) - 1)
            # from the 12/24/2026 edition some figures are printed as HTML tables (FIG 5-4-12, FIG 7-3-1): keep every
            # table as a table (verbatim cells). The figure's number and title caption the first one only: FIG 7−1−22/23
            # are each split into 3 tables, and repeating the heading on every part read as 3 figures (QA BUG-82)
            for tb in tables:
                t = parse_table(tb)
                if not captioned:
                    t["number"] = t["number"] or f["number"]
                    t["title"] = t["title"] or f["title"]
                    captioned = True
                self.tables.append(t)
                self.add(path, "table", None, "", level, text_triplet=("", [], []), table_index=len(self.tables) - 1)
        elif ch.name == "div" and ("table-scroll-box" in cls or ch.find(["table", "figure", "ol", "ul", "aside"])):
            for sub in ch.children:
                if isinstance(sub, Tag):
                    self.collect(sub, path, level, page_url, in_box)
                elif isinstance(sub, NavigableString) and C.norm_ws(str(sub)):
                    self.add(path, "text", None, "", level, text_triplet=(C.norm_ws(str(sub)), [], []))
        elif ch.name == "p" and ch.find("img") and not C.norm_ws(ch.get_text()):
            for img in ch.find_all("img"):
                src = img.get("src") or ""
                if "BlankFooter" in src:
                    continue
                self.figures.append({"number": "", "title": "", "srcs": [src], "alt": C.norm_ws(img.get("alt") or "")})
                self.add(path, "figure", None, "", level, text_triplet=("", [], []), figure_index=len(self.figures) - 1)
        else:
            self.add(path, "text", ch, "", level)

    def to_json(self) -> dict:
        return {"key": self.key, **self.meta, "blocks": self.blocks, "tables": self.tables, "figures": self.figures}


def table_caption(el: Tag) -> bool:
    """The figcaption of a figure printed as a table (no image of its own; images inside its table cells don't count,
    QA BUG-82): it becomes that table's caption, and table captions are not running text."""
    if el.name != "figcaption" or el.parent is None or el.parent.name != "figure":
        return False
    return not figure_images(el.parent) and el.parent.find("table") is not None


def source_text(els: list[Tag]) -> str:
    """Independent extraction for the exact-text gate: every text node under the elements except inside
    tables, figure images (captions count) and the CSS-generated list labels (not in the HTML at all)."""
    bits = []
    for el in els:
        for s in el.find_all(string=True) if isinstance(el, Tag) else [el]:
            if type(s).__name__ in ("Comment", "Doctype"):
                continue
            if any(p.name == "table" or HIDDEN & set(p.get("class") or []) or table_caption(p) for p in s.parents):
                continue
            bits.append(str(s))
    return "".join(bits)


def parse_page(fname: str, url: str) -> list[dict]:
    soup = BeautifulSoup((C.DATA / "aim" / "raw" / fname).read_text(encoding="utf-8"), "lxml")
    inline_text.fix_html(soup)
    art = soup.find("article") or soup.find("main")
    chap_el, sect_el = art.find(class_="chapter-title"), art.find(class_="section-title")
    chap = C.norm_ws(chap_el.get_text()) if chap_el else ""
    sect = C.norm_ws(sect_el.get_text()) if sect_el else (C.norm_ws(art.find("h1").get_text()) if art.find("h1") else "")
    flat: list[Tag] = []

    def flatten(node: Tag):
        for ch in node.children:
            if not isinstance(ch, Tag):
                continue
            if ch.name == "h4" or ch.find("h4") is None:
                flat.append(ch)
            else:
                flatten(ch)
    flatten(art)
    units: list[Unit] = []
    regions: list[list[Tag]] = []
    pre: list[Tag] = []
    cur = None
    for el in flat:
        if el.name == "h4" and "paragraph-title" in (el.get("class") or []):
            pid = el.get("id") or C.norm_ws(el.get_text()).split(".")[0]
            title = re.sub(r"^" + re.escape(pid) + r"\.?\s*", "", C.norm_ws(el.get_text()))
            cur = Unit(f"AIM {pid}", para=pid, title=title, chapter=chap, section=sect, page=fname, url=url)
            units.append(cur)
            regions.append([])
        elif cur is not None:
            cur.collect(el, [], 0, url)
            regions[-1].append(el)
        elif el.name not in ("h1", "h2"):
            pre.append(el)
    if not units and fname.startswith("appendix"):
        n = re.search(r"\d+", fname).group(0)
        cur = Unit(f"AIM Appendix {n}", para=f"Appendix {n}", title=sect, chapter="Appendices", section=sect,
                   page=fname, url=url)
        for el in pre:
            cur.collect(el, [], 0, url)
        units.append(cur)
        regions.append(pre)
        pre = []
    out = []
    for u, reg in zip(units, regions):
        j = u.to_json()
        j["source_text"] = C.norm_ws(source_text(reg))
        j["preamble_text"] = ""
        out.append(j)
    if out and pre:
        out[0]["preamble_text"] = C.norm_ws(source_text(pre))
    return out


def parse_pcg(pages: list[dict]) -> list[dict]:
    terms: list[Unit] = []
    regions: list[list[Tag]] = []
    seen: Counter = Counter()
    for pg in pages:
        soup = BeautifulSoup((C.DATA / "aim" / "raw" / pg["file"]).read_text(encoding="utf-8"), "lxml")
        inline_text.fix_html(soup)
        main = soup.find("article") or soup.find("main") or soup.body
        letter = re.search(r"glossary-([a-z])\.html", pg["url"]).group(1).upper()
        flat: list[Tag] = []

        def flatten(node: Tag):
            for ch in node.children:
                if not isinstance(ch, Tag):
                    continue
                if ch.name in ("p", "ol", "ul", "aside", "table", "figure") or ch.find(class_="glossary-term-entry") is None:
                    flat.append(ch)
                else:
                    flatten(ch)
        flatten(main)
        for el in flat:
            cls = el.get("class") or []
            if el.name == "p" and "glossary-term-entry" in cls:
                dfn = el.find("dfn")
                if dfn:
                    name = C.norm_ws(dfn.get_text())
                else:
                    m = re.match(r"^(.{1,120}?)\s?[-‐‑–]\s", C.norm_ws(el.get_text()) + " ")
                    name = C.norm_ws(m.group(1)) if m else C.norm_ws(el.get_text())[:60]
                name = name.rstrip(" -‐‑–:").strip()
                seen[name] += 1
                key = f"P/CG {name}" + (f" ({seen[name]})" if seen[name] > 1 else "")
                u = Unit(key, term=name, letter=letter, url=pg["url"], anchor=el.get("id") or "")
                u.add([], "entry", el, "", 0)
                terms.append(u)
                regions.append([el])
            elif terms and el.name not in ("h1", "h2", "nav"):
                txt = C.norm_ws(el.get_text())
                if not txt and not el.find(["img", "table"]):
                    continue
                if el.name == "p" and "glossary-cross-reference" in cls:
                    terms[-1].add([], "see", el, "", 1)
                else:
                    terms[-1].collect(el, [], 1, pg["url"])
                regions[-1].append(el)
    out = []
    for u, reg in zip(terms, regions):
        j = u.to_json()
        j["source_text"] = C.norm_ws(source_text(reg))
        out.append(j)
    return out


def source_tables(pages: list[dict]) -> int:
    """Top-level <table> elements in the content area of the given raw pages."""
    n = 0
    for pg in pages:
        soup = BeautifulSoup((C.DATA / "aim" / "raw" / pg["file"]).read_text(encoding="utf-8"), "lxml")
        inline_text.fix_html(soup)
        root = soup.find("article") or soup.find("main") or soup.body
        n += sum(1 for t in root.find_all("table") if t.find_parent("table") is None)
    return n


def main() -> None:
    src = C.read_json(C.DATA / "sources.json")["aim"]
    paras = []
    for pg in src["aim_pages"]:
        paras.extend(parse_page(pg["file"], pg["url"]))
    pcg = parse_pcg(src["pcg_pages"])
    C.write_json(C.DATA / "parsed" / "aim.json", paras)
    C.write_json(C.DATA / "parsed" / "pcg.json", pcg)
    pids = {p["para"] for p in paras}
    links = Counter()
    for p in paras:
        for b in p["blocks"]:
            for s, e, href in b["links"]:
                anchor = href.split("#")[-1] if "#" in href else ""
                ak = C.aim_anchor_key(href)
                links["aim_para_ok" if ak and ak[4:] in pids else ("aim_para_missing" if ak else "other")] += 1
    blocks = [b for p in paras for b in p["blocks"]]
    tables = [t for p in paras for t in p["tables"]]
    m = {"paragraphs": len(paras), "duplicate_ids": [k for k, v in Counter(p["key"] for p in paras).items() if v > 1],
         "blocks": len(blocks), "block_kinds": dict(Counter(b["kind"] for b in blocks)),
         "tables": len(tables), "tables_blank_header": sorted(t["number"] or "?" for t in tables
                                                              if t["rows"] and not any(c["t"] for c in t["rows"][0])),
         "figures": sum(len(p["figures"]) for p in paras), "links": dict(links),
         "pcg_terms": len(pcg), "pcg_duplicates": [t["key"] for t in pcg if re.search(r" \(\d+\)$", t["key"])],
         "preamble_chars": sum(len(p.get("preamble_text", "")) for p in paras),
         # completeness (QA G4): every top-level <table> of the source pages is a parsed table. Table text is excluded
         # from source_text, so a table the parser never reached would otherwise vanish without failing any gate.
         "tables_in_source": source_tables(src["aim_pages"]), "pcg_tables": sum(len(t["tables"]) for t in pcg),
         "pcg_tables_in_source": source_tables(src["pcg_pages"])}
    C.write_json(C.REPORTS / "aim_metrics.json", m)
    print(m)


if __name__ == "__main__":
    main()
