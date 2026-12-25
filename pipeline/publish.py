"""Publish step (content repo CI, after approval): sign an unsigned pack, then produce the GitHub Release assets and the
signed Pages index the app reads.

  python pipeline/publish.py sign  --key PEM [--pack DIR]
      Sets signing_key_id in DIR/manifest.json (canonical JSON) and writes DIR/manifest.sig. Pack files are untouched.
  python pipeline/publish.py index --key PEM --tag TAG --out OUT [--pack DIR] [--previous-index FILE] [--channel prod|dev]
      OUT/assets/   release assets: <sha256>.z (raw DEFLATE of each pack file), pack-manifest.json, pack-manifest.sig,
                    amendments-<sha12>.json
      OUT/site/<channel path>/manifest.json + manifest.sig   the signed index (schema 1, sequence = unix time)
      Unchanged files keep their previous asset URL (delta: the app downloads only what changed).
  python pipeline/publish.py verify --index FILE --sig FILE --pubkey B64
      Re-verifies a published index like the app does (signature over the exact bytes).

The private key is read from the PEM path only; it is never printed or written anywhere else. The prod channel
(Pages path v1/) refuses any key that isn't a production (or backup) key pinned in Sources/Support/PackKeys.swift.
"""
from __future__ import annotations

import base64
import calendar
import hashlib
import json
import re
import sys
import time
import zlib
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey

import common as C

OWNER, REPO = "pavanakarna-commits", "regfinder-content"
PAGES = f"https://{OWNER}.github.io/{REPO}"
CHANNEL_PATH = {"prod": "v1", "dev": "dev/v1"}


def arg(name: str, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def canon(o) -> bytes:
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def load_key(path: str) -> Ed25519PrivateKey:
    k = serialization.load_pem_private_key(Path(path).read_bytes(), password=None)
    assert isinstance(k, Ed25519PrivateKey), "not an Ed25519 key"
    return k


def pub_b64(k: Ed25519PrivateKey) -> str:
    return base64.b64encode(k.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)).decode()


def production_pubs() -> set[str]:
    """Production + offline backup public keys pinned in the app."""
    s = (C.ROOT / "Sources" / "Support" / "PackKeys.swift").read_text()
    return {k for k in re.findall(r'(?:production|backup)PublicKey = "([^"]+)"', s)}


def key_id(k: Ed25519PrivateKey) -> str:
    raw = k.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    prefix = "prod" if pub_b64(k) in production_pubs() else "dev"
    return f"{prefix}-" + hashlib.sha256(raw).hexdigest()[:12]


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def deflate(b: bytes) -> bytes:
    c = zlib.compressobj(9, zlib.DEFLATED, -15)   # raw DEFLATE: what Apple's NSData .zlib decompresses
    return c.compress(b) + c.flush()


def cmd_sign() -> int:
    pack = Path(arg("--pack", str(C.PACK)))
    k = load_key(arg("--key"))
    m = json.loads((pack / "manifest.json").read_bytes())
    m["signing_key_id"] = key_id(k)
    body = canon(m)
    (pack / "manifest.json").write_bytes(body)
    (pack / "manifest.sig").write_bytes(base64.b64encode(k.sign(body)))
    print(json.dumps({"signed": True, "pack_version": m["pack_version"], "signing_key_id": m["signing_key_id"],
                      "manifest_sha256": sha(body)}))
    return 0


def cmd_index() -> int:
    pack = Path(arg("--pack", str(C.PACK)))
    out = Path(arg("--out"))
    tag = arg("--tag")
    channel = arg("--channel", "prod")
    k = load_key(arg("--key"))
    kid = key_id(k)
    if channel == "prod" and not kid.startswith("prod-"):
        print("refusing: the prod channel needs the production key pinned in the app")
        return 2
    body = (pack / "manifest.json").read_bytes()
    sig = (pack / "manifest.sig").read_bytes()
    Ed25519PublicKey.from_public_bytes(base64.b64decode(pub_b64(k))).verify(base64.b64decode(sig), body)
    m = json.loads(body)
    if m["signing_key_id"] != kid:
        print("refusing: pack signed by a different key than the index")
        return 2
    prev = {}
    if arg("--previous-index") and Path(arg("--previous-index")).exists():
        prev = json.loads(Path(arg("--previous-index")).read_text())
    problems = publish_problems(m, prev, channel, time.time())
    if problems:
        print("refusing:\n  " + "\n  ".join(problems))
        return 2
    prev_files = {f["sha256"]: f for p in ([prev["current"]] if prev.get("current") else []) for f in p["files"]}
    assets = out / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    rel = f"https://github.com/{OWNER}/{REPO}/releases/download/{tag}"
    files = []
    for f in m["files"]:
        if f["sha256"] in prev_files and prev_files[f["sha256"]].get("url"):
            files.append({**prev_files[f["sha256"]], "name": f["name"]})
            continue
        raw = (pack / f["name"]).read_bytes()
        assert sha(raw) == f["sha256"] and len(raw) == f["bytes"], f["name"]
        z = deflate(raw)
        (assets / f"{f['sha256']}.z").write_bytes(z)
        files.append({"name": f["name"], "sha256": f["sha256"], "bytes": f["bytes"], "url": f"{rel}/{f['sha256']}.z",
                      "encoding": "deflate", "zbytes": len(z)})
    (assets / "pack-manifest.json").write_bytes(body)
    (assets / "pack-manifest.sig").write_bytes(sig)
    amend = None
    ap = pack / "amendments.json"
    if ap.exists():
        ab = ap.read_bytes()
        name = f"amendments-{sha(ab)[:12]}.json"
        (assets / name).write_bytes(ab)
        amend = {"url": f"{rel}/{name}", "sha256": sha(ab), "bytes": len(ab)}
    current = {"pack_version": m["pack_version"], "activates_at": None, "edition": None,
               "manifest": {"url": f"{rel}/pack-manifest.json", "sha256": sha(body), "bytes": len(body)},
               "signature": {"url": f"{rel}/pack-manifest.sig", "sha256": sha(sig), "bytes": len(sig)},
               "files": files, "documents": changed_docs(m, prev)}
    seq = int(time.time())
    if prev.get("sequence", 0) >= seq:
        seq = prev["sequence"] + 1
    idx = {"schema": 1, "sequence": seq, "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "signing_key_id": kid,
           "min_app_version": m["min_app_version"], "current": current, "pending": [], "calendar": m.get("calendar") or [],
           "amendments": amend, "documents_sha": {d["id"]: d.get("source_sha256") for d in m["documents"]}}
    ib = canon(idx)
    site = out / "site" / CHANNEL_PATH[channel]
    site.mkdir(parents=True, exist_ok=True)
    (site / "manifest.json").write_bytes(ib)
    (site / "manifest.sig").write_bytes(base64.b64encode(k.sign(ib)))
    print(json.dumps({"index": str(site / "manifest.json"), "sequence": seq, "pack_version": m["pack_version"],
                      "new_assets": sum(1 for f in files if f["url"].startswith(rel)), "files": len(files),
                      "url": f"{PAGES}/{CHANNEL_PATH[channel]}/manifest.json"}))
    return 0


def publish_problems(m: dict, prev: dict, channel: str, now: float) -> list[str]:
    """Why this pack must not become the channel's CURRENT pack (empty = fine). The index has no activation time for
    `current`: every installed app switches to it as soon as it downloads it, so
      - its AIM/P/CG edition must already be in effect (calendar `installed` entry, activates_at = 0901Z on the
        effective date; DECISIONS M1b). Publishing a new edition earlier would switch apps before the effective date;
      - its pack_version must be above the channel's current one (apps ignore anything else);
      - prod only: pipeline/prod_floor.json (minimum pack number, pathways that shipped builds depend on), and a
        key_map (BUG-95) must have been computed against the channel's current pack."""
    out = []
    inst = [c for c in m.get("calendar") or [] if c.get("installed")]
    for c in inst:
        at = c.get("activates_at") or ""
        try:
            t = calendar.timegm(time.strptime(at, "%Y-%m-%dT%H:%M:%SZ")) if at else None
        except ValueError:
            t = None
        if t is None:
            out.append(f"calendar entry {c.get('edition')} has no valid activates_at ({at!r})")
        elif t > now:
            out.append(f"{c.get('edition')} activates at {at}; publish it as current only after that instant")
    cur = (prev.get("current") or {}).get("pack_version")
    if cur is not None and int(m["pack_version"]) <= int(cur):
        out.append(f"pack {m['pack_version']} is not above the channel's current pack {cur}")
    if channel == "prod":
        floor = json.loads((C.PIPE / "prod_floor.json").read_text())
        if int(m["pack_version"]) < floor["min_pack_version"]:
            out.append(f"pack {m['pack_version']} < prod floor {floor['min_pack_version']}: {floor['min_pack_version_why']}")
        # BUG-95: the key map's newest step must start at the pack installed apps have now. A pack diffed against an
        # older baseline (another pack was published while its PR waited) would move items saved on the newer one.
        km = m.get("key_map")
        if km is not None and cur is not None and int(km.get("baseline", -1)) != int(cur):
            out.append(f"key_map was computed against pack {km.get('baseline')}, but the channel's current pack is {cur}: "
                       "rebuild so the map starts at the current pack")
        have = set((m.get("pathways") or {}).get("versions", {}))
        missing = [p for p in floor["pathways"] if p not in have]
        if missing:
            out.append(f"pathways missing from the pack: {', '.join(missing)} ({floor['pathways_why']})")
    return out


def changed_docs(m: dict, prev: dict) -> list[str] | None:
    """Document ids whose source hash changed since the previously published pack (None = unknown)."""
    if not prev.get("current"):
        return None
    old = prev.get("documents_sha", {})
    if not old:
        return None
    return sorted(d["id"] for d in m["documents"] if old.get(d["id"]) != d.get("source_sha256"))


def cmd_verify() -> int:
    body = Path(arg("--index")).read_bytes()
    sig = base64.b64decode(Path(arg("--sig")).read_bytes())
    Ed25519PublicKey.from_public_bytes(base64.b64decode(arg("--pubkey"))).verify(sig, body)
    idx = json.loads(body)
    print(json.dumps({"verified": True, "sequence": idx["sequence"], "pack_version": idx["current"]["pack_version"],
                      "signing_key_id": idx["signing_key_id"]}))
    return 0


if __name__ == "__main__":
    sys.exit({"sign": cmd_sign, "index": cmd_index, "verify": cmd_verify}[sys.argv[1]]())
