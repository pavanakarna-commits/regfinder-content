"""Meaning that the source carries only in inline markup, made part of the text before anything is parsed.

The parsers build plain text by dropping tags. Three tags change what the text says, so dropping them changed numbers:

  mixed fraction   1<sup>1</sup>⁄<sub>4</sub>   was "11⁄4"     -> "1 1/4"  (a space after the whole number; U+2044 -> "/",
                                                                as eCFR's own <FR>1/2</FR> and the AIM print fractions)
  superscript      123.400<sup>1</sup>          was "123.4001" -> "123.400¹" (Unicode superscript digits: a footnote mark or an
                   10<E T="51">−5</E>           was "10−5"     -> "10⁻⁵"    exponent can't read as digits of the value)
  line break       based on<br/>number of       was "based onnumber of" -> a space

Everything else stays: ordinals ("53<sup>rd</sup>" -> "53rd"), subscripts ("V<sub>so</sub>" -> "Vso", "SO<sub>2</sub>" -> "SO2").
Lowered text that isn't a fraction's denominator is styled italic, not "sub": RegFinder 1.0.0 builds 1 to 6 can crash on a
"sub" style outside a pathway highlight (old_apps.py says when this can go).
Works on the parsed tree (lxml for eCFR and Federal Register XML, BeautifulSoup for the AIM and P/CG), so body text,
tables, captions, headings, notes and definitions all get it. pipeline/fidelity.py checks the result against the raw
source without using this module.
"""
from __future__ import annotations

import re

SUPERSCRIPT = str.maketrans("0123456789+-\u2212\u2013", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁻")
MARK_RE = re.compile(r"[\s\d,+\-\u2212\u2013]*\d[\s\d,]*")  # a superscript of digits only: footnote mark(s) or an exponent
SLASH = "/\u2044"
# GPO <E T="…"> typeface codes that are superscripts and subscripts (51/52 roman, 53/54 italic); others are plain emphasis
E_SUP, E_SUB = {"51", "53"}, {"52", "54"}
XML_BLOCKS = {"P", "FP", "HD1", "HD2", "HD3", "HED", "HEAD", "PSPACE", "TD", "TH", "TR", "TABLE", "CAPTION", "NOTE", "EXTRACT",
              "CITA", "FTNT", "BR", "DIV", "ENT", "ROW", "LI", "P2", "AMDPAR"}
HTML_BLOCKS = {"p", "div", "li", "br", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "td", "th", "table", "caption", "dt", "dd",
               "blockquote", "pre", "ol", "ul", "aside", "figure", "figcaption", "section", "article"}


class Slot:
    """One text node: `kind` is "sup", "sub", "frac" (GPO <FR>) or "" for ordinary text; None text = a block boundary.
    `mark` runs when a superscript became characters, or when lowered text isn't a denominator."""

    __slots__ = ("text", "kind", "put", "mark", "new", "denominator")

    def __init__(self, text, kind="", put=None, mark=None):
        self.text, self.kind, self.put, self.mark, self.new = text, kind, put, mark, text
        self.denominator = False


def resolve(slots: list[Slot]) -> None:
    """Sets `new` on every slot whose text must change, in document order."""
    live = [s for s in slots if s.text is None or s.text != ""]
    for i, s in enumerate(live):
        if s.kind not in ("sup", "frac") or not s.text or not s.text.strip():
            continue
        if s.kind == "frac" or _fraction(live, i):
            prev = live[i - 1] if i else None
            if prev is not None and prev.new and prev.new[-1].isdecimal() and not s.text[0].isspace():
                prev.new += " "
            for d in live[i + 1:i + 3]:
                if d.text is None or d.kind == "sub":
                    d.denominator = d.text is not None
                    break
            if s.kind == "sup":
                s.new = s.new.replace("\u2044", "/")
                j = i + 1  # the slash's own slot, if it isn't in the superscript
                if j < len(live) and live[j].text and live[j].text.lstrip()[:1] == "\u2044":
                    live[j].new = live[j].new.replace("\u2044", "/", 1)
        elif MARK_RE.fullmatch(s.text):
            s.new = s.text.translate(SUPERSCRIPT)
            if s.mark:
                s.mark()  # the characters are superscripts now; superscript styling on top would shrink them twice
    for s in live:
        if s.kind == "sub" and s.mark and s.text.strip() and not s.denominator:
            s.mark()


def _fraction(live: list[Slot], i: int) -> bool:
    """Is superscript slot i a numerator? "<sup>5</sup>/<sub>8</sub>", "<sup>5/</sup><sub>8</sub>", "<sup>1</sup>/4"."""
    core = live[i].text.strip()
    nxt = live[i + 1] if i + 1 < len(live) else None
    if nxt is None or nxt.text is None:
        return False
    if core[-1] in SLASH:
        return core[:-1].strip().isdecimal() and nxt.text.lstrip()[:1].isdecimal()
    if not core.isdecimal() or nxt.kind or nxt.text.lstrip()[:1] not in tuple(SLASH):
        return False
    rest = nxt.text.lstrip()[1:].lstrip()
    if rest:
        return rest[0].isdecimal()
    after = live[i + 2] if i + 2 < len(live) else None
    return after is not None and after.text is not None and after.kind == "sub" and after.text.lstrip()[:1].isdecimal()


def fix_xml(root) -> None:
    """eCFR / Federal Register XML (lxml), in place. Superscript marks become a neutral <X> element, lowered text <I>."""
    slots: list[Slot] = []

    def kind_of(el) -> str:
        tag = el.tag.upper()
        if tag in ("SUP", "SU") or (tag == "E" and el.get("T") in E_SUP):
            return "sup"
        if tag == "SUB" or (tag == "E" and el.get("T") in E_SUB):
            return "sub"
        return "frac" if tag in ("FR", "FRAC") else ""

    def rec(el, kind: str) -> None:
        if not isinstance(el.tag, str):
            return
        k = kind_of(el) or kind
        block = el.tag.upper() in XML_BLOCKS
        if block:
            slots.append(Slot(None))
        if el.tag.lower() == "br":
            el.tail = " " + (el.tail or "")  # a line break is white space
        slots.append(Slot(el.text or "", k, lambda t, e=el: setattr(e, "text", t),
                          (lambda e=el: setattr(e, "tag", "X")) if k == "sup" else
                          (lambda e=el: setattr(e, "tag", "I")) if kind_of(el) == "sub" else None))
        for ch in el:
            rec(ch, k)
            slots.append(Slot(ch.tail or "", k, lambda t, e=ch: setattr(e, "tail", t)))
        if block:
            slots.append(Slot(None))

    rec(root, "")
    resolve(slots)
    for s in slots:
        if s.text is not None and s.new != s.text:
            s.put(s.new)


def fix_html(soup) -> None:
    """AIM / P/CG HTML (BeautifulSoup), in place. Superscript marks lose their <sup>, lowered text becomes <em>."""
    from bs4 import NavigableString, Tag
    slots: list[Slot] = []
    unwrap: list = []

    def rec(el, kind: str, sup) -> None:
        for ch in list(el.children):
            if isinstance(ch, Tag):
                k = ch.name if ch.name in ("sup", "sub") else kind
                block = ch.name in HTML_BLOCKS
                if block:
                    slots.append(Slot(None))
                rec(ch, k, ch if ch.name == "sup" else sup)
                if block:
                    slots.append(Slot(None))
            elif type(ch) is NavigableString:
                slots.append(Slot(str(ch), kind, lambda t, n=ch: n.replace_with(NavigableString(t)),
                                  (lambda e=sup: unwrap.append(e)) if kind == "sup" else
                                  (lambda e=el: setattr(e, "name", "em")) if el.name == "sub" else None))

    rec(soup, "", None)
    resolve(slots)
    for s in slots:
        if s.text is not None and s.new != s.text:
            s.put(s.new)
    for e in {id(e): e for e in unwrap}.values():
        e.unwrap()
