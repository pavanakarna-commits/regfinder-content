"""The routing pin CI's calibrate.py passes to pathways.calibrate(keep=...) (pack 18 onward)."""
import json
import unittest
from pathlib import Path

PIPE = Path(__file__).resolve().parents[1]


class RoutingKeepTests(unittest.TestCase):
    def test_pin_has_every_tier_value(self):
        pin = {k: v for k, v in json.loads((PIPE / "pathway_routing_keep.json").read_text()).items()
               if not k.startswith("_")}
        self.assertEqual(set(pin), {"threshold", "margin", "open_threshold", "open_margin", "employer_bar"})
        self.assertGreaterEqual(pin["open_threshold"], pin["threshold"])
        self.assertGreaterEqual(pin["margin"], 0.012)
        self.assertGreaterEqual(pin["open_margin"], 0.03)

    def test_calibrate_passes_the_pin(self):
        src = (PIPE / "calibrate.py").read_text()
        self.assertIn("pathway_routing_keep.json", src)
        self.assertIn("keep=keep", src)


if __name__ == "__main__":
    unittest.main()
