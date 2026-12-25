# lines whose worst consonant got clearly worse than in every earlier listening
import json,glob,os,sys
A='/home/user/anim/';V=('a','i','u','aa','ii','uu')
for n in map(int,sys.argv[1:]):
    f=f'{A}ep{n}/gop_dh{n}.json'
    if not os.path.exists(f): continue
    N={int(k.rsplit(':',1)[1]):E for k,E in json.load(open(f)).items()};O={}
    for t in glob.glob(f'{A}ep{n}/gop*.json'):
        if '_dh' in t or '_op' in t: continue
        for k,E in json.load(open(t)).items(): O.setdefault(int(k.rsplit(':',1)[1]),[]).append((os.path.getmtime(t),E))
    R=[]
    for i,E in N.items():
        C=[e for _,e in sorted(O.get(i,[]),key=lambda a:a[0]) if [(x[0],x[1]) for x in e]==[(x[0],x[1]) for x in E]]
        if not C: R.append((i,'no earlier listening',round(min((x[2][0]+x[4][0])/2 for x in E if x[1] not in V),1)));continue
        w=[(round((x[2][0]+x[4][0])/2-(y[2][0]+y[4][0])/2,1),x[0],x[1],round((x[2][0]+x[4][0])/2,1)) for x,y in zip(E,C[-1]) if x[1] not in V and not (x[1] in('h','<','t') and x is E[-1])]
        b=[q for q in w if q[0]<-2 and q[3]<.8]
        if b: R.append((i,min(b)))
    print(n,len(N),R)
