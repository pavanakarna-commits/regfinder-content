"""pipeline/prevpack.py: the previous prod pack is taken only from an index signed by a pinned key, with every byte
checked against it (as the app does)."""
from __future__ import annotations

import base64
import hashlib
import json
import sys
import unittest
import zlib
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import prevpack as PP  # noqa: E402

BASE = "https://pavanakarna-commits.github.io/regfinder-content/v1"
REL = "https://github.com/pavanakarna-commits/regfinder-content/releases/download/pack-18-prod"


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def deflate(b: bytes) -> bytes:
    c = zlib.compressobj(9, zlib.DEFLATED, -15)
    return c.compress(b) + c.flush()


class PrevPackTests(unittest.TestCase):
    def setUp(self):
        self.k = Ed25519PrivateKey.generate()
        pub = base64.b64encode(self.k.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)).decode()
        self.keys = {"prod-test": pub}
        self.corpus = b"SQLite format 3\x00" + b"x" * 1000
        self.manifest = json.dumps({"pack_version": 18, "files": [{"name": "corpus.sqlite", "sha256": sha(self.corpus),
                                                                    "bytes": len(self.corpus)}]}).encode()
        self.z = deflate(self.corpus)
        self.files = {f"{REL}/pack-manifest.json": self.manifest, f"{REL}/{sha(self.corpus)}.z": self.z}
        self.index = {"signing_key_id": "prod-test", "current": {
            "pack_version": 18,
            "manifest": {"url": f"{REL}/pack-manifest.json", "sha256": sha(self.manifest), "bytes": len(self.manifest)},
            "files": [{"name": "corpus.sqlite", "sha256": sha(self.corpus), "bytes": len(self.corpus),
                       "url": f"{REL}/{sha(self.corpus)}.z", "encoding": "deflate", "zbytes": len(self.z)}]}}
        self.sign()

    def sign(self, key=None):
        body = json.dumps(self.index).encode()
        self.files[f"{BASE}/manifest.json"] = body
        self.files[f"{BASE}/manifest.sig"] = base64.b64encode((key or self.k).sign(body))

    def fetch(self, url):
        if url not in self.files:
            raise FileNotFoundError(url)
        return self.files[url]

    def test_verified_download(self):
        idx, man, corpus = PP.fetch_previous(self.fetch, self.keys, BASE)
        self.assertEqual((idx["current"]["pack_version"], man, corpus), (18, self.manifest, self.corpus))

    def test_nothing_published(self):
        self.assertIsNone(PP.fetch_previous(lambda u: (_ for _ in ()).throw(FileNotFoundError(u)), self.keys, BASE))

    def test_unpinned_key_or_bad_signature(self):
        self.sign(Ed25519PrivateKey.generate())
        with self.assertRaises(SystemExit):
            PP.fetch_previous(self.fetch, self.keys, BASE)
        self.index["signing_key_id"] = "prod-other"
        self.sign()
        with self.assertRaises(SystemExit):
            PP.fetch_previous(self.fetch, self.keys, BASE)

    def test_tampered_corpus(self):
        bad = deflate(self.corpus[:-1] + b"y")
        self.files[f"{REL}/{sha(self.corpus)}.z"] = bad
        self.index["current"]["files"][0]["zbytes"] = len(bad)
        self.sign()
        with self.assertRaises(SystemExit):
            PP.fetch_previous(self.fetch, self.keys, BASE)

    def test_untrusted_host(self):
        evil = "https://example.com/pack-manifest.json"
        self.files[evil] = self.manifest
        self.index["current"]["manifest"]["url"] = evil
        self.sign()
        with self.assertRaises(SystemExit):
            PP.fetch_previous(self.fetch, self.keys, BASE)

    def test_pinned_keys_are_read_from_the_app_source(self):
        keys = PP.pinned_keys("prod")
        self.assertEqual(len(keys), 2)
        self.assertTrue(all(k.startswith("prod-") and len(base64.b64decode(v)) == 32 for k, v in keys.items()))


if __name__ == "__main__":
    unittest.main()
