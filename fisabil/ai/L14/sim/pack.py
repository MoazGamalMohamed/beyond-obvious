"""pack.py DATADIR RESULTS OUT.json : what the drawings need, in one small file. Pictures are 784 bytes in base64."""
import base64, json, sys
import numpy as np
from deep import Net, Step, train
from data import load
XT, yT, _, _, Z, t = load(sys.argv[1]); J = lambda n: json.load(open(f'{sys.argv[2]}/{n}.json')); q = np.random.default_rng(5); pic = lambda x: base64.b64encode((np.clip(x, 0, 1) * 255).round().astype(np.uint8).tobytes()).decode(); r3 = lambda v: [round(float(u), 4) for u in v]
S, C, K, A, D, W, H = [J(n) for n in ('starts', 'chain', 'canyon', 'adam', 'dead', 'wake', 'checks')]
out = dict(curve={k: r3([v for v in S['curve'][k] if v == v]) for k in S['curve']}, over=S['over'], scan=[[g, *r3(e)] for g, *e in S['scan']], scanlevel=[[g, *r3(e)] for g, *e in S['scanlevel']], chain={k: dict(f=v['forward'], b=v['backward']) for k, v in C['chain'].items()}, adam=A['scan'], units=A['units'], asleep=D['asleep'], cool=D['cool'], wake=W['wake'], all=W['all'], first=H['first'], learn100=r3(H['right']), smooth=J('smooth'), pics=[pic(Z[:, i]) for i in q.permutation(9999)[:24]])
# a dead rectifier: its sums on 60 pictures, then minus their mean, divided by their standard deviation
T = []; see = lambda t, n: T.append(n.W[0] @ XT[:, :5000] + n.b[0][:, None]) if t <= 60 else None
N = Net([784, 128, 10], 0); train(N, Step(N.parameters(), eta=2.), XT, yT, 500, seed=1, see=see); s = N.W[0] @ XT[:, :5000] + N.b[0][:, None]; death = lambda k: next((i for i in range(1, 60) if all(S[k].max() < 0 for S in T[i:])), 0)   # T[i] = the sums after step i + 1
# the example: a neuron with positive sums for most pictures before one step, negative sums for all of them after it, and no change of its weights in the steps that follow
k, d = next((int(k), death(k)) for k in np.where(s.max(1) < 0)[0] if death(k) and (T[death(k) - 1][k] > 0).mean() > .5 and (T[death(k)][k] == s[k]).all()); u = s[k, :60]
z = (s[k] - s[k].mean()) / s[k].std(); out['sleeper'] = dict(step=d + 1, prior=r3(T[d - 1][k, :60]), prior_positive=float((T[d - 1][k] > 0).mean()), change=float(np.abs(s[k] - T[d][k]).max()), before=r3(u), after=r3(z[:60]), n=int((s.max(1) <= 0).sum()), bias=float(N.b[0][k])); print({a: out['sleeper'][a] for a in ('step', 'prior_positive', 'change')}, out['sleeper']['n'], u.max(), u.min(), z.max(), z.min(), N.b[0][k])
# two derivatives, one that keeps its sign and one that is mostly noise, and the steps of Adam
out['two'] = {}
for name, g in (('steady', 1 + .25 * q.normal(size=120)), ('shaky', 1.2 * q.normal(size=120))):
    m = v = 0; T = []
    for i, x in enumerate(g): m = .9 * m + .1 * x; v = .999 * v + .001 * x * x; T.append(m / (1 - .9 ** (i + 1)) / np.sqrt(v / (1 - .999 ** (i + 1))))
    out['two'][name] = dict(g=r3(g), r=r3(T)); print(name, np.mean(T[30:]), np.abs(T[30:]).mean())
json.dump(out, open(sys.argv[3], 'w'), separators=(',', ':')); print(len(json.dumps(out)), {k: v[-1] for k, v in out['curve'].items()}, len(out['curve']['2.0']))
