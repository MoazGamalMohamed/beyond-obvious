# independent check of film 12: (1) the numbers of the paper; (2) a beam from the theory of waves scattered by a few layers of nickel atoms, with no number of the experiment put in; (3) sizes said about light, virus, atom
import numpy as np
h,m,e=6.62607e-34,9.10938e-31,1.602177e-19; lam=lambda V:h/np.sqrt(2*m*e*V)*1e10; a=3.524; d=a*np.sqrt(3/8); D=a/np.sqrt(3)
print('row distance from the nickel cube %.2f A (paper 2.15); from the angle %.2f A, from de Broglie %.2f A, difference %.1f %%'%(d,2.15*np.sin(np.radians(50)),lam(54),100*(lam(54)/(2.15*np.sin(np.radians(50)))-1)))
A=[[.759,1.664],[.476,1.19],[.372,.929],[.335,.766],[.817,.919],[.675,.782],[.534,.667],[.864,.661],[.99,2.13]]; B=[[.691,1.52],[.466,1.09],[.335,.887],[.33,.714],[.859,.971],[.717,.808],[.586,.693],[.937,.709],[.832,.635],[.985,2.12]]; C=[[.832,1.04],[.728,.955],[.686,.913],[.56,.787],[.99,1.23]]
o=[min(abs(np.degrees(np.arcsin(min(1,n*l/g)))-np.degrees(np.arcsin(s))) for n in range(1,4 if g>2 else 2)) for L,g in ((A+B,2.15),(C,1.24)) for s,l in L]; print('%d beams; angle away from the nearest line: typical %.1f, most %.1f degrees (paper: in no case more than 4, calculated from the exact numbers)'%(len(o),np.median(o),max(o)))
# rows of atoms, 12 wide, layers shifted by a third, each deeper layer weaker; refraction inside the metal raises the energy by U volts
def I(V,th,U=15,N=12,Z=8,dec=.75):
    k=2*np.pi/lam(V); K=2*np.pi/lam(V+U); q=np.radians(th); s=np.sin(q)*k; kz=np.sqrt(K*K-s*s); A=0
    for z in range(Z): A=A+dec**z*np.exp(1j*z*(D*(K+kz)-s*d/3*SH))*np.exp(1j*s*d*np.arange(N)).sum()
    return abs(A)**2
for SH in (1,-1):
    G=[(I(V,t),V,t) for V in range(36,80) for t in range(25,80)]; b=max(G); print('simulation: strongest beam in this direction at %d V, %d degrees'%(b[1],b[2]))
print('random particles: same pattern at every voltage. wave of a 300 kV electron %.4f nm; atom about 0.2 to 0.3 nm; light 500 nm; virus about 100 nm'%(h/np.sqrt(2*m*e*3e5*(1+e*3e5/(2*m*8.98755e16)))*1e9))
