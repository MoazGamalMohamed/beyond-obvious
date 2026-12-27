"""losses.py OUT.json : which loss tells the truth, and which one can still learn when it is surely wrong.
1. a coin with 7 heads of 10: the mean loss as a function of the declared p, for -log, the square and the plain distance.  2. one parameter b, the answer is yes, the start is b = -6: steps until p > .9.
3. the shape of the two losses over one parameter: curvature by finite differences.  4. two bell curves of one width: the share of each class, counted in 4 million throws, against the logistic curve."""
import json, sys
import numpy as np
sig = lambda s: 1 / (1 + np.exp(-s)); R = {}; p = np.linspace(.001, .999, 999); q = .7
C = dict(log=-(q * np.log(p) + (1 - q) * np.log(1 - p)), square=q * (1 - p) ** 2 + (1 - q) * p ** 2, distance=q * (1 - p) + (1 - q) * p)
R['best'] = {k: float(p[np.argmin(v)]) for k, v in C.items()}; R['curves'] = {k: np.round(np.interp(np.linspace(.02, .98, 97), p, v), 4).tolist() for k, v in C.items()}
R['coin'] = dict(like7=float(.7 ** 7 * .3 ** 3), like5=float(.5 ** 10), like9=float(.9 ** 7 * .1 ** 3))
R['price'] = {str(a): dict(log=float(-np.log(a)), square=float((1 - a) ** 2)) for a in (.99, .9, .5, .1, .01, .001)}
R['stuck'] = {}
for s0 in (-2., -4., -6., -8.):
    r = {}
    for k, g in dict(log=lambda p: p - 1, square=lambda p: 2 * (p - 1) * p * (1 - p)).items():
        b = s0; n = 0; path = [float(sig(b))]
        while sig(b) < .9 and n < 10 ** 6: b -= g(sig(b)); n += 1; path.append(float(sig(b)))
        r[k] = n; r[k + '_path'] = path[:301]; r[k + '_slope'] = float(g(sig(s0)))
    R['stuck'][str(s0)] = r
s = np.linspace(-6, 6, 1201); h = s[1] - s[0]; c2 = lambda f: np.diff(f, 2) / h ** 2; R['curvature'] = dict(log=[float(c2(-np.log(sig(s))).min()), float(c2(-np.log(sig(s))).max())], square=[float(c2((1 - sig(s)) ** 2).min()), float(c2((1 - sig(s)) ** 2).max())])
g1 = (sig(s + 1e-5) - sig(s - 1e-5)) / 2e-5; R['slope_check'] = float(abs(g1 - sig(s) * (1 - sig(s))).max())
rng = np.random.default_rng(2); m0, m1, sd = 0., 2., 1.; n0, n1 = 3_000_000, 1_000_000; e = np.linspace(-3, 5, 41); a = np.histogram(rng.normal(m0, sd, n0), e)[0]; b = np.histogram(rng.normal(m1, sd, n1), e)[0]; x = (e[1:] + e[:-1]) / 2; k = (a + b) > 2000
th = sig((m1 - m0) / sd ** 2 * x - (m1 ** 2 - m0 ** 2) / 2 / sd ** 2 + np.log(n1 / n0)); R['bells'] = dict(x=np.round(x[k], 2).tolist(), share=np.round((b / (a + b))[k], 4).tolist(), theory=np.round(th[k], 4).tolist(), worst=float(abs(b / (a + b) - th)[k].max()), w=(m1 - m0) / sd ** 2, b=float(-(m1 ** 2 - m0 ** 2) / 2 / sd ** 2 + np.log(n1 / n0)))
json.dump(R, open(sys.argv[1], 'w')); print(json.dumps({k: (v if k not in ('curves',) else '') for k, v in R.items() if k != 'stuck'}, indent=0)[:3000]); print({k: {a: b for a, b in v.items() if 'path' not in a} for k, v in R['stuck'].items()})
