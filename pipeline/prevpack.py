"""Fetch the previous pack of a channel (default prod: what installed apps have or will get) for keymap.py step.

  python pipeline/prevpack.py [--channel prod|dev] [--out build/prev]

Reads the channel's signed Pages index (v1/manifest.json + manifest.sig), verifies its Ed25519 signature against the
public keys pinned in the app (Sources/Support/PackKeys.swift; dev channel: PackKeysDev.swift), then downloads the pack
manifest and corpus.sqlite that the index lists and checks their SHA-256 and size, exactly like the app does. Public URLs
only (GitHub Pages and Releases); nothing secret is read. No published pack yet: writes nothing, and keymap.py step skips.

Output: OUT/manifest.json (the pack manifest bytes), OUT/corpus.sqlite, OUT/index.json.
"""
from __future__ import annotations

import base64
import hashlib
import json
import re
import shutil
import sys
import zlib
from pathlib import Path
from urllib.parse import urlparse

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

import common as C

OWNER, REPO = "pavanakarna-commits", "regfinder-content"
PAGES = f"https://{OWNER}.github.io/{REPO}"
CHANNEL_PATH = {"prod": "v1", "dev": "dev/v1"}
TRUSTED_HOSTS = {f"{OWNER}.github.io", "github.com", "objects.githubusercontent.com", "release-assets.githubusercontent.com"}


def arg(name: str, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def pinned_keys(channel: str) -> dict[str, str]:
    """key id -> base64 public key, as the app pins them."""
    if channel == "prod":
        s = (C.ROOT / "Sources" / "Support" / "PackKeys.swift").read_text()
        ids = dict(re.findall(r'static let (production|backup)KeyID = "([^"]+)"', s))
        pubs = dict(re.findall(r'static let (production|backup)PublicKey = "([^"]+)"', s))
        return {ids[r]: pubs[r] for r in ids if r in pubs}
    s = (C.ROOT / "Sources" / "Support" / "PackKeysDev.swift").read_text()
    kid = re.search(r'keyID = "([^"]+)"', s).group(1)
    return {kid: re.search(r'publicKey = "([^"]+)"', s).group(1)}


def verify_index(body: bytes, sig_text: bytes, keys: dict[str, str]) -> dict:
    """The app's SignedJSON.verify: key chosen by the index's signing_key_id, signature over the exact bytes."""
    idx = json.loads(body)
    pub = keys.get(idx.get("signing_key_id", ""))
    if pub is None:
        raise SystemExit(f"index signed by an unpinned key {idx.get('signing_key_id')!r}")
    try:
        Ed25519PublicKey.from_public_bytes(base64.b64decode(pub)).verify(base64.b64decode(sig_text.strip()), body)
    except InvalidSignature:
        raise SystemExit("index signature does not verify") from None
    return idx


def checked(url: str, data: bytes, sha256: str, size: int, what: str) -> bytes:
    if urlparse(url).scheme != "https" or urlparse(url).hostname not in TRUSTED_HOSTS:
        raise SystemExit(f"{what}: untrusted URL {url}")
    if len(data) != size or hashlib.sha256(data).hexdigest() != sha256:
        raise SystemExit(f"{what}: size or SHA-256 does not match the signed index")
    return data


def fetch_previous(fetch, keys: dict[str, str], base: str) -> tuple[dict, bytes, bytes] | None:
    """-> (index, pack manifest bytes, corpus.sqlite bytes), or None if the channel has no pack. `fetch(url) -> bytes`
    (raises on HTTP errors; a 404 index means nothing published)."""
    try:
        body = fetch(f"{base}/manifest.json")
        sig = fetch(f"{base}/manifest.sig")
    except FileNotFoundError:
        return None
    idx = verify_index(body, sig, keys)
    cur = idx["current"]
    mf = cur["manifest"]
    manifest = checked(mf["url"], fetch(mf["url"]), mf["sha256"], mf["bytes"], "pack manifest")
    pm = json.loads(manifest)
    if int(pm["pack_version"]) != int(cur["pack_version"]):
        raise SystemExit("pack manifest version differs from the index")
    f = next((x for x in cur["files"] if x["name"] == "corpus.sqlite"), None)
    if f is None:
        raise SystemExit("index lists no corpus.sqlite")
    raw = fetch(f["url"])
    if f.get("encoding") == "deflate":
        if len(raw) != f.get("zbytes", len(raw)):
            raise SystemExit("corpus.sqlite: compressed size does not match the index")
        raw = zlib.decompress(raw, -15)
    corpus = checked(f["url"], raw, f["sha256"], f["bytes"], "corpus.sqlite")
    listed = {x["name"]: x["sha256"] for x in pm["files"]}
    if listed.get("corpus.sqlite") != f["sha256"]:
        raise SystemExit("corpus.sqlite in the index is not the one the pack manifest signs")
    return idx, manifest, corpus


def http_fetch(url: str) -> bytes:
    import requests
    r = requests.get(url, timeout=300, headers={"User-Agent": C.UA})
    if r.status_code == 404:
        raise FileNotFoundError(url)
    r.raise_for_status()
    return r.content


def main() -> int:
    channel = arg("--channel", "prod")
    out = Path(arg("--out", str(C.BUILD / "prev")))
    if out.exists():
        shutil.rmtree(out)
    got = fetch_previous(http_fetch, pinned_keys(channel), f"{PAGES}/{CHANNEL_PATH[channel]}")
    if got is None:
        print(f"no published {channel} pack: nothing to diff against")
        return 0
    idx, manifest, corpus = got
    out.mkdir(parents=True)
    (out / "manifest.json").write_bytes(manifest)
    (out / "corpus.sqlite").write_bytes(corpus)
    C.write_json(out / "index.json", idx)
    print(json.dumps({"channel": channel, "pack_version": idx["current"]["pack_version"], "corpus_bytes": len(corpus),
                      "key_map_steps": len((json.loads(manifest).get("key_map") or {}).get("steps", []))}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
