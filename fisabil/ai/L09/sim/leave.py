"""leave.py [OUT]: problems 2, 3 and 8 of the notes by machine: leave one flight out, the medical test, the descent by hand."""
import json, os, sys
import numpy as np
F = np.array([53, 57, 58, 63, 66, 67, 67, 67, 68, 69, 70, 70, 70, 70, 72, 73, 75, 75, 76, 76, 78, 79, 81.]); Y = np.isin(np.arange(23), (0, 1, 2, 3, 12, 13, 17)).astype(float)
T = (F - 32) / 1.8; sig = lambda s: 1 / (1 + np.exp(-s))


def fit(t, y):                       # Newton's method for the smallest cross entropy
    X = np.stack([t - 20, np.ones_like(t)], 1); a = np.zeros(2)
    for _ in range(40): p = sig(X @ a); a -= np.linalg.solve((X.T * (p * (1 - p))) @ X, X.T @ (p - y))
    return a[0], a[1] - 20 * a[0]


rows = []
for i in range(-1, 23):
    k = np.arange(23) != i; w, b = fit(T[k], Y[k]); rows.append(dict(out='none' if i < 0 else '%dF %s' % (F[i], 'damage' if Y[i] else 'none'), w=w, half=-b / w, cold=sig(b + w * (31 - 32) / 1.8)))
    print('%-10s w %.3f  half at %.2f C  p(31 F) %.5f' % (rows[-1]['out'], w, -b / w, rows[-1]['cold']))
r = 1 / 99; test = []
for _ in range(2): r *= .90 / .09; test.append(r / (1 + r))
print('medical test, one and two positives:', np.round(test, 3))
w = 0.; hand = []
for _ in range(3): hand.append([w, float(np.log1p(np.exp(w)))]); w -= .5 * ((sig(-w) - 1) * -1 + sig(w))
print('by hand (w, loss):', np.round(hand, 3).tolist())
if len(sys.argv) > 1: json.dump(dict(flights=rows, test=test, hand=hand), open(sys.argv[1], 'w'))
