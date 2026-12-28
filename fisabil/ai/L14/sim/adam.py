"""adam.py DATADIR OUT.json : (1) error after 500 steps against the learning rate, for plain descent, momentum and Adam, on the ten-layer network with sigma^2 = 2/n; (2) the same loss written in other units (times 100): which method depends on the units; (3) the size of one step"""
import json, sys, time
import numpy as np
from deep import Net, Step, train
from data import load
XT, yT, XV, yV, _, _ = load(sys.argv[1]); S = [784] + [100] * 10 + [10]; R = dict(scan={}, units={}); t0 = time.time()
GRID = dict(sgd=(.001, .003, .01, .03, .1, .3, 1.), momentum=(.0003, .001, .003, .01, .03, .1), adam=(.00003, .0001, .0003, .001, .003, .01, .03))
for how, etas in GRID.items():
    R['scan'][how] = []
    for e in etas: E = [(lambda N: (train(N, Step(N.parameters(), how, e), XT, yT, 500, seed=s + 1), N.error(XV, yV))[1])(Net(S, s)) for s in range(2)]; R['scan'][how].append([e, *E])
    print(how, R['scan'][how], round(time.time() - t0), flush=True)


class Units(Net):
    def slopes(self, X, y): L, G = super().slopes(X, y); return L, [self.c * g for g in G]


for how, e in (('sgd', .05), ('adam', .001)):
    for c in (.01, 1., 100.): N = Units(S, 0); N.c = np.float32(c); T = train(N, Step(N.parameters(), how, e), XT, yT, 300); R['units'][f'{how} {c:g}'] = N.error(XV, yV)
print(R['units'], round(time.time() - t0), flush=True); json.dump(R, open(sys.argv[2], 'w'))
