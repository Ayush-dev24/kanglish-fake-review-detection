import csv
import json
from common import *
from reports import intervals,table
from sklearn.metrics import f1_score


def doc(name,title,body):
    (HERE/(name+".md")).write_text("# "+title+"\n\n"+body+"\n",encoding="utf-8")


def run():
    rows=read(HERE/"predictions.csv"); ref=read(HERE/"reference_verification.csv")
    hist=sorted([r for r in read(REF/"predictions.csv") if r["cell"]=="char_lr"],key=lambda r:r["id"])
    y=np.array([int(r["y"]) for r in hist])
    g=np.unique([r["group"] for r in hist],return_inverse=True)[1]
    ng=max(g)+1; draws=np.random.default_rng(42).multinomial(ng,np.full(ng,1/ng),size=2000)
    base=np.array([float(r["p"]) for r in hist]); boot=intervals(y,base,g,draws)
    basef=f1_score(y,base>=.5,average="macro")
    results=[]; error=[]
    for mode in dict.fromkeys(r["mode"] for r in rows):
        rr=sorted([r for r in rows if r["mode"]==mode],key=lambda r:r["id"])
        assert [(r["id"],r["y"],r["group"],r["outer"]) for r in rr]==[(r["id"],r["y"],r["group"],r["fold"]) for r in hist]
        p=np.array([float(r["original"]) for r in rr]);q=np.array([float(r["heldout"]) for r in rr])
        s=np.array([float(r["sensitivity"]) for r in rr])
        mask=np.array([r["heldout_changed"]=="True" for r in rr]); sm=np.array([r["sensitivity_changed"]=="True" for r in rr])
        a=p>=.5;b=q>=.5
        ci=intervals(y,p,g,draws)
        results.append(dict(model=mode,n=len(y),**score(y,p),f1_lo=np.quantile(ci,.025),f1_hi=np.quantile(ci,.975),
             delta_vs_char=f1_score(y,a,average="macro")-basef,delta_lo=np.quantile(ci-boot,.025),delta_hi=np.quantile(ci-boot,.975),
             changes=int(mask.sum()),flips=int((a[mask]!=b[mask]).sum()),flip_rate=(a[mask]!=b[mask]).mean(),
             mean_abs_shift=np.abs(p[mask]-q[mask]).mean(),shifted_f1=f1_score(y,b,average="macro"),
             changed_f1=f1_score(y[mask],a[mask],average="macro"),changed_shifted_f1=f1_score(y[mask],b[mask],average="macro"),
             changed_accuracy=(a[mask]==y[mask]).mean(),changed_shifted_accuracy=(b[mask]==y[mask]).mean(),
             robust_accuracy=((a==y)&(b==y)).mean(),changed_robust_accuracy=((a[mask]==y[mask])&(b[mask]==y[mask])).mean(),
             negation_probe_n=int(sm.sum()),negation_probe_flips=int((a[sm]!=(s[sm]>=.5)).sum()),negation_mean_abs_shift=np.abs(p[sm]-s[sm]).mean()))
        error.append(dict(model=mode,fp=int(((y==0)&a).sum()),fn=int(((y==1)&~a).sum()),
                          fixes_vs_ref=int(((base>=.5)!=y)[a==y].sum()),new_errors=int(((base>=.5)==y)[a!=y].sum())))
    write_csv(HERE/"PHASE4_MODEL_RESULTS.csv",results)
    cols=lambda rr,*cc:table(rr,cc)
    names="A original character LR; B normalized character LR; C original + normalized character TF-IDF; D original character + original MuRIL; E normalized character + normalized MuRIL; F original + normalized MuRIL; G both character views + normalized MuRIL; H fixed agreement-sensitive pooling of A and E."
    doc("TRANSLITERATION_ABLATION_REPORT","Matched-fold feature ablation",names+"\n\n"+cols(results,"model","accuracy","balanced_accuracy","macro_f1","roc_auc","pr_auc_ap")+"\n\nA–G tune C on inner macro F1. H uses each branch's independently tuned posterior. The nested procedure selects among A–G inside each outer training fold. Different branch counts change the effective regularization. Observed changes cannot establish linguistic equivalence.")
    doc("ROBUSTNESS_EVALUATION","Spelling stress and meaning-sensitive control",cols(results,"model","changes","flips","flip_rate","mean_abs_shift","changed_f1","changed_shifted_f1","robust_accuracy")+"\n\n"+cols(results,"model","negation_probe_n","negation_probe_flips","negation_mean_abs_shift")+"\n\nRobust accuracy requires the original and perturbed decisions both to match the source label. Changed-subset accuracy and robust accuracy are in the CSV. The frozen evaluation-only replacements are tumba→tumbaa, swalpa→svalpa and beku→baeku. None is an active normalization substitution. They are unseen by the augmentation procedure because Phase 4 uses no augmentation. They may have occurred naturally in training. These are candidate sound/spelling variants, without independent validation. The separate illa→ide probe can reverse meaning: only decision and probability sensitivity are reported; it carries no accuracy target.")
    doc("PAIRED_STATISTICAL_COMPARISON","Paired differences against saved Phase 2 character LR",cols(results,"model","macro_f1","f1_lo","f1_hi","delta_vs_char","delta_lo","delta_hi")+"\n\n2,000 paired multinomial group resamples with seed 42 give percentile 95% intervals. Each replicate preserves the observations in a sampled group. These conditional development intervals omit retraining variability and have no multiple-comparison adjustment. Results are exploratory.")
    contrasts=[]
    for modified,original in (("B","A"),("E","D"),("C","A"),("G","D"),("H","A")):
        def probabilities(mode):
            return np.array([float(r["original"]) for r in sorted((r for r in rows if r["mode"]==mode),key=lambda r:r["id"])])
        p,q=probabilities(modified),probabilities(original)
        delta=intervals(y,p,g,draws)-intervals(y,q,g,draws)
        contrasts.append(dict(contrast=modified+" minus "+original,delta=f1_score(y,p>=.5,average="macro")-f1_score(y,q>=.5,average="macro"),
                              lower=np.quantile(delta,.025),upper=np.quantile(delta,.975)))
    with (HERE/"PAIRED_STATISTICAL_COMPARISON.md").open("a",encoding="utf-8") as f:
        f.write("\n## Within-phase paired contrasts\n\n"+cols(contrasts,"contrast","delta","lower","upper")+"\n")
    doc("CALIBRATION_REPORT","Probabilities and selective screening",cols(results,"model","brier","ece_10","coverage","selective_accuracy")+"\n\nThreshold 0.80 was fixed before outer scoring. Inner validation margins fit regularized sigmoid calibrators; three posteriors are averaged. ECE uses ten equal-width probability bins. H's fixed pooling follows branch calibration. The saved Phase 2 character reference used sklearn sigmoid calibration and reached 91.48% selective accuracy at 17.96% coverage. Compare coverage alongside selective accuracy.")
    doc("ERROR_ANALYSIS","Errors relative to source-designated veracity",cols(error,"model","fp","fn","fixes_vs_ref","new_errors")+"\n\nThe reference uses saved Phase 2 character LR predictions. False positives flag source-genuine reviews. False negatives miss source-fake reviews. A changed decision is not evidence that the normalizer corrected meaning. Linguistic error categories to adjudicate include false equivalence, missed spelling variant, product/suffix boundary, emphasis loss, incorrect language tag, and ambiguous short form.")
    best=max(results[:-1],key=lambda r:r["macro_f1"])
    doc("MODEL_COMPARISON","GESIS model comparison",names+"\n\n"+cols(results,"model","macro_f1","roc_auc","brier","flip_rate","coverage")+"\n\nVerified historical references:\n\n"+cols(ref,"model","macro_f1","roc_auc")+"\n\nHighest observed Phase 4 fixed configuration: "+str(best["model"])+f" (macro F1 {best['macro_f1']:.4f}). The exploratory fixed-cell maximum is selection-biased. Original and normalized views differ on only 16 reviews. Retain original character LR as the low-cost reference pending independently validated broader variation and independent evaluation.")
    enc=json.loads((HERE/"encoding.json").read_text());run=json.loads((HERE/"model_manifest.json").read_text())
    doc("RESOURCE_USAGE","CPU resource measurements",f"MuRIL encoding and setup took {enc['seconds']:.1f} s for {enc['rows']} unique input strings, with peak process working set {enc['peak_mib']} MiB. Phase 4 fitting, calibration and prediction took {run['training_seconds']:.1f} s and observed {run['peak_mib']} MiB peak working set in its separate process. The CPU encoder used batch 12, three torch threads, 128 tokens and attention-mask mean pooling followed by L2 normalization. The checkpoints, prior reports, folds and predictions were available; compatible per-text Phase 3 embeddings were absent in the inspected directories. The local cache keys exact UTF-8 text hashes and stores vectors once per input. Text changes produce new keys. See encoding.json for cache digest and checkpoint hashes.")
    print([(r["model"],round(r["macro_f1"],4),r["flips"],round(r["delta_lo"],4),round(r["delta_hi"],4)) for r in results])

if __name__=="__main__":run()
