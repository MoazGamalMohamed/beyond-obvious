# independent check of film 11: (1) the 29 printed densities and their mean; (2) the balance from Newton's law with the sizes of the paper, solved in time, read like Cavendish did; (3) the other numbers spoken
import numpy as np
from scipy.integrate import solve_ivp
D=[5.50,5.61,4.88,5.07,5.26,5.55,5.36,5.29,5.58,5.65,5.57,5.53,5.62,5.29,5.44,5.34,5.79,5.10,5.27,5.39,5.42,5.47,5.63,5.34,5.46,5.30,5.75,5.68,5.85]
print('%d values, mean %.3f, scatter %.2f; today 5.513, difference %.1f %%; with 5.88 in place of 4.88: %.2f'%(len(D),np.mean(D),np.std(D,ddof=1),100*(5.513/np.mean(D)-1),np.mean(D)+1/29))
G,g,Me,Re=6.674e-11,9.81,5.972e24,6.371e6; inch=.0254
M=158.0; m=.730; L=36.65*inch; r=8.85*inch; print('one weight %.0f kg (2439000 grains in the paper), distance of the centres %.1f cm'%(M,r*100))
F=G*M*m/r**2; d=(6*F/g/2650/np.pi)**(1/3); print('pull %.2e N = weight/%.0f million = grain of sand %.2f mm'%(F,m*g/F/1e6,d*1e3)); P=G*70*70; print('two people of 70 kg at 1 m: %.1e N, grain of %.2f mm'%(P,(6*P/g/2650/np.pi)**(1/3)*1e3))
# balance: two balls + light rod, wire stiffness chosen to give a 7.05 min swing; both weights pull both balls
I=2*m*L**2*1.04; k=I*(np.pi/(7.05*60))**2
def tq(th,s):
    b=np.array([[L*np.cos(th),L*np.sin(th)],[-L*np.cos(th),-L*np.sin(th)]]); a=s*np.arcsin(r/L); w=np.array([[L*np.cos(a),L*np.sin(a)],[-L*np.cos(a),-L*np.sin(a)]]); T=0
    for x in b:
        for y in w: v=y-x; f=G*M*m*v/np.hypot(*v)**3; T+=x[0]*f[1]-x[1]*f[0]
    return T
rest=[]
for s in (1,-1):
    f=lambda t,y:[y[1],(tq(y[0],s)-k*y[0])/I-2*3e-4*y[1]]; q=solve_ivp(f,[0,6*3600],[0,0],rtol=1e-9,atol=1e-13,max_step=20); rest.append(q.y[0][-200:].mean())
mv=(rest[0]-rest[1])*38.3*inch; print('pointer moves %.1f mm = %.2f divisions of 1/20 inch (paper 5.6 to 6.3)'%(mv*1e3,mv/inch*20))
Gm=(rest[0]-rest[1])/2*k/(tq(rest[0],1)/G); print('density from it: %.2f (put in 5.51)'%(g/(Gm*4/3*np.pi*Re)/1000)); print('mass of the Earth %.2e kg = %.1f thousand billion billion tonnes'%(5.448e3*4/3*np.pi*Re**3,5.972e24/1e3/1e21))
