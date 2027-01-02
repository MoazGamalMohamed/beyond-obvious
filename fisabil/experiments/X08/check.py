# independent checks of film 8: the distance of the layers from the density of salt alone, the angles that follow from it against the printed curves, then X-rays scattered by every atom of a small block (salt, potassium salt, and "pairs")
import numpy as np,re,os
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'scenes/data.js')).read(); D={k:np.array(eval(re.search(k+r' = (\[\[.*?\]\]);',s).group(1)),float) for k in('Na100','Na111','K111')}
NA=6.02214e23; d=lambda M,rho:(M/NA/rho/2)**(1/3)*1e7      # nm: one atom in each small cube
dn,dk=d(58.44,2.165),d(74.55,1.984); lam=.0586       # nm, palladium K-alpha (today; Bragg had .0576)
print('layers: salt %.3f nm, potassium salt %.3f nm; layers in 0.3 mm: %.2e; green light 550 nm is %.0f layers wide'%(dn,dk,3e5/dn,550/dn)); print('Bragg: .0576 nm at 5.9 deg gives %.3f nm; paper 0.281'%(.0576/2/np.sin(np.radians(5.9))))
def top(k,a,b): q=D[k]; m=(q[:,0]>=a)&(q[:,0]<=b); u=q[m]; h=u[:,1].max(); v=u[u[:,1]>.8*h]; return (v[:,0].min()+v[:,0].max())/2,h
ang=lambda dd,n:2*np.degrees(np.arcsin(n*lam/2/dd))
for k,dd,rg in(('Na100',dn,[(11,13),(23,25),(35,37)]),('Na111',2*dn/3**.5,[(9.9,10.6),(19.9,21.2)]),('K111',2*dk/3**.5,[(8.8,9.8),(18,19.1)])):
    for n,r in enumerate(rg,1): a,h=top(k,*r); print('%s order %d: printed %.1f deg (height %3.0f), from density %.1f deg, off by %.1f %%'%(k,n,a,h,ang(dd,n),100*(np.sin(np.radians(a/2))/np.sin(np.radians(ang(dd,n)/2))-1)))
def block(d,f1,f2,n=12): i=np.array(np.meshgrid(*[np.arange(n)]*3)).reshape(3,-1).T; return i*d,np.where(i.sum(1)%2,f2,f1)
def pairs(d,f1,f2,n=10,seed=1): g=np.random.default_rng(seed); a=2**(1/3)*d; c=np.array(np.meshgrid(*[np.arange(n)]*3)).reshape(3,-1).T*a; u=g.normal(size=c.shape); u/=np.linalg.norm(u,axis=1)[:,None]; return np.vstack([c-u*d/2,c+u*d/2]),np.r_[np.full(len(c),f1),np.full(len(c),f2)]
def scan(R,f,nrm): nrm=np.array(nrm)/np.linalg.norm(nrm); z=R@nrm; T=np.arange(6,26,.05); q=4*np.pi/lam*np.sin(np.radians(T/2)); B=np.exp(-(.014*q)**2/2); return T,np.abs((f*np.exp(1j*np.outer(q,z))).sum(1)*B)**2/f.sum()**2
def pk(T,I,a,b): m=(T>=a)&(T<=b); return T[m][I[m].argmax()],I[m].max()
for nm,(R,f),dd in(('salt',block(dn,10,18),dn),('potassium salt',block(dk,18,18),dk)):      # electrons of Na+, K+, Cl-
    T,I=scan(R,f,[1,1,1]); a,b=ang(2*dd/3**.5,1),ang(2*dd/3**.5,2); p,q=pk(T,I,a-.6,a+.6),pk(T,I,b-.8,b+.8); print('%s, corner face, every atom: first %.1f deg %.4f, second %.1f deg %.4f, first/second %.3f'%(nm,*p,*q,p[1]/q[1]))
T,I=scan(*pairs(dn,10,18),[1,0,0]); p=pk(T,I,7,26); print('pairs: strongest reflection of the cube face at %.1f deg, printed 11.8 (layers %.1f); at 11.8 the pairs give %.3f of their peak'%(p[0],ang(dn,1),pk(T,I,11.5,12.1)[1]/p[1]))
