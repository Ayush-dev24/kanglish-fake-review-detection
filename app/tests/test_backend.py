"""Additional backend tests for the extended research application.
Tests the normalization diagnostic endpoint and application-specific behavior.
"""
import hashlib
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "backend"))
import api


class NormalizationDiagnosticTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(api.app)
        cls.client.__enter__()

    @classmethod
    def tearDownClass(cls):
        cls.client.__exit__(None, None, None)

    def test_normalization_endpoint_exists(self):
        r = self.client.get("/normalization-diagnostic", params={"text": "Battery tumba chennagide"})
        self.assertEqual(r.status_code, 200)
        data = r.json()
        self.assertIn("model_version", data)
        self.assertIn("input_text", data)
        self.assertIn("normalized_text", data)
        self.assertIn("total_tokens", data)
        self.assertIn("changed_tokens", data)
        self.assertIn("tokens", data)

    def test_normalization_detects_changes(self):
        r = self.client.get("/normalization-diagnostic", params={"text": "aagutte aagide maadbeku"})
        data = r.json()
        self.assertGreater(data["changed_tokens"], 0)
        changed = [t for t in data["tokens"] if t["changed"]]
        self.assertGreater(len(changed), 0)

    def test_normalization_no_changes(self):
        r = self.client.get("/normalization-diagnostic", params={"text": "This is English only text"})
        data = r.json()
        # English-only text should have no normalization changes
        self.assertEqual(data["changed_tokens"], 0)

    def test_normalization_token_tags(self):
        r = self.client.get("/normalization-diagnostic", params={"text": "3000mAh phone super"})
        data = r.json()
        tags = [t["tag"] for t in data["tokens"]]
        self.assertIn("protected", tags)  # 3000mAh
        self.assertIn("english", tags)    # phone
        self.assertIn("ambiguous", tags)  # super

    def test_model_info_threshold(self):
        r = self.client.get("/model-info")
        data = r.json()
        self.assertEqual(data["threshold"], 0.8)
        self.assertFalse(data["operational_decisions_enabled"])

    def test_health_ready(self):
        r = self.client.get("/health")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["status"], "ready")

    def test_research_metrics_structure(self):
        r = self.client.get("/research-metrics")
        data = r.json()
        required = ["population", "model_family", "n", "accuracy", "macro_f1", "roc_auc"]
        for key in required:
            self.assertIn(key, data)
        self.assertEqual(data["n"], 980)

    def test_screen_preserves_original_text(self):
        text = "Battery tumba chennagide aadre camera quality swalpa kadime ide. ₹299!"
        with patch.object(api.app.state.candidate, "predict_proba", wraps=api.app.state.candidate.predict_proba) as fn:
            self.client.post("/screen", json={"text": text})
            fn.assert_called_once_with([text])

    def test_batch_preserves_order(self):
        texts = ["Battery tumba chennagide aadre camera quality.", "", "Phone tumba chennagi work aagutte fast."]
        r = self.client.post("/screen-batch", json={"reviews": [{"text": t} for t in texts]})
        results = r.json()
        self.assertEqual(len(results), 3)
        self.assertIn("empty", results[1]["abstention_reasons"])

    def test_no_private_endpoints(self):
        r = self.client.get("/private/training.csv")
        self.assertEqual(r.status_code, 404)


class ApplicationIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(api.app)
        cls.client.__enter__()

    @classmethod
    def tearDownClass(cls):
        cls.client.__exit__(None, None, None)

    def test_end_to_end_valid_review(self):
        """Full flow: valid Kanglish review gets diagnostic scores."""
        text = "Battery tumba chennagide aadre camera quality swalpa kadime ide."
        r = self.client.post("/screen", json={"text": text})
        self.assertEqual(r.status_code, 200)
        data = r.json()
        self.assertEqual(data["model_version"], "gesis980-charlr-1.0.0")
        self.assertEqual(data["status"], "insufficient_evidence")

    def test_end_to_end_empty_input(self):
        r = self.client.post("/screen", json={"text": ""})
        self.assertEqual(r.status_code, 200)
        data = r.json()
        self.assertIn("empty", data["abstention_reasons"])
        self.assertIsNone(data["fake_like"])

    def test_end_to_end_english_only(self):
        r = self.client.post("/screen", json={"text": "This new phone takes wonderful photos in daylight."})
        self.assertEqual(r.status_code, 200)
        data = r.json()
        self.assertIn("insufficient_kanglish_evidence", data["abstention_reasons"])

    def test_end_to_end_mixed_script(self):
        r = self.client.post("/screen", json={"text": "নನ್ನ phone tumba olle camera takes really good pictures today"})
        self.assertEqual(r.status_code, 200)
        data = r.json()
        self.assertIn("unsupported_script", data["abstention_reasons"])

    def test_413_payload_too_large(self):
        r = self.client.post("/screen", content=b"x" * 262145)
        self.assertEqual(r.status_code, 413)

    def test_422_invalid_request(self):
        r = self.client.post("/screen", json={"text": 7})
        self.assertEqual(r.status_code, 422)
        self.assertEqual(r.json(), {"error": "invalid_request"})

    def test_no_null_as_zero(self):
        """Null scores must not be rendered as 0% — verified in API response."""
        r = self.client.post("/screen", json={"text": ""})
        data = r.json()
        self.assertIsNone(data["fake_like"])
        self.assertIsNone(data["genuine_like"])
        self.assertIsNone(data["calibrated_confidence"])

    def test_independent_validation_pending(self):
        """Every result includes independent_validation_pending."""
        r = self.client.post("/screen", json={"text": "Battery tumba chennagide aadre camera quality swalpa kadime ide."})
        data = r.json()
        self.assertIn("independent_validation_pending", data["abstention_reasons"])


if __name__ == "__main__":
    unittest.main()
