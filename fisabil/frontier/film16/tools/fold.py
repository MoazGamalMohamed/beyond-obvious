# fold.py: a Go model (one ball per amino acid, attraction only between balls that touch in the measured structure 1A3N, chain A: human haemoglobin, alpha) folded from a stretched thread by Langevin dynamics.
import numpy as np,json,sys,time
P=np.array([[float(l[30:38]),float(l[38:46]),float(l[46:54])] for l in open('1A3N.pdb') if l.startswith('ATOM') and l[12:16].strip()=='CA' and l[21]=='A'])/3.8;P-=P.mean(0);n=len(P)
D0=np.linalg.norm(P[:,None]-P[None],axis=-1);I,J=np.triu_indices(n,3);nat=D0[I,J]<8.0/3.8;CI,CJ=I[nat],J[nat];R0=D0[CI,CJ];NI,NJ=I[~nat],J[~nat];b0=D0[np.arange(n-1),np.arange(1,n)];a0=D0[np.arange(n-2),np.arange(2,n)]
def dih(X):
    b=X[1:]-X[:-1];return b
def force(X,ep):
    F=np.zeros_like(X)
    d=X[1:]-X[:-1];r=np.linalg.norm(d,axis=1);f=(400*(r-b0)/r)[:,None]*d;F[:-1]+=f;F[1:]-=f
    d=X[2:]-X[:-2];r=np.linalg.norm(d,axis=1);f=(30*(r-a0)/r)[:,None]*d;F[:-2]+=f;F[2:]-=f
    d=X[CJ]-X[CI];r2=(d*d).sum(1);s=R0*R0/r2;s5=s**5;f=(-60*ep*s5*(s-1)/r2*1.0)[:,None]*d;f=np.clip(f,-60,60)
    for k in range(3): F[:,k]+=np.bincount(CI,f[:,k],n)-np.bincount(CJ,f[:,k],n)
    d=X[NJ]-X[NI];r2=(d*d).sum(1);m=r2<1.35;d=d[m];r2=r2[m];f=(-12*(1.1/r2)**6/r2)[:,None]*d;f=np.clip(f,-60,60)
    for k in range(3): F[:,k]+=np.bincount(NI[m],f[:,k],n)-np.bincount(NJ[m],f[:,k],n)
    return F
def Q(X): return float((np.linalg.norm(X[CJ]-X[CI],axis=1)<1.25*R0).mean())
def rmsd(X):
    A=X-X.mean(0);U,S,Vt=np.linalg.svd(A.T@P);d=np.sign(np.linalg.det(U@Vt));return float(np.sqrt(((A@U@np.diag([1,1,d])@Vt-P)**2).sum(1).mean())*3.8),A@U@np.diag([1,1,d])@Vt
if __name__=='__main__':
    seed=int(sys.argv[1]);r=np.random.default_rng(seed);t=np.arange(n);X=np.c_[t*.93,.32*np.cos(t*1.8),.32*np.sin(t*1.8)]+r.normal(0,.02,(n,3));X-=X.mean(0);V=np.zeros_like(X);dt=.012;g=.35;T0=time.time();fr=[];N=int(sys.argv[2]);F=force(X,1)
    for k in range(N):
        T=.95*max(0,1-k/N*1.15)+.12;V+=.5*dt*F;X+=.5*dt*V;c=np.exp(-g*dt);V=c*V+np.sqrt(T*(1-c*c))*r.normal(size=X.shape);X+=.5*dt*V;F=force(X,1);V+=.5*dt*F
        if k%(N//400)==0: fr.append(X.copy())
        if k==2000: print('per 1000 steps',(time.time()-T0)/2,flush=True)
    q=[Q(x) for x in fr];print(seed,[round(a,2) for a in q[::25]],'rmsd',round(rmsd(fr[-1])[0],2),round(time.time()-T0),'s');np.save(f'tr{seed}.npy',np.array(fr,np.float32))
