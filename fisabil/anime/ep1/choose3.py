import json,os,shutil
A='/home/user/anim/';V=('a','i','u','aa','ii','uu');M=json.load(open('/tmp/oc/map.json'));G={int(k.rsplit(':',1)[1]):E for k,E in json.load(open(A+'ep81/gop_oc.json')).items()}
K=json.load(open('/tmp/dkm/map.json'));D={int(k.rsplit(':',1)[1]):E for k,E in json.load(open(A+'ep80/gop_dk.json')).items()}
R={}
for k,E in G.items(): t,n,i=M[k];R.setdefault((n,i),{})[t]=E
for k,E in D.items():
    if tuple(K[k]) in R: R[tuple(K[k])]['f']=E
c=lambda x:max(-4,min(1,(x[2][0]+x[4][0])/2))
def dmg(o,n): return round(sum(max(0,c(a)-c(b)) for a,b in zip(o,n) if a[1] not in V),1),round(sum(max(0,c(b)-c(a)) for a,b in zip(o,n) if a[1] not in V),1)
out={}
for key,r in sorted(R.items()):
    o=r['o'];f=dmg(o,r['f']);m=dmg(o,r['m']) if 'm' in r else (99,0);nf,nm=f[0]-f[1],m[0]-m[1]
    out[key]='f' if nf<=1.2 or nf<=nm+.3 and nf<=2 else 'm' if nm<=1.5 else 'o';print(key,'full',f,'mild',m,'->',out[key]) if nf>1.2 else None
from collections import Counter;print(Counter(out.values()))
json.dump([[n,i,w] for (n,i),w in out.items()],open('/tmp/choice.json','w'))
