import asyncio
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend import kanglens


class KangLensTests(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.object(kanglens.api.screening, "load", return_value=object()))
        self.client = self.enterContext(TestClient(kanglens.app))

    def test_home_serves_kanglens_and_local_assets(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("<title>KangLens", response.text)
        self.assertEqual(response.headers["cache-control"], "no-store")
        self.assertIn("connect-src 'self'", response.headers["content-security-policy"])
        for url, mime in (
            ("/static/app.js", "text/javascript"),
            ("/static/styles.css", "text/css"),
            ("/static/research-metrics.json", "application/json"),
            ("/static/vendor/core/tesseract-core-lstm.wasm", "application/wasm"),
        ):
            with self.subTest(url=url):
                asset = self.client.get(url)
                self.assertEqual(asset.status_code, 200)
                self.assertTrue(asset.headers["content-type"].startswith(mime))
        self.assertEqual(self.client.get("/static/backend/candidate.joblib").status_code, 404)

    def test_normalization_uses_post_and_preserves_original_input(self):
        text = "Phone aagide tumba chennagide"
        self.assertEqual(self.client.get("/normalization-diagnostic").status_code, 405)
        response = self.client.post("/normalization-diagnostic", json={"text": text})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["referrer-policy"], "no-referrer")
        self.assertEqual(response.json()["input_text"], text)
        self.assertGreater(response.json()["changed_tokens"], 0)
        invalid = self.client.post("/normalization-diagnostic", json={"text": "x" * 8001})
        self.assertEqual(invalid.status_code, 422)
        self.assertEqual(invalid.json(), {"error": "invalid_request"})

    def test_batch_uses_existing_model_guard_and_keeps_order(self):
        response = self.client.post("/screen-batch", json={"reviews": [{"text": ""}, {"text": "phone"}]})
        self.assertEqual(response.status_code, 200)
        results = response.json()
        self.assertEqual([item["status"] for item in results], ["insufficient_evidence"] * 2)
        self.assertIn("empty", results[0]["abstention_reasons"])
        self.assertIn("short_input", results[1]["abstention_reasons"])
        self.assertTrue(all(item["fake_like"] is None for item in results))

    def test_cross_origin_review_request_is_rejected(self):
        response = self.client.post(
            "/screen", json={"text": "synthetic test"}, headers={"Origin": "https://example.invalid"}
        )
        self.assertEqual(response.status_code, 403)

    def test_missing_model_does_not_hide_frontend_or_enable_scoring(self):
        with patch.object(kanglens.api.screening, "load", side_effect=FileNotFoundError), TestClient(kanglens.app) as client:
            self.assertEqual(client.get("/").status_code, 200)
            self.assertEqual(client.get("/health").status_code, 503)
            for path, body in (("/screen", {"text": ""}), ("/screen-batch", {"reviews": [{"text": ""}]})):
                response = client.post(path, json=body)
                self.assertEqual(response.status_code, 503)
                self.assertEqual(response.json(), {"error": "model_unavailable"})

    def test_disconnected_post_does_not_create_an_error_response(self):
        scope = {"type": "http", "method": "POST", "scheme": "http", "path": "/screen",
                 "query_string": b"", "headers": [(b"host", b"127.0.0.1")]}
        incoming = iter(({"type": "http.request", "body": b'{"text":', "more_body": True}, {"type": "http.disconnect"}))
        sent = []

        async def receive():
            return next(incoming)

        async def send(message):
            sent.append(message)

        asyncio.run(kanglens.app(scope, receive, send))
        self.assertEqual(sent, [])
