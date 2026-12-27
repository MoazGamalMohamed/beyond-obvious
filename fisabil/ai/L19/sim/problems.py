"""problems.py OUT.json RESULTS_DIR : the numbers of the solved problems, computed without the formulas of the solutions where that is possible"""
import json, sys
import numpy as np
o = {}; r = np.random.default_rng(0); count = json.load(open(sys.argv[2] + '/count.json'))['sizes']['100000000']
t = 'باب دار باب بارد '; n = {}                                                          # 1 counting by hand, k = 1
for a, b in zip(t, t[1:]): n.setdefault(a, {}); n[a][b] = n[a].get(b, 0) + 1
q = lambda b, a: n.get(a, {}).get(b, 0) / sum(n[a].values()); o['1'] = dict(table=n, dar=q('د', ' ') * q('ا', 'د') * q('ر', 'ا') * q(' ', 'ر'), bar=q('ب', ' ') * q('ا', 'ب') * q('ر', 'ا') * q(' ', 'ر'), dab=[q('د', ' '), q('ا', 'د'), q('ب', 'ا'), q(' ', 'ب')])
vv, vc = 1104 / 8638, (8638 - 1104) / 11362; x = np.zeros(400_000, bool); u = r.random(len(x)); x[0] = True      # 2 Markov's chain run for 400 000 letters
for i in range(1, len(x)): x[i] = u[i] < (vv if x[i - 1] else vc)
c = [float(np.corrcoef(x[:-d], x[d:])[0, 1]) for d in (1, 2, 3)]; o['2'] = dict(vv=vv, vc=vc, part=float(x.mean()), formula=vc / (1 - vv + vc), corr=c, lam=vv - vc)
s = lambda q, p=.5: -p * np.log2(q) - (1 - p) * np.log2(1 - q); o['3'] = dict(honest=s(.5), sure=s(.9), very=s(.99), best=float(min(np.arange(.01, 1, .01), key=lambda q: s(q, .7))), h7=s(.7, .7), s9=s(.9, .7))
b = count[6]['bits']; o['4'] = dict(bits=b, doors=2 ** b, digits_all=100 * np.log10(38), digits_real=100 * b * np.log10(2))
R = {'ا': (.6, 1), 'ل': (.3, .6), 'م': (.1, .3), 'ر': (0, .1)}; lo, hi = 0., 1.                                 # 5 the ruler
for ch in 'مال': a, z = R[ch]; lo, hi = lo + (hi - lo) * a, lo + (hi - lo) * z
bits = next(m for m in range(1, 20) if np.ceil(lo * 2 ** m) < hi * 2 ** m); o['5'] = dict(lo=lo, hi=hi, width=hi - lo, surprise=-np.log2(hi - lo), fewest=bits, number=float(np.ceil(lo * 2 ** bits) / 2 ** bits))
o['6'] = dict(p=(3 + 2 * .1) / (4 + 2), unseen=(0 + 2 * .1) / 6)                                                # 6 four times met, two different signs, the sign itself three times or never, q_{k-1} = .1
o['7'] = dict(met=count[10]['pasts'], possible=38. ** 10, part=count[10]['pasts'] / 38. ** 10, once=count[10]['entries'] / count[10]['pasts'], times=1e8 / count[10]['pasts'], times4=1e8 / count[4]['pasts'])
json.dump(o, open(sys.argv[1], 'w'), ensure_ascii=False, default=float); print(json.dumps(o, ensure_ascii=False, indent=0, default=float))
