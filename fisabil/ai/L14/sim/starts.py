"""starts.py DATADIR OUT.json : ten hidden layers of 100 on the digits: one number of the start, from too small to too large; then the same with every batch levelled"""
import json, sys, time
import numpy as np
from deep import Net, Step, train
from data import load
XT, yT, XV, yV, _, _ = load(sys.argv[1]); S = [784] + [100] * 10 + [10]; R = dict(curve={}, scan=[], scanlevel=[]); t0 = time.time()
for g in (.5, 1., 2.): N = Net(S, 0, g); T = train(N, Step(N.parameters(), eta=.05), XT, yT, 500); R['curve'][g] = T; print(g, T[0], T[-1], len(T), N.error(XV, yV), time.time() - t0, flush=True)
for level, name in ((False, 'scan'), (True, 'scanlevel')):
    for g in (.3, .5, .7, .85, 1., 1.2, 1.5, 2., 3.):
        E = []
        for s in range(3): N = Net(S, s, g, level); train(N, Step(N.parameters(), eta=.05), XT, yT, 500, seed=s + 1); e = N.error(XV, yV); E.append(e)
        R[name].append([g, *E]); print(name, R[name][-1], round(time.time() - t0), flush=True)
json.dump(R, open(sys.argv[2], 'w'))
