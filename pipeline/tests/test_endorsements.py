"""AC 61-65 sample endorsements, `when` and `form` (zero to hero stage 2), and the weekly edition check."""
from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import endorsements as EN  # noqa: E402
import pathways as PW  # noqa: E402
from test_pathways import BASE, corpus  # noqa: E402

try:
    import watch as W
except ImportError:  # no requests here
    W = None

LIST = {"schema": 1, "source": {"doc": "AC 61-65K", "title": "T", "date": "2025-11-14", "url": "https://www.faa.gov/x.pdf",
                                "sha256": "a" * 64, "checked": "2026-12-28", "mustInclude": "Each endorsement must…",
                                "mustIncludePage": "A-7"},
        "items": [{"id": "A.1", "title": "Hours: 14 CFR § 61.109", "wording": "I certify that…", "page": "A-7", "requiredByRule": True},
                  {"id": "A.3", "title": "Age: 14 CFR §§ 61.103(a) and 61.105", "wording": "I certify…", "page": "A-7",
                   "requiredByRule": False, "ruleNote": "Not an endorsement."}]}


def ledger(fn=lambda s: None) -> dict:
    s = copy.deepcopy(BASE)
    s["form"] = "ledger"
    s["nodes"][1].update(optional=True, when="Night solo", endorsements=["A.1"])
    fn(s)
    return s


def run(*srcs, data=LIST) -> PW.Result:
    return PW.compile_all(corpus(), {s["id"]: s for s in srcs}, None, data)


class Compiler(unittest.TestCase):
    def assertFails(self, res, needle):
        self.assertTrue(any(needle in e for e in res.errors), f"expected {needle!r}, got {res.errors}")
        self.assertEqual(res.compiled, [])

    def test_fields_reach_the_graph_and_the_list_the_pack(self):
        res = run(ledger())
        self.assertEqual(res.errors, [])
        g = res.compiled[0]["graph"]
        self.assertEqual(g["form"], "ledger")
        n = next(n for n in g["nodes"] if n["id"] == "R1")
        self.assertEqual((n["when"], n["endorsements"]), ("Night solo", ["A.1"]))
        con = corpus()
        PW.write(con, res)
        got = json.loads(con.execute("SELECT value FROM meta WHERE key='endorsements'").fetchone()[0])
        self.assertEqual([i["id"] for i in got["items"]], ["A.1", "A.3"])
        self.assertIs(got["source"]["newerEdition"], False)
        self.assertEqual(con.execute("SELECT value FROM meta WHERE key='pathway_schema'").fetchone()[0], "1")

    def test_nothing_new_without_the_fields(self):
        res = run(BASE)
        self.assertEqual(res.errors, [])
        self.assertIsNone(res.endorsements)
        self.assertNotIn("form", res.compiled[0]["graph"])
        con = corpus()
        con.execute("INSERT INTO meta VALUES ('endorsements', 'stale')")
        PW.write(con, res)
        self.assertIsNone(con.execute("SELECT 1 FROM meta WHERE key='endorsements'").fetchone())

    def test_unknown_number(self):
        self.assertFails(run(ledger(lambda s: s["nodes"][1].update(endorsements=["A.99"]))), "A.99 isn't in the AC 61-65 list")

    def test_list_of_different_numbers(self):
        for bad in ([], ["A.1", "A.1"], "A.1", [1]):
            self.assertFails(run(ledger(lambda s: s["nodes"][1].update(endorsements=bad))), "different numbers")

    def test_missing_when(self):
        self.assertFails(run(ledger(lambda s: s["nodes"][1].pop("when"))), 'needs "when"')
        # other pathways may leave it out
        self.assertEqual(run(ledger(lambda s: (s.pop("form"), s["nodes"][1].pop("when")))).errors, [])

    def test_when_shape(self):
        self.assertFails(run(ledger(lambda s: s["nodes"][1].pop("optional"))), "only for optional nodes")
        for bad in ("night solo", "Night solo.", "N" * 41):
            self.assertFails(run(ledger(lambda s: s["nodes"][1].update(when=bad))), "must start with a capital")
        self.assertFails(run(ledger(lambda s: s["nodes"][1].update(when="Over 50 hours"))), "aren't in a span of this node")
        self.assertEqual(run(ledger(lambda s: s["nodes"][1].update(when="Over 40 hours"))).errors, [])

    def test_never_the_only_support(self):
        self.assertFails(run(ledger(lambda s: s["nodes"][1].pop("cites"))), "can't be a node's only support")

        def decision(s):
            s["nodes"].append({"id": "D", "kind": "decision", "label": "Which", "anyOf": ["M0", "M1"], "endorsements": ["A.1"]})
        self.assertFails(run(ledger(decision)), "can't be a node's only support")

    def test_for_a_section_the_node_cites(self):
        self.assertFails(run(ledger(lambda s: s["nodes"][1].update(endorsements=["A.3"]))), "a section this node doesn't cite")

    def test_unknown_form(self):
        self.assertFails(run(ledger(lambda s: s.update(form="cards"))), "form must be one of")

    def test_kept_when_embedded(self):
        parent = copy.deepcopy(BASE)
        parent.update(id="P91", questions=["other"], form="ledger", startAt=[], edges=[],
                      nodes=[{"id": "S1", "kind": "subpathway", "pathway": "P90", "label": "Private"}])
        res = run(ledger(), parent)
        self.assertEqual(res.errors, [])
        n = next(n for n in res.compiled[1]["graph"]["nodes"] if n["id"] == "S1/R1")
        self.assertEqual((n["when"], n["endorsements"]), ("Night solo", ["A.1"]))
        # an embedded optional node needs `when` for the ledger that shows it
        child = ledger(lambda s: (s.pop("form"), s["nodes"][1].pop("when")))
        self.assertTrue(any("P91 node S1/R1" in e and 'needs "when"' in e for e in run(child, parent).errors))

    def test_optional_sub_pathway_needs_when(self):
        parent = copy.deepcopy(BASE)
        parent.update(id="P91", questions=["other"], form="ledger", startAt=[], edges=[],
                      nodes=[{"id": "S1", "kind": "subpathway", "pathway": "P90", "label": "Private", "optional": True}])
        self.assertTrue(any("P91 node S1" in e and 'needs "when"' in e for e in run(ledger(), parent).errors))
        parent["nodes"][0]["when"] = "Later"
        self.assertEqual(run(ledger(), parent).compiled[1]["graph"]["groups"][0]["when"], "Later")


class TheList(unittest.TestCase):
    def test_shipped_list_is_valid(self):
        d = EN.load()
        self.assertEqual(EN.validate(d), [])
        self.assertEqual(d["source"]["sha256"], "34c255d17ffa65c4a2454343c9ab8dfc2a9069e782ecb72a8d53d287e290b2c9")
        self.assertEqual({i["id"] for i in d["items"] if not i["requiredByRule"]}, {"A.3", "A.4", "A.14", "A.46"})

    def test_bad_lists(self):
        def bad(fn):
            d = copy.deepcopy(LIST)
            fn(d)
            return " ".join(EN.validate(d))
        self.assertIn("twice", bad(lambda d: d["items"].append(d["items"][1])))
        self.assertIn("out of order", bad(lambda d: d["items"].reverse()))
        self.assertIn("ruleNote", bad(lambda d: d["items"][1].pop("ruleNote")))
        self.assertIn("ruleNote must be text", bad(lambda d: d["items"][0].update(ruleNote=" ")))
        self.assertIn("requiredByRule", bad(lambda d: d["items"][0].pop("requiredByRule")))
        self.assertIn("mustInclude", bad(lambda d: d["source"].pop("mustInclude")))
        self.assertIn("SHA-256", bad(lambda d: d["source"].update(sha256="x")))
        self.assertTrue(run(ledger(), data={"schema": 2}).errors)

    def test_rule_note_on_a_required_endorsement(self):
        d = copy.deepcopy(LIST)
        d["items"][0]["ruleNote"] = "The rule asks for more than this sample says."
        self.assertEqual(EN.validate(d), [])
        res = run(ledger(), data=d)
        self.assertEqual(res.errors, [])
        got = res.endorsements["items"][0]
        self.assertEqual((got["requiredByRule"], got["ruleNote"]), (True, d["items"][0]["ruleNote"]))

    def test_newer_edition_flag(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / "watch.json"
            self.assertFalse(EN.newer_edition(LIST, p))
            for st, want in (({}, False), ({"ac61_65": {"doc": "AC 61-65K", "sha256": "a" * 64}}, False),
                             ({"ac61_65": {"doc": "AC 61-65L", "sha256": "b" * 64}}, True),
                             ({"ac61_65": {"doc": "AC 61-65K", "sha256": "b" * 64}}, True),
                             ({"ac61_65": {"doc": "", "sha256": ""}}, True)):
                p.write_text(json.dumps(st))
                self.assertIs(EN.packed(LIST, p)["source"]["newerEdition"], want, st)

    def test_pdf_text_to_entries(self):
        toc = "11/14/25  AC 61-65K \n  Appendix A \nA-1 \nA.5 Night: 14 CFR § 61.87(o) ....... A-8\nA.6 Long \nname: 14 CFR § 61.1 .... A-8\n"
        p7 = ("11/14/25  AC 61-65K \n  Appendix A \nA-7 \nSAMPLE ENDORSEMENTS \nThe following. Each endorsement must be legible and \n"
              "include a signature, as applicable. The endorsing \nSTUDENT PILOT ENDORSEMENTS \nA.5 Night: 14 CFR \n§ 61.87(o). Must be \n"
              "received. \nI certify that [name] flew \n")
        p8 = "11/14/25  AC 61-65K \n  Appendix A \nA-8 \nat night. \nNote: Extra. \nMORE ENDORSEMENTS \nA.6 Long name: 14 CFR § 61.1. \nI certify that x. \n"
        got, must = EN.pdf_entries(["cover", toc, p7, p8])
        self.assertEqual(got["A.5"], {"title": "Night: 14 CFR § 61.87(o)", "note": "Must be received. Note: Extra.",
                                      "wording": "I certify that [name] flew at night.", "page": "A-7"})
        self.assertEqual(got["A.6"]["wording"], "I certify that x.")
        self.assertEqual(must, ("Each endorsement must be legible and include a signature, as applicable.", "A-7"))


@unittest.skipIf(W is None, "requests isn't installed")
class EditionCheck(unittest.TestCase):
    PAGE = ("<h3><a>61-65L - Certification: Pilots</a></h3><p>Status Active</p>"
            "<h3>61-65K - Certification: Pilots</h3><p>(Cancelled)</p> Cancelled by 61-65L")

    def fetch(self, page=PAGE, pdf=b"%PDF-1"):
        class R:
            text, content = page, pdf
        return lambda url: R

    def test_page(self):
        self.assertEqual(W.ac_edition(self.PAGE), "AC 61-65L")
        self.assertEqual(W.ac_edition("<p>61-65K - Certification: x</p>"), "AC 61-65K")
        self.assertEqual(W.ac_edition("moved"), "")
        self.assertEqual(W.ac_edition("61-65K - Certification: a 61-65L - Certification: b"), "")

    def test_weekly_and_failures(self):
        old = {"doc": "AC 61-65K", "sha256": "x"}
        st, chk = W.check_ac(old, {"at": "2026-12-28", "failures": 0}, "2027-01-03", self.fetch())
        self.assertEqual((st, chk["at"]), (old, "2026-12-28"))  # not due yet
        st, chk = W.check_ac(old, {"at": "2026-12-28", "failures": 0}, "2027-01-04", self.fetch())
        self.assertEqual((st["doc"], chk), ("AC 61-65L", {"at": "2027-01-04", "failures": 0}))
        for bad in (self.fetch(page="moved"), self.fetch(pdf=b"<html>")):
            st, chk = W.check_ac(old, {"at": "2026-12-28", "failures": 0}, "2027-01-04", bad)
            self.assertEqual((st, chk["failures"]), (old, 1))   # one failure: keep the last result
            st, chk = W.check_ac(st, chk, "2027-01-11", bad)
            self.assertEqual((st["doc"], chk["failures"]), ("", 2))


if __name__ == "__main__":
    unittest.main()
