"""G13: the range arithmetic of RegFinder 1.0.0 builds 1 to 6."""
from __future__ import annotations

import json
import sqlite3
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import old_apps as O  # noqa: E402

TEXT = "(a) Fly at VS or VH now"
SUB = [[12, 13, "sub"], [18, 19, "sub"]]


def pack(styles: list, spans: list[tuple[int, int]]) -> sqlite3.Connection:
    con = sqlite3.connect(":memory:")
    con.executescript("CREATE TABLE node(id, key); CREATE TABLE block(id, node_id, path, label_len, text, styles);"
                      "CREATE TABLE pathway_span(block_id, pathway_id, node_id, cell_row, start, \"end\");"
                      "INSERT INTO node VALUES(1, '14 CFR 61.1');")
    con.execute("INSERT INTO block VALUES(1, 1, '(a)', 3, ?, ?)", (TEXT, json.dumps(styles)))
    con.executemany("INSERT INTO pathway_span VALUES(1, 'P1', 'A', NULL, ?, ?)", spans)
    return con


class OldApps(unittest.TestCase):
    def test_mark_outside_a_highlight_fails(self):
        r = O.check(pack(SUB, [(4, 10)]))
        self.assertFalse(r["pass"])
        self.assertEqual([(f["key"], f["path"]) for f in r["findings"]], [("14 CFR 61.1", "(a)")])

    def test_italic_or_no_highlight_passes(self):
        self.assertTrue(O.check(pack([[a, b, "i"] for a, b, _ in SUB], [(4, 10)]))["pass"])
        self.assertEqual(O.check(pack(SUB, []))["findings"], [])

    def test_lowered_text_that_is_no_denominator_fails(self):
        self.assertEqual(len(O.check(pack(SUB, []))["lowered_not_a_fraction"]), 2)

    def test_mark_in_the_paragraph_label_fails_without_highlights(self):
        self.assertEqual(O.check(pack([[1, 2, "sup"]], []))["findings"][0]["first"]["offset"], 4)

    def test_arithmetic(self):
        self.assertEqual(O.pieces(23, 4, [(6, 9), (12, 14)]), [(4, 6), (6, 9), (9, 12), (12, 14), (14, 23)])
        self.assertFalse(O.reversed_range([9, 10, "sup"], 4, 9))   # touching the piece: an empty range, no crash
        self.assertTrue(O.reversed_range([10, 11, "sup"], 4, 9))
        self.assertFalse(O.reversed_range([3, 4, "sup"], 4, 9))
        self.assertTrue(O.reversed_range([2, 3, "sup"], 4, 9))


if __name__ == "__main__":
    unittest.main()
