"""Cheap change watch (content repo cron, twice daily): asks eCFR, the Federal Register and faa.gov whether anything the
pack depends on changed since the last build. A handful of small requests, 2 s apart, generic User-Agent.

  python pipeline/watch.py STATE_JSON      -> prints a JSON summary; writes `changed=true|false` to $GITHUB_OUTPUT
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
from pathlib import Path

import requests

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
    changed = {k: (old.get(k), v) for k, v in now.items() if old.get(k) != v}
    state_p.parent.mkdir(parents=True, exist_ok=True)
    state_p.write_text(json.dumps(now, indent=1, sort_keys=True) + "\n")
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write(f"changed={'true' if changed else 'false'}\n")
    print(json.dumps({"changed": sorted(changed), "state": now}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
