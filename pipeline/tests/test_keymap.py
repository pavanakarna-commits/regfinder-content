"""BUG-95: the old-key -> new-key map (pipeline/keymap.py) on small synthetic packs.

Every case asks two things: the confident change IS mapped, and nothing uncertain is (the app then shows
"Not in this edition", which is always safe)."""
from __future__ import annotations

import json
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import keymap as K  # noqa: E402

FILL = ("pilots shall maintain the assigned altitude and heading unless otherwise instructed by air traffic control "
        "or when a deviation is required for safety of flight in visual meteorological conditions")


def para(topic: str, n: int = 3) -> str:
    """A distinctive paragraph: the topic woven into enough unique words to clear MIN_SHINGLES."""
    return " ".join(f"{topic} item{i} {topic.lower()}x{i} detail{i}{topic[:3]}" for i in range(n * 4))


def make_db(path: Path, units: list[tuple]) -> Path:
    """units: (doc, key, title, [block texts], optional [table rows of cell texts])."""
    con = sqlite3.connect(path)
    con.executescript("""
        CREATE TABLE node(id INTEGER PRIMARY KEY, doc_id TEXT, key TEXT UNIQUE, title TEXT);
        CREATE TABLE block(id INTEGER PRIMARY KEY, node_id INTEGER, seq INTEGER, text TEXT, table_id INTEGER, figure_id INTEGER);
        CREATE TABLE tbl(id INTEGER PRIMARY KEY, cells TEXT);
        CREATE TABLE figure(id INTEGER PRIMARY KEY, number TEXT, title TEXT, alt TEXT);
    """)
    for nid, u in enumerate(units, 1):
        doc, key, title, blocks = u[:4]
        con.execute("INSERT INTO node VALUES (?,?,?,?)", (nid, doc, key, title))
        seq = 0
        for seq, t in enumerate(blocks):
            con.execute("INSERT INTO block(node_id, seq, text) VALUES (?,?,?)", (nid, seq, t))
        if len(u) > 4:
            cur = con.execute("INSERT INTO tbl(cells) VALUES (?)", (json.dumps([[{"t": c} for c in r] for r in u[4]]),))
            con.execute("INSERT INTO block(node_id, seq, text, table_id) VALUES (?,?,?,?)", (nid, seq + 1, "", cur.lastrowid))
    con.commit()
    con.close()
    return path


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def run_diff(self, old: list[tuple], new: list[tuple]) -> tuple[dict, dict]:
        m, rows, _ = K.compute(make_db(self.d / "old.sqlite", old), make_db(self.d / "new.sqlite", new))
        return m, {r["old"]: r for r in rows}


PCG_COMMON = [("PCG", f"P/CG TERM {i}", f"TERM {i}", [f"TERM {i}– " + para(f"Common{i}")]) for i in range(6)]


class PCGTests(Base):
    def test_rename_with_same_definition_is_followed(self):
        old = PCG_COMMON + [("PCG", "P/CG SPECIALIST", "SPECIALIST", ["SPECIALIST– " + para("Specialist")])]
        new = PCG_COMMON + [("PCG", "P/CG SPECIALIST–PROVIDED SERVICES", "SPECIALIST–PROVIDED SERVICES",
                             ["SPECIALIST–PROVIDED SERVICES– " + para("Specialist")])]
        m, rows = self.run_diff(old, new)
        self.assertEqual(m, {"P/CG SPECIALIST": "P/CG SPECIALIST–PROVIDED SERVICES"})
        self.assertEqual(rows["P/CG SPECIALIST"]["why"], "move:text")

    def test_dropped_term_never_moves_to_a_sibling_that_shares_sentences(self):
        shared = "A standard instrument approach procedure in which an electronic glideslope or other type of " \
                 "glidepath is not provided " + para("Approach", 2)
        old = PCG_COMMON + [
            ("PCG", "P/CG PRECISION APPROACH PROCEDURE", "PRECISION APPROACH PROCEDURE",
             ["PRECISION APPROACH PROCEDURE– " + shared + " " + para("Precision", 2)]),
            ("PCG", "P/CG NONPRECISION APPROACH PROCEDURE", "NONPRECISION APPROACH PROCEDURE",
             ["NONPRECISION APPROACH PROCEDURE– " + shared + " " + para("Nonprecision", 2)])]
        new = [u for u in old if u[1] != "P/CG PRECISION APPROACH PROCEDURE"]
        m, rows = self.run_diff(old, new)
        self.assertEqual(m, {})
        self.assertEqual(rows["P/CG PRECISION APPROACH PROCEDURE"]["why"], "uncertain")

    def test_near_miss_rename_is_left_out(self):
        # TERMINAL VFR RADAR SERVICE -> VFR RADAR SERVICE in pack 18: 0.74 Jaccard, a rename plus an edit. Not certain.
        body = para("Radar", 4)
        old = PCG_COMMON + [("PCG", "P/CG TERMINAL VFR RADAR SERVICE", "TERMINAL VFR RADAR SERVICE", [body])]
        new = PCG_COMMON + [("PCG", "P/CG VFR RADAR SERVICE", "VFR RADAR SERVICE",
                             [body.rsplit(" ", 14)[0] + " " + para("Edited", 1)])]
        m, rows = self.run_diff(old, new)
        self.assertEqual(m, {})
        self.assertLess(rows["P/CG TERMINAL VFR RADAR SERVICE"]["best_jaccard"], K.MOVE_JACCARD)

    def test_two_old_terms_with_the_same_text_are_ambiguous(self):
        body = para("Twin", 3)
        old = PCG_COMMON + [("PCG", "P/CG TWIN A", "TWIN A", [body]), ("PCG", "P/CG TWIN B", "TWIN B", [body])]
        new = PCG_COMMON + [("PCG", "P/CG TWIN", "TWIN", [body])]
        m, _ = self.run_diff(old, new)
        self.assertEqual(m, {})

    def test_split_entries_merged_into_the_term_that_gained_them(self):
        types, intensity = "Types of icing are: " + para("Rime", 2), "Intensity of icing: " + para("Trace", 3)
        old = PCG_COMMON + [("PCG", "P/CG ICING", "ICING", ["ICING– The accumulation of airframe ice."]),
                            ("PCG", "P/CG Types of icing are", "Types of icing are", [types]),
                            ("PCG", "P/CG Intensity of icing", "Intensity of icing", [intensity])]
        new = PCG_COMMON + [("PCG", "P/CG ICING", "ICING", ["ICING– The accumulation of airframe ice.", types, intensity])]
        m, rows = self.run_diff(old, new)
        self.assertEqual(m, {"P/CG Types of icing are": "P/CG ICING", "P/CG Intensity of icing": "P/CG ICING"})
        self.assertEqual({rows[k]["why"] for k in m}, {"merge"})

    def test_no_merge_into_a_term_that_already_held_the_text(self):
        note = "Note: " + para("Severe", 2)
        old = PCG_COMMON + [("PCG", "P/CG ICING", "ICING", ["ICING– ice.", note]),
                            ("PCG", "P/CG SEVERE ICING NOTE", "SEVERE ICING NOTE", [note])]
        new = [u for u in old if u[1] != "P/CG SEVERE ICING NOTE"]
        m, rows = self.run_diff(old, new)
        self.assertEqual(m, {})
        self.assertIn("merge_rejected", rows["P/CG SEVERE ICING NOTE"])

    def test_short_term_moves_only_by_dash_rewrite(self):
        old = PCG_COMMON + [("PCG", "P/CG BACK‐TAXI", "BACK‐TAXI", ["BACK‐TAXI– A term used by air traffic."]),
                            ("PCG", "P/CG ARTCC", "ARTCC", ["ARTCC– See AIR ROUTE TRAFFIC CONTROL CENTER."])]
        new = PCG_COMMON + [("PCG", "P/CG BACK-TAXI", "BACK-TAXI", ["BACK-TAXI– A term used by air traffic."]),
                            ("PCG", "P/CG ARTCC (EN ROUTE)", "ARTCC (EN ROUTE)", ["ARTCC (EN ROUTE)– See AIR ROUTE TRAFFIC CONTROL CENTER."])]
        m, rows = self.run_diff(old, new)
        self.assertEqual(m, {"P/CG BACK‐TAXI": "P/CG BACK-TAXI"})
        self.assertEqual(rows["P/CG BACK‐TAXI"]["why"], "rewrite")

    def test_numbered_duplicate_that_shifted_is_followed_or_retired(self):
        a, b, c = para("FixA", 2), para("FixB", 2), para("FixC", 2)
        old = PCG_COMMON + [("PCG", "P/CG OUTER FIX", "OUTER FIX", [a]), ("PCG", "P/CG OUTER FIX (2)", "OUTER FIX", [b])]
        # a new same-named entry comes second: old (2) is now (3)
        new = PCG_COMMON + [("PCG", "P/CG OUTER FIX", "OUTER FIX", [a]), ("PCG", "P/CG OUTER FIX (2)", "OUTER FIX", [c]),
                            ("PCG", "P/CG OUTER FIX (3)", "OUTER FIX", [b])]
        m, _ = self.run_diff(old, new)
        self.assertEqual(m, {"P/CG OUTER FIX (2)": "P/CG OUTER FIX (3)"})


def aim(sec: str, n: int, title: str, body: str) -> tuple:
    return ("AIM", f"AIM {sec}-{n}", title, [body])


SEC = [aim("5-4", i, f"Title {w}", para(w, 3)) for i, w in enumerate(
    ["General", "Approach", "Holding", "Missed", "Visual", "Contact", "Circling", "Landing"], 1)]


class AIMTests(Base):
    def test_inserted_paragraph_renumbers_the_rest(self):
        new = SEC[:3] + [aim("5-4", 4, "Brand New Topic", para("Novelty", 3))] + \
            [aim("5-4", i + 1, t, b[0]) for (_, k, t, b) in SEC[3:] for i in [int(k.rsplit("-", 1)[1])]]
        m, _ = self.run_diff(SEC, new)
        self.assertEqual(m, {f"AIM 5-4-{i}": f"AIM 5-4-{i + 1}" for i in range(4, 9)})

    def test_deleted_paragraph_retires_its_reused_key(self):
        new = SEC[:3] + [aim("5-4", int(k.rsplit("-", 1)[1]) - 1, t, b[0]) for (_, k, t, b) in SEC[4:]]
        m, rows = self.run_diff(SEC, new)
        exp = {f"AIM 5-4-{i}": f"AIM 5-4-{i - 1}" for i in range(5, 9)}
        exp["AIM 5-4-4"] = None   # 5-4-4 now names the old 5-4-5: without this the app would open the wrong paragraph
        self.assertEqual(m, exp)
        self.assertEqual(rows["AIM 5-4-4"]["why"], "retired")

    def test_retitled_and_edited_in_place_is_the_same_paragraph(self):
        old = SEC + [aim("4-1", 18, "Terminal Radar Services for VFR Aircraft", para("Radar", 3))]
        body = para("Radar", 3).split()
        new = SEC + [aim("4-1", 18, "Radar Services for VFR Aircraft", " ".join(body[:30] + ["edited"] + body[30:]))]
        m, _ = self.run_diff(old, new)
        self.assertEqual(m, {})

    def test_heavily_edited_paragraph_moved_by_its_unique_title(self):
        body = para("Wake", 4).split()
        old = SEC + [aim("7-4", 3, "Wake Turbulence Separations", " ".join(body))]
        edited = " ".join(body[: len(body) * 2 // 3] + para("Rewrite", 1).split())
        new = SEC + [aim("7-4", 3, "Something Else", para("Other", 3)), aim("7-4", 4, "Wake Turbulence Separations", edited)]
        m, rows = self.run_diff(old, new)
        self.assertEqual(m, {"AIM 7-4-3": "AIM 7-4-4"})
        self.assertEqual(rows["AIM 7-4-3"]["why"], "move:title")

    def test_table_only_paragraph_is_matched_by_its_cells(self):
        rows_ = [[f"cell {w} {i}" for w in ("TAF", "METAR", "Explanation", "Forecast")] for i in range(12)]
        old = SEC + [("AIM", "AIM 7-1-28", "Key to TAF", [], rows_)]
        new = SEC + [("AIM", "AIM 7-1-28", "Something new", [para("New", 3)]), ("AIM", "AIM 7-1-29", "Key to TAF", [], rows_)]
        m, _ = self.run_diff(old, new)
        self.assertEqual(m, {"AIM 7-1-28": "AIM 7-1-29"})


class ManifestFieldTests(Base):
    def write(self, step: dict) -> Path:
        p = self.d / "step.json"
        p.write_text(json.dumps(step))
        return p

    def test_appends_to_the_previous_steps(self):
        prev = [{"from": 18, "to": 19, "map": {"AIM 1-1-1": "AIM 1-1-2"}}]
        f = K.manifest_field(self.write({"from": 19, "map": {"P/CG A": "P/CG B"}, "previous_steps": prev,
                                         "previous_format": 1}), 21)
        self.assertEqual(f, {"format": 1, "baseline": 19,
                             "steps": prev + [{"from": 19, "to": 21, "map": {"P/CG A": "P/CG B"}}]})

    def test_empty_map_adds_no_step_but_records_the_baseline(self):
        self.assertEqual(K.manifest_field(self.write({"from": 18, "map": {}, "previous_steps": []}), 19),
                         {"format": 1, "baseline": 18, "steps": []})
        self.assertIsNone(K.manifest_field(self.d / "missing.json", 19))

    def test_keeps_previous_steps_when_nothing_changed(self):
        prev = [{"from": 18, "to": 19, "map": {"AIM 1-1-1": None}}]
        f = K.manifest_field(self.write({"from": 19, "map": {}, "previous_steps": prev}), 20)
        self.assertEqual(f["steps"], prev)

    def test_refuses_a_pack_not_newer_than_its_baseline(self):
        with self.assertRaises(SystemExit):
            K.manifest_field(self.write({"from": 19, "map": {"a": "b"}, "previous_steps": []}), 19)

    def test_refuses_a_step_computed_for_another_pack(self):
        db = make_db(self.d / "p.sqlite", PCG_COMMON)
        good = {"from": 18, "map": {"a": "b"}, "previous_steps": [], "units_digest": K.units_digest(db)}
        self.assertEqual(K.manifest_field(self.write(good), 19, db)["steps"][0]["to"], 19)
        with self.assertRaises(SystemExit):
            K.manifest_field(self.write({**good, "units_digest": "0" * 64}), 19, db)

    def test_refuses_an_unknown_previous_format(self):
        with self.assertRaises(SystemExit):
            K.manifest_field(self.write({"from": 18, "map": {}, "previous_steps": [], "previous_format": 2}), 19)


class FoldTests(unittest.TestCase):
    def test_matches_the_app_rules(self):
        self.assertEqual(K.fold("P/CG BACK‐TAXI"), K.fold("p/cg back-taxi"))
        self.assertEqual(K.fold("FIG 7−1−22"), "FIG 7-1-22")
        self.assertEqual(K.fold("PILOT’S­DISCRETION"), "PILOT'SDISCRETION")


if __name__ == "__main__":
    unittest.main()
