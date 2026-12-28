"""levels.py OUT.json [SAMPLES] : how near do two neighbouring levels come?

1. Measured: 24 heavy and middle-weight nuclei (resonances.json). In every nucleus the distances between neighbours are divided by their mean.
2. Computed: random hermitian matrices that know nothing but their symmetry: real symmetric (film run backwards, T^2 = +1), complex (no symmetry), quaternion (T^2 = -1, every level twice).
   The levels of the middle are measured in units of their local mean distance (semicircle law).
3. Compared with Wigner's guess p(s) = a s^beta exp(-b s^2), a and b fixed by "total one, mean one"; and with numbers thrown at random, p(s) = exp(-s).
The power beta is measured from the share of distances below s, which must grow like s^(beta+1).
"""
import json
import math
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def wigner(b):
    """(a, c) with p(s) = a s^b exp(-c s^2): integral of p and of s p equal to one"""
    g = math.gamma; c = (g((b + 2) / 2) / g((b + 1) / 2)) ** 2; return 2 * c ** ((b + 1) / 2) / g((b + 1) / 2), c


def matrix(b, n, r):
    if b == 1:
        X = r.normal(size=(n, n)); return (X + X.T) / 2
    if b == 2:
        X = r.normal(size=(n, n)) + 1j * r.normal(size=(n, n)); return (X + X.conj().T) / 2
    A = r.normal(size=(n, n)) + 1j * r.normal(size=(n, n)); B = r.normal(size=(n, n)) + 1j * r.normal(size=(n, n)); X = np.block([[A, B], [-B.conj(), A.conj()]]); return (X + X.conj().T) / 2


def distances(b, n, samples, seed):
    r = np.random.default_rng(seed); out = []
    for _ in range(samples):
        E = np.linalg.eigvalsh(matrix(b, n, r)); E = E[::2] if b == 4 else E; R = math.sqrt(2 * np.mean(E ** 2)) * math.sqrt(2); x = np.clip(E / R, -1, 1); u = n * (.5 + (x * np.sqrt(1 - x * x) + np.arcsin(x)) / np.pi); k = np.abs(x) < .5; out.append(np.diff(u[k]))
    s = np.concatenate(out); return s / s.mean()


if __name__ == '__main__':
    m = int(sys.argv[2]) if len(sys.argv) > 2 else 400; N = json.load(open(os.path.join(HERE, 'resonances.json')))['energies']; S = np.concatenate([np.diff(v) / np.diff(v).mean() for v in N.values()]); bins = np.arange(0, 3.51, .25); mid = (bins[1:] + bins[:-1]) / 2; R = dict(bins=bins.tolist())
    h = np.histogram(S, bins)[0]; R['nuclei'] = dict(count=len(S), p=(h / len(S) / .25).tolist(), err=(np.sqrt(np.maximum(h, 1)) / len(S) / .25).tolist(), below={str(x): float((S < x).mean()) for x in (.1, .2, .3)}, s=np.round(np.sort(S), 4).tolist())
    a1, c1 = wigner(1); W = lambda x: 1 - math.exp(-c1 * x * x)
    k = 10; tail = lambda v: np.concatenate([v[:k], [v[k:].sum()]]); chi = lambda f: float(np.sum((tail(h) - len(S) * tail(f)) ** 2 / (len(S) * tail(f)))); pw = np.diff([W(x) for x in bins]); pp = np.diff(1 - np.exp(-bins)); R['chi2'] = dict(wigner=chi(pw), random=chi(pp), bins=k + 1)  # the far bins, which hold few distances, are counted together
    print('nuclei', len(N), 'distances', len(S), ' share below 0.1, 0.2, 0.3:', [round(R['nuclei']['below'][k], 4) for k in ('0.1', '0.2', '0.3')], ' Wigner', [round(W(x), 4) for x in (.1, .2, .3)], ' thrown at random', [round(1 - math.exp(-x), 4) for x in (.1, .2, .3)])
    print('chi square over', R['chi2']['bins'], 'bins: Wigner', round(R['chi2']['wigner'], 1), ' thrown at random', round(R['chi2']['random'], 1))
    for b, n, k in ((1, 200, 4 * m), (2, 200, 2 * m), (4, 100, 2 * m)):
        s = distances(b, n, k, b); lo = np.array([.05, .08, .12, .17, .23, .3, .4, .5]) if b < 4 else np.array([.15, .2, .25, .3, .37, .45, .55, .65]); F = np.array([(s < x).mean() for x in lo]); w = np.sqrt(F * len(s)); M = np.stack([np.log(lo), np.ones(len(lo)), lo ** 2], 1); slope = np.linalg.lstsq(M * w[:, None], np.log(F) * w, rcond=None)[0][0] - 1  # log F = (beta+1) log s + const + curvature s^2
        a, c = wigner(b); H = np.histogram(s, np.arange(0, 3.51, .1))[0] / len(s) / .1; g = np.arange(.05, 3.5, .1); th = a * g ** b * np.exp(-c * g * g); R[f'beta{b}'] = dict(count=len(s), h=H.tolist(), power=float(slope), a=a, c=c, share=[lo.tolist(), F.tolist()])
        print('beta', b, 'distances', len(s), ' measured power of s', round(slope, 2), ' largest difference from the guess', round(float(np.abs(H - th).max()), 3), ' a, c =', round(a, 4), round(c, 4))
    json.dump(R, open(sys.argv[1], 'w'))
