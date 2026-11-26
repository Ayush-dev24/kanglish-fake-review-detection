import unittest
import numpy as np
from experiment import REF, read, design, splits, canonical, perturb
from reports import intervals


class Phase3Tests(unittest.TestCase):
    def test_same_outer_and_inner_groups(self):
        rows=[r for r in read(REF/"predictions.csv") if r["cell"]=="char_lr"]
        ids=[r["id"] for r in rows]; groups=np.array([r["group"] for r in rows])
        seen=[]
        for fold,inner,test in splits(ids,groups):
            self.assertTrue(all(int(rows[i]["fold"])==fold for i in test))
            self.assertEqual(len(inner),3)
            seen.extend(test)
        self.assertEqual(sorted(seen),list(range(980)))

    def test_fold_augmentation_and_weights(self):
        words=["tumba battery","illa 2.5 kg","thumba unseen X-10"]
        vectors={s:np.array([1.,0.]) for w in words for s in (w,perturb(w))}
        ids,w,matrices=design(vectors,words,np.array([0,1]),np.array([2]),"augmented")
        np.testing.assert_array_equal(ids,[0,1,0])
        self.assertEqual(w[ids==0].sum(),1)
        self.assertEqual(w[ids==1].sum(),1)
        self.assertEqual(matrices[1].shape[0],1)

    def test_features_have_no_test_vocabulary(self):
        words=["alpha beta","delta omega","uniquesentinel"]
        vec={s:np.array([1.,0.]) for s in words}
        _,_,(_,v,_)=design(vec,words,np.array([0,1]),np.array([2]),"char_hybrid")
        self.assertEqual(v[:,2:].nnz,0)

    def test_preservation(self):
        self.assertEqual(canonical("thumba illa 2.5 kg X-10!"),"tumba illa 2.5 kg X-10!")
        self.assertEqual(perturb("thumba illa 2.5 kg X-10!"),"tumba illa 2.5 kg X-10!")

    def test_paired_interval(self):
        y=np.array([0,1,0,1]); p=np.array([.1,.9,.1,.9])
        groups=np.array([0,0,1,1]); draw=np.array([[0,2],[2,0],[1,1]])
        np.testing.assert_array_equal(intervals(y,p,groups,draw),np.ones(3))

    def test_prediction_manifest(self):
        from experiment import HERE,digest
        import json
        m=json.loads((HERE/"minilm/manifest.json").read_text())
        self.assertEqual(m["partitions_sha256"],digest(REF/"partitions.csv"))
        self.assertEqual(m["predictions_sha256"],digest(HERE/"minilm/predictions.csv"))
        rows=read(HERE/"minilm/predictions.csv")
        for cell in {r["cell"] for r in rows}:
            ids=[r["id"] for r in rows if r["cell"]==cell]
            self.assertEqual(len(ids),980)
            self.assertEqual(len(set(ids)),980)
