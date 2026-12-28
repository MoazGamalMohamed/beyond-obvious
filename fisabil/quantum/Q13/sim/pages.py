# pages.py RESULTS OUT.json: the numbers that the pages of the film draw: the results of the three programs (liquid.py, looks.py, leftover.py) and one random balanced function of ten bits
import json, sys
import numpy as np
R, out = sys.argv[1:3]; L, K, G = (json.load(open(f'{R}/{n}.json')) for n in ('liquid', 'looks', 'leftover')); r = lambda v, k=4: [round(float(x), k) + 0. for x in v]
f = np.random.default_rng(13).permutation([0, 1] * 512); assert f.sum() == 512
top = max(np.max(np.abs(v)) for v in L['line'].values()); w = np.array(L['w']); keep = (np.abs(w) < 200).nonzero()[0]
path = {k: [[round(t * 1e3, 4), *r(v, 3)] for t, *v in P[::max(1, len(P) // 260)]] for k, P in L['path'].items()}
json.dump({'f': ''.join(map(str, f)), 'w': r(w[keep], 1), 'line': {k: r(np.array(v)[keep] / top, 3) for k, v in L['line'].items()}, 'end': {k: r(v, 3) for k, v in L['end'].items()}, 'path': path, 'quantum': [[n, *r(v, 4)] for n, *v in K['quantum']],
           'looks': [[n, round(m, 3), need] for n, m, _, need in K['looks']], 'wrong': K['wrong'], 'between': [r(v) for v in K['between']], 'left': [round(float(np.mean(G['constant left'])), 3), round(float(np.mean(G['constant clean'])), 3)],
           'dots': r(sorted(G['constant left']), 3)}, open(out, 'w'))
print(len(keep), {k: len(p) for k, p in path.items()}, np.mean(G['constant left']), [n[2] for n in K['looks']])
