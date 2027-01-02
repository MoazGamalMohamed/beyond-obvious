# independent check of film 9: silver atoms from an oven at 1000 C fly 3.5 cm through a field with a gradient of 10 T/cm; once with two directions, once with every direction (compass needles)
import numpy as np
mu,k,m=9.274e-24,1.381e-23,107.87*1.6605e-27; L,G,T=.035,1000.,1300.; g=np.random.default_rng(1); n=400000
v=np.sqrt(2*k*T/m*g.gamma(2,1,n)); print('speeds in the beam: mean %.0f m/s, gas in the oven %.0f m/s (paper of Stern about 660); sound 343'%(v.mean(),np.sqrt(8*k*T/np.pi/m)))
z=mu*G*L**2/(2*m*v**2)*1e3; slit=g.uniform(-.03,.03,n); two=np.where(g.random(n)<.5,1,-1)*z+slit; cl=g.uniform(-1,1,n)*z+slit
b=np.linspace(-.3,.3,61); c=(b[1:]+b[:-1])/2; H=lambda x:np.histogram(x,b)[0]/n
A,B=H(two),H(cl); p=abs(c[A.argmax()]); print('two directions: lines at +-%.3f mm, distance %.2f mm (paper: between .11 inside and .20 outside, middle .155); middle has %.3f of the line'%(p,2*p,A[29:31].mean()/A.max())); print('every direction: highest at %.3f mm, middle has %.2f of the highest'%(c[B.argmax()],B[29:31].mean()/B.max()))
for i in range(6,54,2): print('%6.2f mm  %-34s| %s'%(c[i],'#'*int(A[i]*400),'#'*int(B[i]*400)))
