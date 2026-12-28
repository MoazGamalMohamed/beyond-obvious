"""catalogue.py OUT.json [number] : a small catalogue of random crystals with quarter turns.

Every crystal: a square lattice, atoms chosen at random among the places a (corner of the cell, 4-fold), b (centre, 4-fold), c (middles of the edges, 2-fold), orbitals with random turning eigenvalue, random hoppings
that obey the quarter turn and nothing else. The lowest bands are filled.
Judge 1 : the Chern number by plaquettes over the whole zone.  Judge 2 : only the eigenvalues of the turn at Gamma, M, X.  Neither uses the other.
Judge 2 also asks whether the list of eigenvalues is a sum of lists that atoms give (integers >= 0: atoms; integers with a minus sign: fragile; no integers: topological)."""
import itertools
import json
import sys
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from crystal import average, bloch, chern

C4 = np.array([[0, -1], [1, 0]]); KP = dict(G=(0., 0.), M=(np.pi, np.pi), X=(np.pi, 0.)); I4 = [1, 1j, -1, -1j]


class Sites:
    """orbitals: (place, turning eigenvalue). Orbital centres sit at tau; H(k) in the gauge exp(i k.R) with whole cells R. The turn sends orbital o in cell R to orbital o2 in cell C4 R + shift"""
    def __init__(s, atoms):
        s.orb = []; s.to = []
        for p, l in atoms:
            i = len(s.orb)
            if p in 'ab': s.orb.append((p, l)); s.to.append((i, (0, 0) if p == 'a' else (-1, 0), l))
            else:                                                             # c: two orbitals at (1/2,0) and (0,1/2); a half turn gives l (+1 or -1)
                s.orb += [('c1', l), ('c2', l)]; s.to += [(i + 1, (0, 0), 1), (i, (-1, 0), l)]
        s.n = len(s.orb)

    def turn(s, k):
        """matrix B(k): B H(k) B^-1 = H(C4 k)"""
        q = C4 @ np.array(k); B = np.zeros((s.n, s.n), complex)
        for o, (p, sh, l) in enumerate(s.to): B[p, o] = l * np.exp(-1j * (q @ np.array(sh)))
        return B

    def random(s, rng, reach=2, decay=.55):
        h = {}
        for R in itertools.product(range(-reach, reach + 1), repeat=2):
            if abs(R[0]) + abs(R[1]) > reach: continue
            m = decay ** np.hypot(*R) * (rng.normal(size=(s.n,) * 2) + 1j * rng.normal(size=(s.n,) * 2)); h[R] = h.get(R, 0) + m / 2; h[(-R[0], -R[1])] = h.get((-R[0], -R[1]), 0) + m.conj().T / 2
        out = {}                                                              # mean over the four turns: h[(o', R', o)] with the amplitude from (o, cell 0) to (o', cell R)
        for j in range(4):
            for R, m in h.items(): out.setdefault(R, np.zeros((s.n,) * 2, complex)); out[R] += m / 4
            g = {}
            for R, m in h.items():
                for a in range(s.n):
                    for b in range(s.n):
                        pa, sa, la = s.to[a]; pb, sb, lb = s.to[b]; Q = C4 @ np.array(R) + np.array(sa) * -1 + np.array(sb); Q = tuple(int(x) for x in Q); g.setdefault(Q, np.zeros((s.n,) * 2, complex))[pa, pb] += la * m[a, b] * np.conj(lb)
            h = g
        return out


def card(s, h, nu):
    """number of filled states with each turning eigenvalue: at Gamma and M the quarter turn (1, i, -1, -i), at X the half turn (1, -1)"""
    c = []
    for K, k in KP.items():
        v = np.linalg.eigh(bloch(h, k))[1][:, :nu]; B = s.turn(k) if K != 'X' else s.turn(C4 @ np.array(k)) @ s.turn(k); w = np.linalg.eigvals(v.conj().T @ B @ v)
        for x in (I4 if K != 'X' else [1, -1]): c.append(int(np.sum(abs(w - x) < 1e-6)))
    assert sum(c) == 3 * nu, c; return c


def atomic_cards():
    out = {}
    for p, ls in (('a', I4), ('b', I4), ('c', [1, -1])):
        for l in ls: s = Sites([(p, l)]); out[p + str(l)] = card(s, {(0, 0): np.eye(s.n, dtype=complex)}, s.n)
    return out


def verdict(c, A):
    """'atoms': the card is a sum of atomic cards; 'fragile': a difference of such sums only; 'topological': neither"""
    M = np.array(list(A.values()), float).T; m = M.shape[1]
    for name, low in (('atoms', 0), ('fragile', -30)):
        r = milp(np.ones(m), constraints=LinearConstraint(M, c, c), integrality=np.ones(m), bounds=Bounds(low, 30))
        if r.success: return name
    return 'topological'


def chern_card(c):
    """i^C from the card: product over the filled bands of (turn at Gamma) (turn at M) / (half turn at X)"""
    z = np.prod([I4[j] ** c[j] for j in range(4)]) * np.prod([I4[j] ** c[4 + j] for j in range(4)]) * (-1) ** c[9]; return int(np.argmin([abs(z - x) for x in I4]))


def one(seed, A):
    """one crystal of the catalogue, or None when its filled bands are not separated from the empty ones"""
    rng = np.random.default_rng([28, seed]); at = [(p, (I4[rng.integers(4)] if p in 'ab' else [1, -1][rng.integers(2)])) for p in rng.choice(list('abc'), size=rng.integers(2, 4))]; s = Sites(at)
    if s.n < 3: return None
    h = s.random(rng); nu = int(rng.integers(1, s.n)); k0 = np.array([.7, 1.9]); B = s.turn(k0); assert np.allclose(B @ bloch(h, k0) @ B.conj().T, bloch(h, C4 @ k0))
    for n in (24, 48, 96, 192):                                               # finer grid until the flux of every plaquette is small
        w = 2 * np.pi * np.arange(n) / n; e, v = np.linalg.eigh(bloch(h, np.stack(np.meshgrid(w, w, indexing='ij'), -1))); g = float((e[..., nu] - e[..., nu - 1]).min())
        if g < .05: return None
        C, f = chern(v[..., :nu])
        if f < .8: break
    else: return None
    c = card(s, h, nu); return dict(seed=seed, atoms=''.join(p for p, l in at), bands=s.n, filled=nu, gap=round(g, 4), C=int(round(float(C))), err=abs(float(C) - round(float(C))), card=c, from_card=chern_card(c), verdict=verdict(c, A))


if __name__ == '__main__':
    A = atomic_cards(); N = int(sys.argv[2]); out = []; seed = 0
    while len(out) < N:
        r = one(seed, A); seed += 1
        if r: out.append(r)
    ok = sum((r['C'] - r['from_card']) % 4 == 0 for r in out); miss = [r for r in out if r['C'] and r['verdict'] != 'topological']; same = sum((r['verdict'] == 'topological') == (r['from_card'] != 0) for r in out); V = {v: sum(r['verdict'] == v for r in out) for v in ('atoms', 'fragile', 'topological')}
    print('crystals', N, 'tried', seed, 'C = card mod 4:', ok, 'verdict topological exactly when card number is not 0:', same, V, 'with C != 0:', sum(r['C'] != 0 for r in out), 'missed:', len(miss), [r['C'] for r in miss][:20], 'largest |C - integer|', max(r['err'] for r in out)); print('C counts', sorted({x: sum(r['C'] == x for r in out) for x in {r['C'] for r in out}}.items()))
    json.dump(dict(atomic=A, crystals=out, tried=seed, agree=ok, verdicts=V, missed=len(miss)), open(sys.argv[1], 'w'))
