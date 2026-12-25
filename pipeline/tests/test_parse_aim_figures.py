"""QA BUG-82: a figure printed as HTML tables (FIG 7−1−22/23, AIM Basic 12/24/2026) with seals in its table cells.

Only images outside the figure's tables are the figure's own images. Cell images stay in the cells. The figure's
number and title caption the first table only, and the figcaption is then a table caption (not running text), so the
exact-text gate still compares like with like.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import parse_aim as A  # noqa: E402

# trimmed from chap7_section_1.html (AIM Basic 12/24/2026), same element structure
SPLIT_FIGURE = """<article><h4 class="paragraph-title" id="7-1-28">7-1-28. Key to Aerodrome Forecast (TAF)</h4>
<figure class="fig"><figcaption><span class="fig-number">FIG 7−1−22</span><span class="fig-title">Key to Aerodrome
Forecast (TAF) and Aviation Routine Weather Report (METAR) (Front)</span></figcaption>
<div class="div"><table class="table cals-rules"><tbody class="tbody"><tr class="row">
<td><p class="p"><img alt="Federal Aviation Administration seal" src="./images/aim0701_Shape0.png"/></p></td>
<td><p class="p"><strong class="ph b">Key to Aerodrome Forecast (TAF)</strong></p></td>
<td><p class="p"><img alt="National Oceanic and Atmospheric Administration seal" src="./images/aim0701_Shape1.png"/></p></td>
</tr></tbody></table><table class="table cals-rules"><tbody class="tbody"><tr class="row">
<td><p class="p"><strong class="ph b">TAF</strong></p></td><td><p class="p">KPIT 091730Z 0918/1024 15005KT</p></td>
</tr></tbody></table><table class="table"><thead class="thead"><tr class="row"><th><p class="p">Forecast</p></th>
<th><p class="p">Explanation</p></th><th><p class="p">Report</p></th></tr></thead><tbody class="tbody"><tr class="row">
<td><p class="p">TAF</p></td><td><p class="p">Message type</p></td><td><p class="p">METAR</p></td></tr></tbody></table></div>
</figure></article>"""

PLAIN_FIGURE = """<article><figure class="fig"><figcaption><span class="fig-number">FIG 2−3−1</span>
<span class="fig-title">Runway Markings</span></figcaption><img alt="Runway markings" src="./images/aim0203_fig1.png"/>
</figure></article>"""

MIXED_FIGURE = """<article><figure class="fig"><figcaption><span class="fig-number">FIG 9−9−9</span>
<span class="fig-title">Mixed</span></figcaption><img alt="the figure" src="./images/own.png"/>
<table class="table"><tbody><tr><td><img alt="seal" src="./images/seal.png"/></td><td>cell text</td></tr></tbody></table>
</figure></article>"""


def figure(html: str):
    return BeautifulSoup(html, "lxml").find("figure")


class SplitFigureTests(unittest.TestCase):
    def setUp(self):
        self.fig = figure(SPLIT_FIGURE)
        self.u = A.Unit("AIM 7-1-28")
        self.u.collect(self.fig, [], 0, "https://example.invalid/chap7_section_1.html")

    def test_cell_images_are_not_figure_images(self):
        self.assertEqual(A.figure_images(self.fig), [])
        self.assertEqual(A.parse_figure(self.fig, "")["srcs"], [])
        self.assertEqual(A.parse_figure(self.fig, "")["alt"], "")

    def test_no_figure_row_only_tables(self):
        self.assertEqual(self.u.figures, [])
        self.assertEqual([b["kind"] for b in self.u.blocks], ["table", "table", "table"])
        self.assertEqual(len(self.u.tables), 3)

    def test_caption_on_first_table_only(self):
        nums = [(t["number"], t["title"][:25]) for t in self.u.tables]
        self.assertEqual(nums, [("FIG 7−1−22", "Key to Aerodrome Forecast"), ("", ""), ("", "")])

    def test_seals_stay_in_their_cells(self):
        first_row = self.u.tables[0]["rows"][0]
        self.assertEqual([c["im"][0][1].split("|")[0] for c in first_row if "im" in c],
                         ["./images/aim0701_Shape0.png", "./images/aim0701_Shape1.png"])

    def test_figcaption_is_a_table_caption_not_running_text(self):
        self.assertTrue(A.table_caption(self.fig.find("figcaption")))
        self.assertNotIn("FIG", A.source_text([self.fig]))
        # the exact-text gate: blocks contribute no text, and neither does the source
        self.assertEqual(A.C.norm_ws(A.source_text([self.fig])), "".join(b["text"] for b in self.u.blocks))


class FigureWithOwnImageTests(unittest.TestCase):
    def test_plain_figure_unchanged(self):
        fig = figure(PLAIN_FIGURE)
        u = A.Unit("AIM 2-3-1")
        u.collect(fig, [], 0, "")
        self.assertEqual([f["srcs"] for f in u.figures], [["./images/aim0203_fig1.png"]])
        self.assertEqual([b["kind"] for b in u.blocks], ["figure"])
        self.assertEqual(u.blocks[0]["text"], "FIG 2−3−1 Runway Markings")
        self.assertFalse(A.table_caption(fig.find("figcaption")))

    def test_mixed_figure_counts_only_its_own_image(self):
        fig = figure(MIXED_FIGURE)
        u = A.Unit("AIM 9-9-9")
        u.collect(fig, [], 0, "")
        self.assertEqual([f["srcs"] for f in u.figures], [["./images/own.png"]])
        self.assertEqual(u.figures[0]["alt"], "the figure")
        # the figure row carries the caption, so the table isn't captioned a second time
        self.assertEqual([b["kind"] for b in u.blocks], ["figure", "table"])
        self.assertEqual((u.tables[0]["number"], u.tables[0]["title"]), ("", ""))
        self.assertFalse(A.table_caption(fig.find("figcaption")))


if __name__ == "__main__":
    unittest.main()
