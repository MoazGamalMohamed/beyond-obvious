# independent checks of film 7: the 20 points of 1914 in, the distance of the peaks out; then electrons followed one by one through a tube of mercury (Monte Carlo), once with a staircase atom and once with a slope atom
import numpy as np,re,os
from scipy.interpolate import PchipInterpolator as P
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'scenes/a.js')).read(); D=np.array(eval(re.search(r'FH = (\[\[.*?\]\])',s).group(1)),float); v=np.linspace(0,13.3,2661)
def top(a,b): m=(D[:,0]>=a)&(D[:,0]<=b); q=np.polyfit(D[m,0],D[m,1],2); return -q[1]/2/q[0]
a,b=top(4.3,5),top(9,9.8); print('peaks at %.2f and %.2f V, distance %.2f V (paper: 4.8 to 5.0)'%(a,b,b-a)); print('photon of 253.6 nm: %.2f eV; speed of a 4.9 eV electron %.2e m/s; ionisation needs 10.4'%(1239.84/253.6,np.sqrt(2*4.9*1.602e-19/9.109e-31)))
def tube(V,stairs,n=2500,L=1.,lam=.018,seed=0):      # 1D walk in 3D directions, uniform field; free path lam; above 4.89 eV one collision in 3 excites; slope atom: every collision takes 2 % ; sill 0.5 V; wire spread 1.3 V + 1 eV start as in the paper
    g=np.random.default_rng(seed); x=np.zeros(n); e=.3+.5*g.random(n); V=V-.9*g.random(n)*.6; mu=g.random(n); ok=np.zeros(n,bool); al=np.ones(n,bool); 
    for _ in range(30000):
        if not al.any(): break
        st=.15*lam; v=np.sqrt(np.maximum(e,1e-3)); nx=x+st*mu; de=V*(nx-x)/L; e2=e+de; b=e2<=1e-3; vx=mu*np.sqrt(np.maximum(e,1e-3)); w=vx*vx+de; t=np.sqrt(np.maximum(vx*vx,1e-9)); nv=np.where(w>0,np.sign(mu)*np.sqrt(np.maximum(w,0)),-vx); x=np.where(al,np.where(w>0,nx,x),x); e=np.where(al,np.where(w>0,e2,e),e); mu=np.where(al,np.clip(nv/np.sqrt(np.maximum(e,1e-3)),-1,1),mu)
        c=al&(g.random(n)<.15); mu=np.where(c,2*g.random(n)-1,mu)
        if stairs: k=c&(e>4.89)&(g.random(n)<.5); e=np.where(k,e-4.89,e)
        else: e=np.where(c,e*.98,e)
        x=np.abs(x); out=al&(x>=L); ok|=out&(e*mu*mu>.5); al&=~out
    return ok.mean()
U=np.arange(2,13.1,.5)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p: r=p.starmap(tube,[(u,k) for k in (True,False) for u in U])
    A,B=np.array(r[:len(U)]),np.array(r[len(U):]); [print('%4.1f V  staircase %s %.2f   slope %.2f'%(u,'#'*int(40*i),i,j)) for u,i,j in zip(U,A,B)]
    pk=[U[i] for i in range(1,len(U)-1) if A[i]>A[i-1] and A[i]>=A[i+1] and A[i]>.15]; print('staircase peaks near',pk,'; slope atom: drops',int((np.diff(B)<-.06).sum()))
