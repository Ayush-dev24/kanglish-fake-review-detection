from common import *
from time import perf_counter
import json
if __name__=="__main__":
    start=perf_counter()
    _,text,*_=cohort()
    ckpt=HERE.parents[1]/"checkpoints/muril-base-cased"
    words=list(dict.fromkeys(w for s in text for t in (s,transform(s,"heldout"),transform(s,"sensitivity")) for w in (t,analyze(t)[0])))
    key=[digest(p) for p in sorted(ckpt.iterdir()) if p.is_file()]
    import hashlib
    hashes=[hashlib.sha256(w.encode()).hexdigest() for w in words]
    dest=HERE/"embedding_cache.npz"
    if dest.exists(): raise FileExistsError(dest)
    vectors=encode(words,ckpt)
    np.savez(dest,keys=hashes,vectors=np.stack([vectors[w] for w in words]))
    (HERE/"encoding.json").write_text(json.dumps(dict(checkpoint_files=key,rows=len(words),seconds=perf_counter()-start,peak_mib=working_set(),cache_sha256=digest(dest)),indent=2))
