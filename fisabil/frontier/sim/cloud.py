"""Hydrogen atom, exact solution: electron shared between the 1s and 2p states. 1.4e5 points drawn from |psi|^2 and carried along the exact
probability flow (v = Im grad psi / psi), so at every moment their density IS |psi(r,t)|^2. Period = 2 pi/(3/8) a.u. = 405 attoseconds."""
import numpy as np
rng=np.random.default_rng(4); N=140000; w=3/8; T=2*np.pi/w; NF=120; SUB=6
f1=lambda r:np.exp(-r)/np.sqrt(np.pi); f2=lambda z,r:z*np.exp(-r/2)/(4*np.sqrt(2*np.pi))
def dens(P,t): r=np.sqrt((P*P).sum(1)+1e-9); a,b=f1(r),f2(P[:,2],r); return .5*(a*a+b*b+2*a*b*np.cos(w*t))
def vel(P,t):
    r=np.sqrt((P*P).sum(1)+1e-9); a,b=f1(r),f2(P[:,2],r); ga=-(a/r)[:,None]*P; gb=-(b/(2*r))[:,None]*P; gb[:,2]+=np.exp(-r/2)/(4*np.sqrt(2*np.pi))
    return -np.sin(w*t)*(a[:,None]*gb-b[:,None]*ga)/(a*a+b*b+2*a*b*np.cos(w*t)+1e-14)[:,None]
out=[]
while sum(map(len,out))<N:                       # mixture proposal 1s / 2p-like radial, rejection
    n=400000; k=rng.random(n)<.5; r=np.where(k,rng.gamma(3,.5,n),rng.gamma(5,1.,n)); u=rng.normal(size=(n,3)); u/=np.linalg.norm(u,axis=1)[:,None]; P=u*r[:,None]
    q=.5*(4*r*r*np.exp(-2*r)+r**4*np.exp(-r)/24)/(4*np.pi*r*r); d=dens(P,0.); out.append(P[rng.random(n)*3.2*q<d]); 
P=np.concatenate(out)[:N]; dt=T/(NF*SUB); F=np.zeros((NF,N,3),np.float32); t=0; z0=P[:,2].mean()
for i in range(NF):
    F[i]=P
    for s in range(SUB):
        k1=vel(P,t); k2=vel(P+dt/2*k1,t+dt/2); k3=vel(P+dt/2*k2,t+dt/2); k4=vel(P+dt*k3,t+dt); P=P+dt/6*(k1+2*k2+2*k3+k4); t+=dt
print('mean z at 0',z0,'exact',.7449/1*1.,' half period',F[NF//2][:,2].mean(),' closes to',abs(P-F[0]).max(),np.percentile(abs(P-F[0]),99))
F16=np.clip(F*1000,-32000,32000).astype(np.int16); F16.tofile('/tmp/w/r/cloud.bin'); print(F16.nbytes/1e6,'MB')
