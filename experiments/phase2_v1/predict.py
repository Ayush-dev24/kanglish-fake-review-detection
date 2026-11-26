import argparse
import hashlib
import json
from pathlib import Path
import joblib


def load(folder):
    meta=json.loads((folder/"manifest.json").read_text())
    path=folder/"model.joblib"
    if hashlib.sha256(path.read_bytes()).hexdigest()!=meta["sha256"]:
        raise ValueError("Model digest mismatch")
    return meta,joblib.load(path)


def predict(bundle,text):
    meta,clf=bundle
    result=dict(version=meta["version"],corpus=meta["corpus"],status="insufficient_evidence",
                fake_like=None,genuine_like=None)
    if not text.strip():
        return result
    p=float(clf.predict_proba([text])[0,1])
    result.update(fake_like=p,genuine_like=1-p)
    if meta["corpus"]=="gesis" and max(p,1-p)>=meta["threshold"]:
        result["status"]="fake_like" if p>=.5 else "genuine_like"
    return result


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("folder",type=Path)
    group=cli.add_mutually_exclusive_group(required=True)
    group.add_argument("--text")
    group.add_argument("--batch",type=Path,help="UTF-8 file, one review per line")
    args=cli.parse_args()
    bundle=load(args.folder)
    texts=[args.text] if args.text is not None else args.batch.read_text(encoding="utf-8-sig").splitlines()
    for text in texts:
        print(json.dumps(predict(bundle,text)))
