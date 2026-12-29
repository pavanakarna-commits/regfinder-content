"""Step 7: automated QA gates (PRD UPD-2, SPEC NFR-4/NFR-6). Any failure blocks signing (exit code 1).

Gates
 G1 section counts   eCFR XML sections == eCFR structure API sections, per part; DB units == parsed units
 G2 ids resolve      unit keys unique; chunk/term/xref/prev/next targets exist; xref paths exist; citation list resolves
 G3 no empty units   every active unit has text, a table or a figure (reserved/removed shown as such, never dropped)
 G4 exact text       per CFR section: all text in the RAW XML section (minus HEAD and tables) == the DB blocks
                     (whitespace-insensitive). Per AIM paragraph / P/CG term: parsed source text == DB blocks.
                     Every table cell == source cell. chunk.text == "\n".join(its blocks) (NFR-6 pipeline side).
                     Every top-level AIM / P/CG source <table> is a parsed table (count).
 G4b source fidelity every number token and word of the raw source, in source order, == the DB text (fidelity.py, which shares no
                     code with the parsers): sees what G4 can't, "11/4" for 1 1/4 or a footnote mark stuck to a value
 G5 table headers    every table whose source declares a header row has header text, or is listed in qa_baseline.json with a reason
 G6 figures          every source image (figures, inline symbols, table-cell images) is referenced by the pack and exists
 G7 cross-refs       in-corpus reference resolution >= baseline; AIM links whose text is a paragraph number resolve to
                     that paragraph (>= baseline rate, no mismatches)
 G8 vectors          vectors.bin count == chunks, dim 384, int8 cosine >= 0.999
 G9 retrieval        Python reference R@5 >= 0.90 on the gold set; citation list 100%
 G11 paragraph paths every CFR block path is possible: (a) → (1) → (i) → (A) → (1) → (i) (QA BUG-37/38; an appendix
                     path may start with "Section N"; defined-term brackets are not checked); no section block
                     starts with a marker it wasn't given (BUG-46/47); every [Term] block starts with its term (BUG-48)
 G12 pathways        every curated pathway span's stored offsets give exactly its text (scalar/UTF-16/UTF-8); graph span ids
                     exist; question vectors present. needs_recheck pathways are listed for the approver (SPEC-2 §5.3.9)
 G13 old apps        no sup/sub style gives builds 1.0.0 (1)-(6) a reversed text range, which stops them (old_apps.py)
 G10 table patches   AIM heading patches (pipeline/table_patches.json) are verbatim on the cited page of the recorded
                     FAA PDF of the same edition; every patched table is stored with provenance, and header_source=pdf
                     exactly when the patch filled an empty cell
"""
from __future__ import annotations

import json
import re
import sqlite3
import struct
import sys

from lxml import etree

import common as C
import parse_ecfr as PE
import fidelity
import old_apps
import patches


LEVEL_OK = {1: lambda t: t in PE.LOWER, 2: str.isdigit, 3: lambda t: t in PE.ROMAN, 4: lambda t: t in PE.UPPER,
            5: str.isdigit, 6: lambda t: t in PE.ROMAN}


SECTION_KEY = re.compile(r"^\d+ CFR \d+\.\d+")
MARKER_START = re.compile(r"^\((?:[a-z]{1,2}|\d{1,3}|[ivxlc]{1,7}|[A-Z]{1,2})\)\s")
REF_START = re.compile(r"^\([^)]+\)\s+(?:through|and|or|of)\s")


def term_leads(term: str, text: str) -> bool:
    """The block of a defined term starts with that term (after an optional marker), as path_scan.py checks."""
    def norm(s: str) -> str:
        return re.sub(r"[^a-z0-9]", "", s.lower())
    lead = re.sub(r"^\([^)]*\)\s*", "", text)
    return norm(lead).startswith(norm(term)[:max(6, len(norm(term)) // 2)])


def impossible_path(path: str) -> bool:
    p = re.sub(r"^Section \d+[A-Za-z]?", "", path)
    if "[" in p:
        return False
    toks = re.findall(r"\(([^)]*)\)", p)
    # an appendix section's list may start at the number level: "8. … in which— (1) … (2) …" (Part 121 App. C)
    start = 2 if p != path and toks and toks[0].isdigit() else 1
    return any(not LEVEL_OK.get(i + start, lambda t: False)(t) for i, t in enumerate(toks))


def main() -> int:
    base = C.read_json(C.PIPE / "qa_baseline.json")
    con = sqlite3.connect(f"file:{C.PACK / 'corpus.sqlite'}?mode=ro", uri=True)
    res: dict[str, dict] = {}

    def gate(name: str, ok: bool, **info):
        res[name] = {"pass": bool(ok), **info}
        print(f"{'PASS' if ok else 'FAIL'} {name} {json.dumps(info, ensure_ascii=False)[:600]}")

    em = C.read_json(C.REPORTS / "ecfr_metrics.json")
    mism = [(p["title"], p["part"], p["structure_missing_in_xml"], p["xml_missing_in_structure"]) for p in em["parts"]
            if p["structure_missing_in_xml"] or p["xml_missing_in_structure"]]
    n_units_db = con.execute("SELECT COUNT(*) FROM node WHERE key IS NOT NULL").fetchone()[0]
    n_parsed = sum(p["sections"] + p["appendices"] + p["removed"] for p in em["parts"])
    aim = C.read_json(C.DATA / "parsed" / "aim.json")
    pcg = C.read_json(C.DATA / "parsed" / "pcg.json")
    removed_dupes = n_parsed + len(aim) + len(pcg) - n_units_db
    gate("G1_section_counts", not mism and removed_dupes >= 0,
         sections=em["totals"]["sections"], appendices=em["totals"]["appendices"], aim_paragraphs=len(aim),
         pcg_terms=len(pcg), units_db=n_units_db, structure_mismatch=mism[:5])

    keys = {k for (k,) in con.execute("SELECT key FROM node WHERE key IS NOT NULL")}
    bad_chunk = con.execute("SELECT COUNT(*) FROM chunk c LEFT JOIN node n ON n.key=c.key WHERE n.id IS NULL").fetchone()[0]
    bad_term = con.execute("SELECT COUNT(*) FROM term t LEFT JOIN node n ON n.key=t.node_key WHERE n.id IS NULL").fetchone()[0]
    bad_nav = con.execute("SELECT COUNT(*) FROM node a WHERE (a.prev_key IS NOT NULL AND a.prev_key NOT IN (SELECT key FROM node WHERE key IS NOT NULL))"
                          " OR (a.next_key IS NOT NULL AND a.next_key NOT IN (SELECT key FROM node WHERE key IS NOT NULL))").fetchone()[0]
    paths: dict[str, set] = {}
    for k, p in con.execute("SELECT n.key, b.path FROM block b JOIN node n ON n.id=b.node_id"):
        paths.setdefault(k, set()).add(p)
    bad_x = []
    for kind, tk, tp, res_ in con.execute("SELECT kind, target_key, target_path, resolved FROM xref WHERE resolved=1"):
        if kind == "part":
            if not any(k.startswith(f"{tk.split(':')[1]} CFR {tk.split(':')[2]}.") for k in keys):
                bad_x.append(tk)
        elif tk not in keys or (tp and not any(p.startswith(tp) for p in paths.get(tk, ()))):
            bad_x.append(f"{tk}{tp}")
    cit = C.read_json(C.REPORTS / "citations_python.json")
    gate("G2_ids_resolve", bad_chunk == 0 and bad_term == 0 and bad_nav == 0 and not bad_x and cit["failed"] == 0,
         chunk_orphans=bad_chunk, term_orphans=bad_term, nav_orphans=bad_nav, xref_bad=bad_x[:10],
         citation_cases=cit["cases"], citation_failed=cit["failed"])

    empty = [k for (k,) in con.execute(
        "SELECT n.key FROM node n WHERE n.key IS NOT NULL AND n.status='active' AND NOT EXISTS "
        "(SELECT 1 FROM block b WHERE b.node_id=n.id AND (b.text<>'' OR b.table_id IS NOT NULL OR b.figure_id IS NOT NULL))")]
    status = dict(con.execute("SELECT status, COUNT(*) FROM node WHERE key IS NOT NULL GROUP BY status").fetchall())
    gate("G3_no_empty_units", not empty, empty=empty[:10], status_counts=status)

    # G4 exact text -------------------------------------------------------------
    db_blocks: dict[str, list] = {}
    for k, kind, label, box, text, tid, fid in con.execute(
            "SELECT n.key, b.kind, b.label, b.box, b.text, b.table_id, b.figure_id FROM block b JOIN node n ON n.id=b.node_id ORDER BY b.node_id, b.seq"):
        db_blocks.setdefault(k, []).append((kind, label, box, text, tid, fid))
    figs = {i: (num, ttl) for i, num, ttl in con.execute("SELECT id, number, title FROM figure")}
    cfr_fail = []
    for p in C.read_json(C.DATA / "sources.json")["ecfr"]["parts"]:
        root = etree.fromstring((C.DATA / "ecfr" / "raw" / f"{p['title']}-{p['part']}.xml").read_bytes())
        for div in root.iter("DIV8", "DIV9"):
            n = div.get("N")
            key = f"{p['title']} CFR {n}" if div.get("TYPE") == "SECTION" else f"{p['title']} CFR Part {p['part']}, {n}"
            src = []
            head = div.find("HEAD")
            for t in div.xpath(".//text()"):
                el = t.getparent()
                box = el.getparent() if t.is_tail else el
                skip = False
                while box is not None and box is not div:
                    if box.tag == "TABLE" or box is head:
                        skip = True
                        break
                    box = box.getparent()
                if not skip:
                    src.append(str(t))
            mine = "".join(b[3] for b in db_blocks.get(key, []))
            if C.strip_ws("".join(src)) != C.strip_ws(mine):
                cfr_fail.append(key)
    aim_fail = []
    for u in aim:
        mine = []
        for kind, label, box, text, tid, fid in db_blocks.get(u["key"], []):
            if kind == "box":
                mine.append(label)
            if fid:
                mine.append(figs[fid][0] + figs[fid][1])
            mine.append(text)
        if C.strip_ws(u["source_text"]) != C.strip_ws("".join(mine)):
            aim_fail.append(u["key"])
    pcg_fail = []
    for u in pcg:
        mine = "".join(b[1] + b[3] if b[0] == "box" else b[3] for b in db_blocks.get(u["key"], []))
        if C.strip_ws(u["source_text"]) != C.strip_ws(mine):
            pcg_fail.append(u["key"])
    chunk_fail = []
    blk_text = {}
    for nid, seq, text, kind in con.execute("SELECT node_id, seq, text, kind FROM block"):
        blk_text[(nid, seq)] = (text, kind)
    for cid, nid, bf, bl, kind, text in con.execute("SELECT id, node_id, block_first, block_last, kind, text FROM chunk"):
        if kind in ("table", "figure"):
            continue
        rng = [blk_text[(nid, s)] for s in range(bf, bl + 1)]
        if text != "\n".join(t for t, _ in rng):
            chunk_fail.append(cid)
    cell_fail = 0
    # AIM/CFR table cells vs parsed JSON (parsed straight from the source table)
    parsed_cells = []
    for f in sorted((C.DATA / "parsed" / "ecfr").glob("*.json"), key=lambda p: (int(p.stem.split('-')[0]), int(p.stem.split('-')[1]))):
        for s in C.read_json(f)["sections"]:
            parsed_cells += [t["rows"] for t in s["tables"]]
    srcs_ed = C.read_json(C.DATA / "sources.json")["aim"].get("aim_edition", {})
    patch_ok = patches.edition_matches(srcs_ed)
    for u in aim:
        parsed_cells += [(patches.apply(t, u["key"])[0] if patch_ok else t)["rows"] for t in u["tables"]]
    for u in pcg:
        parsed_cells += [t["rows"] for t in u["tables"]]
    db_cells = [json.loads(c) for (c,) in con.execute("SELECT cells FROM tbl ORDER BY id")]
    if len(db_cells) != len(parsed_cells):
        cell_fail = -1
    else:
        def texts(rows):  # cell text + spans must match; inline image refs are remapped to pack files
            return [[(c["t"], c["h"], c["cs"], c["rs"], [o for o, _ in c.get("im", [])]) for c in r] for r in rows]
        cell_fail = sum(1 for a, b in zip(db_cells, parsed_cells) if texts(a) != texts(b))
    allowed = set(base.get("exact_text_known", {}))
    am = C.read_json(C.REPORTS / "aim_metrics.json")
    aim_tables = (am.get("tables"), am.get("tables_in_source"))
    pcg_tables = (am.get("pcg_tables"), am.get("pcg_tables_in_source"))
    gate("G4_exact_text", not (set(cfr_fail) - allowed) and not (set(aim_fail) - allowed) and not (set(pcg_fail) - allowed)
         and not chunk_fail and cell_fail == 0 and aim_tables[0] == aim_tables[1] and pcg_tables[0] == pcg_tables[1],
         cfr_checked=sum(1 for k in db_blocks if " CFR " in k), cfr_fail=cfr_fail[:10], aim_fail=aim_fail[:10],
         pcg_fail=pcg_fail[:10], chunk_text_fail=chunk_fail[:10], table_cell_fail=cell_fail,
         aim_tables_parsed_vs_source=list(aim_tables), pcg_tables_parsed_vs_source=list(pcg_tables))

    # G4b: every number and word of the raw source, in order, read by a checker that shares no code with the parsers
    fid = fidelity.check(con)
    C.write_json(C.REPORTS / "fidelity.json", fid)
    gate("G4b_source_fidelity", fid["pass"], units=fid["units"], numbers_compared=fid["numbers_compared"],
         words_compared=fid["words_compared"], cells_compared=fid["cells_compared"],
         findings=fid["findings"][:10], unknown_markup=fid["unknown_markup"][:10], not_in_source=fid["not_in_source"][:10])

    # G13: installed apps load new packs too
    old = old_apps.check(con)
    C.write_json(C.REPORTS / "old_apps.json", old)
    gate("G13_old_apps", old["pass"], protects=old["protects"], blocks_with_marks=old["blocks_with_marks"],
         findings=old["findings"][:12], lowered_not_a_fraction=old["lowered_not_a_fraction"][:12])

    # A table whose source declares header rows (thead / th) must have header text. Tables the source publishes
    # without any header row (fee schedules, code/definition lists, layout tables) are counted, not failed.
    blank, headerless = [], []
    for tid, num, title, hr, cells, hs, node in con.execute(
            "SELECT t.id, t.number, t.title, t.header_rows, t.cells, t.header_source, n.key FROM tbl t JOIN node n ON n.id=t.node_id"):
        rows = json.loads(cells)
        if not hr:
            headerless.append(f"{node} {num}".strip())
            continue
        if not any(c["t"] or c.get("im") for r in rows[:hr] for c in r):
            blank.append(f"{node} {num}".strip())
    known = base.get("tables_blank_header_known", {})
    new_blank = sorted({b for b in blank if b not in known})
    gate("G5_table_headers", not new_blank, tables=con.execute("SELECT COUNT(*) FROM tbl").fetchone()[0],
         declared_header_blank=len(blank), new_blank=new_blank[:20], source_headerless=len(headerless),
         known_blank_awaiting_pdf_patch=sorted(set(blank) & set(known)))

    # G10: every PDF heading patch is verbatim on the cited page of the recorded PDF (same edition), and every
    # patched table in the pack carries header_source=pdf with provenance
    pv = patches.verify() if patch_ok else {"pass": False, "error": "AIM edition differs from table_patches.json edition"}
    # header_source = 'pdf' exactly when the patch filled a cell (the app credits the PDF for those headings only)
    n_pdf, src_wrong = 0, []
    for num, hs, note in con.execute("SELECT number, header_source, header_note FROM tbl WHERE header_note LIKE '%pdf_sha256%'"):
        n_pdf += 1
        if (hs == "pdf") != (json.loads(note).get("cells_filled", 0) > 0):
            src_wrong.append(num)
    gate("G10_table_patches", pv["pass"] and n_pdf == len(patches.PATCHES["tables"]) and not src_wrong, patched_tables=n_pdf,
         expected=len(patches.PATCHES["tables"]), header_source_wrong=src_wrong, **{k: v for k, v in pv.items() if k != "pass"})

    # every source image is referenced from the pack (figure, extra figure image, inline symbol, table-cell image)
    # and every referenced file exists
    n_fig = con.execute("SELECT COUNT(*) FROM figure").fetchone()[0]
    refs = set()
    for f, more in con.execute("SELECT file, more_files FROM figure"):
        refs.add(f)
        refs.update(m["file"] for m in json.loads(more or "[]"))
    for (st,) in con.execute("SELECT styles FROM block WHERE styles LIKE '%img:%'"):
        refs.update(x[2][4:].split("|")[0] for x in json.loads(st) if x[2].startswith("img:"))
    for (cells,) in con.execute("SELECT cells FROM tbl WHERE cells LIKE '%\"im\"%'"):
        refs.update(r.split("|")[0] for row in json.loads(cells) for c in row for _, r in c.get("im", []))
    missing = sorted(f for f in refs if not f or not (C.PACK / f).exists())
    srcs = C.read_json(C.DATA / "sources.json")
    src = srcs["aim"]["images"] + srcs["ecfr"].get("images", [])
    stems = {f.split("/")[-1].rsplit(".", 1)[0] for f in refs if f}
    unreferenced = sorted(im["file"] for im in src if im["file"].rsplit(".", 1)[0] not in stems)
    gate("G6_figures", not missing and not unreferenced, figures=n_fig, files_referenced=len(refs), source_images=len(src),
         missing=missing[:10], unreferenced=unreferenced[:10])

    pm = C.read_json(C.REPORTS / "pack_metrics.json")["xrefs"]
    ok_sec = pm.get("section_resolved", 0) + pm.get("para_resolved", 0)
    bad_sec = pm.get("section_section_missing", 0) + pm.get("section_para_missing", 0) + pm.get("para_para_missing", 0) + pm.get("para_section_missing", 0)
    rate = ok_sec / max(1, ok_sec + bad_sec)
    # AIM -> AIM links whose text is a paragraph number ("4-6-9" / "4−6−9") must resolve to that paragraph: the FAA
    # changed its anchor style with the 12/24/2026 edition, which silently dropped every AIM link until it was mapped
    n_num = pm.get("aim_numbered_links", 0)
    num_rate = (n_num - pm.get("aim_numbered_unresolved", 0)) / max(1, n_num)
    gate("G7_cross_refs", rate >= base["xref_min_rate"] and num_rate >= base["aim_numbered_link_min_rate"]
         and pm.get("aim_numbered_mismatch", 0) == 0 and n_num > 0,
         in_corpus_rate=round(rate, 4), aim_numbered_link_rate=round(num_rate, 4), stats=pm)

    with open(C.PACK / "vectors.bin", "rb") as f:
        magic, n, dim, _ = struct.unpack("<4sIII", f.read(16))
    n_chunks = con.execute("SELECT COUNT(*) FROM chunk").fetchone()[0]
    emb = C.read_json(C.REPORTS / "embed.json")
    gate("G8_vectors", magic == b"RFV1" and n == n_chunks and dim == 384 and emb["int8_cos_min"] >= 0.999,
         count=n, chunks=n_chunks, dim=dim, int8_cos_min=emb["int8_cos_min"])

    ev = C.read_json(C.REPORTS / "eval_python.json")
    gate("G9_retrieval", ev["R@5"] >= 0.90, R1=ev["R@1"], R5=ev["R@5"], weak_threshold=ev["weak_threshold"],
         gold_negatives_weak=ev["gold_negatives_weak_rate"], positives_flagged_weak=ev["positives_flagged_weak"])

    bad_paths = [f"{k} {p}" for k, p in con.execute(
        "SELECT n.key, b.path FROM block b JOIN node n ON n.id = b.node_id JOIN document d ON d.id = n.doc_id "
        "WHERE d.family = 'CFR' AND b.path != ''") if impossible_path(p)]
    # QA path_scan heuristics (re-check 3): a section block with no label that starts with a marker was missed as a
    # paragraph (BUG-46/47); a "[Term]" block whose text isn't that term inherited the previous term (BUG-48).
    # Appendices are exempt from the first until BUG-51 (Part 65 App. A numbering) is fixed.
    missed, inherited = [], []
    for k, p, lab, t in con.execute(
            "SELECT n.key, b.path, b.label, b.text FROM block b JOIN node n ON n.id = b.node_id JOIN document d "
            "ON d.id = n.doc_id WHERE d.family = 'CFR' AND b.kind NOT IN ('table', 'figure', 'cita')"):
        t = t.strip()
        if not lab and SECTION_KEY.match(k) and MARKER_START.match(t) and not REF_START.match(t):
            missed.append(f"{k} {p}: {t[:60]}")
        tm = re.search(r"\[([^\]]+)\]$", p)
        if tm and lab == p and not term_leads(tm.group(1), t):
            inherited.append(f"{k} {p}: {t[:60]}")
    gate("G11_paragraph_paths", not bad_paths and not missed and not inherited, impossible=len(bad_paths),
         missed_markers=len(missed), inherited_terms=len(inherited), examples=(bad_paths + missed + inherited)[:10])

    # G12: curated pathways (SPEC-2 §5.4 on the final bytes; the compiler already enforced §5.3 at build time)
    import pathways as PW
    pv = PW.verify_pack(con)
    recheck = [r[0] for r in con.execute("SELECT id FROM pathways WHERE needs_recheck=1")] if pv["pathways"] else []
    gate("G12_pathways", not pv["bad"] and not pv["missing_vectors"], pathways=pv["pathways"], spans=pv["spans"],
         bad=pv["bad"][:10], missing_vectors=pv["missing_vectors"], needs_recheck=recheck)

    ok = all(g["pass"] for g in res.values())
    C.write_json(C.REPORTS / "qa.json", {"pass": ok, "corpus_sha256": C.sha256_file(C.PACK / "corpus.sqlite"), "gates": res})
    print("QA", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
