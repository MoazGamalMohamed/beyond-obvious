"""replay.py MEASURED.json OUT.json: the experiment of 2025 played again. (1) The two numbers from its 50 counts. (2) Two thousand invented experiments, shot by shot with the same lengths, to see how far chance moves the result."""
import json, sys
import numpy as np
from scipy.optimize import minimize
R = np.random.default_rng(7); O = json.load(open(sys.argv[1]))['oxford']; l, k, n = np.array(O['gates']), np.array(O['errors']), O['shots']
def fit(k):
    def nll(t): q = .5 - (.5 - abs(t[0]) * 1e-3) * (1 - 2e-7 * t[1]) ** l; q = np.clip(q, 1e-12, 1); return -np.sum(k * np.log(q) + (n - k) * np.log(1 - q))
    s = minimize(nll, [1, 1.5], method='Nelder-Mead'); return abs(s.x[0]) * 1e-3, s.x[1] * 1e-7
a, e = fit(k); print('from the counts: reading %.2e, gate %.2e; by hand: %.2e' % (a, e, (k.sum() - 5 * n * a) / (n * l.sum())))
def play(a, e): last = R.geometric(e, n * 5).reshape(5, n) <= l[:, None]; read = R.random((5, n)) < a; return (last ^ read).sum(1)
F = np.array([fit(play(1.1e-3, 1.5e-7)) for _ in range(600)]); print('600 experiments: gate %.2e +- %.2e, reading %.2e +- %.2e' % (F[:, 1].mean(), F[:, 1].std(), F[:, 0].mean(), F[:, 0].std()))
json.dump(dict(reading=a, gate=e, hand=float((k.sum() - 5 * n * a) / (n * l.sum())), total=int(n * l.sum()), runs=F[:, 1].tolist(), mean=F[:, 1].mean(), dev=F[:, 1].std(), rmean=F[:, 0].mean(), rdev=F[:, 0].std()), open(sys.argv[2], 'w'))
