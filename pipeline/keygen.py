"""Generate the PRODUCTION (or BACKUP) Ed25519 pack-signing key (run once each; DECISIONS 2026-12-08).

  python pipeline/keygen.py <absolute path of the new private-key file>            production slot
  python pipeline/keygen.py --backup <absolute path of the new private-key file>   backup slot (offline only, never CI)

- Refuses to overwrite an existing file. The private key is written with mode 0600 (umask 077) and is NEVER printed,
  logged or committed. Upload it to CI with `gh secret set REGFINDER_PACK_KEY < <file>` (stdin; nothing printed).
- Prints only the PUBLIC key (base64, raw 32 bytes) and its key id, and pins them in Sources/Support/PackKeys.swift.
"""
from __future__ import annotations

import base64
import hashlib
import os
import re
import sys
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

ROOT = Path(__file__).resolve().parent.parent


def key_id(pub: bytes, prefix: str = "prod") -> str:
    return f"{prefix}-" + hashlib.sha256(pub).hexdigest()[:12]


def pin(pub_b64: str, kid: str, slot: str = "production") -> None:
    p = ROOT / "Sources" / "Support" / "PackKeys.swift"
    s = p.read_text()
    if f"static let {slot}KeyID" not in s:
        raise SystemExit(f"PackKeys.swift has no {slot} slot")
    s = re.sub(rf'static let {slot}KeyID = "[^"]*"', f'static let {slot}KeyID = "{kid}"', s)
    s = re.sub(rf'static let {slot}PublicKey = "[^"]*"', f'static let {slot}PublicKey = "{pub_b64}"', s)
    p.write_text(s)


def main() -> int:
    args = sys.argv[1:]
    slot = "production"
    if args[:1] == ["--backup"]:
        slot, args = "backup", args[1:]
    if len(args) != 1:
        print(__doc__)
        return 2
    out = Path(args[0])
    if out.exists():
        print(f"refusing: {out.name} exists (rotate keys deliberately, never overwrite)")
        return 1
    k = Ed25519PrivateKey.generate()
    pem = k.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
    old = os.umask(0o077)
    try:
        fd = os.open(out, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "wb") as f:
            f.write(pem)
    finally:
        os.umask(old)
    os.chmod(out, 0o600)
    pub = k.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    b64 = base64.b64encode(pub).decode()
    kid = key_id(pub)
    pin(b64, kid, slot)
    print(f"{slot} public key {b64} id {kid} (private key written, mode 600)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
