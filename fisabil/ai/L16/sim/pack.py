"""pack.py DATADIR RESULTS NETFOLDER OUT.json : what the drawings need, in one small file. A picture is [height, width, bytes in base64]; signed maps have their zero at byte 128."""
import base64, json, sys
import numpy as np
from data import load
from cnn import two_layers
from main import fetch, pictures
from order import pair
X, y = load(sys.argv[1])[4:]; X = pictures(X); J = lambda n: json.load(open(f'{sys.argv[2]}/{n}.json')); b64 = lambda a: [*a.shape, base64.b64encode(np.clip(a, 0, 255).round().astype(np.uint8).tobytes()).decode()]
ink = lambda a: b64(np.asarray(a, float) * 255)
def signed(a, top=None): a = np.asarray(a, float); return b64(128 + 127 * a / (top or np.abs(a).max()))
O, T = J('order'), J('tune'); R = {k: J(k) for k in ('plain', 'random', 'moved', 'again')}; q = np.random.default_rng(5); Z = pair(q); out = dict(order={k: O[k]['error'] for k in ('bag', 'layers')}, letters=[ink(Z[0]), ink(Z[1])], reach=O['reach'])
out['main'] = {k: dict(test=R[k]['test'], shift=R[k]['shift'], loss=R[k]['loss'][:60]) for k in R}; w = R['plain']['wrong']; out['wrong'] = [dict(p=ink(X[i, 0]), y=a, s=s) for i, a, s in w]; f = lambda k: [signed(v) for v in T[k]['filters']]; out['filters'] = f('plain'); out['lot'] = f('random'); out['curves'] = {k: T[k]['curves'] for k in ('plain', 'random')}; out['narrow'] = {k: T[k]['narrow'] for k in ('plain', 'random')}
N = fetch(two_layers(q), f'{sys.argv[3]}/plain.npz'); i = int(np.where(y == 3)[0][2]); x = X[i:i + 1]; out['three'] = ink(x[0, 0]); out['h1'] = [ink(m / max(m.max(), 1e-6)) for m in N.forward(x, 2)[0]]; out['h2'] = [ink(m / max(m.max(), 1e-6)) for m in N.forward(x, 5)[0]]
out['best'] = [dict(often=b['often'], digits=b['digits'], p=[ink(v) for v in b['patches']]) for b in T['best']]; out['pics'] = [ink(X[i, 0]) for i in q.choice(2000, 12, replace=False)]
XT, yT = load(sys.argv[1])[:2]; XT = pictures(XT); g = np.random.default_rng(0); first = [int(np.where(yT == c)[0][7]) for c in range(5)]; few = [int(i) for c in range(5, 10) for i in g.choice(np.where(yT == c)[0], 5, replace=False)]   # the 25 pictures of the first draw of transfer.py
W = J('reach'); out['weigh'] = dict(paths=W['paths'], measured=W['measured']); out['old'] = [ink(XT[i, 0]) for i in first]; out['few'] = [ink(XT[i, 0]) for i in few]; out['carry'] = {k: float(np.mean(v)) for k, v in J('transfer').items()}
json.dump(out, open(sys.argv[4], 'w'), separators=(',', ':')); print(len(json.dumps(out)), len(out['wrong']))
