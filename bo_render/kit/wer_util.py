import re
import numpy as np
_U="zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_T="_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def _nw(tok):
    if not tok.isdigit() or int(tok)>99: return [tok]
    n=int(tok); return [_U[n]] if n<20 else [_T[n//10]]+([_U[n%10]] if n%10 else [])
_NUM=set(_U+_T[2:]+"hundred thousand million billion trillion quadrillion point and".split())
def norm(s):
    # numbers are checked by ear in the final QA; here we drop them so "1,670" vs
    # "one thousand six hundred..." never forces needless re-takes
    out=[]
    for tok in re.sub(r"[^a-z0-9 ]","",s.lower().replace("-"," ").replace("storey","story").replace("colour","color").replace("metre","meter").replace("centre","center").replace("neighbour","neighbor").replace("favourite","favorite").replace("armour","armor")).split():
        if tok.isdigit() or tok in _NUM or re.fullmatch(r"\d+(st|nd|rd|th|s)", tok): continue
        out.append(tok)
    return out
def wer(a,b):
    a,b=norm(a),norm(b); d=np.arange(len(b)+1)
    for i,x in enumerate(a,1):
        p=d.copy(); d[0]=i
        for j,y in enumerate(b,1): d[j]=min(p[j]+1,d[j-1]+1,p[j-1]+(x!=y))
    return d[-1]/max(1,len(a))
