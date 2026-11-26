import hashlib
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
import numpy as np
from fastapi.testclient import TestClient
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'backend'))
import api
import screening

class ReleaseTests(unittest.TestCase):
    def test_unavailable(self):
        with patch.object(screening,'load',side_effect=ValueError('integrity')),TestClient(api.app) as c:
            for path in ('/health','/screen','/screen-batch'):
                r=c.get(path) if path=='/health' else c.post(path,json={})
                self.assertEqual(r.status_code,503)
                self.assertNotIn('integrity',r.text)
    def test_reproducibility(self):
        x=['Phone tumba chennagide aadre camera quality swalpa kadime ide.']
        a,b=screening.load(),screening.load()
        self.assertEqual(list(a.classes_),[0,1])
        self.assertEqual(len(a.calibrated_classifiers_),3)
        independent=[]
        for fold in a.calibrated_classifiers_:
            v=fold.estimator[0].transformer_list[0][1]
            self.assertEqual((v.analyzer,v.ngram_range,v.max_features,v.sublinear_tf,v.norm,v.lowercase),('char',(3,5),10000,True,'l2',True))
            lr=fold.estimator[-1]
            self.assertEqual((lr.solver,lr.C),('liblinear',0.25))
            margin=fold.estimator.decision_function(x)[0]
            cal=fold.calibrators[0]
            independent.append(1/(1+np.exp(cal.a_*margin+cal.b_)))
        np.testing.assert_array_equal(a.predict_proba(x),b.predict_proba(x))
        self.assertAlmostEqual(np.mean(independent),a.predict_proba(x)[0,1],places=13)
    def test_diagnostic_privacy(self):
        with TestClient(api.app) as c:
            self.assertEqual(c.get('/normalization-diagnostic').status_code,405)
            for value,code in [('thumba',200),('a'*8001,422)]:
                r=c.post('/normalization-diagnostic',json={'text':value})
                self.assertEqual(r.status_code,code)
                self.assertEqual(r.headers['cache-control'],'no-store')
                if code==200:
                    self.assertFalse(r.json()['tokens'][0]['changed'])
                    self.assertIn('lacks',r.json()['tokens'][0]['reason'])
            self.assertEqual(c.post('/screen',content=b'{').status_code,422)
            for path in ['/backend/candidate.joblib','/metrics.json','/restore/','/screenshots/']:
                self.assertEqual(c.get(path).status_code,404)
            self.assertEqual(c.get('/health',headers={'host':'unrelated.invalid'}).status_code,400)

