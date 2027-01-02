# independent check of film 14: numbers of the paper, our own count of molecules from the printed path, and a simulation that is given only the size of the grain, the water and today's constant
import numpy as np, re
p=np.array(eval(re.search(r'PT = (\[\[.*\]\]);',open(__file__.replace('check.py','scenes/path.js')).read()).group(1)))*3.125/69.5
R=8.314; NA=6.022e23; k=R/NA; rng=np.random.default_rng(3)
s=np.diff(p,axis=0); m=(s**2).sum(1).mean(); T=296.4; eta=.00093; a=.52e-6
print('printed path: %d steps, mean step %.1f um, rms %.2f (paper, 365 steps: 6.4 and 7.16); our N from this one path: %.0fe22'%(len(s),np.hypot(*s.T).mean(),m**.5, 2*R*T*30/(3*np.pi*a*eta*m*1e-12)/1e22))
a=.212e-6; D=lambda a,T,eta:k*T/(6*np.pi*eta*a); d=D(a,290,.0012)
x=np.cumsum(rng.normal(0,np.sqrt(2*d),(20000,120,2)),1)*1e6; r=np.hypot(x[...,0],x[...,1]).mean(0); print('simulation: mean distance at 30, 60, 90, 120 s: %.1f %.1f %.1f %.1f um (paper 8.4 11.6 14.8 17.5; measured ratio %.2f)'%(r[29],r[59],r[89],r[119],17.5/8.4))
g=np.hypot(*rng.normal(0,7.16/2**.5,(2,1000000))); print('rings for 365:',(np.histogram(g,[0,2,4,6,8,10,12,14,16,20])[0]*365/1e6).round().astype(int),'paper found 24 76 90 67 45 34 20 4 5 sum',sum([24,76,90,67,45,34,20,4,5]))
m=4/3*np.pi*a**3*206.7*9.81; z=np.array([0,30,60,90])*1e-6; print('layers with today\'s constant:',(100*np.exp(-m*z/(k*293))).round(1),'found 100 47 22.6 12')
print('N from the layers 100:47:22.6:12 -> %.0fe22 (paper 70.5)'%(R*293/m*-np.polyfit(z,np.log([1,.47,.226,.12]),1)[0]/1e22))
print('molecules in a drop of 0.05 ml: %.1e (with Perrin\'s number %.1e)'%(.05/18*NA,.05/18*70.5e22)); print('hair 80 um / grain 0.424 um = %.0f'%(80/.424))
