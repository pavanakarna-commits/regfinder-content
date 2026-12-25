"""BUG-95 gate (pipeline/saved_keys.py): what builds 1.0.0 (1)-(5) do with saved items, compared with the key map."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import saved_keys as S  # noqa: E402
from test_keymap import PCG_COMMON, SEC, make_db, para  # noqa: E402


class GateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def run_findings(self, old, new, key_map):
        return S.findings(make_db(self.d / "o.sqlite", old), make_db(self.d / "n.sqlite", new), key_map)

    def test_rewrite_that_agrees_with_the_map_is_fine(self):
        old = PCG_COMMON + [("PCG", "P/CG BACK‐TAXI", "BACK‐TAXI", ["BACK‐TAXI– A term used by air traffic."])]
        new = PCG_COMMON + [("PCG", "P/CG BACK-TAXI", "BACK-TAXI", ["BACK-TAXI– A term used by air traffic."])]
        fs, st = self.run_findings(old, new, {"P/CG BACK‐TAXI": "P/CG BACK-TAXI"})
        self.assertEqual(fs, [])
        self.assertEqual(st["rewrite_agrees"], 1)

    def test_quote_follow_to_a_sibling_is_a_finding(self):
        shared = "A standard instrument approach procedure in which no electronic glideslope is provided."
        old = PCG_COMMON + [
            ("PCG", "P/CG PRECISION APPROACH PROCEDURE", "PRECISION APPROACH PROCEDURE", ["N APPROACH PROCEDURE– " + shared]),
            ("PCG", "P/CG NONPRECISION APPROACH PROCEDURE", "NONPRECISION APPROACH PROCEDURE",
             ["NONPRECISION APPROACH PROCEDURE– " + shared])]
        new = [u for u in old if u[1] != "P/CG PRECISION APPROACH PROCEDURE"]
        fs, st = self.run_findings(old, new, {})
        self.assertEqual({(f["finding"], f["old"], f["legacy_to"], f["rule"]) for f in fs},
                         {("legacy_wrong", "P/CG PRECISION APPROACH PROCEDURE", "P/CG NONPRECISION APPROACH PROCEDURE", "quote")})
        self.assertGreater(st["highlights_wrong"], 0)

    def test_quote_follow_that_agrees_with_the_map_is_fine(self):
        body = para("Specialist", 2)
        old = PCG_COMMON + [("PCG", "P/CG SPECIALIST", "SPECIALIST", [body])]
        new = PCG_COMMON + [("PCG", "P/CG SPECIALIST–PROVIDED SERVICES", "SPECIALIST–PROVIDED SERVICES", [body])]
        fs, st = self.run_findings(old, new, {"P/CG SPECIALIST": "P/CG SPECIALIST–PROVIDED SERVICES"})
        self.assertEqual(fs, [])
        self.assertGreater(st["highlights_agree"], 0)

    def test_reused_aim_key_is_a_finding(self):
        new = SEC[:3] + [("AIM", f"AIM 5-4-{int(k.rsplit('-', 1)[1]) - 1}", t, b) for (_, k, t, b) in SEC[4:]]
        km = {f"AIM 5-4-{i}": f"AIM 5-4-{i - 1}" for i in range(5, 9)} | {"AIM 5-4-4": None}
        fs, _ = self.run_findings(SEC, new, km)
        self.assertEqual(sorted((f["finding"], f["old"]) for f in fs),
                         [("reused_key", f"AIM 5-4-{i}") for i in range(4, 8)])

    def test_reviewed_findings_pass(self):
        rv = self.d / "reviewed.json"
        rv.write_text(json.dumps({"reviewed": [
            {"baseline_pack": 18, "finding": "reused_key", "old": "AIM 5-4-4", "legacy_to": "AIM 5-4-4", "map_to": None,
             "why": "renumbered by the FAA; builds 1-5 can't follow it"},
            {"baseline_pack": 18, "finding": "reused_key", "old": "AIM 5-4-5", "legacy_to": "AIM 5-4-5",
             "map_to": "AIM 5-4-4", "why": ""}]}))   # no reason given: not reviewed
        with mock.patch.object(S, "REVIEWED", rv):
            ok = S.reviewed_keys(18)
            self.assertEqual(ok, {("reused_key", "AIM 5-4-4", "AIM 5-4-4", None)})
            self.assertEqual(S.reviewed_keys(19), set())   # a review is for one baseline only


if __name__ == "__main__":
    unittest.main()
