import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from deploy import serve


ORIGIN = "https://kanglens-preview.onrender.com"
PASSWORD = "local-automated-test-placeholder-only"


class HostedTests(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.object(serve.kanglens.api.screening, "load", side_effect=FileNotFoundError))
        self.client = self.enterContext(TestClient(serve.create_service(ORIGIN, PASSWORD), base_url=ORIGIN.replace("https:", "http:")))
        self.auth = ("kanglens", PASSWORD)

    def test_health_check_does_not_require_weights_or_credentials(self):
        health = self.client.get("/healthz")
        self.assertEqual(health.status_code, 200)
        self.assertEqual(health.json(), {"status": "serving"})
        self.assertEqual(self.client.get("/health", auth=self.auth).status_code, 503)
        response = self.client.post("/screen", auth=self.auth, headers={"Origin": ORIGIN}, json={"text": ""})
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json(), {"error": "model_unavailable"})

    def test_credentials_protect_page_assets_and_metrics(self):
        for path in ("/", "/static/app.js", "/research-metrics", "/model-info", "/health"):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 401)
                self.assertTrue(response.headers["www-authenticate"].startswith("Basic "))
        self.assertEqual(self.client.get("/", auth=("kanglens", "wrong")).status_code, 401)
        self.assertIn("<title>KangLens", self.client.get("/", auth=self.auth).text)
        self.assertEqual(self.client.get("/static/backend/candidate.joblib", auth=self.auth).status_code, 404)

    def test_only_configured_https_origin_works_behind_http_proxy(self):
        kwargs = {"auth": self.auth, "json": {"text": "Phone aagide tumba chennagide"}}
        self.assertEqual(self.client.post("/normalization-diagnostic", headers={"Origin": ORIGIN}, **kwargs).status_code, 200)
        self.assertEqual(self.client.post("/normalization-diagnostic", headers={"Origin": "https://example.invalid"}, **kwargs).status_code, 403)
        self.assertEqual(self.client.get("/", auth=self.auth, headers={"Host": "example.invalid"}).status_code, 400)

    def test_invalid_hosting_configuration_fails_closed(self):
        for origin, password in ((ORIGIN, ""), ("http://kanglens-preview.onrender.com", PASSWORD), (ORIGIN + "/app", PASSWORD)):
            with self.subTest(origin=origin, password_configured=bool(password)):
                with self.assertRaises(ValueError):
                    serve.create_service(origin, password)
