# independent check of film 10: straight line through the six points of Millikan's Fig. 6, read from the printed paper; then a small simulation of the instrument: grains of light free electrons, a retarding voltage turns them back
import numpy as np
c,e=2.99792458e8,1.602177e-19; L=np.array([5461,4339,4047,3650,3126,2535.])*1e-10; V=np.array([-2.06,-1.498,-1.303,-.924,-.385,.527]); f=c/L
s,b=np.polyfit(f,V,1); r=V-s*f-b; print('slope %.3f e-15 V s (paper 4.124); h = %.2f e-34 J s with today\'s charge, %.2f with the charge of 1916 (paper 6.56 to 6.57; today 6.626)'%(s*1e15,s*e*1e34,s*4.774e-10/2.99792458e9*1e34))
print('distance of the points from the line, volts:',np.round(r,3),' (read by eye from the print)'); f0=(-2.51-b)/s; print('threshold with contact voltage 2.51: %.1f e13 Hz = %.0f nm, red (paper 43.9 e13)'%(f0/1e13,c/f0*1e9))
# simulation: h and threshold of today's theory go in, a stopping voltage is measured from the current alone, with noise
g=np.random.default_rng(3); h=6.626e-34; P=h*43.9e13; U=np.linspace(0,3.6,361); S=[]
for x in f:
    k=(h*x-P)*(1-g.random(200000)**2)/e; I=np.array([(k>u).sum() for u in U])+g.normal(0,40,U.size); q=I<500; S.append(U[q.argmax()])
S=np.array(S); z=np.polyfit(f,S,1); print('simulated stopping voltages:',np.round(S,2),'-> h = %.2f e-34'%(z[0]*e*1e34)); print('energies in the film:',np.round(V+2.51,2))
# brightness: ten times more red grains free nothing, ten times more violet grains free more electrons, not faster ones
for n,w in ((1,700),(1000,700),(1,405),(1000,405)):
    E=(h*c/(w*1e-9)-P)/e; print('%4d x light of %d nm: %s'%(n,w,'%d electrons, fastest %.2f eV'%(n*100,E) if E>0 else 'no electrons'))
