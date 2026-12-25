"""stray.py DIR ...: after cleaning, sounds that stand alone where no word belongs: a gap inside a word, or an island outside all words"""
import sys,json,os,numpy as np,soundfile as sf
for d in sys.argv[1:]:
    for o in json.load(open(f'/tmp/w/{d}/lines.json')):
        i=o['i'];y,s=sf.read(f'/tmp/w/{d}/ln/{i:02d}.wav',dtype='float32');h=int(.02*s);E=np.array([np.sqrt(np.mean(y[k:k+h]**2)) for k in range(0,len(y)-h+1,h)]);on=E>np.percentile(E,85)*.05;I=[];a=None
        for k,v in enumerate(list(on)+[False]):
            if v and a is None: a=k
            if not v and a is not None: I.append([a*.02,k*.02]);a=None
        J=[]
        for q in I:
            if J and q[0]-J[-1][1]<.18: J[-1][1]=q[1]
            else: J.append(q)
        J=[q for q in J if q[1]-q[0]>.05];W=o['w'];r=[]
        for q,(a,b) in enumerate(J):
            c=[k for k,(p,z) in enumerate(W) if min(b,z)-max(a,p)>.06]
            if not c: r.append(f'alone {a:.2f}-{b:.2f}')
            elif q and len(c)==1 and W[c[0]][0]<J[q-1][1]-.12: r.append(f"{'TAIL' if q==len(J)-1 else 'split'} {o['show'][c[0]]} {a:.2f}-{b:.2f} after gap {a-J[q-1][1]:.2f}")
        if r: print(d,i,o['who'],f'{len(y)/s:.2f}','; '.join(r),'|',' '.join(o['show']))
