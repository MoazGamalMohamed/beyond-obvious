"""autocue.py N : the picture tells when something happens (render.js wrote every page change and every jump); each gets its sound -> cue1NN.py. Extra hand-made sounds: L/cx/1NN.py"""
import json,glob,sys,os,random
n=sys.argv[1];E=set();[E.update(json.load(open(f))) for f in glob.glob(f'r{n}/g_*.ev')];end=json.load(open(f'tl{n}.json'))['dur'];R=random.Random(int(n))
S=sorted({float(e[1:]) for e in E if e[0]=='s'});P=sorted({float(e[1:]) for e in E if e[0]=='p'});o=["hit(.02,.34)"];C=[(523.3,784,1046.5),(659.3,987.8),(523.3,659.3,784),(587.3,880,1174.7),(440,659.3,880),(784,1046.5,1318.5)];R.shuffle(C);c=0;last=0
for k,a in enumerate(S):
    b=S[k+1] if k+1<len(S) else end
    if a>.3:
        pan=(-1)**k*.35;o.append([f"wh({a:.2f},.27,{pan})",f"wh({a:.2f},.27,{pan},0)",f"hit({a:.2f},.32);wh({a:.2f},.16,{pan})",f"wh({a:.2f},.24,{-pan});put(boing(.25,300),{a+.05:.2f},.09)"][k%4 if k<len(S)-1 else 0])
    q=[]
    for p in P:
        if a+.28<p<b-.05 and (not q or p-q[-1]>.14): q.append(p)
    for j,p in enumerate(q):
        if j==len(q)-1 and p-last>1.2:
            f=C[c%len(C)];c+=1;o.append(f"chime({p:.2f},{f},.12)"+(f";put(riser(.5),{p-.52:.2f},.13)" if c%3==0 and p-a>.7 else ''));last=p
        else: o.append([f"pop({p:.2f},.26,{(-1)**j*.3})",f"tick({p:.2f},.24)"][(j+k)%2])
x=f'L/cx/{n}.py'
if os.path.exists(x): o.append(open(x).read())
open(f'cue{n}.py','w').write('\n'.join(o));print(n,len(S),'pages',len(P),'jumps')
