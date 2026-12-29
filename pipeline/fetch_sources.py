"""Step 1: fetch every Tier-1 source (cached, >= 2 s between requests, generic User-Agent).

eCFR: titles.json -> per part full XML at the title's up_to_date_as_of date + version history + title structure.
AIM : section pages + appendices + every figure image; P/CG letter pages; edition headers; publication schedule.

Federal Register: final rules effective after the title's eCFR up-to-date date that amend parts in the corpus (UPD-4
     for CFR): the VERBATIM amendatory text (REGTEXT) only, never applied to the regulation text.
AIM PDF: the edition PDF named in pipeline/table_patches.json (heading patches are verified against it, QA G10).
FAA publications page: which scheduled AIM editions have been posted (calendar "published" evidence, UPD-9).

Usage: python pipeline/fetch_sources.py [--refresh-titles]
  --refresh-titles  re-read eCFR titles.json / AIM index pages / FR / publications (moves to the newest edition)
Writes build/data/sources.json (provenance: URL, SHA-256, bytes, Last-Modified for every source file).
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
from urllib.parse import urlencode, urljoin

from bs4 import BeautifulSoup

import common as C
import inline_text


def fetch_ecfr(refresh: bool) -> dict:
    api = C.CONFIG["ecfr"]["api"]
    titles = {t["number"]: t for t in json.loads(C.http_get(f"{api}/titles.json", refresh=refresh))["titles"]}
    out = {"titles": {}, "parts": []}
    raw = C.DATA / "ecfr" / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    for title, parts in C.CONFIG["ecfr"]["parts"].items():
        t = titles[int(title)]
        date = t["up_to_date_as_of"]
        out["titles"][title] = {"up_to_date_as_of": date, "latest_amended_on": t.get("latest_amended_on"),
                                "latest_issue_date": t.get("latest_issue_date"), "name": t.get("name")}
        surl = f"{api}/structure/{date}/title-{title}.json"
        (raw / f"structure-{title}.json").write_bytes(C.http_get(surl))
        out["titles"][title]["structure_url"] = surl
        for part in parts:
            url = f"{api}/full/{date}/title-{title}.xml?part={part}"
            xml = C.http_get(url)
            (raw / f"{title}-{part}.xml").write_bytes(xml)
            vurl = f"{api}/versions/title-{title}.json?part={part}"
            ver = C.http_get(vurl, tag=date)  # amendment dates (pathway rule 9): per eCFR date, not per day
            (raw / f"versions-{title}-{part}.json").write_bytes(ver)
            m = C.http_meta(url)
            out["parts"].append({
                "title": int(title), "part": str(part), "date": date, "url": url, "versions_url": vurl,
                "bytes": len(xml), "sha256": C.sha256_bytes(xml),
                "fetched": m.get("fetched"), "last_modified": m.get("headers", {}).get("Last-Modified"),
                "latest_amendment_date": json.loads(ver)["meta"].get("latest_amendment_date"),
            })
            print(f"{title} CFR {part}: {len(xml):,} B", flush=True)
    # graphics referenced by the regulation text (<img src="/graphics/...">): maps and charts in appendices etc.
    out["images"] = []
    gdir = C.DATA / "ecfr" / "images"
    gdir.mkdir(parents=True, exist_ok=True)
    seen = set()
    for pinfo in out["parts"]:
        xml = (raw / f"{pinfo['title']}-{pinfo['part']}.xml").read_bytes()
        for src in re.findall(rb'<img[^>]*src="(/graphics/[^"]+)"', xml):
            src = src.decode()
            if src in seen:
                continue
            seen.add(src)
            # ecfr.gov/graphics answers 406 to non-browser clients; the same GPO graphic is served by the
            # Federal Register image service under its upper-case id
            gid = src.rsplit("/", 1)[-1].rsplit(".", 1)[0].upper()
            url = f"https://img.federalregister.gov/{gid}/{gid}_original_size.png"
            ib = C.http_get(url)
            name = f"{gid}.png"
            (gdir / name).write_bytes(ib)
            out["images"].append({"src": src, "file": name, "url": url, "bytes": len(ib), "sha256": C.sha256_bytes(ib)})
    print(f"eCFR graphics: {len(out['images'])}", flush=True)
    return out


def links(html: bytes, pattern: str) -> list[str]:
    soup = BeautifulSoup(html.decode("utf-8", "replace"), "lxml")
    out = []
    for a in soup.find_all("a"):
        h = (a.get("href") or "").lstrip("./")
        if re.match(pattern, h) and h not in out:
            out.append(h)
    return out


def edition(html: bytes) -> dict:
    t = BeautifulSoup(html.decode("utf-8", "replace"), "lxml").get_text(" ", strip=True)
    m = re.search(r"Effective:\s*([\d/]+)\s*Change:\s*(?:Change\s*)?(\d+|Basic)", t)
    return {"effective": m.group(1), "change": m.group(2)} if m else {}


def schedule(html: bytes) -> list[dict]:
    """Publication Schedule table. Parsed defensively (the live table contains the typo '6/10727');
    anomalies are kept in 'raw' and flagged, never silently fixed."""
    soup = BeautifulSoup(html.decode("utf-8", "replace"), "lxml")
    rows = []
    for tr in soup.find_all("tr"):
        cells = [C.norm_ws(c.get_text(" ")) for c in tr.find_all(["td", "th"])]
        if len(cells) >= 3 and re.match(r"(Basic|Change)", cells[0]):
            ok = all(re.fullmatch(r"\d{1,2}/\d{1,2}/\d{2,4}", d) for d in cells[1:3])
            rows.append({"edition": cells[0], "cutoff": cells[1], "effective": cells[2], "valid": ok})
    return rows


def fetch_aim(refresh: bool) -> dict:
    base, pbase = C.CONFIG["aim"]["base"], C.CONFIG["aim"]["pcg_base"]
    raw = C.DATA / "aim" / "raw"
    figs = C.DATA / "aim" / "images"
    raw.mkdir(parents=True, exist_ok=True)
    figs.mkdir(parents=True, exist_ok=True)
    idx = C.http_get(base + "index.html", refresh=refresh)
    pidx = C.http_get(pbase + "index.html", refresh=refresh)
    desc = C.http_get(base + "chap0_faa_desc.html", refresh=refresh)
    pages = links(idx, r"(chap\d+_section_\d+|appendix_\d+)\.html$")
    pcg = links(pidx, r"glossary-[a-z]\.html$")
    out = {"aim_index_url": base + "index.html", "pcg_index_url": pbase + "index.html",
           "aim_edition": edition(idx), "pcg_edition": edition(pidx), "schedule": schedule(desc),
           "aim_pages": [], "pcg_pages": [], "images": []}
    # Page and image URLs don't name the edition, so their cache entries are scoped to the edition the (always
    # refreshed) index pages announce: a new edition is never assembled from a previous edition's cached pages
    # (CI run 51459034626 restored the same-day cache and built the 12/24/2026 index over Change 3 page text).
    if not out["aim_edition"] or not out["pcg_edition"]:
        raise SystemExit(f"AIM/P/CG index without an edition header: {out['aim_edition']} {out['pcg_edition']}")
    atag = "aim:" + json.dumps(out["aim_edition"], sort_keys=True)
    ptag = "pcg:" + json.dumps(out["pcg_edition"], sort_keys=True)
    seen_img = set()
    for p in pages:
        b = C.http_get(base + p, tag=atag)
        (raw / p).write_bytes(b)
        m = C.http_meta(base + p, atag)
        out["aim_pages"].append({"file": p, "url": base + p, "bytes": len(b), "sha256": C.sha256_bytes(b),
                                 "last_modified": m.get("headers", {}).get("Last-Modified"), "fetched": m.get("fetched")})
        soup = BeautifulSoup(b.decode("utf-8", "replace"), "lxml")
        for img in soup.find_all("img"):
            src = img.get("src") or ""
            # figures only: skip page furniture and third-party tracking pixels
            if not src or src in seen_img or "BlankFooter" in src or not re.match(r"^(\./)?images/", src):
                continue
            seen_img.add(src)
            url = urljoin(base + p, src)
            ib = C.http_get(url, tag=atag)
            name = url.rsplit("/", 1)[-1]
            (figs / name).write_bytes(ib)
            out["images"].append({"src": src, "file": name, "url": url, "bytes": len(ib), "sha256": C.sha256_bytes(ib)})
        print(f"AIM {p}: {len(b):,} B, images so far {len(out['images'])}", flush=True)
    for p in pcg:
        b = C.http_get(pbase + p, tag=ptag)
        (raw / f"pcg_{p}").write_bytes(b)
        m = C.http_meta(pbase + p, ptag)
        out["pcg_pages"].append({"file": f"pcg_{p}", "url": pbase + p, "bytes": len(b), "sha256": C.sha256_bytes(b),
                                 "last_modified": m.get("headers", {}).get("Last-Modified"), "fetched": m.get("fetched")})
    return out


# Part 71 rules amend FAA Order JO 7400.11 (incorporated by reference in §71.1), not CFR text; eCFR never changes for them.
FR_EXCLUDE_PARTS = {"71"}
SECTION_RE = re.compile(r"(?:§+|\bSections?)\s*(\d{1,4})\.(\d{1,4}[a-z]?)")


def regtext_lines(el) -> list[dict]:
    """Verbatim lines of one REGTEXT element, in document order. kind: amdpar | heading | p | stars | row."""
    out = []
    for e in el.iter():
        tag = e.tag if isinstance(e.tag, str) else ""
        if tag == "AMDPAR":
            out.append({"k": "amdpar", "t": C.norm_ws("".join(e.itertext()))})
        elif tag == "SECTNO":
            subj = e.getnext()
            subj_t = C.norm_ws("".join(subj.itertext())) if subj is not None and subj.tag == "SUBJECT" else ""
            out.append({"k": "heading", "t": C.norm_ws("".join(e.itertext())) + ("  " + subj_t if subj_t else "")})
        elif tag == "HD" and (e.getparent() is not None and e.getparent().tag in ("AUTH", "SECTION", "REGTEXT", "SUBPART", "APPENDIX")):
            out.append({"k": "heading", "t": C.norm_ws("".join(e.itertext()))})
        elif tag in ("P", "FP"):
            out.append({"k": "p", "t": C.norm_ws("".join(e.itertext()))})
        elif tag == "STARS":
            out.append({"k": "stars", "t": "* * * * *"})
        elif tag == "ROW":
            out.append({"k": "row", "cells": [C.norm_ws("".join(c.itertext())) for c in e if isinstance(c.tag, str)]})
    return [l for l in out if l.get("t") or l.get("cells")]


def fr_window_start(as_of: str | None, tomorrow: str) -> str:
    """First effective date (ISO) still missing from regulation text consolidated to `as_of` (eCFR up-to-date date):
    the day after it, never later than tomorrow."""
    return min(tomorrow, (dt.date.fromisoformat(as_of) + dt.timedelta(days=1)).isoformat()) if as_of else tomorrow


def fetch_fr(refresh: bool, up_to_date: dict[str, str] | None = None) -> dict:
    """Final rules (Federal Register API, no key) that amend sections in the corpus and are NOT yet in our text: effective
    after the title's eCFR "up to date as of" date (the date the pack's regulation text is consolidated to). That keeps a
    rule that took effect today but that eCFR hasn't consolidated yet, which the app shows amber "in effect, not yet in
    this text" from the pilot's local midnight (DECISIONS UPD-4; Currency.swift `effectiveOn > upToDateAsOf`).
    Without `up_to_date` (or for a title missing from it) the window starts tomorrow (UTC)."""
    from lxml import etree
    api = C.CONFIG["federal_register"]["api"]
    tomorrow = (dt.datetime.now(dt.timezone.utc).date() + dt.timedelta(days=1)).isoformat()
    corpus = {t: {str(p) for p in ps} for t, ps in C.CONFIG["ecfr"]["parts"].items()}
    rules = []
    gte_by_title = {}
    for title in corpus:
        gte = fr_window_start((up_to_date or {}).get(title), tomorrow)
        gte_by_title[title] = gte
        q = [("conditions[cfr][title]", title), ("conditions[type][]", "RULE"), ("conditions[effective_date][gte]", gte),
             ("per_page", "200"), ("order", "oldest")]
        q += [("fields[]", f) for f in ("document_number", "title", "effective_on", "publication_date", "citation",
                                        "cfr_references", "full_text_xml_url", "html_url", "action")]
        url = f"{api}/documents.json?{urlencode(q)}"
        for r in json.loads(C.http_get(url, refresh=refresh)).get("results", []):
            parts = {str(c.get("part")) for c in r.get("cfr_references") or [] if str(c.get("title")) == title}
            if not (parts & corpus[title]) - FR_EXCLUDE_PARTS or not r.get("full_text_xml_url"):
                continue
            xml = C.http_get(r["full_text_xml_url"], refresh=refresh)
            root = etree.fromstring(xml)
            inline_text.fix_xml(root)
            blocks, sections = [], set()
            for rt in root.iter("REGTEXT"):
                if rt.get("TITLE") != title or rt.get("PART") not in corpus[title] or rt.get("PART") in FR_EXCLUDE_PARTS:
                    continue
                lines = regtext_lines(rt)
                for l in lines:
                    if l["k"] in ("amdpar", "heading"):
                        for m in SECTION_RE.finditer(l["t"]):
                            if m.group(1) == rt.get("PART"):
                                sections.add(f"{title} CFR {m.group(1)}.{m.group(2)}")
                blocks.append({"part": rt.get("PART"), "lines": lines})
            if not blocks:
                continue
            rules.append({"document_number": r["document_number"], "title": r["title"], "action": r.get("action"),
                          "citation": r.get("citation"), "publication_date": r["publication_date"],
                          "effective_on": r["effective_on"], "html_url": r["html_url"], "xml_url": r["full_text_xml_url"],
                          "xml_sha256": C.sha256_bytes(xml), "cfr_title": int(title),
                          "parts": sorted({b["part"] for b in blocks}, key=int), "sections": sorted(sections), "regtext": blocks})
            print(f"FR {r['document_number']} effective {r['effective_on']}: parts {sorted({b['part'] for b in blocks})}, "
                  f"{len(sections)} sections", flush=True)
    rules.sort(key=lambda r: (r["effective_on"], r["document_number"]))
    return {"queried_effective_gte": min(gte_by_title.values()), "queried_effective_gte_by_title": gte_by_title, "rules": rules}


def fetch_aim_pdf() -> dict:
    """The edition PDF used for table-heading patches (pipeline/table_patches.json)."""
    import patches as P
    p = P.PATCHES["pdf"]
    dst = P.PDF_PATH
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists() or C.sha256_file(dst) != p["sha256"]:
        dst.write_bytes(C.http_get(p["url"]))
    m = C.http_meta(p["url"])
    return {"url": p["url"], "sha256": C.sha256_file(dst), "bytes": dst.stat().st_size,
            "last_modified": m.get("headers", {}).get("Last-Modified", p.get("last_modified"))}


def posted_aim_editions(refresh: bool) -> list[str]:
    """Effective dates (M/D/YYYY) of AIM editions the FAA publications page currently links (HTML or PDF)."""
    html = C.http_get(C.CONFIG["aim_pdf"]["publications"], refresh=refresh, expect="html").decode("utf-8", "replace")
    text = C.norm_ws(BeautifulSoup(html, "lxml").get_text(" "))
    dates = re.findall(r"Aeronautical Information Manual \(\s*AIM\s*\)[^()]{0,80}\(\s*(?:HTML|PDF)\s*\)\s*\(effective (\d{1,2}/\d{1,2}/\d{4})\)", text)
    return sorted(set(dates))


def main() -> None:
    refresh = "--refresh-titles" in sys.argv
    ecfr = fetch_ecfr(refresh)
    src = {"ecfr": ecfr, "aim": fetch_aim(refresh),
           "fr": fetch_fr(refresh, {t: v["up_to_date_as_of"] for t, v in ecfr["titles"].items()})}
    src["aim"]["pdf"] = fetch_aim_pdf()
    src["aim"]["posted_editions"] = posted_aim_editions(refresh)
    src["fetched_at"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    C.write_json(C.DATA / "sources.json", src)
    print("fetch stats", C.stats)


if __name__ == "__main__":
    main()
