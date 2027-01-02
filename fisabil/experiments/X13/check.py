# independent check of film 13: muons fall through a real (exponential) atmosphere, lose energy, and die at random by their own clock. Nothing of the measured sea-level count is put in
import numpy as np
c=299792458.; tau=2.197e-6; H=1907.; v=.9952
print('flight %.2f us; without slow clocks %.0f of 568 arrive (paper 27)'%(H/v/c*1e6,568*np.exp(-H/v/c/2.211e-6)))
print('distance in one mean life at the speed of light %.0f m; 412 of 568 are left after %.2f us (paper 0.7)'%(c*tau,2.21*np.log(568/412)))
up=np.array([568,554,582,527,588,559]); dn=np.array([412,403,436,395,393]); print('means %.0f +- %.0f and %.0f +- %.0f'%(up.mean(),np.sqrt(up.sum())/6,dn.mean(),np.sqrt(dn.sum())/5))
# one rest energy lost per 55 g/cm2 of air; 218 g/cm2 between the two places (paper, IV); energy at the top 10.0 to 10.5 for the band, and 5 % higher for those counted at the sea
rng=np.random.default_rng(1); n=400000; g0=rng.uniform(10.0,10.5,n)*1.05; h=np.linspace(0,H,400); rho=np.exp(h/8400); rho*=218/np.trapezoid(rho,h)   # h = way fallen
g=g0.copy(); alive=np.ones(n,bool); own=np.zeros(n); life=rng.exponential(tau,n); lab=0
for i in range(399):
    dh=h[i+1]-h[i]; b=np.sqrt(1-1/g**2); dt=dh/(b*c); own+=dt/g; lab+=dt.mean(); g-=rho[i]*dh/55
alive=life>own; r=alive.mean(); print('simulation: own time %.2f us of %.2f us (slow %.1f times); of 563 arrive %.0f (measured 408 +- 9); gamma at the sea %.1f'%(own.mean()*1e6,lab*1e6,lab/own.mean(),563*r,g.mean()))
t=H/v/c; print('measured factor %.1f (paper 8.8 +- 0.8)'%(t/(2.211e-6*np.log(552./397)))); print('mountain as the muon sees it: %.0f m (factor 8.4)'%(1907/8.4))
# flux at the sea: about 1 per cm2 and minute; a hand of 100 to 150 cm2
print('through a hand: %.1f to %.1f per second'%(100/60,150/60))
# times at which the printed scale of fig. 6 says 500, 400 ... are left, against exp(-t/2.2)
for n_,y in ((500,.29),(400,.83),(300,1.45),(200,2.27),(140,3.04),(100,3.98),(60,5.0),(40,5.8),(20,6.7)): print(n_,y,'%.0f'%(568*np.exp(-y/2.2)),end=' | ')
