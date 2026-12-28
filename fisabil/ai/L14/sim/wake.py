"""wake.py DATADIR OUT.json : one hidden layer of 128 rectifiers, most of them dead after steps that were too large. Does more training with a small learning rate make them active again? And with batch normalization? Then the ten-layer network with all the methods, on the test pictures"""
import copy, json, sys, time
import numpy as np
from deep import Net, Step, train
from data import load
XT, yT, XV, yV, X, y = load(sys.argv[1]); R = {}; t0 = time.time(); Z = XT[:, :5000]
def asleep(N): N.forward(Z); return int((N.H[1].max(1) == 0).sum())
A = []
for s in range(3):
    N = Net([784, 128, 10], s); train(N, Step(N.parameters(), eta=2.), XT, yT, 500, seed=s + 1); a, ea = asleep(N), N.error(XV, yV); M = copy.deepcopy(N); train(M, Step(M.parameters(), eta=.1), XT, yT, 1500, seed=s + 7)   # more training, small step
    U = Net([784, 128, 10], s, level=True); U.W = [w.copy() for w in N.W]; U.b[1] = N.b[1].copy(); st = Step(U.parameters(), eta=.1); U.slopes(XT[:, :1000], yT[:1000]); U.run = [[(U.W[0] @ Z).mean(1), (U.W[0] @ Z).var(1)]]; first = asleep(U); train(U, st, XT, yT, 1500, seed=s + 7)   # the same sleeping weights, levelled
    V = Net([784, 128, 10], s, level=True); train(V, Step(V.parameters(), eta=2.), XT, yT, 500, seed=s + 1); A.append([a, ea, asleep(M), M.error(XV, yV), first, asleep(U), U.error(XV, yV), asleep(V), V.error(XV, yV)]); print(A[-1], flush=True)
R['wake'] = A; R['names'] = 'dead after eta = 2, its error; after 1500 small steps, error; with batch normalization at once, after 1500 small steps, error; eta = 2 with batch normalization from the start, error'.split('; ')
n = 5000; N = Net([784] + [100] * 10 + [10], 0, level=True); train(N, Step(N.parameters(), 'adam', lambda t: .003 * min(1, t / 200) * (1 + np.cos(np.pi * t / n)) / 2), XT, yT, n); R['all'] = [N.error(XV, yV), N.error(X, y), sum(k.size for k in N.parameters())]; print(R['all'], time.time() - t0); json.dump(R, open(sys.argv[2], 'w'))
