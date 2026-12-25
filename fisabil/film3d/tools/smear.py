# smear.py FR_DIR : in-between frames (odd) whose neighbours differ a lot in one spot = risk of a smeared picture
import sys,glob,os,numpy as np
from concurrent.futures import ProcessPoolExecutor as E
from PIL import Image
D=sys.argv[1]
def L(f): return np.asarray(Image.open(f'{D}/c_{f:05d}.png').convert('L').resize((480,270),Image.BOX),np.float32)
def g(f):
    a,b,c=L(f-1),L(f+1),L(f)
    def B(x): return x[:264].reshape(11,24,20,24).mean((1,3))
    def S(x): return B(np.abs(np.diff(x,axis=1,prepend=x[:,:1]))+np.abs(np.diff(x,axis=0,prepend=x[:1])))
    s=np.minimum(S(a),S(b)); lose=(s-S(c))*(s>2)          # detail that both neighbours have and the in-between lost
    return f,float(B(np.abs(a-b)).max()),float(lose.max())
if __name__=='__main__':
    n=max(int(os.path.basename(p)[2:7]) for p in glob.glob(D+'/c_*.png'))
    with E(4) as p: R=list(p.map(g,range(1,n,2),chunksize=20))
    print('lost detail',[(f,round(d),round(l,1)) for f,d,l in sorted(R,key=lambda r:-r[2])[:24]])
    print('big change',[(f,round(d),round(l,1)) for f,d,l in sorted(R,key=lambda r:-r[1])[:24]])
