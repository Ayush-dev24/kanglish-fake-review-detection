import argparse
import csv
import hashlib
import json
from pathlib import Path
from time import perf_counter
import joblib
from phase1 import components, fixtures, folds, metrics, write_csv, working_set
import numpy as np
from sklearn.calibration import CalibratedClassifierCV
from sklearn.metrics import average_precision_score, brier_score_loss, f1_score
from models import model, perturb

HERE = Path(__file__).resolve().parent
CONFIG = json.loads((HERE / "TRAINING_CONFIGURATION.yaml").read_text())
DIGEST = "63f7804c18e1032cd6257d184983a7154391b863aa717135c606558c99afc45d"


def data(mode):
    if mode == "fixture":
        return [r for r in fixtures() if r["source_dataset"] == "fixture_a"]
    gate = json.loads((HERE.parent / "phase1_controlled_v1/TRAINING_GATE_STATUS.json").read_text())
    entry = gate["source_decisions"]["gesis"]
    if (entry.get("local_training_authorized") is not True or
            not entry.get("authorization_reference") or not entry.get("upstream_revision") or
            entry.get("eligibility") != "LOCAL_TRAINING_APPROVED" or
            gate.get("real_data_training_permitted") is not True):
        raise ValueError("GESIS private local fitting awaits a documented source-specific decision")
    path = HERE.parents[1] / "restore/kanglish_combined_3088.csv"
    if hashlib.sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Unexpected combined export")
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["source_dataset"] == "gesis"]
    if len(rows) != 980 or sum(int(r["label"]) for r in rows) != 490:
        raise ValueError("Unexpected GESIS cohort")
    # Use model identity wherever available. All raw review texts remain paired by row.
    metadata = HERE.parents[1] / "fake_review_detection/research_package/kanglish_fake_genuine_980.csv"
    with metadata.open(encoding="utf-8-sig", newline="") as f:
        lookup = {r["source_review_id"]:r for r in csv.DictReader(f)}
    for row in rows:
        upstream = lookup[row["review_id"].removeprefix("gesis:")]
        row.update(product_id=upstream["phone_model"].strip().casefold(), pair_id=upstream["matched_pair_id"])
    return rows


def score(y, p):
    pred = p >= .5
    result = metrics(y, pred, p)
    confidence = np.maximum(p, 1-p)
    keep = confidence >= CONFIG["coverage_threshold"]
    bins = np.minimum((p*10).astype(int),9)
    ece = sum(np.mean(bins==b)*abs(np.mean(p[bins==b])-np.mean(y[bins==b])) for b in set(bins))
    result.update(pr_auc_ap=average_precision_score(y,p), brier=brier_score_loss(y,p),
                  ece_10=ece, coverage=keep.mean(), selective_accuracy=(pred[keep]==y[keep]).mean() if keep.any() else "")
    return result


def tune(cell,x,y,inner,checkpoint):
    settings = CONFIG["alpha"] if cell=="multinomial_nb" else CONFIG["C"]
    if cell in ("dummy","sentiment_only","length_only"):
        settings=[1]
    scores=[]
    for setting in settings:
        values=[]
        for a,b in inner:
            clf=model(cell,setting,checkpoint).fit(x[a],y[a])
            values.append(f1_score(y[b],clf.predict(x[b]),average="macro"))
        scores.append(np.mean(values))
    index=int(np.argmax(scores))
    return settings[index],scores[index]


def calibrated(cell, setting, x, y, inner, checkpoint):
    if cell=="dummy":
        return model(cell,setting).fit(x,y)
    return CalibratedClassifierCV(model(cell,setting,checkpoint),cv=inner,method="sigmoid").fit(x,y)


def run(mode, checkpoint=None):
    rows=data(mode)
    out=HERE / ("run_"+mode+"_v2"+("_"+Path(checkpoint).name if checkpoint else ""))
    out.mkdir(exist_ok=False)
    x=np.array([r["kanglish_review"] for r in rows])
    y=np.array([int(r["label"]) for r in rows])
    g=components(rows)
    cells=["encoder"] if checkpoint else CONFIG["cells"]
    results=[]; predictions=[]; partitions=[]
    for fold,(a,b) in enumerate(folds(y,g,y,CONFIG["outer"])):
        inner=list(folds(y[a],g[a],y[a],CONFIG["inner"]))
        for i,(u,v) in enumerate(inner):
            for role,idx in (("fit",a[u]),("validation",a[v]),("evaluation",b)):
                partitions.extend(dict(outer=fold,inner=i,role=role,id=rows[j]["review_id"],group=g[j]) for j in idx)
        choices={}
        for cell in cells:
            start=perf_counter()
            setting,quality=tune(cell,x[a],y[a],inner,checkpoint)
            clf=calibrated(cell,setting,x[a],y[a],inner,checkpoint)
            p=clf.predict_proba(x[b])[:,1]
            xp=[perturb(s) for s in x[b]]
            q=clf.predict_proba(xp)[:,1]
            choices[cell]=quality
            results.append(dict(corpus=mode,cell=cell,fold=fold,n=len(b),setting=setting,
                                **score(y[b],p),fit_eval_seconds=perf_counter()-start,peak_process_mib=working_set()))
            predictions.extend(dict(cell=cell,fold=fold,id=rows[j]["review_id"],group=g[j],y=int(y[j]),p=float(v),
                                    perturbed=float(w),changed=x[j]!=s) for j,v,w,s in zip(b,p,q,xp))
        eligible=[c for c in cells if c not in ("dummy","length_only","sentiment_only")]
        winner=max(eligible,key=choices.get)
        predictions.extend([dict(r,cell="nested_selected") for r in predictions if r["cell"]==winner and r["fold"]==fold])
    write_csv(out/"fold_metrics.csv",results)
    write_csv(out/"predictions.csv",predictions)
    write_csv(out/"partitions.csv",partitions)
    summary=[]
    for cell in [*cells,"nested_selected"]:
        rr=[r for r in predictions if r["cell"]==cell]
        actual=np.array([r["y"] for r in rr]); prob=np.array([r["p"] for r in rr])
        shifted=np.array([r["perturbed"] for r in rr])
        groups=np.array([r["group"] for r in rr]); unique=np.unique(groups)
        rng=np.random.default_rng(CONFIG["seed"]); boot=[]
        for _ in range(CONFIG["bootstrap"]):
            idx=np.concatenate([np.flatnonzero(groups==group) for group in rng.choice(unique,len(unique))])
            boot.append(f1_score(actual[idx],prob[idx]>=.5,labels=[0,1],average="macro",zero_division=0))
        summary.append(dict(corpus=mode,cell=cell,n=len(rr),**score(actual,prob),
                            f1_ci_low=np.quantile(boot,.025),f1_ci_high=np.quantile(boot,.975),
                            changed=sum(r["changed"] for r in rr),flips=sum((prob>=.5)!=(shifted>=.5)),
                            perturbed_macro_f1=f1_score(actual,shifted>=.5,average="macro")))
    write_csv(out/"BASELINE_RESULTS.csv",summary)
    inner=list(folds(y,g,y,CONFIG["inner"]))
    choices={c:tune(c,x,y,inner,checkpoint) for c in eligible}
    best=max(choices,key=lambda c: choices[c][1])
    clf=calibrated(best,choices[best][0],x,y,inner,checkpoint)
    path=out/"model.joblib"
    joblib.dump(clf,path)
    (out/"manifest.json").write_text(json.dumps(dict(version="phase2_v1",corpus=mode,cell=best,
        threshold=CONFIG["coverage_threshold"],sha256=hashlib.sha256(path.read_bytes()).hexdigest()),indent=2))


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("mode",choices=["fixture","gesis"])
    cli.add_argument("--checkpoint",help="Optional local frozen encoder checkpoint directory")
    args=cli.parse_args()
    run(args.mode,args.checkpoint)
