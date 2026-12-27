"""pack.py DATADIR RESULTS OUT.json : what the drawings need, in one small file. Pictures are 784 bytes in base64."""
import base64, json, sys
import numpy as np
from deep import Net, Step, train
from data import load
XT, yT, _, _, Z, t = load(sys.argv[1]); J = lambda n: json.load(open(f'{sys.argv[2]}/{n}.json')); q = np.random.default_rng(5); pic = lambda x: base64.b64encode((np.clip(x, 0, 1) * 255).round().astype(np.uint8).tobytes()).decode(); r3 = lambda v: [round(float(u), 4) for u in v]
S, C, K, A, D, W, H = [J(n) for n in ('starts', 'chain', 'canyon', 'adam', 'dead', 'wake', 'checks')]
out = dict(curve={k: r3([v for v in S['curve'][k] if v == v]) for k in S['curve']}, scan=[[g, *r3(e)] for g, *e in S['scan']], scanlevel=[[g, *r3(e)] for g, *e in S['scanlevel']], chain={k: dict(f=v['forward'], b=v['backward']) for k, v in C['chain'].items()}, adam=A['scan'], units=A['units'], asleep=D['asleep'], cool=D['cool'], wake=W['wake'], all=W['all'], first=H['first'], pics=[pic(Z[:, i]) for i in q.permutation(9999)[:24]])
# a rectifier that fell asleep: its sums on 60 pictures, then with their mean taken away and their spread made 1
N = Net([784, 128, 10], 0); train(N, Step(N.parameters(), eta=2.), XT, yT, 500, seed=1); s = N.W[0] @ XT[:, :5000] + N.b[0][:, None]; k = int(np.where(s.max(1) < 0)[0][3]); u = s[k, :60]; z = (s[k] - s[k].mean()) / s[k].std(); out['sleeper'] = dict(before=r3(u), after=r3(z[:60]), n=int((s.max(1) <= 0).sum()), bias=float(N.b[0][k])); print(out['sleeper']['n'], u.max(), u.min(), z.max(), z.min(), N.b[0][k])
# two slopes, one that keeps its direction and one that trembles, and what Adam makes of them
out['two'] = {}
for name, g in (('steady', 1 + .25 * q.normal(size=120)), ('shaky', 1.2 * q.normal(size=120))):
    m = v = 0; T = []
    for i, x in enumerate(g): m = .9 * m + .1 * x; v = .999 * v + .001 * x * x; T.append(m / (1 - .9 ** (i + 1)) / np.sqrt(v / (1 - .999 ** (i + 1))))
    out['two'][name] = dict(g=r3(g), r=r3(T)); print(name, np.mean(T[30:]), np.abs(T[30:]).mean())
json.dump(out, open(sys.argv[3], 'w'), separators=(',', ':')); print(len(json.dumps(out)), {k: v[-1] for k, v in out['curve'].items()}, len(out['curve']['2.0']))
