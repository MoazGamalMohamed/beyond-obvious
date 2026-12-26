"""memory.py DATADIR OUT.json : the ten neurons of Lecture 9 with few pictures. Labels as they are, and labels drawn by lot; then weight decay chosen with pictures set aside, and more pictures."""
import json, sys
import numpy as np
tr, te = [np.load(f'{sys.argv[1]}/{n}.npz') for n in ('train', 'test')]; X, y = tr['X'].reshape(-1, 784) / 255., tr['y'].astype(int); Z, t = te['X'].reshape(-1, 784) / 255., te['y'].astype(int); B = lambda A: np.c_[A, np.ones(len(A))]
rng = np.random.default_rng(0); order = rng.permutation(len(X)); Z = B(Z); R = {}
soft = lambda s: (lambda e: e / e.sum(1, keepdims=True))(np.exp(s - s.max(1, keepdims=True))); loss = lambda W, A, u: float(-np.log(soft(A @ W)[np.arange(len(u)), u] + 1e-300).mean()); right = lambda W, A, u: float(((A @ W).argmax(1) == u).mean())
def learn(A, u, steps, lam=0., eta=None, look=()):
    n = len(A); eta = eta or 2 / (np.linalg.eigvalsh(A @ A.T / n if n < 785 else A.T @ A / n)[-1] / 2 + 2 * lam) * .9; W = np.zeros((785, 10)); V = 0 * W; Y = np.eye(10)[u]; H = []
    for k in range(steps + 1):
        if k in look: H.append([k, loss(W, A, u), right(W, A, u), loss(W, Z, t), right(W, Z, t)])
        g = A.T @ (soft(A @ W) - Y) / n + 2 * lam * np.r_[W[:-1], 0 * W[-1:]]; V = .9 * V - .3 * eta * g; W = W + V
    return W, H
n = 500; A, u = B(X[order[:n]]), y[order[:n]]; w = rng.integers(0, 10, n); look = [0, 1, 3, 10, 30, 100, 300, 1000, 3000, 10000, 20000]; sv = np.linalg.svd(A, compute_uv=False); R['rank'] = int((sv > 1e-9 * sv[0]).sum()); R['n'] = n
for name, lab in (('true', u), ('lot', w)): W, H = learn(A, lab, look[-1], look=look); R[name] = H; R[name + '_size'] = float(np.linalg.norm(W[:-1])); print(name, R[name + '_size'], *H, sep='\n')
R['lot_labels'] = w[:12].tolist(); R['lot_true'] = u[:12].tolist(); R['lot_index'] = order[:12].tolist()
E = np.linalg.lstsq(A, np.eye(10)[w], rcond=None)[0]; R['exact'] = float(np.abs(A @ E - np.eye(10)[w]).max()); print('rank', R['rank'], 'largest miss of an exact solution', R['exact'])
val = order[1000:3000]; Av, uv = B(X[val]), y[val]; R['decay'] = []
for lam in (0, 1e-5, 1e-4, 1e-3, 3e-3, 1e-2, 3e-2, .1, .3, 1): W, _ = learn(A, u, 2000, lam); R['decay'].append([lam, loss(W, A, u), right(W, A, u), loss(W, Av, uv), right(W, Av, uv), loss(W, Z, t), right(W, Z, t), float(np.linalg.norm(W[:-1]))]); print(R['decay'][-1])
R['more'] = []
for m in (100, 300, 1000, 3000, 10000, 60000): W, _ = learn(B(X[order[:m]]), y[order[:m]], 1500 if m < 5000 else 600); R['more'].append([m, right(W, B(X[order[:m]]), y[order[:m]]), right(W, Z, t), loss(W, B(X[order[:m]]), y[order[:m]]), loss(W, Z, t)]); print(R['more'][-1])
json.dump(R, open(sys.argv[2], 'w'))
