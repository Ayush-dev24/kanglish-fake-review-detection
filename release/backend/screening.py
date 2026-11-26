"""Private, local research scoring contract."""
import hashlib
import json
from pathlib import Path
import re
import unicodedata
import joblib

ROOT=Path(__file__).resolve().parent
VERSION="gesis980-charlr-1.0.0"
PIN="fd27b7bdd88053b0b5ac9edca30059d7d9b277d5f1e27fee9227110bc47286ac"
KANNADA=set("tumba thumba chennagide chenagide illa ide idu aadre matte nanu nanna nanage swalpa beku agide aagide madide olle olleyadu ide idde ittu kuda chennagi uttama tumbaa aadru hegide".split())
DOMAIN=set("phone smartphone mobile battery camera display screen charging charger sound speaker android samsung galaxy iphone pixel moto nokia redmi sim storage ram processor touchscreen".split())


def load():
    path=ROOT/"candidate.joblib"
    with path.open("rb") as stream:
        if hashlib.file_digest(stream,"sha256").hexdigest()!=PIN:raise ValueError("Candidate integrity failure")
        stream.seek(0)
        return joblib.load(stream)


def screen(model,text):
    reasons=[]
    if not isinstance(text,str):reasons.append("invalid_type")
    elif len(text)>8000:reasons.append("too_long")
    elif not text.strip():reasons.append("empty")
    else:
        words=re.findall(r"[a-z]+",text.casefold())
        if len(words)<8 or len(text.strip())<40:reasons.append("short_input")
        if any(c.isalpha() and "LATIN" not in unicodedata.name(c,"") for c in text):reasons.append("unsupported_script")
        if not KANNADA.intersection(words):reasons.append("insufficient_kanglish_evidence")
        if not DOMAIN.intersection(words):reasons.append("outside_known_product_domain")
        if not reasons:
            vocab=model.calibrated_classifiers_[0].estimator[0].transformer_list[0][1].vocabulary_
            grams=[w[i:i+3] for w in words for i in range(len(w)-2)]
            if not grams or sum(gram in vocab for gram in grams)/len(grams)<.60:
                reasons.append("low_character_coverage")
    out=dict(model_version=VERSION,status="insufficient_evidence",diagnostic_direction=None,
             fake_like=None,genuine_like=None,calibrated_confidence=None,
             input_validation={"eligible_for_diagnostic_score":not reasons},abstention_reasons=reasons.copy())
    if reasons:return out
    genuine,fake=map(float,model.predict_proba([text])[0])
    conf=max(fake,genuine)
    out.update(fake_like=fake,genuine_like=genuine,calibrated_confidence=conf)
    if conf<.80:out["abstention_reasons"].append("below_development_threshold")
    else:out["diagnostic_direction"]="fake_like" if fake>=.5 else "genuine_like"
    out["abstention_reasons"].append("independent_validation_pending")
    return out
