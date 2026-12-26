"""fade.py OUT.json : what is left of the message on its way back through ten hidden layers of 100 neurons: sigmoid against rectifier (mean size of delta per layer, 200 random networks)."""
import json, sys
import numpy as np
from back import start, slopes
R = {}; q = np.random.default_rng(5)
for bend, sc in (('sigmoid', .1), ('relu', None)):
    A = []
    for s in range(200): W, b = start([100] * 11 + [1], s, np.float64, sc); X = q.normal(size=(100, 20)); D = slopes(W, b, X, np.zeros((1, 20)), bend, 'square', True)[2]; A.append([np.sqrt((d ** 2).sum(0)).mean() for d in D]); A[-1] = [a / A[-1][-1] for a in A[-1]]
    R[bend] = np.exp(np.log(np.array(A)).mean(0)).tolist(); print(bend, ['%.2e' % v for v in R[bend]], flush=True)
json.dump(R, open(sys.argv[1], 'w'))
