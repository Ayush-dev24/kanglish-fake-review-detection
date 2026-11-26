import unittest
import json
from common import *
from language import RULES
from training import agreement


class Phase4Tests(unittest.TestCase):
    def test_normalization_context(self):
        self.assertEqual(analyze("aagide")[0],"aagide")
        self.assertEqual(analyze("idu aagide")[0],"idu agide")
        self.assertEqual(analyze("idu Aagide")[0],"idu Aagide")

    def test_protection(self):
        s="illa ₹599 2.5 kg Pixel-10 good! idu aagide"
        self.assertEqual(analyze(s)[0],s.replace("aagide","agide"))
        self.assertEqual(analyze("case phonege bar")[0],"case phonege bar")

    def test_idempotence_trace(self):
        for s in ["idu aagide","tumba maadbeku","illa 2.5 kg"]:
            t,log=analyze(s)
            self.assertEqual(analyze(t)[0],t)
            for offset,old,*_ in log:self.assertEqual(s[offset:offset+len(old)],old)

    def test_stress(self):
        self.assertTrue(set(RULES["heldout"].values()).isdisjoint(RULES["rules"]))
        self.assertEqual(transform("swalpa illa","heldout"),"svalpa illa")
        self.assertEqual(transform("swalpa illa","sensitivity"),"swalpa ide")

    def test_agreement(self):
        self.assertAlmostEqual(agreement(np.array([.9]),np.array([.8]))[0],.85)
        self.assertLess(abs(agreement(np.array([.9]),np.array([.2]))[0]-.5),.05)

    def test_saved_evaluation(self):
        ids,txt,y,g,folds=cohort()
        rr=read(HERE/"predictions.csv")
        self.assertEqual(len(rr),9*980)
        for mode in {r["mode"] for r in rr}:
            for outer,inner,test in folds:
                actual=[r["id"] for r in rr if r["mode"]==mode and r["outer"]==str(outer)]
                self.assertCountEqual(actual,[ids[i] for i in test])
                for a,b in inner:self.assertFalse(set(g[test]) & (set(g[a])|set(g[b])))

    def test_integrity(self):
        m=json.loads((HERE/"model_manifest.json").read_text())
        self.assertEqual(m["prediction_sha256"],digest(HERE/"predictions.csv"))
        self.assertEqual(m["partitions_sha256"],digest(REF/"partitions.csv"))
        self.assertEqual(m["normalizer_sha256"],digest(HERE/"KANGLISH_NORMALIZATION_RULES.json"))
