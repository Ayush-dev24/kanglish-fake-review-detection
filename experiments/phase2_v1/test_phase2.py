import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import numpy as np
from models import canonical, model, perturb
from train import HERE, data, folds, calibrated
from predict import load, predict

OUT=HERE/"run_fixture_v2"


class Phase2(unittest.TestCase):
    def test_gate_precedes_intake(self):
        with patch.object(Path,"read_bytes",side_effect=AssertionError("opened data")):
            with self.assertRaisesRegex(ValueError,"private local"):
                data("gesis")

    def test_group_isolation(self):
        with (OUT/"partitions.csv").open() as f:
            rows=list(csv.DictReader(f))
        for a in range(5):
            for b in range(3):
                groups={role:{r["group"] for r in rows if r["outer"]==str(a) and
                              r["inner"]==str(b) and r["role"]==role}
                        for role in ("fit","validation","evaluation")}
                self.assertTrue(all(groups.values()))
                self.assertEqual(sum(map(len,groups.values())),len(set.union(*groups.values())))

    def test_reproducible_calibration(self):
        rows=data("fixture")
        x=np.array([r["kanglish_review"] for r in rows])
        y=np.array([r["label"] for r in rows])
        g=np.array([r["group_id"] for r in rows])
        def fit():
            return calibrated("combined_lr",1,x,y,list(folds(y,g,y,3)),None).predict_proba(x)
        np.testing.assert_allclose(fit(),fit(),rtol=0,atol=0)

    def test_feature_leakage(self):
        clf=model("hybrid",1).fit(["olle ide","bad ide","super ide","worst ide"],[0,1,0,1])
        clf.predict(["sentinelword"])
        for _,branch in clf[0].transformer_list:
            self.assertFalse({"sentinelword","senti"} & branch.vocabulary_.keys())

    def test_spellings(self):
        self.assertEqual(canonical("thumba illa 2.5 kg X-10!"),"tumba illa 2.5 kg X-10!")
        self.assertEqual(perturb("tumba illa 2.5 kg"),"thumba illa 2.5 kg")

    def test_inference(self):
        bundle=load(OUT)
        self.assertIsNone(predict(bundle," ")["fake_like"])
        result=predict(bundle,"tumba olle ide")
        self.assertEqual(result["status"],"insufficient_evidence")
        self.assertAlmostEqual(result["fake_like"]+result["genuine_like"],1)

    def test_integrity(self):
        with TemporaryDirectory() as temp:
            path=Path(temp)
            (path/"manifest.json").write_text((OUT/"manifest.json").read_text())
            (path/"model.joblib").write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError,"digest"):
                load(path)

    def test_result_completeness(self):
        with (OUT/"predictions.csv").open() as f:
            rows=list(csv.DictReader(f))
        for cell in {r["cell"] for r in rows}:
            ids=[r["id"] for r in rows if r["cell"]==cell]
            self.assertEqual(len(ids),60)
            self.assertEqual(len(set(ids)),60)
