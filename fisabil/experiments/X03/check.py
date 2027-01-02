# independent checks of film 3: the published times of Table IV, drop No. 6, go in; whole numbers and the charge come out
import numpy as np
tg=11.88; tf=[80.708,22.375,140.565,79.600,34.785,29.261,137.308,34.638,22.186,500.1,19.686,77.718,42.302]
s=np.array([1/tg+1/t for t in tf]); u=np.linspace(.0034,.02,40000)
r=np.array([np.sqrt(np.mean((s/x-np.round(s/x))**2)) for x in u]); k=np.argmin(r); print('unit',u[k],r[k]); n=np.round(s/u[k]); print(n); print((s/u[k]).round(2))
# charge from the published conditions, Stokes + Cunningham
eta=1.824e-5;g=9.803;rho=919.9-1.2;v1=.01021/tg;F=5085/.016;p=75.62*13.5951*9.80665*10
b=8.2e-3
a=np.sqrt(9*eta*v1/(2*rho*g))
for _ in range(20): a=np.sqrt(9*eta*v1/(2*rho*g)/(1+b/(p*a)))
m=4/3*np.pi*a**3*rho; print('radius um',a*1e6,'mass',m,'e =',m*g/F*tg*u[k])
print('balance charge n at hover', m*g/F/1.602e-19, 'Millikan e C',4.774e-10/2.99792458e9, 4.774e-10/2.99792458e9/1.602176634e-19-1)
# sizes and other numbers said in the film
print('slowest rise', 500.1/60, 'min; drop', 2*a*1e6, 'um; hair 70 um /drop =', 70/(2*a*1e6))
print('ampere =', 1/1.602176634e-19, 'electrons a second')
# the drop followed step by step (weight, field, drag), not with the formula: seconds for 10.21 mm with 0 and n electrons
g_=6*np.pi*eta*a/(1+b/(p*a)); e=m*g/F*tg*u[k]
for q in (0,16,17,18,21,25):
    v=x=t=0.; dt=2e-6; f=(q*e*F-m*g)/m; k2=g_/m
    for _ in range(2000): v+=dt*(f-k2*v)
    print(q,'electrons:',round(.01021/abs(v),1),'s', 'up' if v>0 else 'down')
