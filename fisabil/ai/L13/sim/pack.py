"""pack.py DATADIR RESULTS NET.npz OUT.json : what the drawings need, in one small file. Pictures are 784 bytes in base64."""
import base64, json, sys
import numpy as np
from back import walk
from data import load
_, _, _, _, Z, t = load(sys.argv[1]); R, B, I, F, H_ = [json.load(open(f'{sys.argv[2]}/{n}.json')) for n in ('read', 'batch', 'inside', 'fool', 'trust')]; N = np.load(sys.argv[3]); W, b = [N['W0'], N['W1']], [N['b0'], N['b1']]; S, H = walk(W, b, Z); s = H[-1].argmax(0); h = H[1]
pic = lambda x: base64.b64encode((np.clip(x, 0, 1) * 255).round().astype(np.uint8).tobytes()).decode(); wt = lambda w: base64.b64encode((np.clip(w / np.abs(w).max(), -1, 1) * 127 + 128).round().astype(np.uint8).tobytes()).decode(); D = W[0] - N['start']; q = np.random.default_rng(5)
one = lambda d, n: [int(i) for i in np.where((t == d) & (s == d))[0][q.permutation(((t == d) & (s == d)).sum())[:n]]]
out = dict(passes=R['passes'], widths=R['widths'], moved=R['moved'], table=R['table'], seen=B['seen'], noise=B['noise'], cut=I['cut'], flat=I['flat'], small=F['small'], shift=F['shift'], refuse=F['refuse'], trust=H_, shake=B['shake'], mean24=[[round(v / max(I['mean'][k]), 3) for v in I['mean'][k]] for k in I['order'][:24]])
out['wall'] = [pic(Z[:, i]) for i in q.permutation(10000 - 1)[:60]]; out['zero'] = [pic(Z[:, i]) for i in one(0, 8)]; out['five'] = [pic(Z[:, i]) for i in one(5, 8)]; out['digits'] = [pic(Z[:, one(d, 1)[0]]) for d in range(10)]
bad = np.where(s != t)[0]; f = [i for i in bad if t[i] == 5 and s[i] == 0]; out['fz'] = [pic(Z[:, i]) for i in f[:8]]; out['tt'] = [pic(Z[:, i]) for i in [i for i in bad if t[i] == 3 and s[i] == 2][:8]]; k = [int(i) for i in bad[q.permutation(len(bad))[:24]]]; out['bad'] = [[pic(Z[:, i]), int(t[i]), int(s[i])] for i in k]
def neuron(k): m = [float(h[k][t == d].mean()) for d in range(10)]; return dict(k=int(k), ratio=round(float(np.abs(D[k]).max() / np.abs(W[0][k]).max()), 4), full=wt(W[0][k]), learnt=wt(D[k]), mean=[round(v / max(m), 3) for v in m], top=[pic(Z[:, i]) for i in np.argsort(-h[k])[:400:80]])
out['neurons'] = [neuron(k) for k in (99, 86, 79)]; out['crowd'] = [wt(D[k]) for k in I['order'][:40]]; print([(n['k'], n['mean']) for n in out['neurons']])
XT = load(sys.argv[1])[0]; out['empty'] = [int(i) for i in np.where(XT.max(1) == 0)[0]]; print(len(out['empty']))
A = []
for r in F['shown']: x = Z[:, r['i']]; g = np.array(r['sign'], float); lot = np.sign(q.normal(size=784)); A.append(dict(digit=r['digit'], says=r['says'], before=r['before'], after=r['after'], pic=pic(x), sign=wt(g), bad=pic(x + .1 * g), lot=pic(x + .1 * lot), lotsays=int(walk(W, b, np.clip(x + .1 * lot, 0, 1).astype(np.float32)[:, None])[1][-1].argmax()), badsays=int(walk(W, b, np.clip(x + .1 * g, 0, 1).astype(np.float32)[:, None])[1][-1].argmax())))
out['fool'] = A; print([(a['digit'], a['says'], a['badsays'], a['lotsays']) for a in A])
I28 = Z.reshape(28, 28, -1); sh = []
for d in range(10):
    for i in np.where((t == d) & (s == d))[0][:40]:
        m = np.roll(I28[:, :, i], (0, 4), (0, 1)).reshape(784, 1); u = int(walk(W, b, m)[1][-1].argmax())
        if u != d and np.roll(I28[:, :, i], 4, 1)[:, :4].max() == 0: sh.append([pic(Z[:, i]), d, u, pic(m[:, 0])]); break
out['slid'] = sh; no = q.uniform(size=(784, 3)); p = walk(W, b, no.astype(np.float32))[1][-1]; e = np.exp(p - p.max(0)); e /= e.sum(0); out['noisepics'] = [[pic(no[:, i]), int(e[:, i].argmax()), float(e[:, i].max())] for i in range(3)]; print([(a[1], a[2]) for a in sh], [x[1:] for x in out['noisepics']])
json.dump(out, open(sys.argv[4], 'w'), separators=(',', ':')); print(len(json.dumps(out)))
