# independent check of film 16: everything from the published record and two formulas of Einstein's theory, nothing from the paper's own analysis. Usage: check.py DIR (files of figure 1)
import sys,numpy as np
D=sys.argv[1]; g=lambda n:np.loadtxt(f'{D}/fig1-{n}.txt'); H,L,W=g('observed-H'),g('observed-L'),g('waveform-H'); t=H[:,0]; m=(t>.35)&(t<.44)
C=[(np.corrcoef(H[m,1],-np.interp(t[m]-d,L[:,0],L[:,1]))[0,1],d) for d in np.arange(0,.0101,.0001)]; b=max(C); print('second record turned over: most alike (%.2f) when moved by %.1f ms (paper 6.9 +0.5 -0.4); light needs 10.0 ms for 3002 km'%(b[0],b[1]*1e3)); print('record against theory: %.2f'%np.corrcoef(H[m,1],np.interp(t[m],W[:,0],W[:,1]))[0,1])
G,c,M=6.674e-11,2.998e8,1.989e30; f=lambda A:None
for A,n in ((H,'record'),(W,'theory')):
    x=A[:,1]; T=A[:,0]; z=[T[i]-x[i]*(T[i+1]-T[i])/(x[i+1]-x[i]) for i in range(len(x)-1) if x[i]*x[i+1]<0 and .35<T[i]<.418]; z=[z[0]]+[b for a,b in zip(z,z[1:]) if b-a>.002]; z=np.array(z); fr=.5/np.diff(z); tm=(z[1:]+z[:-1])/2; k=fr<160; p=np.polyfit(tm[k],fr[k]**(-8/3),1); mc=c**3/G*(-p[0]*5/(8*np.pi)**(8/3))**(3/5)/M; print(n,'tones Hz',fr.round().astype(int),'chirp mass %.0f suns (paper about 30)'%mc)
a,b=36,29; print('chirp mass from 36 and 29, redshift 0.09: %.1f'%(1.09*(a*b)**.6/(a+b)**.2)); print('missing: %d suns; hole radii %.0f and %.0f km, new one (Schwarzschild) %.0f km'%(a+b-62,2*G*36*M/c**2/1e3,2*G*29*M/c**2/1e3,2*G*62*M/c**2/1e3))
h=1e-21; print('mirrors: %.0e m = 1/%.0f of the width of a proton (1.68e-15 m)'%(h*4000,1.68e-15/h/4000)); mc=30.5*M; print('distance if best placed and face on: %.0f Mpc, so it must be nearer than that (paper 410 +160 -180)'%(4/h*(G*mc/c**2)**(5/3)*(np.pi*130/c)**(2/3)/3.086e22))
r=(G*70*M/(np.pi*150)**2)**(1/3); print('at 150 Hz the two are %.0f km apart (paper: only about 350)'%(r/1e3)); print('speed there: %.2f c'%(np.pi*150*r/c))
