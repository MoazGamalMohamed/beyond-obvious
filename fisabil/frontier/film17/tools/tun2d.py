"""A wave meets a wall: time-dependent Schroedinger equation in 2D (split step, hbar = m = 1). The wall is thin and higher than the energy of the wave. -> tun2d.npz + part that got through"""
import numpy as np, json
Nx,Nz=512,128; Lx,Lz=64.,24.; x=(np.arange(Nx)-Nx/2)*Lx/Nx; z=(np.arange(Nz)-Nz/2)*Lz/Nz
kx=2*np.pi*np.fft.fftfreq(Nx,Lx/Nx); kz=2*np.pi*np.fft.fftfreq(Nz,Lz/Nz); X,Z=np.meshgrid(x,z,indexing='ij'); KX,KZ=np.meshgrid(kx,kz,indexing='ij')
k0=2.6; w=.80; E=k0**2/2; V0=E*1.22; s=2.6; x0=-12.
V=V0*(np.abs(X)<w/2); ab=np.maximum(0,np.abs(X)-27)**2*.05
psi=np.exp(-(X-x0)**2/(2*s*s)-Z**2/(2*2.4**2)+1j*k0*(X-x0)).astype(np.complex64); psi/=np.sqrt((abs(psi)**2).sum())
dt=.01; steps=100*10; A=np.exp(-1j*V*dt/2-ab*dt/2).astype(np.complex64); B=np.exp(-1j*(KX**2+KZ**2)*dt/2).astype(np.complex64); F=[]
for i in range(steps+1):
    if i%10==0: F.append(psi[96:416:2,Nz//2:Nz//2+48:2].copy())     # x -20..20 (160 points), z 0..9 (24 points, the other half is the mirror)
    psi=A*np.fft.ifft2(B*np.fft.fft2(A*psi))
F=np.array(F); T=(abs(psi[X>w])**2).sum(); print('through',T,'left',(abs(psi[X<-w])**2).sum(),F.shape,'E/V0',E/V0)
np.savez('/tmp/w/t17/sim/tun2d.npz',F=F,T=T)
