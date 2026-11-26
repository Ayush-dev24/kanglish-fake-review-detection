import hashlib
import json
import unittest
from unittest.mock import patch
from fastapi.testclient import TestClient
import screening
from api import app

SAMPLE="Ee phone battery tumba chennagide aadre camera quality swalpa kadime ide."


class CandidateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client=TestClient(app)
        cls.client.__enter__()

    @classmethod
    def tearDownClass(cls):cls.client.__exit__(None,None,None)

    def test_scores(self):
        result=self.client.post("/screen",json={"text":SAMPLE}).json()
        self.assertAlmostEqual(result["fake_like"]+result["genuine_like"],1)
        self.assertEqual(result["status"],"insufficient_evidence")
        self.assertIn("independent_validation_pending",result["abstention_reasons"])

    def test_guards(self):
        for text,reason in [("","empty"),("tumba olle","short_input"),
                ("This new phone takes wonderful photos in daylight with great battery life.","insufficient_kanglish_evidence"),
                ("ನನ್ನ phone tumba olle camera takes really good pictures today","unsupported_script"),
                ("Nanna hostel food tumba chennagide matte olle dose sigutte.","outside_known_product_domain")]:
            r=self.client.post("/screen",json={"text":text}).json()
            self.assertIn(reason,r["abstention_reasons"]);self.assertIsNone(r["fake_like"])

    def test_batch_order(self):
        r=self.client.post("/screen-batch",json={"reviews":[{"text":""},{"text":SAMPLE}]}).json()
        self.assertEqual(r[1],self.client.post("/screen",json={"text":SAMPLE}).json())
        self.assertIn("empty",r[0]["abstention_reasons"])

    def test_input_limits_and_redaction(self):
        for body in ({"text":7},{"text":"x"*8001},{"text":"PRIVATE SENTINEL","secret":1}):
            r=self.client.post("/screen",json=body)
            self.assertEqual(r.status_code,422);self.assertEqual(r.json(),{"error":"invalid_request"})
        self.assertEqual(self.client.post("/screen",content=b"x"*262145).status_code,413)
        self.assertEqual(self.client.post("/screen-batch",json={"reviews":[]}).status_code,422)

    def test_metadata(self):
        for url in ("/health","/model-info","/research-metrics"):self.assertEqual(self.client.get(url).status_code,200)
        self.assertFalse(self.client.get("/model-info").json()["operational_decisions_enabled"])
        self.assertEqual(self.client.get("/research-metrics").json()["n"],980)
        self.assertEqual(self.client.get("/private/training.csv").status_code,404)

    def test_unfamiliar_text(self):
        text="tumba phone "+"xqzplwx "*12
        response=self.client.post("/screen",json={"text":text}).json()
        self.assertIn("low_character_coverage",response["abstention_reasons"])
        self.assertIsNone(response["fake_like"])

    def test_hash_before_load(self):
        with patch.object(screening,"PIN","0"*64),patch.object(screening.joblib,"load") as loader:
            with self.assertRaises(ValueError):screening.load()
            loader.assert_not_called()

    def test_no_input_rewriting(self):
        text=SAMPLE+" ₹299 2.5 kg Pixel-10 illa!"
        with patch.object(app.state.candidate,"predict_proba",wraps=app.state.candidate.predict_proba) as fn:
            self.client.post("/screen",json={"text":text})
            fn.assert_called_once_with([text])
