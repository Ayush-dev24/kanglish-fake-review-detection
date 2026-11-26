"""One-time packaging from verified historical material. Run from the project layout."""
import csv,json,shutil,platform
from pathlib import Path
from importlib.metadata import version
from reproduce import ROOT,sha
from screening import PIN,VERSION

def read(path):
    with path.open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))

def main():
    repo=ROOT.parents[1]; ref=repo/"experiments/phase2_v1/run_gesis_v2"
    metadata=json.loads((ref/"manifest.json").read_text())
    assert metadata["cell"]=="char_lr" and metadata["corpus"]=="gesis" and sha(ref/"model.joblib")==metadata["sha256"]==PIN
    gate=json.loads((repo/"experiments/phase1_controlled_v1/TRAINING_GATE_STATUS.json").read_text())
    assert gate["source_decisions"]["gesis"]["local_training_authorized"] is True
    groups={r["id"]:(r["group"],r["y"]) for r in read(ref/"predictions.csv") if r["cell"]=="char_lr"}
    merged=repo/"restore/kanglish_combined_3088.csv"
    assert sha(merged)=="63f7804c18e1032cd6257d184983a7154391b863aa717135c606558c99afc45d"
    private=ROOT/"private"; private.mkdir(exist_ok=True)
    snapshot=private/"training.csv"
    with merged.open(encoding="utf-8-sig",newline="") as f,snapshot.open("x",encoding="utf-8",newline="") as out:
        w=csv.writer(out,lineterminator="\n");w.writerow(["id","review","label","group"])
        seen=set()
        for row in csv.DictReader(f):
            if row["source_dataset"]!="gesis":continue
            key=row["review_id"];group,label=groups[key]
            assert key not in seen and label==row["label"]
            seen.add(key);w.writerow([key,row["kanglish_review"],label,group])
    assert seen==set(groups) and len(seen)==980
    shutil.copyfile(ref/"model.joblib",ROOT/"candidate.joblib")
    deps={k:version(k) for k in ("scikit-learn","numpy","scipy","joblib","threadpoolctl","fastapi","starlette","pydantic","uvicorn","httpx")}
    manifest=dict(version=VERSION,artifact_sha256=PIN,training_csv_sha256=sha(snapshot),partition_sha256=sha(ref/"partitions.csv"),
        source_manifest_sha256=sha(ref/"manifest.json"),development_rows=980,groups=900,target="GESIS source review veracity",
        original_feature="lowercase char TF-IDF 3-5 grams, max_features=10000, sublinear_tf=True, l2",
        classifier="liblinear logistic regression C=0.25, max_iter=500, random_state=42",labels=["genuine","fake"],
        calibration="three sigmoid-calibrated fold estimators; averaged probabilities; group stratified shuffled, seed 42",
        threshold=.80,operational_decisions_enabled=False,python=platform.python_version(),dependencies=deps,
        screening_policy=dict(version="1",min_trimmed_chars=40,min_latin_words=8,max_chars=8000,
            require_kannada_marker=True,require_product_term=True,min_known_trigram_fraction=.60,
            implementation_sha256=sha(ROOT/"screening.py")))
    (ROOT/"MODEL_MANIFEST.json").write_text(json.dumps(manifest,indent=2))
    (ROOT/"requirements.txt").write_text("".join(f"{k}=={v}\n" for k,v in deps.items()))
    results=[r for r in read(ref/"BASELINE_RESULTS.csv") if r["cell"]=="char_lr"][0]
    (ROOT/"metrics.json").write_text(json.dumps({"population":"GESIS-980 grouped development OOF","model_family":"Phase 2 character LR","n":980,
        **{k:float(results[k]) for k in ("accuracy","macro_f1","roc_auc","pr_auc_ap","brier","ece_10","coverage","selective_accuracy")}},indent=2))
if __name__=="__main__":main()
