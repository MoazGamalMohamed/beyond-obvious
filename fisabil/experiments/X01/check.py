# independent check: integrates Newton's equation (no Rutherford formula inside) for alpha on gold
import numpy as np
k=1.43996;Z=158.;Ea=7.69  # MeV fm
def defl(b,force,x0,L,n):
    m=1.;v0=1. # units: x in fm, E=Ea=1/2 m v^2 -> accel = F/(2Ea)*v0^2
    x=np.full_like(b,-x0);y=b.copy();vx=np.ones_like(b);vy=np.zeros_like(b)
    for i in range(n):
        r=np.hypot(x,y);dt=.02*np.maximum(r,3.) if n<5000 else L/n
        ax,ay=force(x,y);a=1/(2*Ea)
        vxh=vx+ax*a*dt/2;vyh=vy+ay*a*dt/2;x=x+vxh*dt;y=y+vyh*dt
        ax,ay=force(x,y);vx=vxh+ax*a*dt/2;vy=vyh+ay*a*dt/2
    return np.degrees(np.arctan2(vy,vx))
def nuc(x,y): r=np.hypot(x,y);f=k*Z/r**3;return f*x,f*y
rng=np.random.default_rng(1);bm=300.;N=400000
b=bm*np.sqrt(rng.random(N));th=defl(b,nuc,20000.,0,1400)
e=np.array([13,17,20,25,28,32,35,40,42,48,56,64,70,80,97,113,112,128,127,143,142,158.]).reshape(-1,2)
meas={15:132000,22.5:27300,30:7800,37.5:3300,45:1435,60:477,75:211,105:69.5,120:51.9,135:43,150:33.1}
sim=[]
for (a,c),p in zip(e,meas):
    n=((th>a)&(th<c)).sum();om=np.cos(np.radians(a))-np.cos(np.radians(c));sim.append(n/om)
    print(p,n,round(n/om),meas[p],round(meas[p]*np.sin(np.radians(p/2))**4,1), 'sim*sin4',round(n/om*np.sin(np.radians(p/2))**4,1))
# spread charge: uniform sphere radius 1.44 A, straight-line impulse numerically integrated, then random walk through foil
R=144000.;bb=np.linspace(0,R*.999,400);s=np.linspace(-20*R,20*R,40001)
imp=np.array([np.trapezoid(k*Z*q/np.maximum(np.hypot(s,q),R)**3,s) for q in bb])/(2*Ea) # bare sphere (electrons neglected: overestimates)
print('max single deflection deg',np.degrees(imp.max()))
n=5.9e28*.63e-6*np.pi*(1.44e-10)**2;print('atoms crossed',n)
q=R*np.sqrt(rng.random((20000,int(n))));d=np.interp(q,bb,imp);ph=rng.random(q.shape)*2*np.pi
T=np.degrees(np.hypot((d*np.cos(ph)).sum(1),(d*np.sin(ph)).sum(1)));print('spread charge: mean',T.mean(),'max of 20000',T.max())
