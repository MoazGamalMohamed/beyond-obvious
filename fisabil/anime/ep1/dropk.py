import json,glob,os
A='/home/user/anim/';V=('a','i','u','aa','ii','uu');M=json.load(open('/tmp/dkm/map.json'));N={int(k.rsplit(':',1)[1]):E for k,E in json.load(open(A+'ep80/gop_dk.json')).items()};O={};H={}
F={l[0]:l for l in json.load(open(A+'ep80/full.json'))['lines']}
for n in sorted({n for n,_ in M}):
    for t in glob.glob(f'{A}ep{n}/gop*.json'):
        dh='_dh' in t
        for k,E in json.load(open(t)).items(): (H if dh else O).setdefault((n,int(k.rsplit(':',1)[1])),[]).append((os.path.getmtime(t),E))
m=lambda x:(x[2][0]+x[4][0])/2
bad=[]
for k,E in N.items():
    key=tuple(M[k]);P=[(x[0],x[1]) for x in E];C=[e for _,e in sorted(O.get(key,[]),key=lambda a:a[0]) if [(x[0],x[1]) for x in e]==P]
    if not C: bad.append((-9,key,'no earlier',round(min(m(x) for x in E if x[1] not in V),1)));continue
    for j,x in enumerate(E):
        if x[1] in V: continue
        old=sorted(m(c[j]) for c in C)[len(C)//2 if len(C)>2 else -1];d=m(x)-old
        if d<-2 and m(x)<.8 or m(x)<-3 and d<-1: bad.append((round(d,1),key,x[0],x[1],'now',round(x[2][0],1),x[2][1],round(x[4][0],1),x[4][1],'before',round(old,1)))
for b in sorted(bad): print(*b,F[M.index(list(b[1]))][3] if len(b)>4 else '')
print(len(N),'lines',len({b[1] for b in bad}),'lines worse')
