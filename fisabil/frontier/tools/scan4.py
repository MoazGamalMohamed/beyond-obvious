"""scan.py: finds frames with pink or violet, missing frames, and sudden one-frame jumps"""
import glob,numpy as np,sys
from PIL import Image as I
from concurrent.futures import ThreadPoolExecutor as P
def f(p):
    x=I.open(p);x.draft('RGB',(480,270));x=x.convert('RGB').resize((240,135));h=np.asarray(x.convert('HSV')).astype(int);H,S,V=h[...,0]*360/255,h[...,1],h[...,2];return ((H>262)&(H<345)&(S>85)&(V>85)).mean(),np.asarray(x.convert('L')).astype(np.int16)
D,NF=sys.argv[1],int(sys.argv[2]);F=sorted(glob.glob(''+D+'/*.jpg'));n=[int(p[-9:-4]) for p in F];miss=sorted(set(range(NF))-set(n));print('frames',len(F),'missing',len(miss),miss[:5])
with P(4) as e: R=list(e.map(f,F))
pk=[(round(r[0]*100,1),i) for r,i in zip(R,n)];bad=sorted([q for q in pk if q[0]>1.0],reverse=True);print('pink/violet > 1% of the picture:',len(bad),bad[:12])
d=[(np.abs(a[1]-b[1]).mean()) for a,b in zip(R,R[1:])];G=[(round(d[i],1),n[i+1]) for i in range(1,len(d)-1) if n[i+1]-n[i]==1 and n[i+2]-n[i+1]==1 and d[i]>9 and d[i]>4*np.median(d[max(0,i-6):i+7])];print('jumps',sorted(G,key=lambda q:q[1]))
