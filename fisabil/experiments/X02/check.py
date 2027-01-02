# independent checks of the numbers of film 2 (no number of the script is used as input to itself)
import numpy as np
mu0=4e-7*np.pi
# copper ring, radius 2 cm, wire 3 mm thick, 20 C: resistance from the resistivity, inductance from the Neumann double integral (not from the formula), then the current step by step
R0,a,rho=.02,.0015,1.68e-8; Rres=rho*2*np.pi*R0/(np.pi*a*a)
n=20000; th=(np.arange(n)+.5)*2*np.pi/n; L=mu0/2*R0**2*np.sum(np.cos(th)/np.sqrt(2*R0**2*(1-np.cos(th))+(a*np.exp(-.25))**2))*2*np.pi/n   # wire filled evenly: geometric mean distance a e^-1/4
Lf=mu0*R0*(np.log(8*R0/a)-1.75); dt=1e-7; I=1.; t=0
while I>.01: I-=dt*Rres/L*I; t+=dt
print(f'copper ring: R {Rres:.2e} ohm, L {L:.3e} H (formula {Lf:.3e}), L/R {L/Rres*1e3:.3f} ms, 1 % left after {t*1e3:.2f} ms; left after 1 ms {np.exp(-1e-3*Rres/L)*100:.1f} %')
# less than 1 % an hour: time constant
print(f'1 % an hour means a time constant of {1/-np.log(.99)/24:.1f} days (the paper: above 4 days)')
# resistance of seven mercury threads at 4.23 K and size of the thread from its area
print('thread width from 0.0025 to 0.004 mm2:',[round(2*np.sqrt(s/np.pi)*1000) for s in (.0025,.004)],'micrometres')
print('drop: 4.23-4.20 =',round(4.23-4.20,2),'K; factor >=',round(.114/1e-5))
print('helium 4.2 K =',round(4.2-273.15),'C; mercury 234 K =',round(234-273.15),'C; 1957-1911 =',1957-1911)
# MRI: 0.1 ppm an hour
print('0.1 ppm an hour for a year =',round(.1e-6*24*365.25*100,3),'%')
