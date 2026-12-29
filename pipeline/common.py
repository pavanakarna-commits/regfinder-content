"""Shared paths, config and the polite cached HTTP fetcher for the RegFinder content pipeline.

Everything the pipeline downloads or builds lives under build/ (git-ignored):
  build/cache/http   raw HTTP responses keyed by URL (re-runs never re-hit eCFR/FAA)
  build/data         fetched sources + parsed JSON
  build/pack         the Tier-1 pack the app bundles (corpus.sqlite, vectors.bin, figures/, manifest)
  build/models       Core ML query encoder + vocab
  build/keys         DEV signing key (never the production key; never committed)
"""
from __future__ import annotations

import hashlib
import json
import re
import time
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PIPE = ROOT / "pipeline"
BUILD = ROOT / "build"
CACHE = BUILD / "cache" / "http"
DATA = BUILD / "data"
PACK = BUILD / "pack"
MODELS = BUILD / "models"
KEYS = BUILD / "keys"
REPORTS = BUILD / "reports"
FIXTURES = ROOT / "Tests" / "Fixtures"

CONFIG = json.loads((PIPE / "config.json").read_text())

UA = "Mozilla/5.0 (compatible; regulations-reference-builder/1.0)"  # generic, no personal details
MIN_INTERVAL = 2.0
_last = 0.0
_session = None
stats = {"network": 0, "cache": 0, "bytes": 0}


def _sess():
    global _session
    if _session is None:
        import requests
        _session = requests.Session()
        _session.headers["User-Agent"] = UA
        _session.headers["Accept-Encoding"] = "gzip"  # eCFR answers 406 without it
    return _session


EXPECT_BY_EXT = {"xml": "xml", "json": "json", "html": "html", "htm": "html", "png": "png", "gif": "gif",
                 "jpg": "jpeg", "jpeg": "jpeg", "svg": "svg", "pdf": "pdf", "css": "css"}


def expected_kind(url: str) -> str | None:
    """What a URL should return, from its file extension (query ignored); None = unknown, not checked."""
    last = url.split("?", 1)[0].split("#", 1)[0].rsplit("/", 1)[-1]
    return EXPECT_BY_EXT.get(last.rsplit(".", 1)[-1].lower()) if "." in last else None


def body_problem(body: bytes, content_type: str, expect: str | None) -> str | None:
    """Why `body` isn't a `expect` response (e.g. an HTML error or bot page where XML was asked for), or None if it is.
    Such a response is never cached: a cached error page would be served as the document on every later run."""
    if expect is None:
        return None
    ct = (content_type or "").split(";", 1)[0].strip().lower()
    head = body[:2048].lstrip(b"\xef\xbb\xbf \t\r\n").lower()
    looks_html = head.startswith((b"<!doctype html", b"<html")) or b"<html" in head[:512]
    if not body:
        return "empty body"
    if expect == "html":
        return None if looks_html or "html" in ct else f"not HTML (content type {ct or 'none'})"
    if expect != "css" and ("html" in ct or looks_html):
        return f"HTML where {expect} was expected (content type {ct or 'none'})"
    if expect == "xml":
        from lxml import etree
        try:
            etree.fromstring(body)
        except etree.XMLSyntaxError as e:
            return f"not well-formed XML: {e}"
        return None
    if expect == "json":
        try:
            json.loads(body)
        except ValueError as e:
            return f"not JSON: {e}"
        return None
    magic = {"png": (b"\x89png\r\n\x1a\n",), "gif": (b"gif87a", b"gif89a"), "jpeg": (b"\xff\xd8\xff",), "pdf": (b"%pdf-",)}
    if expect in magic:
        return None if body[:8].lower().startswith(magic[expect]) else f"not a {expect} file"
    if expect == "svg":
        return None if b"<svg" in head else "not an SVG file"
    return None


def _cache_key(url: str, tag: str | None) -> str:
    return hashlib.sha1((url if not tag else f"{url}\n{tag}").encode()).hexdigest()


def http_get(url: str, *, refresh: bool = False, timeout: int = 120, expect: str | None = "auto",
             tag: str | None = None) -> bytes:
    """GET with an on-disk cache and >= 2 s between network requests. The body must be what the URL promises
    (`expect`, by default from the extension; see body_problem); a mismatch is retried like a 5xx, never cached, and
    raises if it persists. A cached body that fails the same check is a cache miss.
    `tag` scopes the cache entry (e.g. the AIM edition): a URL whose content belongs to an edition or date that the URL
    itself doesn't name is cached per tag, so a new edition is never served from an older edition's cache entry."""
    global _last
    CACHE.mkdir(parents=True, exist_ok=True)
    key = _cache_key(url, tag)
    body_p, meta_p = CACHE / f"{key}.bin", CACHE / f"{key}.meta.json"
    kind = expected_kind(url) if expect == "auto" else expect
    if body_p.exists() and not refresh:
        cached = body_p.read_bytes()
        ct = (json.loads(meta_p.read_text()).get("headers", {}).get("Content-Type", "") if meta_p.exists() else "")
        if body_problem(cached, ct, kind) is None:
            stats["cache"] += 1
            return cached
        body_p.unlink()  # a bad body cached before this check existed
        meta_p.unlink(missing_ok=True)
    problem = ""
    for attempt in range(5):
        wait = MIN_INTERVAL - (time.time() - _last)
        if wait > 0:
            time.sleep(wait)
        _last = time.time()
        r = _sess().get(url, timeout=timeout)
        stats["network"] += 1
        if r.status_code in (429, 500, 502, 503, 504):
            time.sleep(10 * (attempt + 1))
            continue
        r.raise_for_status()
        problem = body_problem(r.content, r.headers.get("Content-Type", ""), kind) or ""
        if problem:
            time.sleep(10 * (attempt + 1))
            continue
        body_p.write_bytes(r.content)
        meta_p.write_text(json.dumps({
            "url": url, "status": r.status_code, "fetched": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "headers": {k: v for k, v in r.headers.items() if k.lower() in (
                "content-type", "last-modified", "etag", "content-length", "date")},
        }, indent=1))
        stats["bytes"] += len(r.content)
        return r.content
    raise RuntimeError(f"giving up on {url}" + (f": {problem}" if problem else ""))


def http_meta(url: str, tag: str | None = None) -> dict:
    p = CACHE / f"{_cache_key(url, tag)}.meta.json"
    return json.loads(p.read_text()) if p.exists() else {}


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


WS = re.compile(r"\s+")


def norm_ws(s: str) -> str:
    """The ONLY transformation applied to source text: collapse runs of whitespace (incl. NBSP) to one
    space and trim. HTML/XML whitespace is not significant, so this keeps the text verbatim."""
    return WS.sub(" ", s).strip()


SUPER_FOLD = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻\u2044\u2212", "0123456789+-/-")


def strip_ws(s: str) -> str:
    """For the exact-text QA gate: drop all whitespace so the comparison is about characters only. Superscript digits and
    the fraction slash compare as their plain forms (inline_text writes them out); G4b (fidelity.py) checks those."""
    return WS.sub("", unicodedata.normalize("NFC", s)).translate(SUPER_FOLD)


def write_json(p: Path, obj) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1))


def read_json(p: Path):
    return json.loads(p.read_text())


def title_for_part(part: str) -> int:
    for t, parts in CONFIG["ecfr"]["parts"].items():
        if int(part) in parts:
            return int(t)
    return 14


def aim_anchor_key(href: str) -> str | None:
    """AIM paragraph key of an AIM HTML cross-reference, or None. Two anchor styles:
    Change 3 and earlier  "chap4_section_6.html#4-6-9"
    Basic 12/24/2026      "chap4_section_6.html#c_contingency_actions_..._4_6_9" (paragraph), with "__…-tbl_1" /
                          "__…-fig_2" appended for a table or figure in that paragraph (linked to the paragraph, as before).
    The page name must agree with the chapter and section of the anchor."""
    page, _, anchor = href.partition("#")
    if re.fullmatch(r"\d+-\d+-\d+", anchor):
        c, s, p = anchor.split("-")
    else:
        # the slug is cut at a fixed length, so it may end in "_" ("…_descent_from__4_6_11"); a table or figure
        # suffix starts with "__" and a letter ("__c_…-tbl_1", "__fig_fqy_jjg_nkc")
        m = re.search(r"_(\d{1,2})_(\d{1,2})_(\d{1,3})(?:__[a-z].*)?$", anchor)
        if not m:
            return None
        c, s, p = m.groups()
    pm = re.search(r"chap(\d+)_section_(\d+)\.html$", page)
    if pm and (int(pm.group(1)), int(pm.group(2))) != (int(c), int(s)):
        return None
    return f"AIM {int(c)}-{int(s)}-{int(p)}"
