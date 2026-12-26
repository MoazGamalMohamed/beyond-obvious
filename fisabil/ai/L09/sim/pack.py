"""pack.py DATADIR FLIGHTS.json LOSSES.json DIGITS.json OUT.json : what the pictures of Lecture 9 need, in one small file."""
import base64, json, sys
import numpy as np
F, L, D = [json.load(open(p)) for p in sys.argv[2:5]]; te = np.load(sys.argv[1] + '/test.npz'); pic = lambda i: base64.b64encode(te['X'][i].astype(np.uint8).tobytes()).decode(); r = lambda P, n=4: [round(a, n) for a in P]; one = lambda d: dict(p=pic(d['i']), y=d['y'], P=r(d['P'], 3))
rng = np.random.default_rng(0); no = rng.random(784)
out = dict(T=F['T'], y=F['y'], line=F['line'], w=F['newton']['w'], b=F['newton']['b'], mean=F['descent']['mean'], sd=F['descent']['sd'], path=[r(p) for p in F['descent']['path'][:101]], J=r(F['descent']['J'][:101]), band=F['band'], curves=L['curves'], stuck={k: dict(log=v['log'], square=v['square']) for k, v in L['stuck'].items()},
           bells=dict(x=L['bells']['x'], share=L['bells']['share'], w=L['bells']['w'], b=L['bells']['b']), sure=[one(d) for d in D['sure_ones']], doubt=[one(d) for d in D['doubt'][:12]], wrong=[one(d) for d in D['surely_wrong'][:4]], cal=[r(c) for c in D['cal']], learn=[r(h) for h in D['learn']],
           noise=[base64.b64encode((255 * rng.random(784)).astype(np.uint8).tobytes()).decode() for _ in range(3)])
W = np.load(sys.argv[4].replace('.json', '_W.npy')); P = []
for s in out['noise']: x = np.r_[np.frombuffer(base64.b64decode(s), np.uint8) / 255., 1]; z = x @ W; e = np.exp(z - z.max()); P.append(r((e / e.sum()).tolist(), 3))
out['noiseP'] = P; json.dump(out, open(sys.argv[5], 'w'), separators=(',', ':')); print(P)
