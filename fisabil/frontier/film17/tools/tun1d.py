"""Escape from an energy valley (the tilted washboard of the 1985 experiment): U = a x^2 - b x^3; the lowest state leaks through the hill. -> tun1d.npz (U, |psi|^2 over time)"""
import numpy as np
N=1024; L=60.; x=np.arange(N)*L/N-12; k=2*np.pi*np.fft.fftfreq(N,L/N); xb=5.2; Ub=.22; a=3*Ub/xb**2; b=2*Ub/xb**3
U=a*x**2-b*x**3; U=np.where(x<-6,a*36+b*216,U); Uc=np.maximum(U,-6.0); ab=np.maximum(0,x-34)**2*.02
dt=.02; Uw=np.where(x<xb,U,Ub); p=np.exp(-x**2/3).astype(complex)
for i in range(6000): p=np.exp(-Uw*dt/2)*np.fft.ifft(np.exp(-k**2*dt/2)*np.fft.fft(np.exp(-Uw*dt/2)*p)); p/=np.sqrt((abs(p)**2).sum())
E0=np.real((np.conj(p)*(np.fft.ifft(k**2/2*np.fft.fft(p))+Uw*p)).sum()); F=[];A=np.exp(-1j*Uc*dt/2-ab*dt/2);B=np.exp(-1j*k**2*dt/2); W=[]
for i in range(7201):
    if i%60==0: F.append(abs(p)**2); W.append((abs(p[x<xb])**2).sum())
    p=A*np.fft.ifft(B*np.fft.fft(A*p))
print('E0',E0,'hill',Ub,'still inside',W[0],W[-1]); m=(x>=-5)&(x<=20); np.savez('/tmp/w/t17/sim/tun1d.npz',x=x[m][::2],U=Uc[m][::2],F=np.array(F)[:,m][:,::2],W=W)
