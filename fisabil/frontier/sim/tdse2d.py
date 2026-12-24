"""2-D time-dependent Schroedinger equation: one electron in a soft-core atom driven by a real 800 nm laser pulse (atomic units).
Nothing is drawn by hand: the picture in the film is |psi|^2 of this run. Also returns the dipole acceleration (the light the atom gives off)."""
import numpy as np, scipy.fft as sf, time, sys
Nx,Ny=640,256; dx=.36; x=(np.arange(Nx)-Nx//2)*dx; y=(np.arange(Ny)-Ny//2)*dx
X,Y=np.meshgrid(x,y,indexing='ij'); r2=X*X+Y*Y; V=-1/np.sqrt(r2+.64)
kx=2*np.pi*np.fft.fftfreq(Nx,dx); ky=2*np.pi*np.fft.fftfreq(Ny,dx); K2=(kx[:,None]**2+ky[None]**2)/2
w=.05695; E0=.0755; TC=2*np.pi/w; dt=.08
# ground state by imaginary time
p=np.exp(-np.sqrt(r2+.1)).astype(complex); kk=np.exp(-K2*.05); vv=np.exp(-V*.025)
for i in range(1400):
    p=vv*sf.ifft2(kk*sf.fft2(vv*p,workers=2),workers=2); p/=np.sqrt((abs(p)**2).sum()*dx*dx)
Hp=sf.ifft2(K2*sf.fft2(p))+V*p; print('ground state energy',(p.conj()*Hp).sum().real*dx*dx)
p=p.astype(np.complex64); g0=p.copy()
# absorbing border
def ab(u,W,n): a=np.ones_like(u); d=W-abs(u); m=d<n; a[m]=np.sin(np.pi/2*np.clip(d[m]/n,0,1))**(1/8); return a
A=(ab(X,x[-1],18)*ab(Y,y[-1],10)).astype(np.float32)
ncy=2.0; n=int(ncy*TC/dt); t=np.arange(n)*dt
env=np.where(t<TC*.25,np.sin(np.pi/2*t/(TC*.25))**2,1.); F=E0*env*np.sin(w*t)          # field; force on the electron = -F
kin=np.exp(-1j*K2*dt).astype(np.complex64); vh=np.exp(-.5j*V*dt).astype(np.complex64); gx=(X/(r2+.64)**1.5).astype(np.float32)
S=[];acc=[];T0=time.time(); every=max(1,n//420)
for i in range(n):
    f=np.exp(-.5j*dt*F[i]*x).astype(np.complex64)[:,None]
    p=p*vh*f; p=sf.ifft2(kin*sf.fft2(p,workers=2,overwrite_x=True),workers=2,overwrite_x=True); p=p*vh*f*A
    if i%4==0: d=(p.real**2+p.imag**2); acc.append((t[i],-(d*gx).sum()*dx*dx-F[i]))
    if i%every==0: S.append(p[Nx//2-256:Nx//2+256,Ny//2-112:Ny//2+112].astype(np.complex64)); 
print('norm left',(abs(p)**2).sum()*dx*dx,'time',time.time()-T0)
S=np.array(S); d=(abs(S)**2).astype(np.float32); np.savez_compressed('/tmp/w/sim/tdse.npz',d=d.astype(np.float16),ph=(np.angle(S)*40).astype(np.int8),F=F[::every],t=t[::every],TC=TC,dx=dx); np.save('/tmp/w/sim/acc.npy',np.array(acc)); print(d.shape,d.max())
