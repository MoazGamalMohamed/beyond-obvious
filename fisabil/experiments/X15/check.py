# independent check of film 15: Q from the printed wavelengths, Bohr's atom without any fit, and the places of the lines of the missing elements foretold from Moseley's table against today's values
import numpy as np
K={13:8.364,14:7.142,17:4.750,19:3.759,20:3.368,22:2.758,23:2.519,24:2.301,25:2.111,26:1.946,27:1.798,28:1.662,29:1.549,30:1.445,39:.838,40:.794,41:.750,42:.721,44:.638,46:.584,47:.560}
QP={13:12.05,14:13.04,17:16,19:17.98,20:19,22:20.99,23:21.96,24:22.98,25:23.99,26:24.99,27:26,28:27.04,29:28.01,30:29.01,39:38.1,40:39.1,41:40.2,42:41.2,44:43.6,46:45.6,47:46.6}
L={57:2.676,58:2.567,59:2.471,60:2.382,62:2.208,63:2.130,64:2.057,73:1.525,74:1.486,76:1.397,77:1.354,78:1.316,79:1.287}
Ry=1.09737e-3  # 1/Angstrom
q={z:np.sqrt(1/l/(.75*Ry)) for z,l in K.items()}; print('largest difference from the printed Q: %.2f'%max(abs(q[z]-QP[z]) for z in K)); z=list(range(22,31)); print('steps Ti to Zn:',[round(q[a+1]-q[a],2) for a in z[:-1]])
print('Bohr, no fit: Cu %.3f A (measured 1.549), Fe %.3f (1.946), Ca %.3f (3.368)'%tuple(1/(.75*Ry*(n-1)**2) for n in (29,26,20)))
def guess(T,n):
    a=max(k for k in T if k<n); b=min(k for k in T if k>n); s=np.interp(n,[a,b],[T[a]**-.5,T[b]**-.5]); return s**-2
for T,n,name,now in ((K,43,'technetium K',.6764),(L,61,'promethium L',2.283),(L,75,'rhenium L',1.433)): g=guess(T,n); print('%d %s: foretold %.3f A, today %.3f A (%.1f %%)'%(n,name,g,now,100*abs(g/now-1)))
d=8.454; print('third order angles: Ca %.1f, Zn %.1f degrees'%tuple(np.degrees(np.arcsin(3*K[n]/2/d)) for n in (20,30))); print('jump of Q from Mo to Ru %.1f, usual step 1.0'%(q[44]-q[42])); print('weights Co 58.93 Ni 58.69')
