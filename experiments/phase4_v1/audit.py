import csv
import json
import re
from collections import Counter,defaultdict
from common import *
from language import RULES,WORDS,EN,AMB
from models import canonical


def audit_csv(path,rows):
    import tempfile,os
    with tempfile.NamedTemporaryFile(mode="w",encoding="utf-8",newline="",dir=HERE,delete=False) as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    os.replace(f.name,path)


def verify():
    copied=HERE.parents[1]/"temp2"
    checks=[]
    groups={}
    for prefix,path,mirror,expected in [
        ("phase2",REF,copied,{"char_lr":.6980,"multinomial_nb":.7000}),
        ("muril",HERE.parent/"phase3_v1/muril",copied/"phase3_v1/muril",{"muril_char_hybrid":.7010,"muril_original":.6399}),
        ("xlmr",HERE.parent/"phase3_v1/xlmr",copied/"phase3_v1/xlmr",{"xlmr_char_hybrid":.7000,"xlmr_original":.5777})]:
        assert digest(path/"predictions.csv")==digest(mirror/"predictions.csv")
        if prefix!="phase2":
            manifest=json.loads((mirror/"manifest.json").read_text())
            assert manifest["partitions_sha256"]==digest(REF/"partitions.csv")
            assert manifest["predictions_sha256"]==digest(path/"predictions.csv")
        for name,target in expected.items():
            rr=sorted([r for r in read(path/"predictions.csv") if r["cell"]==name],key=lambda r:r["id"])
            assert len({r["id"] for r in rr})==len(rr)==980
            keys=[(r["id"],r["fold"],r["group"],r["y"]) for r in rr]
            if groups: assert groups["keys"]==keys
            groups["keys"]=keys
            s=score(np.array([int(r["y"]) for r in rr]),np.array([float(r["p"]) for r in rr]))
            assert abs(s["macro_f1"]-target)<.000051
            checks.append(dict(model=name,expected_rounded=target,**s))
    audit_csv(HERE/"reference_verification.csv",checks)


def run():
    verify()
    ids,txt,y,g,folds=cohort()
    metadata_path=HERE.parents[1]/"fake_review_detection/research_package/kanglish_fake_genuine_980.csv"
    metadata={r["source_review_id"]:r for r in read(metadata_path)}
    total=Counter(); changes=[]; sheet=[]; discover=[]; subtype=Counter();byword=Counter()
    def proposal(family,old,new,context,fold,example):
        sheet.append(dict(family=family,original=old,candidate=new,context=context,outer=fold,
            example_id=example,status="unvalidated",reviewer_id="",equivalent_yes_no_unsure="",
            preserves_negation_quantity_sentiment="",preferred_spelling="",comments=""))
    for family in ("rules","heldout","sensitivity"):
        for a,b in RULES[family].items():proposal(family,a,b,"",-1,"")
    for a in ("illa / illaa","swalpa / swalpa","suffix attachment","abbreviation","segmentation","ambiguous product name"):
        proposal("manual assessment",a,"","",-1,"")
    for outer,inner,test in folds:
        fit=np.unique(np.concatenate([inner[0][0],inner[0][1]]))
        vocab=Counter(t[0].lower() for s in txt[fit] for t in WORDS.finditer(s))
        # Frequency candidates are descriptive, never loaded as experimental rules.
        for w,n in vocab.most_common():
            if w in {"pls","plz","btw","bcoz","gr8","gud","msg","abt","u","ur"}:
                discover.append(dict(outer=outer,family="possible abbreviation",form=w,candidate="human decision",form_count=n,candidate_count=""))
        for term in sorted(EN):
            for suf in ("ge","alli","inda","na","annu"):
                attached=term+suf
                if vocab[attached] or vocab[term+"-"+suf]:
                    discover.append(dict(outer=outer,family="possible suffix boundary",form=attached,candidate=term+" "+suf,
                        form_count=vocab[attached]+vocab[term+"-"+suf],candidate_count=""))
        for w,n in vocab.most_common():
            if len(w)>=7:
                halves=[(w[:cut],w[cut:]) for cut in range(3,len(w)-2)
                        if vocab[w[:cut]]>=3 and vocab[w[cut:]]>=3]
                if halves and sum(r["outer"]==outer and r["family"]=="possible segmentation" for r in discover)<12:
                    discover.append(dict(outer=outer,family="possible segmentation",form=w,candidate=" ".join(halves[0]),form_count=n,candidate_count=""))
        for kind,pattern,repl in (("vowel length",r"([aeiou])\1+",r"\1"),("consonant length",r"([^aeiou\W\d])\1+",r"\1"),
                                  ("aspiration",r"([tdkbpg])h",r"\1")):
            candidates=[(w,re.sub(pattern,repl,w)) for w in vocab if re.sub(pattern,repl,w)!=w and re.sub(pattern,repl,w) in vocab]
            for w,alt in sorted(candidates,key=lambda p:(-min(vocab[p[0]],vocab[p[1]]),p))[:20]:
                discover.append(dict(outer=outer,family=kind,form=w,candidate=alt,form_count=vocab[w],candidate_count=vocab[alt]))
        for i in test:
            source=txt[i]; norm,trace=analyze(source); total["reviews"]+=1
            total["modified"]+=source!=norm
            total["legacy_changes"]+=canonical(source)!=source
            total["idempotence_failures"]+=analyze(norm)[0]!=norm
            meta=metadata[ids[i].removeprefix("gesis:")]
            for field in ("brand","phone_model"):
                value=meta[field].strip().casefold()
                if value and value in source.casefold():
                    total["known_product_mentions"]+=1
                    total["known_product_mention_failures"]+=source.casefold().count(value)!=norm.casefold().count(value)
            words=lambda s:[m[0].lower() for m in WORDS.finditer(s)]
            for name,check in (("negation",lambda w:w in {"illa","illaa","alla","beda","beda","not","never","no"}),
                               ("quantity",lambda w:any(c.isdigit() for c in w) or w in {"kg","gb","mah","rs","inr"}),
                               ("protected_product_terms",lambda w:w in EN)):
                total[name+"_failures"] += [w for w in words(source) if check(w)]!=[w for w in words(norm) if check(w)]
            for pos,old,new,tag,reason in trace:
                total["tokens"]+=1; total[tag]+=1;total[tag+"_changed"]+=old!=new
                byword[old.lower()]+=1
                if old!=new or reason=="candidate lacks context":
                    changes.append(dict(id=ids[i],outer=outer,start=pos,end=pos+len(old),original=old,normalized=new,
                        language_tag=tag,action="changed" if old!=new else "retained",confidence="candidate_context_supported" if old!=new else "abstain",reason=reason))
                if old!=new or tag in ("mixed","ambiguous","unknown") or re.search(r"(.)\1\1",old):
                    key=(outer,tag,old!=new)
                    if subtype[key]<3:
                        proposal(tag,old,new,source[max(0,pos-28):pos+len(old)+28],outer,ids[i]);subtype[key]+=1
    old_vocab={t[0].lower() for s in txt for t in WORDS.finditer(s)}
    new_vocab={t[0].lower() for s in txt for t in WORDS.finditer(analyze(s)[0])}
    total.update(original_vocab=len(old_vocab),normalized_vocab=len(new_vocab))
    for source in ("thumba","chenagide","chennagidhe"):total["legacy_source_"+source]=byword[source]
    for family in sorted({r["family"] for r in discover}):
        for r in [entry for entry in discover if entry["family"]==family][:5]:
            proposal(family,r["form"],r["candidate"],"",r["outer"],"")
    audit_csv(HERE/"HUMAN_NORMALIZATION_VALIDATION.csv",sheet)
    if changes:audit_csv(HERE/"NORMALIZATION_CHANGE_LOG.csv",changes)
    else:(HERE/"NORMALIZATION_CHANGE_LOG.csv").write_text("id,outer,start,end,original,normalized,language_tag,action,confidence,reason\n")
    audit_csv(HERE/"fold_discovery.csv",discover)
    (HERE/"quality.json").write_text(json.dumps(total,indent=2))
    print(json.dumps(total))

if __name__=="__main__":run()
