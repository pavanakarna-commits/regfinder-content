"""Numbers that the source writes with markup: inline_text (the fix) and fidelity (the independent gate)."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from bs4 import BeautifulSoup  # noqa: E402
from lxml import etree  # noqa: E402

import common as C  # noqa: E402
import fidelity as F  # noqa: E402
import inline_text as T  # noqa: E402
import parse_aim as A  # noqa: E402
import parse_ecfr as E  # noqa: E402


def xml(s: str) -> str:
    el = etree.fromstring(f"<P>{s}</P>")
    T.fix_xml(el)
    return E.plain(el)


def html(s: str) -> str:
    soup = BeautifulSoup(f"<div><p>{s}</p></div>", "lxml")
    T.fix_html(soup)
    return A.rich(soup.find("div"))[0]


def checker(s: str, is_xml: bool) -> str:
    f = F.Source(lambda tag, a, cls: "u" if tag == "p" else None, xml=is_xml)
    f.feed(f"<p>{s}</p>")
    f.close()
    return " ".join(f.text()[0][1].split())


CASES_XML = [  # as printed in eCFR
    ("1<sup>1</sup>&#x2044;<sub>4</sub>", "1 1/4"),                       # 91.175(h)
    ("<sup>5</sup>&#x2044;<sub>8</sub> ", "5/8"),
    ("(i) 1\n<FR>1/2</FR> years", "(i) 1 1/2 years"),                    # 141
    ("&#xB1;7<FR>1/2</FR> percent", "±7 1/2 percent"),
    ("equal to 10<E T=\"51\">&#x2212;5</E> per flight hour", "equal to 10⁻⁵ per flight hour"),  # 91.227
    ("(dBW/m<sup>2</sup>/MHz)", "(dBW/m²/MHz)"),                          # 91.220: not a fraction
    ("45,000 <sup>1</sup>", "45,000 ¹"),
    ("0.8%<sup>3</sup>", "0.8%³"),
    ("systems). <sup>3 18</sup>", "systems). ³ ¹⁸"),
    ("pounds. <SU>1</SU> (0.60 factor.)", "pounds. ¹ (0.60 factor.)"),
    ("based on<br/>number of", "based on number of"),
    ("500 feet below.<br/>1,000 feet", "500 feet below. 1,000 feet"),
    ("V<sub>so</sub> and N<sub>1</sub>, V<I>S </I>is", "Vso and N1, VS is"),
]
CASES_HTML = [  # as printed in the AIM
    ("MSL: 1<sup>1</sup>/<sub>2</sub> minutes", "MSL: 1 1/2 minutes"),    # 5-3-8
    ("1 <sup>1</sup>/<sub>4</sub>", "1 1/4"),
    ("0, <sup>5/</sup><sub>16</sub>, 1", "0, 5/16, 1"),
    ("e.g.,<sup> 1</sup>/<sub>16</sub>, ", "e.g., 1/16,"),
    ("to<sup>2</sup>/<sub>3.</sub>", "to2/3."),                          # the source has no space here
    ("123.400<sup>1</sup>", "123.400¹"),                                 # 4-1-11
    ("3407/10615<sup>3</sup> 3407", "3407/10615³ 3407"),
    ("the 53<sup>rd</sup> WRS", "the 53rd WRS"),
    ("SO<sub>2</sub> gas", "SO2 gas"),
    ("LAX<sup>5<br>1</sup> Departure", "LAX⁵\n¹ Departure"),
]


class Fix(unittest.TestCase):
    def test_ecfr(self):
        for s, want in CASES_XML:
            self.assertEqual(xml(s), want, s)

    def test_aim(self):
        for s, want in CASES_HTML:
            self.assertEqual(html(s), want, s)

    def test_marks_lose_superscript_styling_and_fractions_keep_it(self):
        el = etree.fromstring("<P>45,000<sup>1</sup> or 1<sup>1</sup>&#x2044;<sub>4</sub> V<E T='52'>S</E></P>")
        T.fix_xml(el)
        self.assertEqual(E.inline_markup(el), "45,000¹ or 1 <sup>1</sup>/<sub>4</sub> V<i>S</i>")

    def test_only_denominators_stay_sub(self):
        el = etree.fromstring("<P>V<sub>so</sub> <sup>5/</sup><sub>8</sub> N<sub>1</sub>/<sub>2</sub></P>")
        T.fix_xml(el)
        self.assertEqual(E.inline_markup(el), "V<i>so</i> <sup>5/</sup><sub>8</sub> N<i>1</i>/<i>2</i>")
        soup = BeautifulSoup("<div><p>V<sub>REF</sub> 1<sup>1</sup>/<sub>2</sub></p></div>", "lxml")
        T.fix_html(soup)
        self.assertEqual(A.rich(soup.find("div"))[:2], ("VREF 1 1/2", [[1, 4, "i"], [7, 8, "sup"], [9, 10, "sub"]]))


class Gate(unittest.TestCase):
    def test_checker_agrees_without_sharing_code(self):
        for cases, is_xml in ((CASES_XML, True), (CASES_HTML, False)):
            for s, want in cases:
                self.assertEqual(checker(s, is_xml), " ".join(want.split()), s)

    def test_old_faults_are_differences(self):
        for s, old in (("1<sup>1</sup>&#x2044;<sub>4</sub>", "11⁄4"), ("123.400<sup>1</sup>", "123.4001"),
                       ("10<E T=\"51\">&#x2212;5</E>", "10−5"), ("below.<br/>1,000", "below.1,000"),
                       ("0.8%<sup>3</sup>", "0.8%3"), ("1%<sup>3</sup>", "1%3"), ("0.2% <sup>2</sup>", "0.2% 2")):
            src = checker(s, True)
            self.assertNotEqual(src.split(), old.split(), s)
            if "<br/>" not in s:  # a mark after a digit, a percent sign or a space is a number difference too
                self.assertNotEqual(F.NUMBER.findall(src), F.NUMBER.findall(old), s)

    def test_diff_names_the_number(self):
        self.assertEqual(F.diffs(["6,000", "1", "1/4"], ["6,000", "11/4"])[0],
                         {"source": ["1", "1/4"], "pack": ["11/4"], "after": "6,000"})


def unknown(s: str, is_xml: bool = True) -> list[str]:
    f = F.Source(lambda tag, a, cls: "u" if tag == "p" else None, xml=is_xml)
    f.feed(f"<p>{s}</p>")
    f.close()
    return f.unknown_markup()


class UnknownMarkup(unittest.TestCase):
    def test_unknown_raised_or_lowered_text_and_codes_fail(self):
        for cases, is_xml in ((CASES_XML, True), (CASES_HTML, False)):
            for s, _ in cases:
                self.assertEqual(unknown(s, is_xml), [], s)
        for s in ("x<sup>a</sup>", "10<sup>2.5</sup>", "note <sup>(1)</sup>", "x<sup>th</sup>", "10<sub>5</sub>",
                  "x<sub>\u22121</sub>", "10<E T=\"55\">5</E>", "10<E>5</E>", "10<SUPER>5</SUPER>", "10<sup>5<sub>2</sub></sup>"):
            self.assertTrue(unknown(s), s)
        for s in ("10<span style=\"vertical-align: super\">5</span>", "10<span class=\"ph superscript\">5</span>", "10<math>5</math>"):
            self.assertTrue(unknown(s, False), s)


class TablePositions(unittest.TestCase):
    RAW = ("<p><table><tr><th rowspan='2'>Class</th><th colspan='2'>Minimum</th></tr><tr><th>Day</th><th>Night</th></tr>"
           "<tr><td>G</td><td>1<sup>1</sup>/<sub>4</sub></td><td>3</td></tr></table></p>")

    def test_moved_or_resized_cells_fail(self):
        f = F.Source(lambda tag, a, cls: "u" if tag == "p" else None)
        f.feed(self.RAW)
        f.close()
        src = f.table_grids()
        rows = [[(1, 2, "Class"), (2, 1, "Minimum")], [(1, 1, "Day"), (1, 1, "Night")], [(1, 1, "G"), (1, 1, "1 1/4"), (1, 1, "3")]]
        self.assertEqual(F.table_diffs(src, {"u": [F.grid(rows)]}), ([], 7))
        self.assertIn((1, 1, 1, 1, "Day"), F.grid(rows))  # column 1: "Class" covers column 0
        swapped = rows[:2] + [[rows[2][0], rows[2][2], rows[2][1]]]
        other_row = [rows[0], rows[1] + rows[2][:1], rows[2][1:]]       # same words in the same order
        narrow = [[(1, 2, "Class"), (1, 1, "Minimum")]] + rows[1:]
        short = [[(1, 1, "Class"), (2, 1, "Minimum")]] + rows[1:]
        for bad in (swapped, other_row, narrow, short):
            self.assertTrue(F.table_diffs(src, {"u": [F.grid(bad)]})[0], bad)
        self.assertTrue(F.table_diffs(src, {})[0])
        blank = [("u", F.grid([[(2, 1, "")], [(1, 1, "a"), (1, 1, "b")]]))]
        pack = {"u": [F.grid([[(1, 1, "a"), (1, 1, "b")]])]}
        self.assertTrue(F.table_diffs(blank, pack)[0])                       # a lost row, unless a reviewed patch lists it
        self.assertFalse(F.table_diffs(blank, pack, {"u": [0]})[0])
        self.assertEqual(F.drop_blank(blank[0][1], [1]), blank[0][1])        # a row with text is never dropped


class ExactTextFold(unittest.TestCase):
    def test_strip_ws_folds_what_the_fix_writes(self):
        self.assertEqual(C.strip_ws("10⁻⁵ 1 1/4"), C.strip_ws("10−511⁄4"))


if __name__ == "__main__":
    unittest.main()
