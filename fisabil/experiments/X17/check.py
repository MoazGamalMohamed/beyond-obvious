# independent check of film 17: the electron's wave through the instrument from first principles (source, charged wire, free flight), then single hits drawn from it, and from what number of hits the lines can be told from pure chance
import numpy as np
h,me,e,c=6.62607e-34,9.10938e-31,1.60218e-19,2.99792e8; V=5e4; E=e*V; lam=h/np.sqrt(2*me*E*(1+E/(2*me*c*c))); g=1+E/(me*c*c); v=c*np.sqrt(1-1/g**2)
print('wave %.4f A (paper 0.054), speed %.2f c, green light is %.0f times longer'%(lam*1e10,v/c,550e-9/lam)); print('between two electrons at 1000 a second: %.0f km (paper 150, with half the speed of light); instrument 1.5 m; chance that a second one is inside: %.1e'%(v/1e3/1e3,1000*1.5/v))
kx=np.pi*e*10/((h/2/np.pi)*(c/2)*np.log(5e-3/.5e-6)); print('bending by the wire: lines every %.0f A for a flat wave (paper 900)'%(np.pi/abs(kx)*1e10)); print('with 2 beta = 8e-6: %.0f A (paper 7000); times 2000 = %.1f mm on the screen (paper 1.4)'%(lam/8e-6*1e10,lam/8e-6*2e6))
# Fresnel integral: point source at a, wire (half width .5 um) pushing each side by kx, screen at 6 a
a=.02; b=6*a; k=2*np.pi/lam; x=np.linspace(-14e-6,14e-6,280001); K=np.pi/900e-10; t=np.exp(-1j*K*abs(x))*(abs(x)>.5e-6)*np.exp(-(x/9e-6)**8); X=np.linspace(-1.75e-6,1.75e-6,701); I=np.array([abs(np.trapezoid(t*np.exp(1j*k*(x*x/2/a+(x-u)**2/2/b)),x))**2 for u in X]); pk=[X[i] for i in range(1,len(X)-1) if I[i]>I[i-1] and I[i]>I[i+1] and I[i]>.5*I.max()]; d=np.diff(pk).mean(); print('wave calculation: %d bright lines, every %.0f A'%(len(pk),d*1e10))
r=np.random.default_rng(5); p=I/I.sum()
for n in (10,100,3000,20000,70000):
    w=[]; 
    for _ in range(200 if n<5000 else 20): s=r.choice(X,n,p=p); w.append(n*abs(np.exp(2j*np.pi*s/d).mean())**2)
    print(n,'hits: lines stronger than chance by %.0f (above 7 = surely there); each hit is one point'%np.median(w))
