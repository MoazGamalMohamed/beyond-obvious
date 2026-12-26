"""check.py DATADIR OUT.json: the machine of tape.py against the two-sided checker of Lecture 4, against the line of Lecture 4 for a neuron, and (if it is installed) against PyTorch."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); from tape import T
out = {}
x, w, b, y = T(2.), T(3.), T(-1.), T(1.); a = x * w; s = a + b; d = s - y; L = d ** 2; L.backward()
out['hand'] = {k: [float(n.v), float(n.g)] for k, n in dict(x=x, w=w, b=b, y=y, a=a, s=s, d=d, L=L).items()}; print('by hand:', out['hand'])
u = T(3.); (u * u).backward(); v = T(5.); (v + v).backward(); print('u*u at 3:', u.g, ' v+v:', v.g)
r = np.random.default_rng(6); A, B, C, D = r.normal(size=(4, 5)), r.normal(size=(5, 3)), r.normal(size=(1, 3)), r.normal(size=(4, 1))
def f(P): a, b, c, d = P; h = (a @ b + c) ** 2 + 1.; return ((h ** -.5 * d - a @ b * .3) ** 3 / (d ** 2 + 2.)).sum()
P = [T(m) for m in (A, B, C, D)]; f(P).backward(); worst = 0
for k, m in enumerate((A, B, C, D)):
    for i in np.ndindex(m.shape):
        e = np.zeros_like(m); e[i] = 1e-5; q = lambda s: float(f([T(z + s * e if j == k else z) for j, z in enumerate((A, B, C, D))]).v); worst = max(worst, abs((q(1) - q(-1)) / 2e-5 - P[k].g[i]))
G = max(abs(p.g).max() for p in P); out['checker'] = [worst, float(G), A.size + B.size + C.size + D.size]; print('all shapes at once: %d derivatives, largest %.3g, largest difference from the checker %.1e' % (out['checker'][2], G, worst))
try:
    import torch; Q = [torch.tensor(m, requires_grad=True) for m in (A, B, C, D)]; f(Q).backward(); out['torch'] = max(float(abs(q.grad.numpy() - p.g).max()) for p, q in zip(P, Q)); print('largest difference from PyTorch %.1e' % out['torch'])
except ImportError: print('PyTorch is not installed: this comparison is skipped')
z = np.load(sys.argv[1] + '/train.npz'); k = (z['y'] == 2) | (z['y'] == 3); X = np.hstack([z['X'][k].reshape(-1, 784) / 255, np.ones((k.sum(), 1))]); t = np.where(z['y'][k] == 3, 1., -1.)[:, None]; N = len(X)
W = T(r.normal(size=(785, 1)) * .01); E = ((T(X, need=False) @ W - t) ** 2).sum() * (1 / N); E.backward(); hand = 2 / N * X.T @ (X @ W.v - t); out['neuron'] = [N, float(abs(W.g - hand).max()), float(abs(hand).max())]; print('neuron of Lecture 4, %d pictures: largest difference %.1e, largest derivative %.3g' % tuple(out['neuron']))
json.dump(out, open(sys.argv[2], 'w'))
