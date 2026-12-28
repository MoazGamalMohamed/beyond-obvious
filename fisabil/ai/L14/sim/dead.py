"""dead.py DATADIR OUT.json : dead rectifiers (output 0 for every picture) against the learning rate (one hidden layer of 128, and ten of 100); full learning rate from the first step against a learning rate that grows slowly at the start; large, small and decreasing learning rate compared on the validation set"""
import json, sys, time
import numpy as np
from deep import Net, Step, train
from data import load
XT, yT, XV, yV, _, _ = load(sys.argv[1]); R = dict(asleep=[], cool={}); t0 = time.time(); Z = XT[:, :5000]
def asleep(N): N.forward(Z); return float(np.mean(np.concatenate([(h.max(1) == 0) for h in N.H[1:-1]])))
for e in (.03, .1, .3, .6, 1., 1.5, 2.):
    A = []
    for s in range(3): N = Net([784, 128, 10], s); train(N, Step(N.parameters(), eta=e), XT, yT, 500, seed=s + 1); A.append([asleep(N), N.error(XV, yV)])
    R['asleep'].append([e, *np.mean(A, 0).tolist()]); print(R['asleep'][-1], flush=True)
n = 5000
for name, f in dict(hot=lambda t: .5, cold=lambda t: .05, cooled=lambda t: .5 * (1 + np.cos(np.pi * t / n)) / 2).items():
    E, L = [], []
    for s in range(3):
        N = Net([784, 128, 10], s); H = []; train(N, Step(N.parameters(), eta=f), XT, yT, n, seed=s + 1, see=lambda t, N: H.append(N.error(XV, yV)) if t % 250 == 0 else None); E.append(H)
    R['cool'][name] = np.mean(E, 0).tolist(); print(name, R['cool'][name][-1], R['cool'][name][::4], round(time.time() - t0), flush=True)
json.dump(R, open(sys.argv[2], 'w'))
