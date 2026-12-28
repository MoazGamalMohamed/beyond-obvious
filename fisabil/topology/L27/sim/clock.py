"""clock.py OUT.json N[,N...] LEVELS : N Majorana halves at one end of a chain, joined four at a time by random numbers.

H = sum_{i<j<k<l} J_ijkl  g_i g_j g_k g_l,   J random and real.
The film run backwards leaves every half as it is (g -> g) and turns i into -i. A pair term i g_i g_j is then forbidden, a term of four is allowed: this is the only rule used here.
For every N the program finds (a) how many states share the lowest energy, (b) the mean of r = min(s, s')/max(s, s') of neighbouring distances s, s' between the levels of one parity.
Random matrices of the three laws s, s^2, s^4 give 0.5307, 0.5996, 0.6744 (Y. Y. Atas et al., Phys. Rev. Lett. 110, 084101 (2013)); numbers thrown at random give 0.3863.
"""
import itertools
import json
import sys
import numpy as np


def halves(N):
    """each half as (flip, function of the basis states giving the sign or phase): Jordan-Wigner with ceil(N/2) lamps"""
    q = (N + 1) // 2; b = np.arange(2 ** q, dtype=np.int64); out = []
    for i in range(N):
        j = i // 2; below = np.zeros_like(b)
        for a in range(j):
            below ^= (b >> a) & 1
        ph = (1 - 2 * below).astype(complex)
        if i % 2:
            ph = ph * 1j * (1 - 2 * ((b >> j) & 1))
        out.append((1 << j, ph))                     # g |b> = ph(b) |b ^ flip>
    return q, b, out


def hamiltonian(N, rng):
    q, b, g = halves(N); D = 2 ** q; H = np.zeros((D, D), complex)
    pair = {}
    for i, j in itertools.combinations(range(N), 2):   # g_i g_j |b> = ph_i(b ^ f_j) ph_j(b) |b ^ f_j ^ f_i>
        fi, pi = g[i]; fj, pj = g[j]; pair[i, j] = (fi ^ fj, pi[b ^ fj] * pj)
    amp = {}
    for i, j, k, l in itertools.combinations(range(N), 4):
        f1, p1 = pair[i, j]; f2, p2 = pair[k, l]; f = f1 ^ f2; amp[f] = amp.get(f, 0) + rng.normal() * p1[b ^ f2] * p2
    for f, v in amp.items():
        H[b ^ f, b] += v
    return q, b, H


def parity(q, b):
    p = np.zeros_like(b)
    for a in range(q):
        p ^= (b >> a) & 1
    return p


def merge(E, tol=1e-8):
    """energies with equal ones counted once, and how often the lowest one appears"""
    w = max(E[-1] - E[0], 1e-9); keep = np.concatenate([[True], np.diff(E) > tol * w]); return E[keep], int(np.argmax(keep[1:]) + 1) if keep[1:].any() else len(E)


if __name__ == '__main__':
    out = sys.argv[1]; NN = [int(x) for x in sys.argv[2].split(',')]; want = int(sys.argv[3]); R = {}
    for N in NN:
        rng = np.random.default_rng(N); rs = []; low = set(); times = set(); n = 0; done = 0
        while n < want and done < 40 or done < 20 and N < 12:
            q, b, H = hamiltonian(N, rng); p = parity(q, b); every = []
            for s in (0, 1):
                E = np.linalg.eigvalsh(H[np.ix_(p == s, p == s)]); every.append(E)
                if s:
                    continue                          # the distances are taken from one parity only: for many N the other parity repeats the same list
                u, _ = merge(E); times.add(round(len(E) / len(u), 3)); d = np.diff(u)
                if len(d) > 1:
                    rs.append(np.minimum(d[1:], d[:-1]) / np.maximum(d[1:], d[:-1])); n += len(d)
            allE = np.sort(np.concatenate(every)); g = int(np.sum(allE - allE[0] < 1e-8 * max(allE[-1] - allE[0], 1e-9))); low.add(g / (2 if N % 2 else 1)); done += 1
        r = np.concatenate(rs) if rs else np.array([]); R[N] = dict(ground=sorted(low), times=sorted(times), r=float(r.mean()) if len(r) else None, err=float(r.std() / np.sqrt(len(r))) if len(r) else None, spacings=int(len(r)), samples=done)
        print(N, 'states at the lowest energy', sorted(low), ' every level appears', sorted(times), 'times;  <r> =', None if not len(r) else round(r.mean(), 4), '+-', None if not len(r) else round(R[N]['err'], 4), len(r), flush=True)
    json.dump(R, open(out, 'w'))
