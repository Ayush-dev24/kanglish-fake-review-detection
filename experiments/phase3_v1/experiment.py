"""Frozen CPU encoder experiments using the original Phase 2 folds."""
import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path
from time import perf_counter

HERE = Path(__file__).resolve().parent
P2 = HERE.parent / "phase2_v1"
sys.path.insert(0,str(P2))
from train import data, score
from phase1 import vectorizer, working_set, write_csv
from models import canonical, perturb
import numpy as np
from scipy.sparse import csr_matrix, hstack, vstack
from sklearn.preprocessing import normalize
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score

REF=P2/"run_gesis_v2"
MODES=("original","normalized","dual","char_hybrid","augmented")


def read(path):
    with path.open(encoding="utf-8-sig",newline="") as stream:
        return list(csv.DictReader(stream))


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def splits(ids, groups):
    records=read(REF/"partitions.csv")
    index={key:i for i,key in enumerate(ids)}
    if len(index)!=980 or set(index)!={r["id"] for r in records}:
        raise ValueError("Partition ID mismatch")
    for outer in range(5):
        parts=[]
        for inner in range(3):
            sub=[r for r in records if (r["outer"],r["inner"])==(str(outer),str(inner))]
            fit,val,test=[np.array([index[r["id"]] for r in sub if r["role"]==role]) for role in ("fit","validation","evaluation")]
            if sorted(np.concatenate([fit,val,test]))!=list(range(980)) or any(groups[index[r["id"]]]!=r["group"] for r in sub):
                raise ValueError("Invalid partition membership")
            if any(set(groups[a]) & set(groups[b]) for a,b in ((fit,val),(val,test),(fit,test))):
                raise ValueError("Group leakage")
            if parts and not np.array_equal(test,previous):
                raise ValueError("Outer fold differs between inner folds")
            parts.append((fit,val)); previous=test
        yield outer,parts,test


def encode(text, path):
    import torch
    from transformers import AutoTokenizer, AutoModel
    torch.set_num_threads(3)
    tokenizer=AutoTokenizer.from_pretrained(path,local_files_only=True)
    encoder=AutoModel.from_pretrained(path,local_files_only=True).eval()
    unique=list(dict.fromkeys(text))
    batches=[]
    with torch.inference_mode():
        for i in range(0,len(unique),12):
            inp=tokenizer(unique[i:i+12],padding=True,truncation=True,max_length=128,return_tensors="pt")
            state=encoder(**inp).last_hidden_state
            mask=inp["attention_mask"].unsqueeze(-1)
            batches.append(((state*mask).sum(1)/mask.sum(1)).numpy())
    return dict(zip(unique,normalize(np.vstack(batches))))


def design(vectors,text,fit,evaluation,mode):
    def matrix(words):
        original=np.stack([vectors[w] for w in words])
        if mode in ("dual","normalized"):
            norm=np.stack([vectors[canonical(w)] for w in words])
            return norm if mode=="normalized" else np.hstack((original,norm))/np.sqrt(2)
        return original
    words=[text[i] for i in fit]
    test=[text[i] for i in evaluation]
    shifted=[perturb(w) for w in test]
    selected=np.array([i for i,w in enumerate(words) if perturb(w)!=w],dtype=int)
    weights=np.ones(len(words))
    if mode=="augmented":
        weights[selected]=.5
        words += [perturb(words[i]) for i in selected]
        weights=np.r_[weights,np.full(len(selected),.5)]
        fit=np.r_[fit,fit[selected]]
    matrices=[matrix(w) for w in (words,test,shifted)]
    if mode=="char_hybrid":
        char=vectorizer("char").fit(words)
        matrices=[hstack([csr_matrix(v),char.transform(w)],format="csr") for v,w in zip(matrices,(words,test,shifted))]
    return fit,weights,matrices


def run(path,name):
    start=perf_counter()
    rows=data("gesis")
    ids=[r["review_id"] for r in rows]
    baseline={r["id"]:r for r in read(REF/"predictions.csv") if r["cell"]=="char_lr"}
    y=np.array([int(r["label"]) for r in rows]); groups=np.array([baseline[i]["group"] for i in ids])
    if any(y[j]!=int(baseline[i]["y"]) for j,i in enumerate(ids)): raise ValueError("Label mismatch")
    partitions=list(splits(ids,groups))
    text=[r["kanglish_review"] for r in rows]
    views=[w for s in text for w in (s,canonical(s),perturb(s),canonical(perturb(s)))]
    out=HERE/name
    out.mkdir(exist_ok=False)
    vectors=encode(views,path)
    encoding_seconds=perf_counter()-start
    preds=[]; foldmetrics=[]
    for outer,inner,test in partitions:
        for mode in MODES:
            tick=perf_counter()
            fits={c:[] for c in (.25,1.)}
            for fit,val in inner:
                train,weights,(x,v,_)=design(vectors,text,fit,val,mode)
                for c in fits:
                    clf=LogisticRegression(C=c,solver="liblinear",random_state=42).fit(x,y[train],sample_weight=weights)
                    fits[c].append((f1_score(y[val],clf.predict(v),average="macro"),clf,clf.decision_function(v),y[val]))
            best=max(fits,key=lambda c:np.mean([s[0] for s in fits[c]]))
            pp=[]; qq=[]
            for (fit,val),(_,clf,margin,target) in zip(inner,fits[best]):
                _,_,(_,v,w)=design(vectors,text,fit,test,mode)
                cal=LogisticRegression(C=1.,random_state=42).fit(margin.reshape(-1,1),target)
                pp.append(cal.predict_proba(clf.decision_function(v)[:,None])[:,1])
                qq.append(cal.predict_proba(clf.decision_function(w)[:,None])[:,1])
            p=np.mean(pp,axis=0); q=np.mean(qq,axis=0)
            foldmetrics.append(dict(model=name+"_"+mode,fold=outer,C=best,seconds=perf_counter()-tick,
                                    peak_mib=working_set(),**score(y[test],p)))
            preds.extend(dict(cell=name+"_"+mode,fold=outer,id=ids[j],group=groups[j],y=int(y[j]),p=a,
                              perturbed=b,changed=text[j]!=perturb(text[j])) for j,a,b in zip(test,p,q))
    write_csv(out/"predictions.csv",preds); write_csv(out/"folds.csv",foldmetrics)
    manifest=dict(encoder=name,checkpoint=path.name,files={p.name:digest(p) for p in path.iterdir() if p.is_file()},
                  partitions_sha256=digest(REF/"partitions.csv"),predictions_sha256=digest(out/"predictions.csv"),
                  encoding_and_setup_seconds=encoding_seconds,total_seconds=perf_counter()-start,
                  peak_mib=working_set(),seed=42,max_tokens=128,pooling="attention-mask mean then L2",modes=MODES)
    (out/"manifest.json").write_text(json.dumps(manifest,indent=2))


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("encoder",choices=["minilm","muril","xlmr"])
    cli.add_argument("checkpoint",type=Path)
    args=cli.parse_args()
    run(args.checkpoint.resolve(strict=True),args.encoder)
