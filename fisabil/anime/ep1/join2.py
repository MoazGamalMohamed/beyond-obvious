# join2.py OUT A tA B tB : A[:tA] + B[tB:], level matched, cut in a pause; without times prints pauses
import sys,numpy as np,soundfile as sf
def env(x,S,h=.01):
    n=int(S*h);m=len(x)//n;return np.sqrt((x[:m*n].reshape(m,n)**2).mean(1)+1e-12)
def pauses(f):
    x,S=sf.read(f,dtype='float32');e=20*np.log10(env(x,S));t=e.max()-34;out=[];i=0
    while i<len(e):
        if e[i]<t:
            j=i
            while j<len(e) and e[j]<t:j+=1
            if j-i>=6: out.append((round(i*.01,2),round(j*.01,2)))
            i=j
        else:i+=1
    return out
if len(sys.argv)==3 or sys.argv[1]=='-p':
    for f in sys.argv[2:]: print(f[-14:],pauses(f))
else:
    o,a,ta,b,tb=sys.argv[1:6];x,S=sf.read(a,dtype='float32');y,S2=sf.read(b,dtype='float32');assert S==S2
    r=lambda v:float(np.sqrt((v[np.abs(v)>.01]**2).mean()));g=min(1.4,max(.7,r(x)/r(y)));k=int(.015*S)
    p=x[:int(float(ta)*S)].copy();q=g*y[int(float(tb)*S):].copy();p[-k:]*=np.linspace(1,0,k);q[:k]*=np.linspace(0,1,k)
    z=np.concatenate([p,q]);sf.write(o,z,S,subtype='PCM_16');print(o,round(len(z)/S,2),'gain',round(g,2))
