"""Generate the PRODUCTION Ed25519 pack-signing key (run once; DECISIONS 2026-12-08 M1a review).

  python pipeline/keygen.py <absolute path of the new private-key file>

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


def pin(pub_b64: str, kid: str) -> None:
    p = ROOT / "Sources" / "Support" / "PackKeys.swift"
    s = p.read_text()
    s = re.sub(r'static let productionKeyID = "[^"]*"', f'static let productionKeyID = "{kid}"', s)
    s = re.sub(r'static let productionPublicKey = "[^"]*"', f'static let productionPublicKey = "{pub_b64}"', s)
    p.write_text(s)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    out = Path(sys.argv[1])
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
    pin(b64, kid)
    print(f"production public key {b64} id {kid} (private key written, mode 600)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
