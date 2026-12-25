"""film 17's data: title letters + the computed wave (2D) + the escape from the energy valley (1D) -> r19/letters2.json"""
import numpy as np, base64
exec(open('/tmp/w/sim/letters.py').read().split('O={}')[0]); O={}
C='Cairo%5Bslnt,wght%5D.ttf'
for k,t,h in (('title','كرة تعبر الجدار',3.),('kan2','كان مستحيلًا',3.),('imp','مستحيل',2.4)): O[k]=dump(norm(word(t,C,1000),h))
d=np.load('/tmp/w/t17/sim/tun2d.npz'); F=d['F']; q=127/abs(F).max(); a=np.stack([F.real,F.imag],-1); b=np.round(a*q).clip(-127,127).astype(np.int8)
O['tun']={'n':list(F.shape),'b':base64.b64encode(b.tobytes()).decode(),'T':float(d['T'])}
e=np.load('/tmp/w/t17/sim/tun1d.npz'); P=np.sqrt(e['F']); O['esc']={'n':list(P.shape),'x':[float(e['x'][0]),float(e['x'][-1])],'U':[round(float(v),4) for v in e['U']],'b':base64.b64encode(np.round(P/P.max()*255).astype(np.uint8).tobytes()).decode()}
json.dump(O,open('/tmp/w/r19/letters2.json','w')); print({k:len(v) for k,v in O.items()},O['tun']['n'],O['esc']['n'])
