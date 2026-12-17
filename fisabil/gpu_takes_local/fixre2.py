# general re-read trim: for every record_dec16 ref of the given codes, start the reference at the heard word from which
# the rest best matches the script (drops a stumbled first try); keep only if the analysis score improves
import sys,json,difflib
sys.path.insert(0,'/home/user/beyond-obvious/fisabil')
import fs_native_ref as R, native_ref as NR, fs_words as FW
from fs_words import fold
REC='/mnt/project-files/studio/fisabil_native_private/record_dec16.ogg'
pcs=json.load(open('/tmp/rec/pieces.json')); H0=json.load(open('/tmp/rec/heard.json'))
H=[(w,x+pcs[k][0],y+pcs[k][0]) for k in range(len(pcs)) if str(k) in H0 for w,x,y in H0[str(k)][1]]
idx=json.load(open(NR.INDEX,encoding='utf-8')); a=R.load16k(REC)
codes=sys.argv[1].split(',')
for key,e in list(idx["lines"].items()):
    if e.get("src",[""])[0]!="record_dec16.ogg" or e["code"] not in codes: continue
    t0,t1=e["src"][1],e["src"][2]
    ws=[(w,x,y) for w,x,y in H if x>=t0-0.05 and y<=t1+0.05]
    sw=[fold(w) for w in FW.script_words(e["text"])]
    if len(ws)<=len(sw)+1: continue
    best=max(range(len(ws)-len(sw)//2),key=lambda k:difflib.SequenceMatcher(None,[fold(w) for w,_,_ in ws[k:]],sw).ratio()-0.001*k)
    if best==0: continue
    nt0=ws[best][1]-0.12
    hw=[(w,x-nt0,y-nt0) for w,x,y in ws[best:]]
    ne=R.analyse(None,e["code"],e["i"],e["text"],a[int(nt0*16000):int(t1*16000)],hw=hw)
    ne["src"]=["record_dec16.ogg",round(nt0,2),t1]; ne["matched_words"]=e.get("matched_words")
    ok=ne["score"]<=e["score"]
    print(key,e["score"],"->",ne["score"],"KEEP" if ok else "skip",ne["heard"][:90],flush=True)
    if ok: idx["lines"][key]=ne
json.dump(idx,open(NR.INDEX,"w",encoding="utf-8"),ensure_ascii=False,indent=0)
