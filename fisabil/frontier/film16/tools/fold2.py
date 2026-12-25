# fold2.py SEED STEPS: the same Go model as fold.py, compiled, with the right hand of every turn (triple product of three links) held softly.
import numpy as np,sys,time
from numba import njit
from fold import P,n,CI,CJ,R0,NI,NJ,b0,a0,Q,rmsd
b=P[1:]-P[:-1];CH=np.einsum('ij,ij->i',b[:-2],np.cross(b[1:-1],b[2:]))
@njit(fastmath=True,cache=True)
def force(X,F,n,CI,CJ,R0,NI,NJ,b0,a0,CH):
    F[:]=0.
    for i in range(n-1):
        d=X[i+1]-X[i];r=np.sqrt((d*d).sum());f=400*(r-b0[i])/r*d;F[i]+=f;F[i+1]-=f
    for i in range(n-2):
        d=X[i+2]-X[i];r=np.sqrt((d*d).sum());f=30*(r-a0[i])/r*d;F[i]+=f;F[i+2]-=f
    for i in range(n-3):
        a=X[i+1]-X[i];b=X[i+2]-X[i+1];c=X[i+3]-X[i+2];bc=np.cross(b,c);ca=np.cross(c,a);ab=np.cross(a,b);k=-6*((a*bc).sum()-CH[i]);F[i]-=k*bc;F[i+1]+=k*(bc-ca);F[i+2]+=k*(ca-ab);F[i+3]+=k*ab
    for q in range(len(CI)):
        i=CI[q];j=CJ[q];x=X[j,0]-X[i,0];y=X[j,1]-X[i,1];z=X[j,2]-X[i,2];r2=x*x+y*y+z*z;s=R0[q]*R0[q]/r2
        if s<.12: continue
        f=-60*s**5*(s-1)/r2;f=min(60.,max(-60.,f));F[i,0]+=f*x;F[i,1]+=f*y;F[i,2]+=f*z;F[j,0]-=f*x;F[j,1]-=f*y;F[j,2]-=f*z
    for q in range(len(NI)):
        i=NI[q];j=NJ[q];x=X[j,0]-X[i,0]
        if abs(x)>1.2: continue
        y=X[j,1]-X[i,1];z=X[j,2]-X[i,2];r2=x*x+y*y+z*z
        if r2>1.35: continue
        f=max(-60.,-12*(1.1/r2)**6/r2);F[i,0]+=f*x;F[i,1]+=f*y;F[i,2]+=f*z;F[j,0]-=f*x;F[j,1]-=f*y;F[j,2]-=f*z
@njit(fastmath=True,cache=True)
def run(X,N,ns,seed,n,CI,CJ,R0,NI,NJ,b0,a0,CH,Thi,Tlo):
    np.random.seed(seed);dt=.012;c=np.exp(-.25*dt);V=np.zeros_like(X);F=np.zeros_like(X);out=np.zeros((ns,n,3));force(X,F,n,CI,CJ,R0,NI,NJ,b0,a0,CH);h=0
    for k in range(N):
        T=max(Tlo,Thi*(1-k/N*1.1)+Tlo*k/N);s=np.sqrt(T*(1-c*c));V+=.5*dt*F;X+=.5*dt*V
        for i in range(n):
            for q in range(3): V[i,q]=c*V[i,q]+s*np.random.normal()
        X+=.5*dt*V;force(X,F,n,CI,CJ,R0,NI,NJ,b0,a0,CH);V+=.5*dt*F
        if k%(N//ns)==0 and h<ns: out[h]=X;h+=1
    return out
if __name__=='__main__':
    seed=int(sys.argv[1]);N=int(sys.argv[2]);Thi=float(sys.argv[3]);r=np.random.default_rng(seed);t=np.arange(n);X=np.c_[t*.93,.32*np.cos(t*1.8),.32*np.sin(t*1.8)]+r.normal(0,.02,(n,3));T0=time.time();o=run(X,N,600,seed,n,CI.astype(np.int64),CJ.astype(np.int64),R0,NI.astype(np.int64),NJ.astype(np.int64),b0,a0,CH,Thi,.15)
    q=[Q(x) for x in o];print(seed,Thi,[round(a,2) for a in q[::50]],round(q[-1],2),'rmsd',[round(rmsd(o[i])[0],1) for i in (200,300,400,500,599)],round(time.time()-T0),'s',flush=True);np.save(f'tr{seed}.npy',o.astype(np.float32))
