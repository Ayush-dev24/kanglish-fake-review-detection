import json
import re
from pathlib import Path
RULES=json.loads(Path(__file__).with_name("KANGLISH_NORMALIZATION_RULES.json").read_text())
WORDS=re.compile(r"[\w]+(?:[-.][\w]+)*")
KN=set(RULES["kannada"])|set(RULES["rules"])|set(RULES["rules"].values())
EN=set(RULES["english"])
AMB=set(RULES["ambiguous"])


def analyze(text):
    matches=list(WORDS.finditer(text))
    tokens=[m[0].lower() for m in matches]
    edits=[]; pieces=[]; end=0
    for i,m in enumerate(matches):
        token=m[0]; low=tokens[i]
        context=tokens[max(0,i-4):i]+tokens[i+1:i+5]
        tag="unknown"; reason="abstain"; replacement=token
        if low in AMB:
            tag="ambiguous"; reason="retain in context"
        elif any(c.isdigit() for c in token) or "-" in token:
            tag="protected"; reason="number or identifier"
        elif low in EN:
            tag="english"; reason="protected lexicon"
        elif any(low.endswith(suf) and low[:-len(suf)] in EN for suf in ("alli","inda","ge","na","annu")):
            tag="mixed"; reason="English base and candidate Kannada suffix; preserve boundary"
        elif low in KN:
            tag="kannada"; reason="recognised"
            if low in RULES["rules"]:
                reason="candidate lacks context"
                if token.islower() and any(t in KN for t in context):
                    replacement=RULES["rules"][low]; reason="candidate with Kannada context"
        pieces.extend([text[end:m.start()],replacement]);end=m.end()
        edits.append((m.start(),token,replacement,tag,reason))
    return "".join(pieces)+text[end:],edits


def transform(text,family):
    mapping=RULES[family]
    return WORDS.sub(lambda m:mapping.get(m[0],m[0]),text)
