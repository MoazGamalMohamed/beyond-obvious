"""descent.py OUT.json : gradient descent on Hubble's table (Lecture 7) in different units, with and without the heavy ball.
The predictions come from the curvature matrix H (its two eigenvalues); the runs know nothing about H, they only follow the slope."""
import json, os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from hubble import r, v
n = len(r); LY = 3.2616                                                   # one megaparsec = 3.2616 million light years
def setup(x): X = np.c_[x, np.ones(n)]; H = 2 / n * X.T @ X; return X, H, np.linalg.solve(H, 2 / n * X.T @ v)
def loss(X, t): return float(np.mean((X @ t - v) ** 2))
def run(X, eta, beta=0., steps=100000, tol=1e-6, keep=0, start=(0., 0.)):  # until the distance above the bottom is tol of the first one
    H, best = 2 / n * X.T @ X, np.linalg.solve(X.T @ X, X.T @ v); L0 = loss(X, best); t = np.array(start); u = np.zeros(2); first = loss(X, t) - L0; path = [t.tolist()]; H_ = []
    for k in range(1, steps + 1):
        u = beta * u - eta * 2 / n * X.T @ (X @ t - v); t = t + u; ex = loss(X, t) - L0
        if k <= keep: path.append(t.tolist()); H_.append(ex / first)
        if ex < tol * first and k >= keep: return k, path, H_
        if ex > 1e12 * first and k >= keep: return -k, path, H_
    return None, path, H_
R = {}
UN = dict(Mpc=r, Mly=r * LY, centred=r - r.mean(), standard=(r - r.mean()) / r.std())
for name, x in UN.items():
    X, H, best = setup(x); lam, Q = np.linalg.eigh(H); k = lam[1] / lam[0]; best_eta = 2 / (lam[0] + lam[1]); b = ((k ** .5 - 1) / (k ** .5 + 1)) ** 2; be = 4 / (lam[0] ** .5 + lam[1] ** .5) ** 2
    s = run(X, best_eta)[0]; h = run(X, be, b)[0]
    R[name] = dict(H=H.tolist(), lam=lam.tolist(), Q=Q.tolist(), best=best.tolist(), kappa=k, edge=2 / lam[1], eta_best=best_eta, factor=(k - 1) / (k + 1), steps=s, beta=b, eta_ball=be, steps_ball=h, L=loss(X, best))
X, H, best = setup(r); E = R['Mpc']['edge']
R['near_edge'] = {str(f): run(X, E * f, keep=60)[0] for f in (.5, .9, .99, 1.01, 1.1)}
for a in (.05, .49, .50, .70): s, p, h = run(X, a, keep=60, steps=20000); R[f'eta_{a}'] = dict(steps=s, path=p, excess=h)
# the largest error direction must grow or shrink by the factor |1 - eta lambda| each step: read off from the run at 0.70
p = np.array(R['eta_0.7']['path']) - best; q = p @ np.linalg.eigh(H)[1]; R['measured_factor_0.70'] = dict(stiff=float(q[10, 1] / q[9, 1]), predicted=1 - .70 * R['Mpc']['lam'][1], soft=float(q[5, 0] / q[4, 0]), predicted_soft=1 - .70 * R['Mpc']['lam'][0])
Xs, Hs, bs = setup(UN['standard']); s, p, h = run(Xs, .5, keep=2); R['one_step'] = dict(steps=s, after=p[1], best=bs.tolist())
R['arrive'] = {str(a): run(X, a)[0] for a in (.05, .3, .49, .50)}                            # number of steps; negative = left the map
# one valley, one parameter: L = w^2 (curvature 2), start at 1
R['one_parameter'] = {str(e): [(1 - 2 * e) ** k for k in range(9)] for e in (.1, .5, .9, 1., 1.05)}
# the ball against the plain step: steps grow as kappa and as its square root
K = np.array([10, 30, 100, 300, 1000, 3000.]); G = []
for k in K:
    lam = np.array([1 / k, 1.]); et = 2 / (1 + 1 / k); b = ((k ** .5 - 1) / (k ** .5 + 1)) ** 2; eb = 4 / (1 + k ** -.5) ** 2; out = []
    for eta, be in ((et, 0.), (eb, b)):
        t = np.ones(2); u = np.zeros(2); s = 0
        while np.abs(t).max() > 1e-3: u = be * u - eta * lam * t; t = t + u; s += 1
        out.append(s)
    G.append([float(k)] + out)
R['ball'] = G; R['ball_slopes'] = [float(np.polyfit(np.log([g[0] for g in G[1:]]), np.log([g[i] for g in G[1:]]), 1)[0]) for i in (1, 2)]
json.dump(R, open(sys.argv[1], 'w')); print(json.dumps({k: x for k, x in R.items() if not k.startswith('eta_')}, indent=1)); print({k: R[k]['steps'] for k in R if k.startswith('eta_')})
