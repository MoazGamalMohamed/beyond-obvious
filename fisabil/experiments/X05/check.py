# independent checks of film 5: the 43 published points in, the temperature out; Planck's curve is not assumed but tested against other shapes; then the cooling of stretched light photon by photon
import numpy as np,re,os
from scipy.optimize import curve_fit
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'scenes/data.js')).read(); D=np.array([[float(v) for v in m.split(',')] for m in re.findall(r'\[(\d[\d.,-]*)\]',src.split('FD = [')[1].split('];')[0])]); nu,I,res,sig=D.T; assert len(D)==43
c,h,k=2.99792458e10,6.62607015e-27,1.380649e-16
B=lambda n,T:2*h*(n*c)**3/c**2/np.expm1(h*n*c/(k*T))*1e17
s=sig*1e-3
p,cv=curve_fit(B,nu,I,p0=[5],sigma=s,absolute_sigma=True); print('43 points, best temperature %.4f K = %.1f C (2.7255 is the value of the literature)'%(p[0],p[0]-273.15))
r=I-B(nu,p[0]); print('points minus the curve: rms %.1f kJy/sr = %.4f %% of the peak; largest %.1f kJy/sr'%(r.std()*1e3,100*r.std()/I.max(),abs(r).max()*1e3))
px=lambda q:q/420*710   # picture: 420 MJy/sr on 710 pixels, line 8 pixels thick
print('1-sigma errors in pixels: middle %.3f, largest %.3f; line 8 pixels'%(px(np.median(s)),px(s.max())))
for n,f,p0 in (('two temperatures half and half, 2.4 K and 3.05 K',lambda n,a:a*(B(n,2.4)+B(n,3.05))/2,[1]),('bell curve',lambda n,a,m,w:a*np.exp(-(n-m)**2/2/w**2),[380,6,3])):
    q,_=curve_fit(f,nu,I,p0=p0,maxfev=20000); print('other shape,',n,': rms %.1f MJy/sr, %d times worse'%((I-f(nu,*q)).std(),(I-f(nu,*q)).std()/r.std()))
# stretched light: draw photons from a 3000 K body, make every wave 1100 times longer, and measure the temperature again from their mean energy (2.7012 kT)
g=np.random.default_rng(1); x=np.concatenate([g.gamma(3,1/n,int(4e6/n**3)) for n in range(1,60)]); E0=x*k*3000; E1=E0/1100; print('3000 K light, waves 1100 times longer: %.3f K; shape kept: median/mean %.4f -> %.4f'%(E1.mean()/k/2.70118,np.median(E0)/E0.mean(),np.median(E1)/E1.mean()))
for T in (5800,4600,3200,310): l=np.linspace(.05,60,400000); b=1/l**5/np.expm1(14387.77/l/T); print('peak of',T,'K at %.2f micrometres'%l[b.argmax()])
