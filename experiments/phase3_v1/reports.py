"""Rebuild reports from immutable out-of-fold predictions."""
import csv
import json
from collections import defaultdict
from pathlib import Path
import numpy as np
from experiment import HERE,P2,REF,MODES,read,score


def table(rows, columns):
    def fmt(v):
        if v=="": return "—"
        return f"{v:.4f}" if isinstance(v,(float,np.floating)) else str(v)
    return "\n".join(["| "+" | ".join(columns)+" |","|"+"---|"*len(columns)]+
                     ["| "+" | ".join(fmt(r.get(c,"")) for c in columns)+" |" for r in rows])


def write(path,title,content):
    path.write_text("# "+title+"\n\n"+content+"\n",encoding="utf-8")


def intervals(y,p,groups,draw):
    counts=np.zeros((len(np.unique(groups)),4),dtype=int)
    np.add.at(counts,(groups,2*y+(p>=.5)),1)
    tn,fp,fn,tp=(draw@counts).T
    return tn/np.maximum(1,2*tn+fp+fn)+tp/np.maximum(1,2*tp+fp+fn)


def main():
    predictions=read(REF/"predictions.csv")
    manifests=[]
    for enc in ("minilm","muril","xlmr"):
        path=HERE/enc/"manifest.json"
        if path.exists():
            manifests.append(json.loads(path.read_text()))
            predictions+=read(path.parent/"predictions.csv")
    cells=defaultdict(list)
    for r in predictions: cells[r["cell"]].append(r)
    cells={c:sorted(rr,key=lambda r:r["id"]) for c,rr in cells.items()}
    baseline=cells["char_lr"]
    keys=[(r["id"],r["group"],r["fold"],r["y"]) for r in baseline]
    groups=np.unique([r["group"] for r in baseline],return_inverse=True)[1]
    ng=groups.max()+1
    draw=np.random.default_rng(42).multinomial(ng,np.full(ng,1/ng),size=2000)
    y=np.array([int(r["y"]) for r in baseline])
    def probs(rr,col):return np.array([float(r[col]) for r in rr])
    reference=intervals(y,probs(baseline,"p"),groups,draw)
    result={}
    for c,rr in cells.items():
        assert [(r["id"],r["group"],r["fold"],r["y"]) for r in rr]==keys
        p=probs(rr,"p"); q=probs(rr,"perturbed"); changed=np.array([r["changed"]=="True" for r in rr])
        flips=(p>=.5)!=(q>=.5)
        ci=intervals(y,p,groups,draw)
        a=score(y,p)
        result[c]=dict(model=c,status="executed",n=len(rr),**a,changed=int(changed.sum()),
            flips=int(flips[changed].sum()),flip_rate=flips[changed].mean(),
            changed_accuracy=score(y[changed],p[changed])["accuracy"],
            changed_f1=score(y[changed],p[changed])["macro_f1"],
            shifted_changed_accuracy=score(y[changed],q[changed])["accuracy"],
            shifted_changed_f1=score(y[changed],q[changed])["macro_f1"],
            mean_abs_score_shift=np.mean(abs(q[changed]-p[changed])),
            f1_ci_low=np.quantile(ci,.025),f1_ci_high=np.quantile(ci,.975),
            delta_vs_char=a["macro_f1"]-score(y,probs(baseline,"p"))["macro_f1"],
            delta_low=np.quantile(ci-reference,.025),delta_high=np.quantile(ci-reference,.975))
    advanced=[r for c,r in result.items() if c.split("_")[0] in ("minilm","muril","xlmr")]
    for e in ("muril","xlmr"):
        for m in MODES:
            if e+"_"+m not in result: advanced.append(dict(model=e+"_"+m,status="checkpoint_unavailable"))
    with (HERE/"ADVANCED_MODEL_RESULTS.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(result["char_lr"])); w.writeheader(); w.writerows(advanced)
    selected=[result[c] for c in ("multinomial_nb","nested_selected","char_lr","dual_lr")]
    active=[r for r in advanced if r["status"]=="executed"]
    allrows=selected+active
    methodology="Highest observed fixed-cell accuracy belongs to Multinomial NB (686/980). Nested selection achieved 685/980. It chose settings and family by mean inner grouped-fold macro F1 with registered-order tie breaking. Outer accuracy did not choose the family."
    t=lambda rows,*cols:table(rows,cols)
    write(HERE/"MODEL_COMPARISON.md","GESIS development comparison",methodology+"\n\n"+t(allrows,"model","accuracy","macro_f1","roc_auc","pr_auc_ap","f1_ci_low","f1_ci_high")+"\n\nPR-AUC uses average precision. Each contextual configuration is a fixed family with nested C selection. There is no post-hoc contextual winner estimate.")
    robust=t([result[c] for c in ("word_lr","char_lr","combined_lr","normalized_lr","dual_lr","hybrid")]+active,"model","changed","flips","flip_rate","changed_f1","shifted_changed_f1","mean_abs_score_shift")
    write(HERE/"TRANSLITERATION_ROBUSTNESS_REPORT.md","Controlled spelling perturbations",robust+"\n\nRates use 680 changed reviews. The 300 untouched reviews are excluded from the denominator. Zero decision flips establishes stability on the prescribed swaps only. Mean absolute score shift measures probabilistic consistency.")
    write(HERE/"PAIRED_STATISTICAL_COMPARISON.md","Paired differences versus character LR",t(allrows,"model","delta_vs_char","delta_low","delta_high")+"\n\nEach of 2,000 paired replicates resamples the same 900 recorded groups with replacement. Intervals are percentile 95% intervals conditional on the existing out-of-fold predictions. No multiplicity correction. Missing writer and product links limit group independence.")
    cal=lambda rr:t(rr,"model","brier","ece_10","coverage","selective_accuracy")
    calibration="Acceptance uses max(p,1−p) ≥ 0.80. ECE uses ten equal-width probability bins. Blank selective accuracy indicates zero accepted reviews. Phase 2 uses sklearn sigmoid calibration. Phase 3 uses regularized logistic calibration on the inner validation margins, then averages three probabilities. Differences can reflect the calibrator as well as the representation."
    write(HERE/"CALIBRATION_REPORT.md","Calibration and selective screening",cal(allrows)+"\n\n"+calibration)
    errors=lambda rr:t(rr,"model","tn","fp","fn","tp")
    disagreements=[]
    char_wrong=(probs(baseline,"p")>=.5)!=y
    for r in active:
        rr=cells[r["model"]]
        wrong=(probs(rr,"p")>=.5)!=y
        disagreements.append(dict(model=r["model"],both_wrong=int(sum(char_wrong & wrong)),
            corrected_char_error=int(sum(char_wrong & ~wrong)),new_error=int(sum(~char_wrong & wrong))))
    write(HERE/"ERROR_ANALYSIS.md","Out-of-fold errors",errors(allrows)+"\n\n"+
          t(disagreements,"model","both_wrong","corrected_char_error","new_error")+
          "\n\nPositive means source-designated fake. Each comparison uses exactly the same review IDs as character LR. These errors measure agreement with inherited English labels on converted text. Join the out-of-fold IDs to the approved local development rows for linguistic review.")
    corrected=HERE/"phase2_reports";corrected.mkdir(exist_ok=True)
    old=list(result[c] for c in ("word_lr","char_lr","combined_lr","normalized_lr","dual_lr","hybrid"))
    documents={
    "TRANSLITERATION_ABLATION.md":("Transliteration ablation on GESIS",t(old,"model","accuracy","macro_f1","roc_auc","delta_low","delta_high")+"\n\n"+methodology+" Intervals are paired differences against character LR."),
    "SPELLING_ROBUSTNESS_REPORT.md":("Spelling robustness on GESIS",t(old,"model","changed","flips","flip_rate","changed_f1","shifted_changed_f1")+"\n\nDenominator is 680 changed reviews. Results concern these specific spelling pairs."),
    "BIAS_DIAGNOSTICS.md":("GESIS shortcut diagnostics",t([result[c] for c in ("dummy","length_only","sentiment_only","char_lr")],"model","accuracy","macro_f1","roc_auc","fp","fn")+"\n\nSentiment uses a limited lexicon. Product, rating, ownership and pair metadata are missing for 880/980 reviews. Writer generalization remains unverified."),
    "CALIBRATION_REPORT.md":("GESIS calibration and coverage",cal(selected+old[:1])+"\n\n"+calibration),
    "ERROR_ANALYSIS.md":("GESIS development errors",errors(selected+old[:1])+"\n\nCharacter LR flagged 147 source-genuine reviews and missed 149 source-fake reviews. Each ID has one held-out prediction per model. The 980 translations await independent linguistic validation.")}
    for name,(title,body) in documents.items():
        write(corrected/name,title,body);write(P2/name,title,body)
    write(HERE/"RESOURCE_USAGE.md","Compute and checkpoint availability",t(manifests,"encoder","encoding_and_setup_seconds","total_seconds","peak_mib")+"\n\nCPU-only frozen extraction with three torch threads, batch 12, 128 tokens and deduplication across views. Peak process working set in MiB is a lifetime high-water mark. Per-fold tuning and calibration times are in folds.csv. MuRIL lists 953 MB PyTorch weights plus 3.16 MB vocab (Apache-2.0). XLM-R base lists 1.12 GB safetensors plus tokenizer files (MIT). Neither checkpoint was cached; DNS lookup for huggingface.co failed. No full fine-tuning attempted.\n\n[MuRIL files](https://huggingface.co/google/muril-base-cased/tree/main) · [XLM-R files](https://huggingface.co/FacebookAI/xlm-roberta-base/tree/main)")
    return active

if __name__=="__main__": main()
