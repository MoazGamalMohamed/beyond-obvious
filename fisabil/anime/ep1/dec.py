# greedy reading of both listeners: what do they literally hear?
import sys,torch,librosa
sys.path.insert(0,'/home/user/anim/ep1');import gop
from gop import *
fs=sys.argv[1:]
for k in (0,1):
    e=Ear(k);inv={v:t for t,v in e.ix.items()};inv[0]='_'
    for f in fs:
        a,_=librosa.load(f,sr=16000);E=e.emit(a).argmax(-1).tolist();o=[];p=0
        for x in E:
            if x!=p and x: o.append(inv[x])
            p=x
        print(k,f.split('/')[-1],' '.join(o))
