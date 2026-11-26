"""Matched-fold comparison with fixed views, grid and posteriors."""
from common import *
from collections import defaultdict
import hashlib
import json
from time import perf_counter
from scipy.sparse import csr_matrix,hstack
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score

CONFIG={"A":["char"],"B":["normchar"],"C":["char","normchar"],"D":["char","emb"],
        "E":["normchar","normemb"],"F":["emb","normemb"],"G":["char","normchar","normemb"]}
GRID=(.25,1.)
VIEWS=("original","heldout","sensitivity")


def combine(parts):
    if len(parts)==1:return parts[0]
    return hstack([csr_matrix(x) for x in parts],format="csr")


def agreement(p,q):
    # Direction disagreement shrinks the mean log-odds via a fixed confidence penalty.
    average=(p+q)/2
    return np.where((p>=.5)==(q>=.5),average,.5+(average-.5)*(1-abs(p-q)))


def run():
    start=perf_counter()
    ids,text,y,g,partitions=cohort()
    cache=HERE/"embedding_cache.npz"
    if digest(cache)!=json.loads((HERE/"encoding.json").read_text())["cache_sha256"]: raise ValueError("Cache changed")
    with np.load(cache,allow_pickle=False) as saved:
        lookup=dict(zip(saved["keys"],saved["vectors"]))
    views={k:(text if k=="original" else np.array([transform(s,k) for s in text])) for k in VIEWS}
    norms={k:np.array([analyze(s)[0] for s in seq]) for k,seq in views.items()}
    dense=lambda seq:np.stack([lookup[hashlib.sha256(s.encode()).hexdigest()] for s in seq])
    emb={k:(dense(seq),dense(norms[k])) for k,seq in views.items()}
    predictions=[];selection=[];metrics=[]
    for outer,inner,test in partitions:
        fits=defaultdict(list)
        for fit,val in inner:
            raw=vectorizer("char").fit(text[fit])
            norm=vectorizer("char").fit(norms["original"][fit])
            def parts(idx,k):
                return dict(char=raw.transform(views[k][idx]),normchar=norm.transform(norms[k][idx]),
                            emb=emb[k][0][idx],normemb=emb[k][1][idx])
            train=parts(fit,"original"); valid=parts(val,"original")
            targets={k:parts(test,k) for k in VIEWS}
            for mode,branches in CONFIG.items():
                x=combine([train[z] for z in branches]); v=combine([valid[z] for z in branches])
                for c in GRID:
                    clf=LogisticRegression(C=c,solver="liblinear",random_state=42).fit(x,y[fit])
                    margins=clf.decision_function(v)
                    quality=f1_score(y[val],margins>=0,average="macro")
                    cal=LogisticRegression(C=1.,random_state=42).fit(margins[:,None],y[val])
                    ps={k:cal.predict_proba(clf.decision_function(combine([m[z] for z in branches]))[:,None])[:,1]
                        for k,m in targets.items()}
                    fits[mode,c].append((quality,ps))
        post={}
        for mode in CONFIG:
            avg={c:np.mean([q for q,_ in fits[mode,c]]) for c in GRID}
            best=max(avg,key=avg.get)
            selection.append(dict(outer=outer,mode=mode,selected_C=best,inner_macro_f1=avg[best]))
            post[mode]={k:np.mean([p[k] for _,p in fits[mode,best]],axis=0) for k in VIEWS}
        post["H"]={k:agreement(post["A"][k],post["E"][k]) for k in VIEWS}
        chosen=max([r for r in selection if r["outer"]==outer],key=lambda r:r["inner_macro_f1"])
        post["nested_selected"]=post[chosen["mode"]]
        selection.append(dict(outer=outer,mode="selected_"+chosen["mode"],selected_C=chosen["selected_C"],inner_macro_f1=chosen["inner_macro_f1"]))
        for mode,p in post.items():
            metrics.append(dict(mode=mode,outer=outer,n=len(test),**score(y[test],p["original"])))
            for i,j in enumerate(test):
                predictions.append(dict(mode=mode,id=ids[j],outer=outer,group=g[j],y=y[j],
                    **{k:float(p[k][i]) for k in VIEWS},heldout_changed=bool(views["heldout"][j]!=text[j]),
                    sensitivity_changed=bool(views["sensitivity"][j]!=text[j])))
    write_csv(HERE/"predictions.csv",predictions); write_csv(HERE/"inner_selection.csv",selection)
    write_csv(HERE/"fold_metrics.csv",metrics)
    (HERE/"model_manifest.json").write_text(json.dumps(dict(config=CONFIG,H="fixed agreement pooling of A and E",
        grid=GRID,seed=42,partitions_sha256=digest(REF/"partitions.csv"),prediction_sha256=digest(HERE/"predictions.csv"),
        normalizer_sha256=digest(HERE/"KANGLISH_NORMALIZATION_RULES.json"),training_seconds=perf_counter()-start,
        peak_mib=working_set(),training_scope="out-of-fold only; no deployment fit"),indent=2))

if __name__=="__main__":run()
