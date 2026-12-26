"""problems.py READ.json BATCH.json OUT.json : the numbers of problems 1, 2, 3, 4, 6 and 7 of the notes"""
import itertools, json, sys
import numpy as np
R, Q = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); P = {}
v = np.array([1., 2., 6.]); m = [np.mean(c) for c in itertools.combinations(v, 2)]; P['1'] = dict(means=m, mean=float(np.mean(m)), var=float(np.var(m)), formula=float(v.var() / 2 * (3 - 2) / (3 - 1)))
r = np.exp(np.mean([np.log(n * np.sqrt(B)) for B, n in Q['noise']])); P['2'] = dict(ratio=float(r), B_for_tenth=float((r / .1) ** 2))
w2 = lambda eta, B, h=1, s=1: eta * s * s / (B * h * (2 - eta * h)); P['3'] = dict(w2=w2(.1, 10), rms=w2(.1, 10) ** .5, quarter=w2(.025, 10) ** .5, four=w2(.1, 40) ** .5)
v, t = min(p[2] for p in R['passes']), Q.get('test', .0188019); s = lambda e: float(np.sqrt(e * (1 - e) / 10000)); P['4'] = dict(val=v, sval=s(v), test=t, stest=s(t), gap=(t - v) / np.hypot(s(v), s(t)))
w, x = np.array([1., -2, 3, -1]), np.array([.5, .5, .2, .4]); e = .1; lots = np.array([w @ (x + e * np.array(u)) for u in itertools.product((-1, 1), repeat=4)]); P['6'] = dict(s=float(w @ x), worst=float(w @ (x + e * np.sign(w))), rms=float(lots.std()), sum=float(e * abs(w).sum()), turned=float((lots > 1e-9).mean()))
f = lambda s: (np.exp(np.array(s) - max(s)) / np.exp(np.array(s) - max(s)).sum()).tolist(); P['7'] = [f([10, 3, 1]), f([-2, -9, -11]), f([20, 6, 2])]; print(json.dumps(P, indent=1)); json.dump(P, open(sys.argv[3], 'w'))
