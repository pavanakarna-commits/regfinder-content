"""Cheap change watch (content repo cron, twice daily): asks eCFR, the Federal Register and faa.gov whether anything the
pack depends on changed since the last build. A handful of small requests, 2 s apart, generic User-Agent.

Once a week it also checks the edition of AC 61-65 (sample endorsement numbers move between editions). The result is
state `ac61_65`; endorsements.py turns "not the edition we copied" into the pack's `newerEdition` flag.

  python pipeline/watch.py STATE_JSON      -> prints a JSON summary; writes to $GITHUB_OUTPUT:
      changed=true|false   a source changed: build
      record=true|false    the state file changed (also when only the weekly check's own date moved): commit it
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import endorsements as EN  # noqa: E402

UA = "Mozilla/5.0 (compatible; regulations-reference-builder/1.0)"
S = requests.Session()
S.headers.update({"User-Agent": UA, "Accept-Encoding": "gzip"})


def get(url: str, **kw) -> requests.Response:
    time.sleep(2)
    r = S.get(url, timeout=60, **kw)
    r.raise_for_status()
    return r


def header(url: str) -> str:
    text = re.sub(r"<[^>]+>", " ", get(url).text).replace("&nbsp;", " ")
    text = re.sub(r"\s+", " ", text)
    m = re.search(r"Effective:\s*(\d{1,2}/\d{1,2}/\d{2,4})\s*Change:\s*((?:Change\s*)?\d+|Basic)", text)
    return f"{m.group(1)} {m.group(2)}" if m else ""


AC_PAGE = "https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.current/documentNumber/61-65"
AC_PDF = "https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_{}.pdf"
AC_EVERY_DAYS = 7
AC_FAILURES = 2          # weekly checks that must fail in a row before the edition counts as unconfirmed


def ac_edition(html: str) -> str:
    """"AC 61-65K" from the FAA's results page for document number 61-65: the one edition listed without "(Cancelled)"
    before the next one. "" if there isn't exactly one."""
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", html)))
    heads = list(re.finditer(r"\b(61-65[A-Z]{0,2}) - Certification:", text))
    live = {m[1] for m, nxt in zip(heads, heads[1:] + [None])
            if not re.search(r"\(Cancell?ed\)", text[m.end():nxt.start() if nxt else len(text)], re.I)}
    return f"AC {live.pop()}" if len(live) == 1 else ""


def check_ac(old: dict | None, last: dict | None, today: str, fetch=get) -> tuple[dict | None, dict]:
    """(state ac61_65, state ac61_65_check). At most once in AC_EVERY_DAYS days; a failed check keeps the last result
    until AC_FAILURES checks in a row have failed, then the edition is "" (the app says to check for a newer one)."""
    last = last or {}
    day = lambda s: time.mktime(time.strptime(s, "%Y-%m-%d")) / 86400  # noqa: E731
    if last.get("at") and day(today) - day(last["at"]) < AC_EVERY_DAYS - 0.5:
        return old, last
    try:
        doc = ac_edition(fetch(AC_PAGE).text)
        if not doc:
            raise ValueError("no single current edition on the FAA page")
        pdf = fetch(AC_PDF.format(doc.removeprefix("AC "))).content
        if not pdf.startswith(b"%PDF"):
            raise ValueError("not a PDF")
        return {"doc": doc, "sha256": hashlib.sha256(pdf).hexdigest()}, {"at": today, "failures": 0}
    except (requests.RequestException, ValueError) as e:
        n = last.get("failures", 0) + 1
        print(f"AC 61-65 check failed ({n}): {e}", file=sys.stderr)
        return ({"doc": "", "sha256": ""} if n >= AC_FAILURES else old), {"at": today, "failures": n}


def main() -> int:
    state_p = Path(sys.argv[1])
    old = json.loads(state_p.read_text()) if state_p.exists() else {}
    titles = get("https://www.ecfr.gov/api/versioner/v1/titles.json").json()["titles"]
    now = {"ecfr": {str(t["number"]): t.get("latest_issue_date") or t.get("latest_amended_on")
                    for t in titles if t["number"] in (14, 49)}}
    fr = []
    for title in (14, 49):
        r = get("https://www.federalregister.gov/api/v1/documents.json", params={
            "conditions[cfr][title]": title, "conditions[type][]": "RULE",
            "conditions[effective_date][gte]": time.strftime("%Y-%m-%d"), "per_page": 100,
            "fields[]": ["document_number", "effective_on"]}).json()
        fr += sorted(f"{d['document_number']}@{d.get('effective_on')}" for d in r.get("results", []))
    now["fr"] = fr
    now["aim"] = header("https://www.faa.gov/air_traffic/publications/atpubs/aim_html/index.html")
    now["pcg"] = header("https://www.faa.gov/air_traffic/publications/atpubs/pcg_html/index.html")
    pubs = get("https://www.faa.gov/air_traffic/publications/").text
    now["posted"] = sorted(set(re.findall(r"aim_basic[^\"'<>]*?\.pdf", pubs, flags=re.I)))
    ac, ac_check = check_ac(old.get("ac61_65"), old.get("ac61_65_check"), time.strftime("%Y-%m-%d", time.gmtime()))
    if ac is not None:
        now["ac61_65"] = ac
    changed = {k: (old.get(k), v) for k, v in now.items() if old.get(k) != v}
    if set(changed) == {"ac61_65"} and "ac61_65" not in old and not EN.differs(ac):
        changed = {}      # the first check only confirms the edition we already ship: nothing to build
    now["ac61_65_check"] = ac_check
    record = now != old
    state_p.parent.mkdir(parents=True, exist_ok=True)
    state_p.write_text(json.dumps(now, indent=1, sort_keys=True) + "\n")
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write(f"changed={'true' if changed else 'false'}\nrecord={'true' if record else 'false'}\n")
    print(json.dumps({"changed": sorted(changed), "state": now}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
