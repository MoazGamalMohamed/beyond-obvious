"""problems.py DIR VECTORS.npz OUT.json : the numbers of the solved problems, each made without the formula that the solution uses"""
import json, sys
import numpy as np
from ask import CAP, U, ix
R = {}; ln = np.log; sg = lambda x: 1 / (1 + np.exp(-x)); loss = lambda w, c, F: float(-ln(sg(w @ c)) - sum(ln(sg(-w @ f)) for f in F))
R['2'] = [float(ln((10 / 50) / .02)), float(ln((1 / 100) / .04))]
w, c, F = np.array([1., 0]), np.array([0., 1]), [np.array([1., 1])]; g = np.array([(loss(w + e, c, F) - loss(w - e, c, F)) / 2e-5 for e in np.eye(2) * 1e-5]); v = w - g; R['3'] = dict(slope=g.tolist(), before=[loss(w, c, F), float(w @ c), float(w @ F[0])], after=[loss(v, c, F), float(v @ c), float(v @ F[0])])
def best(N, E, k): x = np.linspace(-15, 15, 300001); return float(x[np.argmin(N * np.logaddexp(0, -x) + k * E * np.logaddexp(0, x))])   # search, no formula
R['4'] = {k: [best(30, 2, k), best(3, 2, k), best(30, 2, k) - best(3, 2, k)] for k in (1, 5, 20)}
R['5'] = np.linalg.eigvalsh([[-2., 1], [1, -2]]).tolist()
C, L = (np.array([ix[p[i]] for p in CAP]) for i in (0, 1)); S = U[C] - U[L]; P = len(CAP); hit = lambda v, no: int(np.argmax(np.where(np.isin(np.arange(len(U)), no), -9, U @ v))); R['8'] = {}
q = np.random.default_rng(0)
for m in (1, 2, 5, 10, 34):
    r = []
    for j in range(P):
        for _ in range(1 if m == 34 else 30): o = q.choice(np.delete(np.arange(P), j), m, replace=False); r.append(hit(U[L[j]] + S[o].mean(0), [L[j]]) == C[j])
    R['8'][m] = float(np.mean(r))
print(R); json.dump(R, open(sys.argv[3], 'w'))
