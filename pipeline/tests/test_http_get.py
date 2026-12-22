"""The fetch cache never stores a response that isn't what the URL promises (CI run 51168095162: the Federal Register
answered an .xml URL with an HTML page). Run: python -m unittest discover -s pipeline/tests"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import common as C  # noqa: E402

XML = b'<?xml version="1.0"?><FEDREG><RULE/></FEDREG>'
HTML = b'<!DOCTYPE html><html><head><link rel="preconnect" crossorigin></head><body>Request access</body></html>'
PNG = b"\x89PNG\r\n\x1a\n" + b"\0" * 16


class FakeResponse:
    def __init__(self, body: bytes, content_type: str, status: int = 200):
        self.content, self.status_code, self.headers = body, status, {"Content-Type": content_type}

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(self.status_code)


class FakeSession:
    def __init__(self, *responses: FakeResponse):
        self.responses, self.calls = list(responses), 0

    def get(self, url, timeout=None):
        self.calls += 1
        return self.responses[min(self.calls, len(self.responses)) - 1]


class HttpGetGuardTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.patches = [mock.patch.object(C, "CACHE", Path(self.tmp.name)), mock.patch.object(C, "MIN_INTERVAL", 0),
                        mock.patch.object(C.time, "sleep", lambda s: None)]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        C._session = None
        self.tmp.cleanup()

    def use(self, *responses):
        C._session = FakeSession(*responses)
        return C._session

    def cached_files(self):
        return list(Path(self.tmp.name).iterdir())

    def test_html_for_an_xml_url_is_retried_never_cached_and_raises(self):
        s = self.use(FakeResponse(HTML, "text/html"))
        with self.assertRaises(RuntimeError) as e:
            C.http_get("https://example.test/full_text/xml/2026-1.xml")
        self.assertIn("HTML where xml was expected", str(e.exception))
        self.assertEqual(s.calls, 5)
        self.assertEqual(self.cached_files(), [])

    def test_a_transient_html_page_then_xml_caches_the_xml(self):
        s = self.use(FakeResponse(HTML, "text/html"), FakeResponse(XML, "text/xml"))
        self.assertEqual(C.http_get("https://example.test/a.xml"), XML)
        self.assertEqual(s.calls, 2)
        self.assertEqual(C.http_get("https://example.test/a.xml"), XML)  # from the cache
        self.assertEqual(s.calls, 2)

    def test_html_mislabelled_as_xml_is_caught_by_its_content(self):
        self.use(FakeResponse(HTML, "application/xml"))
        with self.assertRaises(RuntimeError):
            C.http_get("https://example.test/b.xml")
        self.assertEqual(self.cached_files(), [])

    def test_json_url_needs_json(self):
        self.use(FakeResponse(b"<html>oops</html>", "text/html"))
        with self.assertRaises(RuntimeError):
            C.http_get("https://example.test/api/documents.json?x=1")
        self.use(FakeResponse(b'{"results": []}', "application/json"))
        self.assertEqual(C.http_get("https://example.test/api/documents.json?x=1"), b'{"results": []}')

    def test_image_needs_its_magic_bytes(self):
        self.use(FakeResponse(b"GIF89a....", "image/png"))
        with self.assertRaises(RuntimeError):
            C.http_get("https://example.test/f.png")
        self.use(FakeResponse(PNG, "image/png"))
        self.assertEqual(C.http_get("https://example.test/f.png"), PNG)

    def test_a_bad_body_already_in_the_cache_is_refetched(self):
        url = "https://example.test/c.xml"
        self.use(FakeResponse(XML, "text/xml"))
        C.http_get(url)
        body = next(p for p in self.cached_files() if p.suffix == ".bin")
        body.write_bytes(HTML)  # as if cached before the guard existed
        s = self.use(FakeResponse(XML, "text/xml"))
        self.assertEqual(C.http_get(url), XML)
        self.assertEqual(s.calls, 1)
        self.assertEqual(body.read_bytes(), XML)

    def test_unknown_extensions_and_html_pages_pass(self):
        self.assertIsNone(C.expected_kind("https://www.faa.gov/air_traffic/publications/"))
        self.use(FakeResponse(HTML, "text/html"))
        self.assertEqual(C.http_get("https://example.test/aim/index.html"), HTML)
        self.assertEqual(C.http_get("https://example.test/publications/", expect="html"), HTML)


if __name__ == "__main__":
    unittest.main()
