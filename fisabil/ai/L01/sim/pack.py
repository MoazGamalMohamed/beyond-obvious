"""pack.py SIMDIR OUT.json : everything the pictures of the lecture need, in one small file."""
import json, sys, numpy as np

S = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); L, C, H, F, T = S('leftright'), S('converge'), S('hand'), S('forever'), S('letters6'); r = L['run']; sq = []
for X in np.array(r['sq']): j, i = np.argwhere(X)[0]; sq.append([int(i), int(j), int(X[j].sum())])                      # left edge, upper edge, side
W = np.array(r['W'][-1]); bad = [i for i, v in enumerate(r['ok']) if not v]; Q = sum(r['y'][i] * np.array(r['sq'][i]) for i in bad); assert (W == Q).all() and r['b'] == sum(r['y'][i] for i in bad)      # the weights are the sum of the mistakes
V, AB, K = np.array(T['V']), T['AB'], T['K']; te = V[AB.index('ة')]; A = C['all']
out = dict(sq=sq, sy=r['y'], ok=r['ok'], bad=bad, W=W.astype(int).tolist(), new=r['new'], direct=L['direct'], random=L['random'], forever=[len(m) for m in F['mistakes']], last=[m[-1] for m in F['mistakes']], bound=F['bound'],
           X=C['X'], y=C['y'], u=C['u'], g=C['g'], R=C['R'], M=C['M'], H=[[h[0], round(h[1], 4), round(h[2], 4), h[3], *[round(v, 4) for v in h[4:7]], h[7]] for h in C['H']], all=[[round(a, 5), round(b, 4), int(m), round(q, 2)] for a, b, m, q in A], hand=H['H'], lamp=H['lamp'][:12],
           AB=AB, te=[[float(v) for v in te[k * len(AB):(k + 1) * len(AB)]] for k in range(K)], base=T['base'], pair=T['pair'], acc=T['log'][-1][3])
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, separators=(',', ':')); print({k: (len(v) if hasattr(v, '__len__') else v) for k, v in out.items()})
