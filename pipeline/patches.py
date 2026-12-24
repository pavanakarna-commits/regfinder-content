"""AIM table heading patches from the FAA PDF of the same edition (pipeline/table_patches.json, SPEC A3.3).

apply(table, key)  -> (patched table dict, header_source, header_note) used by build_pack.py AND by qa.py on the parsed
                      source rows, so the exact-text gate compares like with like. header_source is "pdf" only if the
                      patch filled at least one empty cell (the app then credits the PDF for the headings); a patch
                      that only marks header rows or drops a blank spacer row keeps "html". header_note always holds
                      the provenance.
verify()           -> QA G10: the PDF on disk is the one recorded (SHA-256), and every heading string appears verbatim
                      on the cited PDF page (after whitespace collapse and U+2212 -> '-', the two documented rules).

Only header cells that are EMPTY in the HTML are filled; non-empty source cells are never overwritten (a mismatch is
an error). Blank rows may be dropped only if every cell is empty.
"""
from __future__ import annotations

import copy
import json

import common as C

PATCHES = json.loads((C.PIPE / "table_patches.json").read_text())
PDF_PATH = C.DATA / "aim" / "pdf" / "aim_edition.pdf"


def _entry(key: str, title: str) -> dict | None:
    for e in PATCHES["tables"]:
        if e["key"] == key and e["title"] == title:
            return e
    return None


def provenance(e: dict, filled: int = 0) -> str:
    p = PATCHES["pdf"]
    return json.dumps({"pdf_url": p["url"], "pdf_sha256": p["sha256"], "pdf_page_index": e["pdf_page_index"],
                       "pdf_page_label": e["pdf_page_label"], "pdf_table_number": e["pdf_number"],
                       "extracted_with": PATCHES["extracted_with"], "rules": PATCHES["pdf_text_rules"],
                       "reviewed": PATCHES["reviewed"], "cells_filled": filled}, ensure_ascii=False, sort_keys=True)


def edition_matches(aim_edition: dict) -> bool:
    ed = PATCHES["edition"]
    return aim_edition.get("effective") == ed["aim_effective"] and str(aim_edition.get("change")) == ed["aim_change"]


def apply(t: dict, key: str) -> tuple[dict, str, str]:
    """Returns (table, header_source, header_note). Raises on any attempt to overwrite non-empty source text."""
    e = _entry(key, t.get("title", ""))
    if e is None:
        return t, "html", ""
    out = copy.deepcopy(t)
    rows = out["rows"]
    for ri in sorted(e.get("drop_blank_rows", []), reverse=True):
        if any(c["t"] or c.get("im") for c in rows[ri]):
            raise SystemExit(f"patch {key} {t['title']}: row {ri} is not blank; refusing to drop it")
        del rows[ri]
    filled = 0
    for ri, cells in enumerate(e["rows"]):
        if len(cells) > len(rows[ri]):
            raise SystemExit(f"patch {key} {t['title']}: row {ri} has {len(rows[ri])} cells, patch has {len(cells)}")
        for ci, text in enumerate(cells):
            cur = rows[ri][ci]["t"]
            if cur and cur != text:
                raise SystemExit(f"patch {key} {t['title']}: cell {ri},{ci} has source text {cur!r}; not overwriting")
            if text and not cur:
                rows[ri][ci]["t"] = text
                filled += 1
    out["header_rows"] = e["header_rows"]
    for ri in range(e["header_rows"]):
        for c in rows[ri]:
            c["h"] = True
    return out, ("pdf" if filled else "html"), provenance(e, filled)


def _norm(s: str) -> str:
    return C.norm_ws(s.replace("−", "-"))


def verify(pdf_path=PDF_PATH) -> dict:
    """QA G10. Returns {"pass": bool, ...}."""
    if not pdf_path.exists():
        return {"pass": False, "error": f"missing {pdf_path}"}
    sha = C.sha256_file(pdf_path)
    if sha != PATCHES["pdf"]["sha256"]:
        return {"pass": False, "error": "PDF SHA-256 differs from table_patches.json", "have": sha}
    import pypdf
    reader = pypdf.PdfReader(str(pdf_path))
    missing = []
    checked = 0
    for e in PATCHES["tables"]:
        page = _norm(reader.pages[e["pdf_page_index"]].extract_text() or "")
        wanted = [c for row in e["rows"] for c in row if c] + e.get("verify", [])
        wanted.append(e["pdf_number"])
        for w in wanted:
            checked += 1
            if _norm(w) not in page:
                missing.append(f"{e['key']} {e['pdf_number']}: {w!r} not on PDF page {e['pdf_page_label']}")
    return {"pass": not missing, "strings_checked": checked, "missing": missing, "tables": len(PATCHES["tables"])}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=1))
