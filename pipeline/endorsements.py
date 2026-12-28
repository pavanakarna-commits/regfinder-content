"""FAA sample endorsements (AC 61-65) for the pathways: the list the app shows beside the rules.

Data: pipeline/endorsements.json. Titles, wording and notes are copied from the FAA's PDF by `extract`, never typed:
`source.sha256` names the file they came from. `requiredByRule` and `ruleNote` are ours (legal review). The compiler
(pathways.py) loads the list, checks every number a node uses, and stores it in the pack as meta `endorsements`.
The AC is guidance: it's never highlighted, cited as regulation, or the only support for a step.

  python pipeline/endorsements.py extract PDF    rewrite title/wording/note/page/mustInclude from the PDF (needs pypdf)
  python pipeline/endorsements.py verify PDF     same, but only compare; exit 1 on any difference

Both stop if the PDF's SHA-256 isn't `source.sha256`. For a new edition, change `source` first, then extract, then
review every number: they move between editions.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "endorsements.json"
WATCH_STATE = HERE.parent / "state" / "watch.json"
ID_RX = re.compile(r"^A\.[1-9]\d{0,2}$")
SOURCE_FIELDS = ("doc", "title", "date", "url", "sha256", "checked", "mustInclude", "mustIncludePage")
SCHEMA = 1


def load(path: Path = DATA) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def validate(data: dict) -> list[str]:
    """Every problem in the list itself."""
    errs = []
    src = data.get("source")
    if data.get("schema") != SCHEMA or not isinstance(src, dict):
        return ["endorsements: needs schema 1 and a source"]
    for f in SOURCE_FIELDS:
        if not isinstance(src.get(f), str) or not src[f].strip():
            errs.append(f"endorsements: source.{f} is missing")
    for f in ("date", "checked"):
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", str(src.get(f))):
            errs.append(f"endorsements: source.{f} must be YYYY-MM-DD")
    if not re.match(r"^[0-9a-f]{64}$", str(src.get("sha256"))):
        errs.append("endorsements: source.sha256 must be a SHA-256")
    if not str(src.get("url")).startswith("https://www.faa.gov/"):
        errs.append("endorsements: source.url must be on www.faa.gov")
    seen, last = set(), 0
    for it in data.get("items") or []:
        i = it.get("id") if isinstance(it, dict) else None
        if not isinstance(i, str) or not ID_RX.match(i):
            errs.append(f"endorsements: bad number {i!r}")
            continue
        if i in seen:
            errs.append(f"endorsements: {i} is listed twice")
        if int(i[2:]) < last:
            errs.append(f"endorsements: {i} is out of order")
        seen.add(i)
        last = int(i[2:])
        for f in ("title", "wording", "page"):
            if not isinstance(it.get(f), str) or not it[f].strip():
                errs.append(f"endorsements: {i} has no {f}")
        if "note" in it and (not isinstance(it["note"], str) or not it["note"].strip()):
            errs.append(f"endorsements: {i} note must be text when present")
        if not isinstance(it.get("requiredByRule"), bool):
            errs.append(f"endorsements: {i} needs requiredByRule true or false")
        elif not it["requiredByRule"] and "ruleNote" not in it:
            errs.append(f"endorsements: {i} needs a ruleNote: the rule doesn't require it")
        if "ruleNote" in it and not (isinstance(it["ruleNote"], str) and it["ruleNote"].strip()):
            errs.append(f"endorsements: {i} ruleNote must be text when present")
    if not seen:
        errs.append("endorsements: the list is empty")
    return errs


def newer_edition(data: dict, state_path: Path = WATCH_STATE) -> bool:
    """True if the last edition check (watch.py) found another edition or another file, or couldn't confirm this one.
    No check on record yet: false, because `checked` names the day the text was compared by hand."""
    try:
        st = json.loads(state_path.read_text(encoding="utf-8")).get("ac61_65")
    except (OSError, json.JSONDecodeError):
        return False
    return bool(st) and differs(st, data)


def differs(st: dict, data: dict | None = None) -> bool:
    """Whether the edition the watch found isn't the file the list was copied from."""
    src = (data or load())["source"]
    return st.get("doc") != src["doc"] or st.get("sha256") != src["sha256"]


def packed(data: dict, state_path: Path = WATCH_STATE) -> dict:
    """The JSON the app gets (docs/ENDORSEMENT-DATA.md in the app repo)."""
    src = {k: data["source"][k] for k in SOURCE_FIELDS}
    src["newerEdition"] = newer_edition(data, state_path)
    keys = ("id", "title", "note", "wording", "page", "requiredByRule", "ruleNote")
    return {"schema": SCHEMA, "source": src, "items": [{k: it[k] for k in keys if k in it} for it in data["items"]]}


# ---------------------------------------------------------------- from the PDF
def pdf_entries(pages: list[str]) -> tuple[dict[str, dict], tuple[str, str]]:
    """{number: {title, note?, wording, page}} and (mustInclude, its page) from the text of each PDF page."""
    entries: dict[str, list] = {}
    contents: dict[str, str] = {}
    intro, intro_page, cur, started, toc = "", "", None, False, None
    for text in pages:
        lines = [ln.strip() for ln in text.split("\n")]
        page = next((ln for ln in lines[:6] if re.match(r"^A-\d+$", ln)), None)
        if page is None:
            cur = None
            continue
        for ln in lines:
            if not ln or ln == page or ln == "Appendix A" or re.match(r"^\d\d/\d\d/\d\d\s+AC 61-65", ln):
                continue
            if ln == "SAMPLE ENDORSEMENTS":
                started, intro_page = True, page
                continue
            m = re.match(r"^(A\.\d+)\s+(.*)$", ln)
            if not started:                      # the appendix's own contents list: headings and pages
                if m:
                    toc, contents[m[1]] = m[1], m[2]
                elif toc:
                    contents[toc] += " " + ln
                if toc and re.search(r"\.{3,}\s*A-\d+$", contents[toc]):
                    contents[toc] = re.sub(r"\s*\.{3,}\s*A-\d+$", "", contents[toc])
                    toc = None
                continue
            if m:
                cur = m[1]
                entries[cur] = [page, [m[2]]]
            elif not re.search(r"[a-z]", ln):   # a section heading ("PRIVATE PILOT ENDORSEMENTS")
                cur = None
            elif cur:
                entries[cur][1].append(ln)
            elif not entries:
                intro += " " + ln
    out = {}
    for i, (page, lines) in entries.items():
        t = re.sub(r"\s+", " ", " ".join(lines)).strip()
        title = re.sub(r"\s+", " ", contents.get(i, "")).strip()
        if not title or not t.startswith(title + "."):
            continue
        rest = t[len(title) + 1:].strip()
        k = re.search(r"\bI (?:certify that|have reviewed)\b", rest)
        if not k:
            continue
        before, sample = rest[:k.start()].strip(), rest[k.start():]
        n = re.search(r"\sNote: ", sample)
        after = sample[n.start():].strip() if n else ""
        sample = sample[:n.start()].strip() if n else sample
        note = " ".join(x for x in (before, after) if x)
        out[i] = {"title": title, **({"note": note} if note else {}), "wording": sample, "page": page}
    m = re.search(r"Each endorsement must be legible and include .*?, as applicable\.", re.sub(r"\s+", " ", intro))
    return out, (m.group(0) if m else "", intro_page)


def from_pdf(data: dict, pdf: Path) -> dict:
    sha = hashlib.sha256(pdf.read_bytes()).hexdigest()
    if sha != data["source"]["sha256"]:
        raise SystemExit(f"{pdf.name}: SHA-256 {sha} isn't the file the list names; stop")
    from pypdf import PdfReader
    found, (must, page) = pdf_entries([p.extract_text() for p in PdfReader(str(pdf)).pages])
    if not must:
        raise SystemExit("the sentence on what each endorsement must include wasn't found")
    new = {"schema": SCHEMA, "source": dict(data["source"], mustInclude=must, mustIncludePage=page), "items": []}
    for it in data["items"]:
        if it["id"] not in found:
            raise SystemExit(f"{it['id']} wasn't found in the PDF")
        new["items"].append({"id": it["id"], **found[it["id"]],
                             **{k: it[k] for k in ("requiredByRule", "ruleNote") if k in it}})
    return new


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[0] not in ("extract", "verify"):
        print(__doc__)
        return 2
    data = load()
    new = from_pdf(data, Path(argv[1]))
    if argv[0] == "extract":
        DATA.write_text(json.dumps(new, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{len(new['items'])} endorsements written")
        return 0
    bad = [a["id"] for a, b in zip(data["items"], new["items"]) if a != b]
    if data["source"] != new["source"]:
        bad.insert(0, "source")
    print(f"{len(new['items'])} endorsements compared; differences: {bad or 'none'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
