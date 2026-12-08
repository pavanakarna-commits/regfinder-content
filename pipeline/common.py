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


def http_get(url: str, *, refresh: bool = False, timeout: int = 120) -> bytes:
    """GET with an on-disk cache and >= 2 s between network requests."""
    global _last
    CACHE.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha1(url.encode()).hexdigest()
    body_p, meta_p = CACHE / f"{key}.bin", CACHE / f"{key}.meta.json"
    if body_p.exists() and not refresh:
        stats["cache"] += 1
        return body_p.read_bytes()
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
        body_p.write_bytes(r.content)
        meta_p.write_text(json.dumps({
            "url": url, "status": r.status_code, "fetched": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "headers": {k: v for k, v in r.headers.items() if k.lower() in (
                "content-type", "last-modified", "etag", "content-length", "date")},
        }, indent=1))
        stats["bytes"] += len(r.content)
        return r.content
    raise RuntimeError(f"giving up on {url}")


def http_meta(url: str) -> dict:
    p = CACHE / f"{hashlib.sha1(url.encode()).hexdigest()}.meta.json"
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


def strip_ws(s: str) -> str:
    """For the exact-text QA gate: drop all whitespace so the comparison is about characters only."""
    return WS.sub("", unicodedata.normalize("NFC", s))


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
