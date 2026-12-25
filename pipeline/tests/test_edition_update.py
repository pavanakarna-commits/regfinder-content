"""First over-the-air AIM edition (Basic 12/24/2026): anchors, table patches, FR window, publish guards."""
from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import common as C  # noqa: E402
import fetch_sources as F  # noqa: E402
import patches as P  # noqa: E402
import publish as PB  # noqa: E402


def cell(t: str, h: bool = False, cs: int = 1) -> dict:
    return {"t": t, "h": h, "cs": cs, "rs": 1}


class AnchorTests(unittest.TestCase):
    def test_both_anchor_styles(self):
        k = C.aim_anchor_key
        self.assertEqual(k("chap4_section_6.html#4-6-9"), "AIM 4-6-9")
        self.assertEqual(k("chap3_section_4.html#c_general_3_4_1"), "AIM 3-4-1")
        self.assertEqual(k("chap4_section_6.html#c_contingency_actions_weather_encounters_and_aircraft_sys_4_6_9__"
                           "c_contingency_actions_weather_encounters_and_aircraft_sys_4_6_9-tbl_1"), "AIM 4-6-9")
        self.assertEqual(k("chap2_section_3.html#c_airport_signs_2_3_7__c_airport_signs-fig_1"), "AIM 2-3-7")
        self.assertEqual(k("#c_general_1_2_1"), "AIM 1-2-1")
        self.assertEqual(k("chap4_section_6.html#c_non_rvsm_aircraft_requesting_climb_to_and_descent_from__4_6_11"), "AIM 4-6-11")
        self.assertEqual(k("chap5_section_4.html#c_procedure_turn_and_hold_in_lieu_of_procedure_turn_5_4_9__fig_fqy_jjg_nkc"), "AIM 5-4-9")

    def test_rejects_other_anchors_and_page_mismatch(self):
        k = C.aim_anchor_key
        self.assertIsNone(k("chap3_section_4.html#chap3_section_4"))
        self.assertIsNone(k("./appendix_4.html"))
        self.assertIsNone(k("chap3_section_1.html#c_general_3_4_1"))  # page says 3-1, anchor says 3-4


class PatchTests(unittest.TestCase):
    def setUp(self):
        self.saved = copy.deepcopy(P.PATCHES)
        P.PATCHES["tables"] = [
            {"key": "AIM 9-9-9", "title": "Fill", "pdf_number": "TBL 9-9-1", "pdf_page_index": 1, "pdf_page_label": "9-9-1",
             "header_rows": 1, "rows": [["A", "B"]]},
            {"key": "AIM 9-9-9", "title": "Mark", "pdf_number": "TBL 9-9-2", "pdf_page_index": 1, "pdf_page_label": "9-9-1",
             "header_rows": 1, "rows": [["A", "B"]]},
            {"key": "AIM 9-9-9", "title": "Drop", "pdf_number": "TBL 9-9-3", "pdf_page_index": 1, "pdf_page_label": "9-9-1",
             "header_rows": 0, "rows": [], "drop_blank_rows": [0]},
        ]

    def tearDown(self):
        P.PATCHES.clear()
        P.PATCHES.update(self.saved)

    def test_filled_cells_credit_the_pdf(self):
        t, hs, note = P.apply({"title": "Fill", "rows": [[cell(""), cell("")], [cell("1"), cell("2")]]}, "AIM 9-9-9")
        self.assertEqual(hs, "pdf")
        self.assertEqual(json.loads(note)["cells_filled"], 2)
        self.assertEqual([c["t"] for c in t["rows"][0]], ["A", "B"])
        self.assertTrue(all(c["h"] for c in t["rows"][0]))

    def test_marking_header_rows_keeps_html_source(self):
        t, hs, note = P.apply({"title": "Mark", "rows": [[cell("A"), cell("B")], [cell("1"), cell("2")]]}, "AIM 9-9-9")
        self.assertEqual(hs, "html")
        self.assertEqual(json.loads(note)["cells_filled"], 0)
        self.assertEqual(t["header_rows"], 1)
        self.assertTrue(all(c["h"] for c in t["rows"][0]))

    def test_dropping_a_spacer_row_keeps_html_source(self):
        t, hs, _ = P.apply({"title": "Drop", "rows": [[cell(""), cell("")], [cell("x", cs=2)]]}, "AIM 9-9-9")
        self.assertEqual(hs, "html")
        self.assertEqual(t["header_rows"], 0)
        self.assertEqual(len(t["rows"]), 1)

    def test_never_overwrites_source_text(self):
        with self.assertRaises(SystemExit):
            P.apply({"title": "Mark", "rows": [[cell("A"), cell("Other")]]}, "AIM 9-9-9")


class CommittedPatchFileTests(unittest.TestCase):
    def test_edition_and_pdf_recorded(self):
        p = json.loads((C.PIPE / "table_patches.json").read_text())
        self.assertEqual(p["edition"], {"aim_effective": "12/24/2026", "aim_change": "Basic"})
        self.assertRegex(p["pdf"]["sha256"], r"^[0-9a-f]{64}$")
        self.assertTrue(p["pdf"]["url"].startswith("https://www.faa.gov/"))
        self.assertTrue(P.edition_matches({"effective": "12/24/2026", "change": "Basic"}))
        self.assertFalse(P.edition_matches({"effective": "7/9/2026", "change": "3"}))
        keys = [(t["key"], t["pdf_number"]) for t in p["tables"]]
        self.assertIn(("AIM 2-1-8", "TBL 2-1-1"), keys)
        self.assertIn(("AIM 2-1-8", "TBL 2-1-2"), keys)
        four69 = next(t for t in p["tables"] if t["key"] == "AIM 4-6-9")
        self.assertEqual((four69["header_rows"], four69["rows"], four69["drop_blank_rows"]), (0, [], [0]))


class FederalRegisterWindowTests(unittest.TestCase):
    def test_window_starts_the_day_after_the_ecfr_date(self):
        self.assertEqual(F.fr_window_start("2026-12-22", "2026-12-25"), "2026-12-23")
        self.assertEqual(F.fr_window_start(None, "2026-12-25"), "2026-12-25")
        self.assertEqual(F.fr_window_start("2026-12-24", "2026-12-25"), "2026-12-25")
        self.assertEqual(F.fr_window_start("2026-12-30", "2026-12-25"), "2026-12-25")


class PublishGuardTests(unittest.TestCase):
    NOW = 1798102800  # 2026-12-24T09:00:00Z

    def manifest(self, version=19, at="2026-12-24T09:01:00Z", pathways=None):
        floor = json.loads((C.PIPE / "prod_floor.json").read_text())
        ids = floor["pathways"] if pathways is None else pathways
        return {"pack_version": version, "calendar": [{"edition": "AIM Basic", "activates_at": at, "installed": True}],
                "pathways": {"count": len(ids), "versions": {i: 1 for i in ids}}}

    def test_new_edition_waits_for_its_activation_instant(self):
        m = self.manifest()
        self.assertTrue(any("activates at" in p for p in PB.publish_problems(m, {}, "prod", self.NOW)))
        self.assertEqual(PB.publish_problems(m, {}, "prod", self.NOW + 60), [])

    def test_prod_floor(self):
        late = self.NOW + 3600
        self.assertTrue(any("prod floor" in p for p in PB.publish_problems(self.manifest(version=18), {}, "prod", late)))
        self.assertEqual(PB.publish_problems(self.manifest(version=19), {}, "prod", late), [])
        self.assertTrue(any("pathways missing" in p for p in PB.publish_problems(self.manifest(pathways=[]), {}, "prod", late)))
        self.assertEqual(PB.publish_problems(self.manifest(version=17, pathways=[]), {}, "dev", late), [])

    def test_pack_version_must_increase(self):
        prev = {"current": {"pack_version": 19}}
        self.assertTrue(any("not above" in p for p in PB.publish_problems(self.manifest(19), prev, "prod", self.NOW + 3600)))

    def test_key_map_must_start_at_the_current_prod_pack(self):
        """BUG-95: pack 20 diffed against 18 must not go out after 19 was published (devices on 19 would get 18's map)."""
        late = self.NOW + 3600
        m = {**self.manifest(20), "key_map": {"format": 1, "baseline": 18, "steps": [{"from": 18, "to": 20, "map": {}}]}}
        self.assertEqual(PB.publish_problems(m, {"current": {"pack_version": 18}}, "prod", late), [])
        self.assertTrue(any("key_map was computed against pack 18" in p
                            for p in PB.publish_problems(m, {"current": {"pack_version": 19}}, "prod", late)))
        self.assertEqual(PB.publish_problems(m, {"current": {"pack_version": 19}}, "dev", late), [])
        # packs from before the key map (no field) are not blocked by it
        self.assertEqual(PB.publish_problems(self.manifest(20), {"current": {"pack_version": 19}}, "prod", late), [])


if __name__ == "__main__":
    unittest.main()
