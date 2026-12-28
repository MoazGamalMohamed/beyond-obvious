"""smooth.py DATADIR OUT.json : one step against the gradient with a learning rate eta from 0 to 0.8. Does the loss still decrease? Ten hidden layers of 100, with and without batch normalization,
three first weights, five moments of the training. The loss is measured on the same 1000 training pictures that gave the gradient.
Also, every 10 steps: the 15th, 50th and 85th percentile of what enters the rectifiers of five neurons in the last hidden layer, as in Figure 1 of Ioffe and Szegedy (2015)."""
import os
for k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(k, '1')
import copy, json, sys
from multiprocessing import Pool
import numpy as np
from deep import Net, Step, train
from data import load
ETA = [0, .0125, .025, .05, .075, .1, .15, .2, .3, .4, .6, .8]; WHEN = (100, 200, 300, 400, 500)


def loss(net, X, y): s = net.forward(X, True); t = s - s.max(0); return float((np.log(np.exp(t).sum(0)) - t[y, np.arange(len(y))]).mean())


def run(job):
    level, seed = job; XT, yT, _, _, _, _ = load(sys.argv[1]); q = np.random.default_rng(100 + seed); N = Net([784] + [100] * 10 + [10], seed, 1., level); R, band = [], []; Z = XT[:, :1000]

    def see(t, net):
        if t % 10 == 0 and seed == 0: M = copy.deepcopy(net); M.forward(Z, True); S = M.memo[9][0]; band.append([t, *np.percentile(S[:5], (15, 50, 85), axis=1).T.tolist()])
        if t not in WHEN: return
        j = q.integers(0, XT.shape[1], 1000); X, y = XT[:, j], yT[j]; M = copy.deepcopy(net); _, G = M.slopes(X, y); G = [g.copy() for g in G]; P = [p.copy() for p in M.parameters()]; L = []
        for e in ETA:
            for p, p0, g in zip(M.parameters(), P, G): p[...] = p0 - np.float32(e) * g
            L.append(loss(M, X, y))
        R.append([seed, t, L])
    train(N, Step(N.parameters(), eta=.05), XT, yT, 500, seed=seed + 1, see=see); return level, R, band


if __name__ == '__main__':
    out = dict(eta=ETA, plain=[], level=[], band={})
    with Pool(3) as p:
        for level, R, b in p.imap_unordered(run, [(v, s) for s in range(3) for v in (False, True)]):
            k = 'level' if level else 'plain'; out[k] += R
            if b: out['band'][k] = b
    for k in ('plain', 'level'):
        A = np.array([r[2] for r in sorted(out[k])]); r = A / A[:, :1]; print(k, 'loss after the step / loss before, median', np.round(np.median(r, 0), 3).tolist(), 'still smaller at eta = .8 in', int((r[:, -1] < 1).sum()), 'of', len(r), '; best eta', [ETA[i] for i in A.argmin(1)])
        out[k] = sorted(out[k])
    json.dump(out, open(sys.argv[2], 'w'))
