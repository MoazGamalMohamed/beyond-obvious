"""checks.py DATADIR OUT.json : the first loss of a network that gives ten equal probabilities (ln 10), training on a hundred pictures only, and the same with a mistake put into the backward pass"""
import json, sys
import numpy as np
from deep import Net, Step, train
from data import load
XT, yT, _, _, _, _ = load(sys.argv[1]); S = [784] + [100] * 10 + [10]; R = dict(ln10=float(np.log(10)), first={}); X, y = XT[:, :100], yT[:100]
for g in (.5, 1., 2.): R['first'][g] = [Net(S, s, g).slopes(XT[:, :2000], yT[:2000])[0] for s in range(5)]
class Wrong(Net):
    def slopes(self, X, y): L, G = super().slopes(X, y); G[3] = G[3] * 0 + self.D[3] @ np.roll(self.H[3], 1, 1).T; return L, G   # the outputs of the neighbour picture used in one layer
class Sign(Net):
    def slopes(self, X, y): L, G = super().slopes(X, y); G[-1] = -G[-1]; return L, G   # the last biases go up the gradient
for name, C in (('right', Net), ('wrong', Wrong), ('sign', Sign)): N = C(S, 0); T = train(N, Step(N.parameters(), eta=.05), X, y, 300); R[name] = T; print(name, [round(v, 4) for v in T[::50]], T[-1], N.error(X, y))
print(R['ln10'], R['first']); json.dump(R, open(sys.argv[2], 'w'))
