"""twins.py: rubidium atoms on a row of sites made of light (Kaufman et al., Science 353, 794 (2016): 6 atoms, 6 sites, J/U = 0.64, J/h = 66 Hz).
Each site holds one atom at the beginning. Then the barriers are lowered and the Schroedinger equation is solved for all the atoms together.
(1) how random is one part (1, 2, 3 ... sites), if the other sites are not looked at, and how random is the whole?
(2) the number of atoms on one site, against a body at a temperature that has the same average energy
(3) the measurement of the experiment itself for a shorter row: two equal rows are laid side by side, every atom may jump to the other row for a quarter of a period, and the atoms are counted: is the number even or odd? The state of all atoms of both rows is followed."""
import itertools, json, sys, time
from math import factorial
import numpy as np
t0 = time.time(); R = {}


def basis(N, L):
    if L == 1: return [(N,)]
    return [(k, *r) for k in range(N, -1, -1) for r in basis(N - k, L - 1)]


def hop(B, bonds, J):
    """the matrix of the jumps between the sites of each bond"""
    ix = {b: i for i, b in enumerate(B)}; H = np.zeros((len(B),) * 2)
    for i, b in enumerate(B):
        for p, q in bonds:
            for a, c in ((p, q), (q, p)):
                if b[a]: n = list(b); n[a] -= 1; n[c] += 1; H[ix[tuple(n)], i] -= J * np.sqrt(b[a] * (b[c] + 1))
    return H


def on_site(B, U): return np.diag([U / 2 * sum(n * (n - 1) for n in b) for b in B])


def part(psi, B, keep):
    """for every arrangement of the sites that are not looked at: the state of the kept sites. Returned: the matrix that gives all averages of the kept sites"""
    K, O = sorted({tuple(b[i] for i in keep) for b in B}), {}
    k = {s: i for i, s in enumerate(K)}
    for a, b in zip(psi, B): o = tuple(n for i, n in enumerate(b) if i not in keep); O.setdefault(o, np.zeros(len(K), complex))[k[tuple(b[i] for i in keep)]] += a
    M = np.array(list(O.values())); return M.T @ M.conj(), K


purity = lambda r: float(np.trace(r @ r).real)
L = N = 6; J = 2 * np.pi * 66e-3; U = J / .64; B = basis(N, L); H = hop(B, [(i, i + 1) for i in range(L - 1)], J) + on_site(B, U); E, V = np.linalg.eigh(H); s0 = np.zeros(len(B)); s0[B.index((1,) * L)] = 1; c = V.T @ s0; R['states'] = len(B)      # times in ms
T = np.linspace(0, 20, 81); R['t'] = T.tolist(); R['S2'] = {k: [] for k in (1, 2, 3, 6)}; R['one'] = []
for t in T:
    psi = V @ (np.exp(-1j * E * t) * c)
    for k in R['S2']: r, _ = part(psi, B, tuple(range(k))); R['S2'][k].append(-np.log(purity(r)))
r, K = part(psi, B, (2,)); late = []
for t in np.linspace(10, 200, 200): r, K = part(V @ (np.exp(-1j * E * t) * c), B, (2,)); late.append(np.diag(r).real)
R['site'] = np.mean(late, 0).tolist(); R['spread'] = np.std(late, 0).tolist()
mean = float(c ** 2 @ E); lo, hi = 1e-3, 50.
for _ in range(80): b = (lo * hi) ** .5; w = np.exp(-b * (E - E[0])); w /= w.sum(); lo, hi = (b, hi) if w @ E > mean else (lo, b)
q = (V ** 2) @ w; R['hot'] = [float(sum(p for p, s in zip(q, B) if s[2] == n)) for n in range(L + 1)]; R['kT_over_U'] = 1 / b / U; R['cold'] = [float(sum(p for p, s in zip(V[:, 0] ** 2, B) if s[2] == n)) for n in range(L + 1)]
size = []                                                                                 # entropy of the part against its size, long after; and of the hot body
rho = (V * w) @ V.T; bodies = []
for k in range(1, 7):
    size.append(float(np.mean([-np.log(purity(part(V @ (np.exp(-1j * E * t) * c), B, tuple(range(k)))[0])) for t in np.linspace(12, 120, 25)])))
    m = 0
    kk = {}
    ks = [b_[:k] for b_ in B]; os_ = [b_[k:] for b_ in B]; Kk = sorted(set(ks)); ii = {s: i for i, s in enumerate(Kk)}; m = np.zeros((len(Kk),) * 2)
    g = {}
    for i, o in enumerate(os_): g.setdefault(o, []).append(i)
    for idx in g.values(): a = [ii[ks[i]] for i in idx]; m[np.ix_(a, a)] += rho[np.ix_(idx, idx)]
    bodies.append(-np.log(purity(m)))
R['size'] = size; R['size_hot'] = bodies
print(len(B), 'site', np.round(R['site'], 3), 'hot', np.round(R['hot'], 3), 'kT/U', round(R['kT_over_U'], 2), 'size', np.round(size, 2), np.round(bodies, 2), round(time.time() - t0, 1), flush=True)

# (3) two rows of three atoms on three sites: sites 0..2 and 3..5
l = n3 = 3; b1 = basis(n3, l); h1 = hop(b1, [(0, 1), (1, 2)], J) + on_site(b1, U); e1, v1 = np.linalg.eigh(h1); st = np.zeros(len(b1)); st[b1.index((1,) * l)] = 1
B2 = basis(2 * n3, 2 * l); ix = {b: i for i, b in enumerate(B2)}; Jy = 1.; hy = hop(B2, [(0, 3), (1, 4), (2, 5)], Jy); ey, vy = np.linalg.eigh(hy); split = (vy * np.exp(-1j * ey * np.pi / 4 / Jy)) @ vy.T; R['twins'] = []
odd = {k: np.array([(-1) ** sum(b[:k]) for b in B2]) for k in (1, 2, 3)}
for t in np.linspace(0, 12, 25):
    p = v1 @ (np.exp(-1j * e1 * t) * (v1.T @ st)); two = np.zeros(len(B2), complex)
    for i, a in enumerate(b1):
        for j, d in enumerate(b1): two[ix[a + d]] = p[i] * p[j]
    f = abs(split @ two) ** 2; R['twins'].append([float(t), *(float(f @ odd[k]) for k in (1, 2, 3)), *(purity(part(p, b1, tuple(range(k)))[0]) for k in (1, 2, 3))])
print('largest difference between the average of even and odd, and the purity: %.1e' % max(abs(r[k] - r[k + 3]) for r in R['twins'] for k in (1, 2, 3)), round(time.time() - t0, 1)); json.dump(R, open(sys.argv[1], 'w'))
