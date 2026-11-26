"""Reproduce the fixed candidate with the authorized private GESIS-only snapshot."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.calibration import CalibratedClassifierCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion,make_pipeline
from sklearn.model_selection import StratifiedGroupKFold

ROOT=Path(__file__).resolve().parent


def sha(path):
    with path.open("rb") as stream:return hashlib.file_digest(stream,"sha256").hexdigest()


def fit(snapshot):
    manifest=json.loads((ROOT/"MODEL_MANIFEST.json").read_text())
    if sha(snapshot)!=manifest["training_csv_sha256"]:raise ValueError("Training snapshot mismatch")
    with snapshot.open(encoding="utf-8",newline="") as stream:rows=list(csv.DictReader(stream))
    x=[r["review"] for r in rows]
    y=np.array([int(r["label"]) for r in rows]);g=np.array([r["group"] for r in rows])
    assert len(x)==980 and y.sum()==490 and len(set(g))==900
    splits=list(StratifiedGroupKFold(3,shuffle=True,random_state=42).split(x,y,g))
    for a,b in splits:assert not set(g[a])&set(g[b])
    vector=TfidfVectorizer(analyzer="char",ngram_range=(3,5),max_features=10000,sublinear_tf=True)
    est=make_pipeline(FeatureUnion([("char",vector)]),LogisticRegression(C=.25,solver="liblinear",random_state=42,max_iter=500))
    return CalibratedClassifierCV(est,cv=splits,method="sigmoid").fit(x,y),x


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("snapshot",type=Path)
    args=cli.parse_args()
    candidate,x=fit(args.snapshot)
    manifest=json.loads((ROOT/"MODEL_MANIFEST.json").read_text())
    path=ROOT/"candidate.joblib"
    if sha(path)!=manifest["artifact_sha256"]:raise ValueError("Candidate digest mismatch")
    delta=np.max(np.abs(candidate.predict_proba(x)-joblib.load(path).predict_proba(x)))
    print("Maximum absolute probability difference",delta)
    if delta>1e-9:raise ValueError("Probability reproduction failed")
