"""dice.py DATADIR OUT.json : descent with a slope measured on a few examples only.
1. one parameter, the mean of Hubble's 24 speeds: constant step -> the parameter keeps trembling with variance eta s^2 / (2 - eta); step 1/k -> exactly the running mean.
2. the neuron of Lecture 4 (12000 pictures of two digits, 785 parameters): all pictures at every step against 32 at a time, compared by the number of pictures looked at."""
import json, os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from hubble import v
D, OUT = sys.argv[1:3]; R = {}; rng = np.random.default_rng(4); m, s2 = v.mean(), v.var()
R['tremble'] = []
for eta in (.02, .1, .5):
    w = np.full(4000, m); K = int(12 / eta)
    for k in range(K): w = w - eta * (w - rng.choice(v, 4000))
    R['tremble'].append(dict(eta=eta, sd=float(w.std()), theory=float((eta * s2 / (2 - eta)) ** .5)))
x = rng.choice(v, 400); w = 0.; P = []
for k in range(1, 401): w -= (w - x[k - 1]) / k; P.append(w); assert abs(w - x[:k].mean()) < 1e-8
Q = [0.]
for k in range(400): Q.append(Q[-1] - .3 * (Q[-1] - x[k]))
R['walk'] = dict(mean=m, sd=s2 ** .5, cooled=np.round(P, 1).tolist(), constant=np.round(Q[1:], 1).tolist(), theory=float((.3 * s2 / 1.7) ** .5), measured=float(np.std(Q[40:])))
tr, te = [np.load(f'{D}/{n}.npz') for n in ('train', 'test')]
def two(t, a=2, b=3): y = t['y'].astype(int); k = (y == a) | (y == b); X = t['X'][k].reshape(-1, 784) / 255.; return np.c_[X, np.ones(len(X))], np.where(y[k] == b, 1., -1.)
X, y = two(tr); Z, t = two(te); N = len(y); H = 2 / N * X.T @ X; lam = np.linalg.eigvalsh(H); best = np.linalg.lstsq(X, y, rcond=None)[0]; L = lambda w: float(np.mean((X @ w - y) ** 2)); R['neuron'] = dict(N=N, tests=len(t), lam=float(lam[-1]), edge=float(2 / lam[-1]), Lbest=L(best))
g = lambda w, i: 2 / len(i) * X[i].T @ (X[i] @ w - y[i]); w0 = np.zeros(785); w = .01 * rng.standard_normal(785); one = np.stack([2 * X[i] * (X[i] @ w - y[i]) for i in range(N)]); full = g(w, np.arange(N)); R['neuron']['mean_of_single_slopes'] = float(abs(one.mean(0) - full).max())
R['neuron']['cos'] = {str(B): float(np.mean([(lambda q: q @ full / np.linalg.norm(q) / np.linalg.norm(full))(one[rng.choice(N, B)].mean(0)) for _ in range(300)])) for B in (1, 32, 1000)}
eta = 1 / lam[-1]; A = [[0, L(w0)]]; w = w0
for k in range(1, 21): w = w - eta * g(w, np.arange(N)); A.append([k, L(w)])
B = [[0, L(w0)]]; w = w0; eb = eta / 4; k = 0
for ep in range(3):
    o = rng.permutation(N)
    for a in range(0, N - 31, 32): w = w - eb * g(w, o[a:a + 32]); k += 1; (k % 25 == 0) and B.append([k * 32 / N, L(w)])
    if ep == 0: R['neuron']['one_look'] = dict(loss=L(w), right=float(np.mean(np.sign(Z @ w) == t)), steps=k)
w = w0 - eta * g(w0, np.arange(N)); R['neuron'].update(full=A, batch=B, eta=eta, eta_batch=eb, one_full=dict(loss=L(w), right=float(np.mean(np.sign(Z @ w) == t))))
json.dump(R, open(OUT, 'w')); print(json.dumps({**R, 'walk': {k: x for k, x in R['walk'].items() if not isinstance(x, list)}, 'neuron': {k: (x if k not in ('full', 'batch') else x[::max(1, len(x) // 6)]) for k, x in R['neuron'].items()}}, indent=1))
