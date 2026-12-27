"""Pathway compiler (SPEC-2 §5.3): every rule fails the build. A tiny synthetic corpus stands in for the pack, so these
run in CI before anything is fetched. Run: python -m unittest discover -s pipeline/tests"""
from __future__ import annotations

import copy
import json
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import pathways as PW  # noqa: E402

PACK = HERE.parents[1] / "build" / "pack" / "corpus.sqlite"
FIXTURES = HERE / "fixtures" / "pathways"


def corpus() -> sqlite3.Connection:
    con = sqlite3.connect(":memory:")
    con.executescript("""
    CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT NOT NULL);
    CREATE TABLE document(id TEXT PRIMARY KEY);
    CREATE TABLE node(id INTEGER PRIMARY KEY, doc_id TEXT, key TEXT, status TEXT);
    CREATE TABLE block(id INTEGER PRIMARY KEY, node_id INTEGER, seq INTEGER, path TEXT, kind TEXT, text TEXT,
                       table_id INTEGER, label_len INTEGER);
    CREATE TABLE tbl(id INTEGER PRIMARY KEY, cells TEXT);
    INSERT INTO document VALUES ('14CFR61'), ('14CFR141');
    INSERT INTO node VALUES (1, '14CFR61', '14 CFR 61.103', 'active'), (2, '14CFR61', '14 CFR 61.109', 'active'),
                            (3, '14CFR61', '14 CFR 61.99', 'reserved'), (4, '14CFR61', '14 CFR 61.23', 'active'),
                            (5, '14CFR141', '14 CFR Part 141, Appendix B to Part 141', 'active'),
                            (6, '14CFR61', '14 CFR 61.65', 'active'), (7, '14CFR61', '14 CFR 91.205', 'active'),
                            (8, '14CFR61', '14 CFR 91.17', 'active');
    """)
    rows = [
        (1, 1, 1, "(a)", "para", "(a) Be at least 17 years of age for a rating in other than a glider or balloon.", None, 3),
        (2, 1, 2, "(b)", "para", "(b) Be able to read, speak, write, and understand the English language. If the applicant is unable "
                                 "to meet one of these requirements due to medical reasons, then the Administrator may place limitations.", None, 3),
        (3, 2, 1, "(a)", "para", "(a) For an airplane single-engine rating. A person who applies for a private pilot certificate must log "
                                 "at least 40 hours of flight time that includes at least 20 hours of flight training from an authorized "
                                 "instructor and 10 hours of solo flight training, and the training must include at least 3 hours of night "
                                 "flight training and 3 hours of cross-country flight training in a single-engine airplane.", None, 3),
        (4, 4, 1, "(d)", "para", "(d) Duration of a medical certificate. Use the following table.", None, 3),
        (5, 4, 2, "(d)", "table", "", 1, 0),
        (6, 5, 1, "Section 4(a)(1)", "para", "(1) 35 hours of training if the course is for an airplane, rotorcraft, powered-lift, or airship rating.", None, 3),
        (7, 6, 1, "(a)(1)", "para", "(1) Hold at least a current private pilot certificate, or be concurrently applying for a private pilot "
                                    "certificate, with an airplane, helicopter, or powered-lift rating appropriate to the instrument rating sought;", None, 3),
        (8, 7, 1, "(b)(2)", "para", "(2) Altimeter.", None, 4),
        (9, 7, 2, "(d)(4)", "para", "(4) Slip-skid indicator.", None, 4),
        (10, 8, 1, "(a)(4)", "para", "(4) While having an alcohol concentration of 0.04 or greater in a blood or breath specimen.", None, 4),
    ]
    con.executemany("INSERT INTO block VALUES (?,?,?,?,?,?,?,?)", rows)
    cells = [[{"t": "If you hold"}, {"t": "Then it expires at the end of the"}],
             [{"t": "(1) A third-class medical certificate"}, {"t": "60th month after the month of the date ofexamination"}],
             [{"t": "(2) A second-class medical certificate"}, {"t": "12th month after the month of the date ofexamination"}]]
    con.execute("INSERT INTO tbl VALUES (1, ?)", (json.dumps(cells),))
    return con


BASE = {
    "id": "P90", "version": 1, "kind": "journey", "title": "Test journey",
    "questions": ["how do I get a private pilot certificate"],
    "startAt": ["M0", "M1"],
    "nodes": [
        {"id": "M0", "kind": "milestone", "label": "Student", "summary": "Start as a student.",
         "cites": [{"key": "14 CFR 61.103", "path": "(b)",
                    "spans": [{"text": "understand the English language"}]}]},
        {"id": "R1", "kind": "requirement", "label": "Flight time",
         "cites": [{"key": "14 CFR 61.109", "path": "(a)",
                    "spans": [{"text": "must log at least 40 hours of flight time"}]}]},
        {"id": "M1", "kind": "milestone", "label": "Private pilot", "summary": "Then the private certificate (age 17, 40 hours).",
         "cites": [{"key": "14 CFR 61.103", "path": "(a)",
                    "spans": [{"text": "Be at least 17 years of age for a rating in other than a glider or balloon."}]}]},
    ],
    "edges": [["M0", "R1"], ["R1", "M1"]],
    "check": {"by": "qa", "at": "2026-12-23", "packVersion": 14},
    "authoring": {"by": "test", "at": "2026-12-22", "packVersion": 14, "sourceEdition": "eCFR Title 14, up to date as of 12/21/2026"},
}


def run(*srcs, amended=None) -> PW.Result:
    sources = {s["id"]: s for s in srcs}
    return PW.compile_all(corpus(), sources, amended)


def mutate(fn) -> dict:
    s = copy.deepcopy(BASE)
    fn(s)
    return s


class CompilerRules(unittest.TestCase):
    def assertFails(self, res: PW.Result, needle: str):
        self.assertTrue(any(needle in e for e in res.errors), f"expected an error containing {needle!r}, got {res.errors}")
        self.assertEqual(res.compiled, [])

    def test_base_compiles_with_exact_offsets(self):
        res = run(BASE)
        self.assertEqual(res.errors, [])
        c = res.compiled[0]
        self.assertEqual(c["needs_recheck"], 0)
        con = corpus()
        for sid, pid, nid, ci, key, path, bid, r, col, s, e, s16, e16, s8, e8, text in res.spans:
            block = con.execute("SELECT text FROM block WHERE id=?", (bid,)).fetchone()[0]
            self.assertEqual(block[s:e], text)
            self.assertEqual(block.encode("utf-16-le")[2 * s16:2 * e16].decode("utf-16-le"), text)
            self.assertEqual(block.encode()[s8:e8].decode(), text)

    def test_rule1_missing_section(self):
        self.assertFails(run(mutate(lambda s: s["nodes"][0]["cites"][0].update(key="14 CFR 61.555"))), "isn't in the pack (rule 1)")

    def test_rule1_reserved_section(self):
        self.assertFails(run(mutate(lambda s: s["nodes"][0]["cites"][0].update(key="14 CFR 61.99"))), "not active (rule 1)")

    def test_rule2_missing_paragraph(self):
        self.assertFails(run(mutate(lambda s: s["nodes"][0]["cites"][0].update(path="(z)"))), "no paragraph (z)")

    def test_rule2_not_exact_substring(self):
        # one changed character, and whitespace folding is not allowed
        self.assertFails(run(mutate(lambda s: s["nodes"][0]["cites"][0]["spans"][0].update(text="understand the english language"))),
                         "not an exact substring")
        self.assertFails(run(mutate(lambda s: s["nodes"][0]["cites"][0]["spans"][0].update(text="understand  the English language"))),
                         "not an exact substring")

    def test_rule2_span_in_wrong_paragraph(self):
        self.assertFails(run(mutate(lambda s: s["nodes"][0]["cites"][0].update(path="(a)"))), "not an exact substring")

    def test_rule2_table_cell_keeps_pack_quirks(self):
        def f(s):
            s["nodes"][0]["cites"] = [{"key": "14 CFR 61.23", "path": "(d)",
                                       "spans": [{"text": "60th month after the month of the date ofexamination"}]}]
            s["nodes"][0]["summary"] = "Start as a student; a medical lasts 60 months."
        res = run(mutate(f))
        self.assertEqual(res.errors, [])
        span = next(x for x in res.spans if x[2] == "M0")
        self.assertEqual((span[7], span[8]), (1, 1))  # cell row/col
        self.assertFails(run(mutate(lambda s: (f(s), s["nodes"][0]["cites"][0]["spans"][0].update(
            text="60th month after the month of the date of examination")))), "not an exact substring")

    def test_rule3_ambiguous_span_needs_occurrence(self):
        def f(s):
            s["nodes"][0]["cites"] = [{"key": "14 CFR 61.23", "path": "(d)", "spans": [{"text": "month after the month of"}]}]
        self.assertFails(run(mutate(f)), "occurs 2 times")
        ok = mutate(lambda s: (f(s), s["nodes"][0]["cites"][0]["spans"][0].update(occurrence=2)))
        res = run(ok)
        self.assertEqual(res.errors, [])
        self.assertEqual(next(x for x in res.spans if x[2] == "M0")[7], 2)
        self.assertFails(run(mutate(lambda s: (f(s), s["nodes"][0]["cites"][0]["spans"][0].update(occurrence=3)))), "occurrence 3")

    def test_rule4_span_length(self):
        self.assertFails(run(mutate(lambda s: s["nodes"][0]["cites"][0]["spans"][0].update(text="English language"))), "(rule 4)")

    def test_rule4_whole_short_paragraph(self):
        """Lead M2c J5: a span under 3 words is allowed only when it is the whole paragraph ("Altimeter.")."""
        def cite(path, text):
            return lambda s: s["nodes"][1]["cites"].append({"key": "14 CFR 91.205", "path": path, "spans": [{"text": text}]})
        self.assertEqual(run(mutate(cite("(b)(2)", "Altimeter."))).errors, [])
        self.assertEqual(run(mutate(cite("(d)(4)", "Slip-skid indicator."))).errors, [])
        self.assertFails(run(mutate(cite("(d)(4)", "Slip-skid"))), "whole paragraph under 3 words (rule 4)")
        self.assertFails(run(mutate(cite("(b)(2)", "Altimeter"))), "(rule 4)")  # not the whole paragraph (no period)
        self.assertTrue(PW.span_length_ok("Altimeter.", "Altimeter."))
        self.assertFalse(PW.span_length_ok("Altimeter.", None))
        self.assertFalse(PW.span_length_ok("Slip-skid", "Slip-skid indicator."))
        self.assertTrue(PW.span_length_ok("must log at least", None))
        self.assertFalse(PW.span_length_ok(" ".join(["word"] * 61), None))

    def test_rule4_sixty_percent_cap_and_short_paragraph_exemption(self):
        long_span = ("A person who applies for a private pilot certificate must log at least 40 hours of flight time that "
                     "includes at least 20 hours of flight training from an authorized instructor and 10 hours of solo flight "
                     "training, and the training must include at least 3 hours of night flight training")
        self.assertFails(run(mutate(lambda s: s["nodes"][1]["cites"][0]["spans"][0].update(text=long_span))), "at most 60%")
        # M1's span is the whole of a 16-word paragraph: exempt
        self.assertEqual(run(BASE).errors, [])

    def test_rule5_cycle(self):
        self.assertFails(run(mutate(lambda s: s["edges"].append(["M1", "M0"]))), "cycle")

    def test_rule5_not_connected(self):
        self.assertFails(run(mutate(lambda s: s["edges"].remove(["R1", "M1"]))), "isn't connected")

    def test_rule5_edge_to_missing_node(self):
        self.assertFails(run(mutate(lambda s: s["edges"].append(["M1", "M9"]))), "doesn't exist (rule 5)")

    def test_rule5_anyof_needs_two(self):
        def f(s):
            s["nodes"].append({"id": "G1", "kind": "decision", "label": "Pick one", "anyOf": ["M1"]})
            s["edges"] = [["M0", "R1"], ["R1", "G1"]]
        self.assertFails(run(mutate(f)), "at least 2 alternatives")

    def test_rule5_anyof_member_in_edges(self):
        def f(s):
            s["nodes"].append({"id": "M2", "kind": "milestone", "label": "Other",
                               "cites": [{"key": "14 CFR 61.103", "path": "(b)", "spans": [{"text": "read, speak, write"}]}]})
            s["nodes"].append({"id": "G1", "kind": "decision", "label": "Pick one", "anyOf": ["M1", "M2"]})
            s["edges"] = [["M0", "R1"], ["R1", "G1"], ["R1", "M1"]]
        self.assertFails(run(mutate(f)), "must not appear in edges")

    def test_rule5_startat_exists(self):
        self.assertFails(run(mutate(lambda s: s["startAt"].append("M7"))), "startAt 'M7' doesn't exist")

    def test_rule6_grounding(self):
        self.assertFails(run(mutate(lambda s: s["nodes"][2].update(summary="Then the private certificate (age 18)."))), "(rule 6)")
        # spelled-out numbers are normalised; ancestors count
        self.assertEqual(run(mutate(lambda s: s["nodes"][2].update(summary="Forty hours and age seventeen."))).errors, [])
        # a descendant's span doesn't ground an ancestor's summary
        self.assertFails(run(mutate(lambda s: s["nodes"][0].update(summary="You will need 40 hours."))), "(rule 6)")
        self.assertEqual(PW.numbers("1,500 hours, the 65th birthday, twenty-four months, three hundred"),
                         {"1500", "65", "24", "300"})

    def test_rule7_citation_like_text(self):
        self.assertFails(run(mutate(lambda s: s["nodes"][2].update(label="Private pilot (61.113)"))), "(rule 7)")
        self.assertFails(run(mutate(lambda s: s["nodes"][2].update(label="See § 91.103"))), "(rule 7)")
        self.assertEqual(run(mutate(lambda s: s["nodes"][2].update(label="Private pilot (61.103)"))).errors, [])
        self.assertEqual(run(mutate(lambda s: s["nodes"][1].update(label="Part 61 flight time"))).errors, [])

    def test_rule7_leading_zero_decimal_is_not_a_citation(self):
        """Lead M2c (batch B review): "0.04" is a number, not a citation; rule 6 still grounds it."""
        def f(summary):
            def g(s):
                s["nodes"][1]["cites"].append({"key": "14 CFR 91.17", "path": "(a)(4)",
                                                "spans": [{"text": "alcohol concentration of 0.04 or greater"}]})
                s["nodes"][1]["summary"] = summary
            return g
        self.assertEqual(run(mutate(f("Not with an alcohol concentration of 0.04 or greater."))).errors, [])
        self.assertFails(run(mutate(f("Not at 0.05 or more."))), "(rule 6)")
        self.assertFails(run(mutate(f("See 91.205 for 0.04."))), "(rule 7)")
        for text, want in CITE_LIKE_PROBES:
            self.assertEqual([m.group(0).strip() for m in PW.CITE_LIKE_RX.finditer(text)], want, text)

    def test_summary_word_cap_per_view(self):
        """SPEC-2 §5.1: the composed summary is <= 200 words per basis view, counted like the app (split on spaces)."""
        words = lambda n: " ".join(["Study"] * n) + "."  # noqa: E731
        self.assertEqual(run(mutate(lambda s: s["nodes"][1].update(summary=words(188)))).errors, [])  # 200 with M0 (4) and M1 (8)
        self.assertFails(run(mutate(lambda s: s["nodes"][1].update(summary=words(189)))), "composed summary is 201 words")
        self.assertEqual(PW.summary_word_count(["Two  words.", "And three more."]), 5)
        # a sub-pathway's own summary replaces its members' sentences; without one only headline nodes join
        nodes = {"S/M0": {"kind": "milestone", "summary": "a b", "groupPath": ["S"]},
                 "S/R1": {"kind": "requirement", "summary": "c d e", "groupPath": ["S"]},
                 "T/M0": {"kind": "milestone", "summary": "f", "groupPath": ["T"]},
                 "T/R1": {"kind": "requirement", "summary": "g h", "groupPath": ["T"]},
                 "M9": {"kind": "limit", "summary": "i j k"}}
        groups = {"S": {"summary": "one sentence"}, "T": {}}
        self.assertEqual(sorted(PW.composed_summary(nodes, groups, list(nodes))), ["f", "i j k", "one sentence"])

    def test_start_levels_compile_for_old_builds(self):
        """holds: a level builds 1-5 know stays in "holds"; new levels go to "holdsAlso" (old decoders ignore it)."""
        def start(entries):
            return lambda s: s.update(startAt=entries)
        res = run(mutate(start([{"id": "M0", "holds": ["none", "military"]}, {"id": "M1", "label": "Sport", "holds": "sport"}])))
        self.assertEqual(res.errors, [])
        st = res.compiled[0]["graph"]["startAt"]
        self.assertEqual(st[0], {"id": "M0", "holds": "none", "holdsAlso": ["military"]})
        self.assertEqual(st[1], {"id": "M1", "label": "Sport", "holdsAlso": ["sport"]})
        self.assertTrue(all(e.get("holds") in PW.LEGACY_HOLDS for e in st if "holds" in e))
        self.assertFails(run(mutate(start([{"id": "M0", "holds": "pilot"}]))), "holds must be one of")
        self.assertFails(run(mutate(start([{"id": "M0", "holds": ["none", "none"]}]))), "holds must be one of")

    def test_rule8_banned_phrases(self):
        for phrase in ("FAA-approved course", "You are legal to fly", "guaranteed pass", "Certified by a CFI", "official steps"):
            self.assertFails(run(mutate(lambda s, p=phrase: s["nodes"][2].update(label=p))), "(rule 8)")

    def test_rule9_amended_after_check(self):
        res = run(BASE, amended={"14 CFR 61.109": "2026-12-30"})
        self.assertEqual(res.errors, [])
        self.assertEqual(res.compiled[0]["needs_recheck"], 1)
        self.assertEqual(json.loads(res.compiled[0]["recheck_keys"]), ["14 CFR 61.109"])
        unchecked = run(mutate(lambda s: s.pop("check")))
        self.assertEqual(unchecked.compiled[0]["needs_recheck"], 1)
        self.assertEqual(json.loads(unchecked.compiled[0]["recheck_keys"]), [])  # not checked yet != text changed

    def test_label_length_and_kinds(self):
        self.assertFails(run(mutate(lambda s: s["nodes"][2].update(label="x" * 61))), "max 60")
        self.assertFails(run(mutate(lambda s: s["nodes"][1].update(kind="step"))), "kind 'step'")
        self.assertFails(run(mutate(lambda s: s["nodes"][1].pop("cites"))), "needs at least one citation")
        self.assertFails(run(mutate(lambda s: s["nodes"].append({"id": "X1", "kind": "outOfScope", "label": "Employer",
                                                                  "fixedText": "somethingElse"}))), "fixedText")

    def test_subpathway_expansion_and_errors(self):
        child = copy.deepcopy(BASE)
        parent = {"id": "P91", "version": 1, "kind": "journey", "title": "Parent", "questions": ["parent question"],
                  "startAt": ["S1/M1"],
                  "nodes": [{"id": "S1", "kind": "subpathway", "label": "Private", "pathway": "P90"},
                            {"id": "L1", "kind": "limit", "label": "English",
                             "cites": [{"key": "14 CFR 61.103", "path": "(b)", "spans": [{"text": "read, speak, write"}]}]}],
                  "edges": [["S1", "L1"]], "check": {"by": "qa", "at": "2026-12-23"}, "authoring": BASE["authoring"]}
        res = run(child, parent)
        self.assertEqual(res.errors, [])
        g = next(c for c in res.compiled if c["id"] == "P91")["graph"]
        self.assertIn(["S1/M1", "L1"], g["edges"])
        self.assertIn("S1/M0", {n["id"] for n in g["nodes"]})
        bad = run(copy.deepcopy(BASE), dict(parent, nodes=[dict(parent["nodes"][0], pathway="P77"), parent["nodes"][1]]))
        self.assertTrue(any("unresolved sub-pathway" in e for e in bad.errors), bad.errors)
        self.assertNotIn("P91", [c["id"] for c in bad.compiled])
        loop = dict(parent, id="P92", nodes=[{"id": "S1", "kind": "subpathway", "label": "Me", "pathway": "P92"}], edges=[])
        self.assertTrue(any("cycle" in e for e in run(loop).errors))


    def assertErr(self, res: PW.Result, needle: str):
        self.assertTrue(any(needle in e for e in res.errors), res.errors)
        self.assertNotIn("P91", [c["id"] for c in res.compiled])

    def parent(self, **sub) -> dict:
        return {"id": "P91", "version": 1, "kind": "journey", "title": "Parent", "questions": ["parent question"],
                "startAt": ["S1/M1"], "authoring": BASE["authoring"], "check": {"by": "qa", "at": "2026-12-23"},
                "nodes": [dict({"id": "S1", "kind": "subpathway", "label": "Private", "pathway": "P90"}, **sub),
                          {"id": "L1", "kind": "limit", "label": "English",
                           "cites": [{"key": "14 CFR 61.103", "path": "(b)", "spans": [{"text": "read, speak, write"}]}]}],
                "edges": [["S1", "L1"]]}

    def test_subpathway_summary_replaces_and_is_grounded(self):
        res = run(copy.deepcopy(BASE), self.parent(summary="Get the private certificate first (age 17, 40 hours)."))
        self.assertEqual(res.errors, [])
        g = next(c for c in res.compiled if c["id"] == "P91")["graph"]
        self.assertEqual(g["groups"], [{"id": "S1", "label": "Private", "pathway": "P90",
                                        "summary": "Get the private certificate first (age 17, 40 hours)."}])
        self.assertTrue(all(n.get("groupPath") == ["S1"] for n in g["nodes"] if n["id"].startswith("S1/")))
        self.assertErr(run(copy.deepcopy(BASE), self.parent(summary="Get the private certificate first (age 18).")),
                         "sub-pathway S1: summary number(s) ['18']")
        self.assertErr(run(copy.deepcopy(BASE), self.parent(summary="The FAA-approved way to get the private.")), "banned phrase")
        self.assertErr(run(copy.deepcopy(BASE), self.parent(summary="  ")), "sub-pathway summary must be a non-empty string")

    def test_subpathway_exits_from_its_final_milestone_not_its_limits(self):
        # QA 2026-12-23: P24's last milestone has only limits after it, and P26's next node hung off those limits
        child = mutate(lambda s: (s["nodes"].append(
            {"id": "L9", "kind": "limit", "label": "English",
             "cites": [{"key": "14 CFR 61.103", "path": "(b)", "spans": [{"text": "read, speak, write"}]}]}),
            s["edges"].append(["M1", "L9"])))
        nxt = {"id": "M2", "kind": "milestone", "label": "Next",
               "cites": [{"key": "14 CFR 61.109", "path": "(a)", "spans": [{"text": "must log at least 40 hours of flight time"}]}]}
        for extra in ([], [["S1/M1", "M2"]]):  # with and without the PM's stopgap edge
            par = self.parent()
            par["nodes"] = [par["nodes"][0], nxt]
            par["edges"] = [["S1", "M2"]] + extra
            res = run(copy.deepcopy(child), par)
            self.assertEqual(res.errors, [])
            edges = next(c for c in res.compiled if c["id"] == "P91")["graph"]["edges"]
            self.assertIn(["S1/M1", "M2"], edges)
            self.assertNotIn(["S1/L9", "M2"], edges)
            self.assertEqual(edges.count(["S1/M1", "M2"]), 1)
        # and the rule that catches it: a milestone or decision never follows a limit
        bad = mutate(lambda s: (s["nodes"].append(dict(nxt, id="L2", kind="limit")), s["nodes"].append(nxt),
                                s["edges"].extend([["M1", "L2"], ["L2", "M2"]])))
        self.assertFails(run(bad), "edge L2 -> M2 leaves a limit")

    def test_optional_flag(self):
        res = run(copy.deepcopy(BASE), self.parent(optional=True))
        g = next(c for c in res.compiled if c["id"] == "P91")["graph"]
        self.assertTrue(g["groups"][0]["optional"])
        node_opt = run(mutate(lambda s: s["nodes"][1].update(optional=True)))
        self.assertTrue(next(n for n in node_opt.compiled[0]["graph"]["nodes"] if n["id"] == "R1")["optional"])
        self.assertFails(run(mutate(lambda s: s["nodes"][1].update(optional="yes"))), "optional must be true or false")

    def test_authoring_metadata(self):
        self.assertFails(run(mutate(lambda s: s.pop("authoring"))), "authoring needs by and at")
        self.assertFails(run(mutate(lambda s: s["authoring"].update(packVersion="14"))), "authoring.packVersion")
        self.assertFails(run(mutate(lambda s: s["authoring"].update(sourceEdition=""))), "authoring.sourceEdition")
        warn = run(mutate(lambda s: s["authoring"].pop("sourceEdition")))
        self.assertEqual(warn.errors, [])
        self.assertTrue(any("sourceEdition missing" in w for w in warn.warnings))
        self.assertEqual(run(copy.deepcopy(BASE)).compiled[0]["graph"]["authoring"]["packVersion"], 14)


class TrainingBasis(unittest.TestCase):
    def variant(self) -> dict:
        s = copy.deepcopy(BASE)
        s["nodes"][1]["basis"] = "61"
        s["nodes"].append({"id": "R1b", "kind": "requirement", "label": "Part 141 course: 35 hours", "basis": "141",
                           "summary": "In a Part 141 course, 35 hours of training.",
                           "cites": [{"key": "14 CFR Part 141, Appendix B to Part 141", "path": "Section 4(a)(1)",
                                      "spans": [{"text": "35 hours of training if the course is for an airplane"}]}]})
        s["edges"].append(["M0", "R1b"])
        s["edges"].append(["R1b", "M1"])
        s["nodes"][2]["summary"] = "Then the private certificate (age 17)."
        return s

    def test_variants_compile_and_are_tagged(self):
        res = run(self.variant())
        self.assertEqual(res.errors, [])
        g = res.compiled[0]["graph"]
        self.assertEqual(g["bases"], ["61", "141"])
        self.assertEqual({n["id"]: n.get("basis") for n in g["nodes"]}["R1b"], ["141"])

    def test_each_view_is_grounded_on_its_own(self):
        s = self.variant()
        s["nodes"][2]["summary"] = "Then the private certificate (age 17, 40 hours)."  # 40 only exists in the Part 61 view
        res = run(s)
        self.assertTrue(any("(rule 6) [Part 141 view]" in e for e in res.errors), res.errors)
        self.assertFalse(any("[Part 61 view]" in e for e in res.errors), res.errors)

    def test_each_view_must_be_connected(self):
        s = self.variant()
        s["edges"] = [["M0", "R1"], ["R1", "M1"], ["M0", "R1b"]]  # Part 141 view: M1 cut off from M0
        res = run(s)
        self.assertTrue(any("isn't connected" in e and "[Part 141 view]" in e for e in res.errors), res.errors)

    def test_needs_part_61_and_two_bases(self):
        s = self.variant()
        for n in s["nodes"]:
            n.pop("basis", None)
        s["nodes"][1]["basis"] = "141"
        self.assertTrue(any("only Part 141" in e or "Part 61 view" in e for e in run(s).errors))
        s2 = self.variant()
        s2["nodes"][1]["basis"] = "142"
        self.assertTrue(any("basis must be one of" in e for e in run(s2).errors))


# BEGIN OOS_PROBES (QA BUG-71 journeys, BUG-72/77/78 ordinary words and airspace, BUG-75 keywords): the same list,
# in the same order, is Tests/PathwayTests.swift outOfScopeProbes. (expected rule or None, question)
OOS_PROBES = [
    ("employerNamed", "military helicopter pilot to Delta"),
    ("employerNamed", "military helicopter pilot to delta"),
    ("employerNamed", "A military helicopter pilot wants to fly for Delta. What does he need?"),
    ("employerNamed", "I'm a military helicopter pilot and want to fly for an airline like Delta"),
    ("employerNamed", "A commercial pilot from the military who flew helicopters wants to become a pilot at Delta. How does he get there?"),
    ("employerNamed", "ex-Army Black Hawk pilot, path to flying for Southwest"),
    ("employerNamed", "military helicopter pilot wants to fly for Delta"),
    ("employerNamed", "Army helicopter pilot getting out, how do I fly for Delta?"),
    ("employerNamed", "How does a military helicopter pilot become a pilot at Delta?"),
    ("employerNamed", "Navy helo pilot to United"),
    ("employerNamed", "Navy helicopter pilot to United Airlines, what do I need?"),
    ("employerNamed", "army helicopter pilot wants to fly for American Airlines"),
    ("employerNamed", "military rotary wing pilot transitioning to JetBlue"),
    ("employerNamed", "former Marine helicopter pilot, how do I get to a regional like SkyWest?"),
    ("employerNamed", "Coast Guard helicopter pilot to Alaska Airlines"),
    ("employerNamed", "Army Apache pilot wants to fly for FedEx"),
    ("employerNamed", "military helicopter pilot to Hawaiian Airlines"),
    ("employerNamed", "military helicopter pilot to Frontier"),
    ("employerNamed", "helicopter pilot in the National Guard, path to Envoy"),
    ("employerNamed", "ex-military helicopter pilot to Allegiant"),
    ("employerNamed", "military helicopter pilot wants to fly for UPS"),
    ("employerNamed", "ex-Navy pilot hoping to fly for Delta Air Lines"),
    ("employerNamed", "military helicopter pilot to Delta's 737"),
    (None, "military helicopter pilot to a major airline"),
    (None, "military helicopter pilot to a regional airline"),
    ("airlineHiring", "does Delta hire pilots with 1000 hours"),
    ("airlineHiring", "Republic Airways pilot interview"),
    ("airlineHiring", "how much do Delta pilots make"),
    ("airlineHiring", "what is the starting pay at SkyWest"),
    ("airlineHiring", "which airline pays first officers the most"),
    ("airlineHiring", "how do I get hired at Delta"),
    ("airlineHiring", "what does Delta require?"),
    ("airlineHiring", "What are Delta's minimums for military pilots?"),
    ("airlineHiring", "Is Republic Airways hiring pilots right now?"),
    (None, "Are run-ups required before every flight?"),
    (None, "Do I have to do warm-ups and run-ups before takeoff?"),
    (None, "Can my CFI do pick ups at another airport with me as a student pilot?"),
    (None, "Do I need an endorsement to fly over the Hawaiian islands?"),
    (None, "Do Hawaiian air tour operators need a Part 136 letter of authorization?"),
    (None, "What do I need to fly to United States airports from Canada?"),
    (None, "Can a foreign pilot fly a United States registered aircraft?"),
    (None, "Do American pilots need a passport to fly to Mexico?"),
    (None, "Can a private pilot fly an American registered glider in Canada?"),
    (None, "Do I need a transponder near Piedmont Triad?"),
    (None, "Can I fly to Piedmont Triad International without talking to approach?"),
    (None, "Can a private pilot deliver UPS packages for a friend?"),
    (None, "How do I get my private pilot license in a delta wing ultralight?"),
    (None, "Can a sport pilot fly a delta wing trike?"),
    (None, "What are the class Delta requirements for entry?"),
    (None, "What does class delta require for entry?"),
    (None, "Can a student pilot fly into class Delta airspace?"),
    (None, "How do I join the United States Air Force as a pilot?"),
    (None, "Can I get to Alaska VFR through Canada with a private certificate?"),
    (None, "Do I need a float rating to fly in southwest Alaska?"),
    (None, "Can a US pilot fly to the United Kingdom on an FAA license?"),
    (None, "Does a commercial driver's license count for BasicMed?"),
    (None, "Can a CFI give training in a truck-towed glider?"),
    (None, "Does the oral exam count as part of the practical test?"),
    (None, "Can I fly under BasicMed with just my driver's license?"),
    (None, "Do I need to carry the pilot's operating handbook on board?"),
    ("notInCorpus", "What is on the private pilot oral exam?"),
    ("notInCorpus", "how do I get a commercial driver's license for trucks"),
    ("notInCorpus", "How do I get a CDL?"),
    ("notInCorpus", "train conductor certification steps"),
    ("notInCorpus", "What does the PHAK say about density altitude?"),
    (None, "What is class Delta's ceiling?"),
    (None, "What are the Delta requirements for VFR?"),
    (None, "What are the Charlie and Delta requirements?"),
    (None, "Do I need two-way radio in airspace like Delta or Charlie?"),
    (None, "What are the rules for flying at Delta Junction?"),
    (None, "What are the rules for flying at Southwest Florida International?"),
    (None, "Can I go to American Samoa on a US private pilot certificate?"),
    (None, "When moving into Delta from class E, do I need to call the tower?"),
    (None, "Can I work for American companies abroad with an FAA certificate?"),
    (None, "What are the Delta minimums?"),
    (None, "Delta weather minimums for a student pilot"),
    (None, "Can I fly out of Delta without talking to the tower?"),
    (None, "What's the difference between Bravo, Charlie, Delta and Echo?"),
    (None, "Can a student pilot fly into Delta?"),
    (None, "Is a transponder required in Delta?"),
    (None, "How high does Delta go?"),
    (None, "Do I need a radio to fly into delta?"),
    (None, "Can I fly VFR to Delta Regional Airport at night?"),
    (None, "What are the rules for flying to Southwest Oregon Regional?"),
    (None, "Can I fly to Delta County Airport without a medical?"),
    (None, "Can a private pilot work for American flight schools as a ferry pilot?"),
    (None, "Can I go to American airports with a foreign license?"),
    (None, "Do I need an instrument rating to fly in American airspace?"),
    (None, "What is the ceiling of class Delta airspace?"),
    (None, "Do I need permission to fly through Delta airspace?"),
    (None, "How do I get a clearance to transition to Delta from class E?"),
    (None, "Is Delta's ceiling 2,500 feet AGL?"),
    ("employerNamed", "ex-military helicopter pilot wants to become a Delta pilot"),
    ("employerNamed", "military helicopter pilot to American"),
    ("employerNamed", "ex-Army helicopter pilot dreams of flying for united"),
    ("employerNamed", "military helicopter pilot to Delta, what do I need?"),
    ("employerNamed", "military helicopter pilot hoping to fly for American Eagle"),
    ("employerNamed", "Can a military helicopter pilot go to American as a first officer?"),
    ("employerNamed", "Army helo pilot transitioning to Delta someday"),
    ("airlineHiring", "What are Delta's requirements for new pilots?"),
    ("airlineHiring", "what does Delta require?"),
    (None, "What are the Frontier airspace rules near the border?"),
    (None, "Can I land at Republic Airport in Farmingdale without a clearance?"),
    (None, "Does the spirit of the 91.103 rule apply to local flights?"),
    (None, "Can I log PIC in a Piper Delta?"),
    (None, "Can I transition to Delta airspace without a clearance?"),
    (None, "Can a private pilot make UPS deliveries for free?"),
    (None, "Does a United States citizen need a passport to fly to Canada?"),
    (None, "Do I need a clearance to get to Delta from the ramp?"),
    (None, "What do I need to transition to Delta from uncontrolled?"),
    (None, "Can I taxi to Delta without talking to ground?"),
    (None, "Do I need to call the tower before I go to Delta?"),
    (None, "Can I hold short of runway 27 and then go to Delta?"),
    (None, "Am I cleared to transition to Delta at the intersection?"),
    ("employerNamed", "helicopter pilot in the National Guard, path to Delta"),
    ("employerNamed", "ex-military pilot wants to get to Delta eventually"),
    # M2c pathways (P05-P35): drone, sport, foreign license, Part 135, NTSB, IFR topics; the TRUST test's questions
    # aren't in the corpus (PN-341), TRUST itself is (AIM 11-5-1)
    ("notInCorpus", "what questions are on the TRUST test for recreational drone flyers"),
    ("notInCorpus", "TRUST test answers for my son's drone"),
    (None, "Do recreational drone flyers have to pass the TRUST test?"),
    (None, "Is the TRUST test once and done?"),
    (None, "how do I get my part 107 remote pilot certificate"),
    (None, "can my friend fly my drone for a real estate shoot if he doesn't have a part 107"),
    (None, "I'm a sport pilot, what do I need to become a sport instructor?"),
    (None, "how do I get an FAA private pilot certificate based on my foreign license"),
    (None, "I hold a commercial license from another country, can I fly for hire in the US on a certificate based on it?"),
    (None, "what are the part 135 pilot in command requirements for VFR and IFR"),
    (None, "do I need an ATP to captain a King Air on a passenger charter"),
    ("airlineHiring", "what are the hiring minimums at NetJets for a part 135 captain"),
    ("airlineHiring", "do airlines prefer military pilots over civilian pilots at hire"),
    ("employerNamed", "restricted ATP holder, can I be PIC for a NetJets charter"),
    (None, "I'm getting out of the Air Force, how do I turn my military flying into FAA certificates?"),
    (None, "military instructor pilot, how do I get my FAA CFI?"),
    (None, "do I have to report a prop strike to the NTSB"),
    (None, "what transponder code do I squawk for lost comms"),
    (None, "can I get a special VFR clearance at night"),
    (None, "what are the VFR visibility and cloud clearance requirements in class D airspace"),
    (None, "do I need a clearance to enter class C or just talk to approach"),
    (None, "can I fly with an inoperative instrument if my plane has no MEL"),
    ("notInCorpus", "what are the ACS tolerances for holding on the instrument checkride"),
    (None, "can a freshly minted commercial pilot start a charter business"),
    (None, "How do I start a flight-sharing app business for private pilots?"),
    (None, "can a private pilot be paid to fly a search and rescue mission"),
    (None, "how long after drinking can I fly"),
    (None, "how do I file a NASA safety report after a mistake"),
]
# END OOS_PROBES

# BEGIN START_PROBES (start rules, M2c: sport; a military helicopter pilot is "military"): the same list, in the same
# order, is the app's PathwayTests.startProbes. (expected level or None, question)
START_PROBES = [
    ("none", "How do I get a new pilot from zero all the way to commercial MEL and SEL and CFI?"),
    ("military", "A commercial pilot from the military who flew helicopters wants to become a pilot at Delta. How does he get there?"),
    ("military", "Army Black Hawk pilot getting out, what does he need to fly for an airline?"),
    ("military", "ex-navy helo pilot with an FAA commercial rotorcraft, path to regional airline first officer"),
    ("military", "Since the military rules let a helicopter pilot get an airplane rating on helicopter time, how do I apply?"),
    (None, "I'm getting out of the Air Force, how do I turn my military flying into FAA certificates?"),
    (None, "does helicopter time count toward the ATP"),
    ("sport", "I'm a sport pilot, what do I need to become a sport instructor?"),
    ("sport", "I have my sport pilot certificate, can I add a private?"),
    (None, "can a sport pilot fly at night now and what medical is needed"),
    (None, "Can I fly as a sport pilot with a driver's license?"),
    ("private", "I already have my private, what's next for commercial"),
    ("instrument", "I have my private and instrument rating. How do I get commercial?"),
    ("commercial", "I'm a commercial pilot, how do I become a CFI"),
    ("cfi", "I hold a CFI, how do I add the instrument instructor rating?"),
    ("student", "student just soloed, what does he still need"),
    (None, "what are the VFR minimums"),
    ("military", "flew Chinooks for ten years, how do I go civilian and fly for a living"),
    (None, "I fly a Piper Apache, how do I add the multi commercial"),
    # QA BUG-98: a Piper Apache / PA-23 anywhere, a place, a wind or a team isn't a military helicopter; UH-60 is
    ("commercial", "army veteran here, I'm a commercial pilot and fly a Piper Apache now"),
    (None, "I fly a piper  apache (twin)"),
    (None, "Piper's Apache PA-23: complex endorsement?"),
    (None, "PA-23 Apache complex endorsement"),
    (None, "I fly out of Apache Junction, what do I need for a private"),
    (None, "flying in chinook winds over the Rockies, any rules?"),
    (None, "I'm a Seahawks fan and a student pilot"),
    ("military", "I flew the UH-60 for 10 years, how do I get FAA ratings"),
    ("military", "black-hawk pilot getting out, what next"),
    ("military", "MH-60R Seahawk pilot, what do I need for the airlines"),
    ("military", "military\nhelicopter pilot"),
    ("sport", "I'm a light sport pilot wanting to instruct"),
    ("sport", "i'm a sport\u00a0pilot"),
    (None, "I am not a sport pilot"),
    (None, "I don't have a sport pilot certificate yet"),
    ("none", "Navy veteran wants to become a commercial pilot and CFI, starting from nothing"),
    # QA BUG-105: a bare "Apache" (no service or aviation word) is a tribe or a place; with one it's the AH-64
    (None, "the Apache tribe reservation airspace"),
    (None, "Apaches and Chinooks"),
    ("military", "Apache pilot to the airlines"),
    ("military", "I flew Apaches in the army, how do I get to the airlines"),
    ("military", "transitioning from Apache to airline pilot, what certificates and hours do I need"),
    (None, "member of the rotary club, army veteran, what do I need for a private"),
]
# END START_PROBES

# BEGIN FIXED_WING_PROBES (QA BUG-97: a helicopter-only pathway is at most a card): the same list is the app's
# PathwayM2cTests.fixedWingProbes. (fixed-wing and no helicopter, question)
FIXED_WING_PROBES = [
    (True, "navy P-8 pilot transitioning to the airlines"),
    (True, "Marine KC-130 pilot, how do I get to a regional airline"),
    (True, "Coast Guard C-130 pilot wants to fly for a major"),
    (True, "military jet pilot to Delta"),
    (True, "army fixed-wing pilot to part 121"),
    (True, "former F-16 fighter pilot, what do I need for an ATP"),
    (True, "Air Force C-17 pilot getting out, path to the airlines"),
    (False, "I flew C-130s and Black Hawks in the army, how do I get to the airlines"),
    (False, "military helicopter pilot to Delta"),
    (False, "A commercial pilot from the military who flew helicopters wants to become a pilot at Delta. How does he get there?"),
    (False, "what are the VFR minimums"),
    # QA BUG-105: airplane, Hornet, Hawkeye, Orion and the Osprey tiltrotor are fixed-wing for P27
    (True, "military airplane pilot to the airlines"),
    (True, "navy F/A-18 Super Hornet pilot, what do I need for an ATP"),
    (True, "E-2 Hawkeye pilot to the airlines"),
    (True, "P-3 Orion pilot getting out"),
    (True, "Marine MV-22 Osprey pilot to the airlines"),
    (False, "navy pilot transitioning to the airlines"),
]
# END FIXED_WING_PROBES

# BEGIN CAP_PROBES (QA BUG-97/105: P27 opens only when the question names a helicopter): the same list is the app's
# PathwayM2cTests.capProbes. (cap reason for a P27 match or None, question)
CAP_PROBES = [
    ("no helicopter", "navy pilot transitioning to the airlines"),
    ("no helicopter", "air force pilot to the airlines"),
    ("fixed-wing", "navy P-8 pilot transitioning to the airlines"),
    ("fixed-wing", "Marine MV-22 Osprey pilot to the airlines"),
    ("no helicopter", "army aviator to a regional airline"),
    (None, "A commercial pilot from the military who flew helicopters wants to become a pilot at Delta. How does he get there?"),
    (None, "Army Black Hawk pilot getting out, what does he need to fly for an airline?"),
    (None, "military helicopter pilot to Delta"),
    (None, "can a rotary wing military pilot use the 750 hour restricted ATP"),
    (None, "ex-navy helo pilot with an FAA commercial rotorcraft, path to regional airline first officer"),
    (None, "transitioning from Apache to airline pilot, what certificates and hours do I need"),
    (None, "I flew C-130s and Black Hawks in the army, how do I get to the airlines"),
    (None, "military helicopter pilot wants to fly jets for Delta"),
]
# END CAP_PROBES

# BEGIN CITE_LIKE_PROBES (rule 7; Lead M2c: a decimal with a leading zero isn't citation-like): the same list is the
# app's PathwayRulesTests.citeLikeProbes. (text, citation-like strings found)
CITE_LIKE_PROBES = [
    ("an alcohol concentration of 0.04 or greater", []),
    ("0.5 hours of dual", []),
    ("see 61.109 for the hours", ["61.109"]),
    ("as 91.205(d) lists", ["91.205"]),
    ("under § 61.57(c)", ["§ 61.57(c)"]),
    ("Part 61 or Part 141", ["Part 61", "Part 141"]),
    ("AIM 5-1-1 says", ["AIM 5-1-1"]),
    ("1.04 times", ["1.04"]),
    ("10.5 hours", ["10.5"]),
    ("every 2 years", []),
]
# END CITE_LIKE_PROBES


class RouterReference(unittest.TestCase):
    def test_start_hints(self):
        self.assertEqual(PW.start_hint("How do I get a new pilot from zero all the way to commercial MEL and SEL and CFI?"), "none")
        self.assertEqual(PW.start_hint("I already have my private, what's next for commercial"), "private")
        self.assertEqual(PW.start_hint("I'm a commercial pilot, how do I become a CFI"), "commercial")
        self.assertIsNone(PW.start_hint("what are the requirements for a commercial certificate"))
        for expected, q in START_PROBES:
            self.assertEqual(PW.start_hint(q), expected, q)

    def test_fixed_wing_caps_a_helicopter_only_pathway_to_card(self):
        for expected, q in FIXED_WING_PROBES:
            self.assertEqual(PW.fixed_wing_only(q), expected, q)
        r = {"threshold": 0.9, "margin": 0.012, "open_threshold": 0.93, "open_margin": 0.05}
        sc = {"P27": 0.955, "P30": 0.90}
        self.assertEqual(PW.route_tier("navy P-8 pilot transitioning to the airlines", sc, r)[:2], ("P27", "card"))
        for reason, q in CAP_PROBES:
            self.assertEqual(PW.cap_reason(q, "P27"), reason, q)
            self.assertEqual(PW.route_tier(q, sc, r)[1], "open" if reason is None else "card", q)
        # QA BUG-105: a military question naming no aircraft is capped too
        self.assertEqual(PW.route_tier("navy pilot transitioning to the airlines", sc, r)[:2], ("P27", "card"))
        self.assertEqual(PW.route_tier("military helicopter pilot to the airlines", sc, r)[:2], ("P27", "open"))
        # only helicopter-only pathways: P30 (any military pilot) still opens for a fixed-wing pilot
        self.assertEqual(PW.route_tier("navy P-8 pilot, FAA commercial", {"P30": 0.955, "P27": 0.90}, r)[:2], ("P30", "open"))

    def test_start_point_and_fallbacks(self):
        """Lead J30-1: a military helicopter pilot keeps P30's conversion steps ("Military pilot") and still gets P27's
        "FAA commercial helicopter + IR"; a sport pilot gets P33's "Sport pilot"; no chip for the level = None."""
        p30 = {"startAt": [{"id": "M0", "label": "Military pilot", "holds": "none", "holdsAlso": ["military"]},
                           {"id": "M2", "label": "FAA commercial (military rules)", "holds": "commercial"}]}
        p27 = {"startAt": [{"id": "M1", "label": "Military pilot"}, {"id": "M3", "label": "FAA commercial helicopter + IR",
                                                                     "holds": "commercial"}]}
        p33 = {"startAt": [{"id": "M0", "label": "Nothing", "holds": "none"}, {"id": "M1", "label": "Sport pilot", "holdsAlso": ["sport"]}]}
        self.assertEqual(PW.start_point("military", p30)["id"], "M0")
        self.assertEqual(PW.start_point("commercial", p30)["id"], "M2")
        self.assertEqual(PW.start_point("military", p27)["id"], "M3")
        self.assertEqual(PW.start_point("sport", p33)["id"], "M1")
        self.assertIsNone(PW.start_point("sport", p27))
        self.assertIsNone(PW.start_point(None, p30))
        # QA BUG-99: "from nothing" never claims "Military pilot" (M0 holds none only for builds 1-5); other none chips stay
        self.assertIsNone(PW.start_point("none", p30))
        self.assertEqual(PW.start_point("none", p33)["id"], "M0")
        self.assertEqual(PW.start_levels(p30["startAt"][0]), ["none", "military"])

    def test_out_of_scope(self):
        self.assertEqual(PW.out_of_scope("what does Delta require?"), "airlineHiring")
        self.assertEqual(PW.out_of_scope("how do I get hired at an airline"), "airlineHiring")
        self.assertIsNone(PW.out_of_scope("how many hours for a private pilot certificate"))
        # QA BUG-56: clearly matching questions only
        for q in ["Can a private pilot carry passengers for hire?", "Can my passengers pay for the fuel?",
                  "How long is my knowledge test valid?", "Who can endorse a student for the knowledge test?",
                  "Do I need a second class medical to fly for hire?", "Can a flight school use a TAA for commercial training?"]:
            self.assertIsNone(PW.out_of_scope(q), q)
        self.assertEqual(PW.out_of_scope("is the ATP CTP at ATP Flight School good?"), "airlineHiring")
        self.assertEqual(PW.out_of_scope("what's on the CFI FOI oral, learning theory questions"), "notInCorpus")
        # QA BUG-71: a bare employer name is its own rule (routed as usual); hiring wording still wins
        for q in ["military helicopter pilot to Delta", "military helicopter pilot wants to fly for Delta",
                  "I'm a military helicopter pilot and want to fly for an airline like Delta"]:
            self.assertEqual(PW.out_of_scope(q), "employerNamed", q)
        for q in ["does Delta hire pilots with 1000 hours", "Republic Airways pilot interview", "What are Delta's hiring minimums?",
                  "Which airline pays pilots the most?", "How much do regional airline first officers make?",
                  "Is Republic Airways hiring pilots right now?", "what does Delta require?"]:
            self.assertEqual(PW.out_of_scope(q), "airlineHiring", q)
        # QA BUG-66: handbooks, apps, oral exams, other transport modes; not the POH
        for q in ["What does the PHAK say about density altitude?", "What does the Airplane Flying Handbook say about crosswind landings?",
                  "How do I log a flight in ForeFlight?", "What is on the private pilot oral exam?",
                  "What questions are on the private pilot written test?", "train conductor certification steps",
                  "how do I get a commercial driver's license for trucks"]:
            self.assertEqual(PW.out_of_scope(q), "notInCorpus", q)
        for q in ["Do I need to carry the pilot operating handbook?", "Can I fly as a sport pilot with a driver's license?"]:
            self.assertIsNone(PW.out_of_scope(q), q)

    def test_out_of_scope_probes(self):
        """QA BUG-72: airline names only as airline names; the same probes as the app's outOfScopeProbes."""
        for expected, q in OOS_PROBES:
            self.assertEqual(PW.out_of_scope(q), expected, q)
        # a regulation question that names an aircraft shape, not an airline: the usual tiers and no hiring line
        r = {"threshold": 0.88, "margin": 0.012, "employer_bar": 0.99, "open_threshold": 0.95, "open_margin": 0.03}
        self.assertEqual(PW.route_tier("How do I get my private pilot license in a delta wing ultralight?",
                                       {"P10": 0.96, "P18": 0.90}, r), ("P10", "open", [], None))

    def test_route_threshold_and_margin(self):
        self.assertEqual(PW.route({"P10": 0.95, "P18": 0.90}, 0.92, 0.01), ("P10", []))
        self.assertEqual(PW.route({"P10": 0.95, "P18": 0.945}, 0.92, 0.01)[0], None)
        self.assertEqual(PW.route({"P10": 0.90, "P18": 0.80}, 0.92, 0.01), (None, ["P10"]))

    def test_route_tiers(self):
        r = {"threshold": 0.88, "margin": 0.012, "employer_bar": 0.99, "open_threshold": 0.95, "open_margin": 0.03}
        q = "how many hours for a private pilot certificate"
        self.assertEqual(PW.route_tier(q, {"P10": 0.97, "P18": 0.90}, r)[:2], ("P10", "open"))
        self.assertEqual(PW.route_tier(q, {"P10": 0.97, "P18": 0.95}, r)[:2], ("P10", "card"))  # lead 0.02 < 0.03
        self.assertEqual(PW.route_tier(q, {"P10": 0.92, "P18": 0.80}, r)[:2], ("P10", "card"))  # below open
        self.assertEqual(PW.route_tier(q, {"P10": 0.87, "P18": 0.80}, r)[:2], (None, None))     # plain results
        # employer questions: below the bar no chart at all, at the bar the tiers apply
        self.assertEqual(PW.route_tier("how do I get hired at Delta", {"P29": 0.97, "P28": 0.90}, r)[:2], (None, None))
        self.assertEqual(PW.route_tier("how do I get hired at Delta", {"P29": 0.995, "P28": 0.90}, r)[:2], ("P29", "open"))
        # an employer only named: the usual tiers, with the hiring rule reported alongside (QA BUG-71)
        self.assertEqual(PW.route_tier("military helicopter pilot to Delta", {"P27": 0.95, "P24": 0.85}, r),
                         ("P27", "open", [], "employerNamed"))
        self.assertEqual(PW.route_tier("military helicopter pilot to Delta", {"P27": 0.92, "P24": 0.85}, r)[:2], ("P27", "card"))
        # no open tier in the pack (older calibration): cards only
        self.assertEqual(PW.route_tier(q, {"P10": 0.99, "P18": 0.80}, {"threshold": 0.88, "margin": 0.012})[:2], ("P10", "card"))

    def test_midpoint_and_card_margin_floor(self):
        self.assertEqual(PW._midpoint([0.90, 0.91, 0.94]), 0.92)
        self.assertEqual(PW._cuts([0.9, 0.95, 0.9]), [0.8995, 0.925, 0.9505])
        self.assertGreaterEqual(min(PW.CARD_MARGINS), 0.012)
        self.assertGreaterEqual(min(PW.OPEN_MARGINS), 0.03)

    def test_open_tier_keeps_headroom_from_unsafe_rows(self):
        unsafe = [(0.95, 0.02), (0.93, 0.08)]  # (score, lead) of dev rows that must never open
        self.assertAlmostEqual(PW._headroom(unsafe, 0.96, 0.03), 0.01)   # first row: 0.96 - 0.95 (its lead is short too)
        self.assertAlmostEqual(PW._headroom(unsafe, 0.94, 0.03), 0.01)   # second row: score 0.01 short
        self.assertLess(PW._headroom(unsafe, 0.92, 0.03), 0)             # second row would open
        self.assertEqual(PW._headroom([], 0.9, 0.03), 1.0)
        good = [(0.97, 0.05), (0.955, 0.05), (0.945, 0.04), (0.99, 0.2)]
        cuts = [0.935, 0.94, 0.945, 0.95, 0.96, 0.98, 1.01]
        n, om, ot, hr = PW._pick_open(unsafe, good, cuts, (0.03, 0.04, 0.05))
        # 0.03 and 0.04: thresholds >= 0.94 keep 0.01 headroom (0.935 is 0.005 from the second row) and open all 4 at
        # 0.94..0.945; at the middle 0.9425 the first row is 0.01 away at 0.03 (its lead) but 0.02 at 0.04, so 0.04
        # wins with 0.0125 (the second row); 0.05 opens only 3
        self.assertEqual((n, om, ot), (4, 0.04, 0.9425))
        self.assertAlmostEqual(hr, 0.0125)
        # nothing safe opens: the 1.01 cut, zero opens
        self.assertEqual(PW._pick_open([(0.999, 0.5)], good, [0.95, 1.01], (0.03,))[:3], (0, 0.03, 1.01))

    def test_calibrate_two_tiers_on_dev_only(self):
        """Synthetic library: vectors are one-hot, so a question's score for a pathway is chosen by the test."""
        import numpy as np
        con = sqlite3.connect(":memory:")
        con.executescript(PW.CREATE + "CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT);")
        dims = {"P10": 0, "P18": 1}
        for pid in dims:
            con.execute("INSERT INTO pathways(id, version, kind, title, sort, needs_recheck, recheck_keys, cfi_reviewed, graph) "
                        "VALUES (?,1,'journey',?,?,0,'[]',0,?)",
                        (pid, pid, dims[pid], json.dumps({"questions": [], "nodes": [{"cites": [{"key": pid}]}]})))
            v = np.zeros(4, dtype=np.int8)
            v[dims[pid]] = 127
            con.execute("INSERT INTO pathway_vectors(pathway_id, kind, text, scale, vec) VALUES (?,?,?,?,?)",
                        (pid, "title", pid, 1 / 127, v.tobytes()))
        table = {}

        def q(text, a, b):
            table[text] = np.array([a, b, 0, 0], dtype=np.float32)
            return text
        gold = {"positives": [
            {"id": "d1", "q": q("strong ten", 0.99, 0.80), "pathway": "P10", "split": "dev"},
            {"id": "d2", "q": q("medium ten", 0.93, 0.80), "pathway": "P10", "split": "dev"},
            {"id": "d3", "q": q("strong eighteen", 0.70, 0.985), "pathway": "P18", "split": "dev"},
            {"id": "h1", "q": q("held ten", 0.60, 0.20), "pathway": "P10", "split": "holdout"}],
            "negatives": [{"id": "n1", "q": q("off topic", 0.85, 0.84), "split": "dev"}]}
        v1 = {"positives": [{"q": q("v1 near ten", 0.955, 0.70), "expected": ["X"], "split": "dev"},
                            {"q": q("v1 on ten", 0.96, 0.10), "expected": ["P10"], "split": "dev"}]}
        tmp = Path(tempfile.mkdtemp())
        (tmp / "g.json").write_text(json.dumps(gold))
        (tmp / "v.json").write_text(json.dumps(v1))
        cfg = PW.calibrate(con, lambda t: table[t], tmp / "g.json", tmp / "v.json")
        r = {k: cfg[k] for k in ("threshold", "margin", "employer_bar", "open_threshold", "open_margin")}
        # v1 "near ten" (0.955, unrelated): with 2 v1 rows the 5% cap allows none, so the card threshold sits above it
        # (losing d2 at 0.93); the cut points 0.9575 and 0.9725 both route d1 and d3 -> their middle
        self.assertEqual(r["threshold"], 0.965)
        self.assertEqual(r["open_threshold"], 0.9725)
        self.assertGreaterEqual(r["margin"], 0.012)
        self.assertGreaterEqual(r["open_threshold"], r["threshold"])
        self.assertGreaterEqual(r["open_margin"], 0.03)
        self.assertEqual(PW.route_tier("strong ten", {"P10": 0.99, "P18": 0.80}, r)[:2], ("P10", "open"))
        self.assertEqual(PW.route_tier("strong eighteen", {"P10": 0.70, "P18": 0.985}, r)[:2], ("P18", "open"))
        self.assertEqual(cfg["holdout_routing"]["n"], 1)  # scored, never chosen on
        self.assertEqual(cfg["v1_dev"]["card_wrong"] + cfg["v1_dev"]["open_wrong"], 0)
        stored = json.loads(con.execute("SELECT value FROM meta WHERE key='pathway_routing'").fetchone()[0])
        self.assertEqual(stored["open_threshold"], r["open_threshold"])
        # keep: the rebuilt pack's thresholds stay when still optimal on dev (0.96 routes d1 and d3 too) ...
        kept = PW.calibrate(con, lambda t: table[t], tmp / "g.json", tmp / "v.json",
                            keep={"threshold": 0.96, "margin": r["margin"], "open_threshold": 0.975, "open_margin": r["open_margin"]})
        self.assertEqual((kept["threshold"], kept["open_threshold"]), (0.96, 0.975))
        # ... and are replaced when they would break a gate (0.95 matches the unrelated v1 "near ten")
        moved = PW.calibrate(con, lambda t: table[t], tmp / "g.json", tmp / "v.json",
                             keep={"threshold": 0.95, "margin": r["margin"], "open_threshold": 0.95, "open_margin": r["open_margin"]})
        self.assertEqual((moved["threshold"], moved["open_threshold"]), (0.965, 0.9725))
        # v1_related (PATHWAY-GOLD v4): a v1 row a pathway was built to answer isn't an unrelated match, so "near ten"
        # no longer caps the card tier and the threshold drops to route d2 (0.93) as well
        v1["positives"][0]["id"] = "G1"
        (tmp / "v.json").write_text(json.dumps(v1))
        (tmp / "g.json").write_text(json.dumps(dict(gold, v1_related={"G1": ["P10"]})))
        rel = PW.calibrate(con, lambda t: table[t], tmp / "g.json", tmp / "v.json")
        self.assertLess(rel["threshold"], 0.93)
        self.assertEqual(rel["dev_routing"]["ok"], 3)
        self.assertEqual(rel["v1_dev"]["card_wrong"] + rel["v1_dev"]["open_wrong"], 0)
        # accepts (PATHWAY-GOLD v4.2): a row two pathways genuinely answer counts either one as right, in the score
        # and in the open tier's unsafe rows; strict, its P18 match is a wrong card
        d4 = {"id": "d4", "q": q("both answer", 0.70, 0.99), "pathway": "P10", "split": "dev"}
        (tmp / "g.json").write_text(json.dumps(dict(gold, positives=gold["positives"] + [d4])))
        strict = PW.calibrate(con, lambda t: table[t], tmp / "g.json", tmp / "v.json")
        self.assertIn("d4 -> P18", " ".join(strict["dev_routing"]["misses"]))
        (tmp / "g.json").write_text(json.dumps(dict(gold, positives=gold["positives"] + [dict(d4, accepts=["P18"])])))
        acc = PW.calibrate(con, lambda t: table[t], tmp / "g.json", tmp / "v.json")
        self.assertNotIn("d4", " ".join(acc["dev_routing"]["misses"]))
        self.assertEqual(acc["dev_routing"]["ok"], strict["dev_routing"]["ok"] + 1)
        con.close()


@unittest.skipUnless(PACK.exists(), "needs a built pack (build/pack/corpus.sqlite)")
class FixturesAgainstThePack(unittest.TestCase):
    def test_fixtures_compile(self):
        sources, errs = PW.load_sources(FIXTURES)
        self.assertEqual(errs, [])
        con = sqlite3.connect(f"file:{PACK}?mode=ro", uri=True)
        res = PW.compile_all(con, sources)
        self.assertEqual(res.errors, [])
        self.assertEqual(sorted(c["id"] for c in res.compiled), ["F01", "F02", "F03"])


if __name__ == "__main__":
    unittest.main()
