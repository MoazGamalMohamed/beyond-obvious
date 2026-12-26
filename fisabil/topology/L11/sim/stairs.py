"""stairs.py OUT.json [CHIPS] : the Hall conductance of a dirty sheet against the number of its electrons, from the Schroedinger equation alone.

A square sheet of S x S places closed into a torus, NF flux quanta through it, random dirt on every place (white noise, smoothed over neighbours).
For N electrons (the N lowest states, no repulsion) the Hall conductance in units of e^2/h is the Chern number of these states over the two twists
of the boundary (Niu, Thouless and Wu 1985), calculated with the link method of Fukui, Hatsugai and Suzuki (2005).
Nothing about steps or integers of the ladder is put in. Clean sheet: N / NF would give the straight line of Hall.
  nu      electrons per seat = N / NF
  s, mid  mean and middle value (median) over the chips; chips: every single chip
  hist    where the energies lie (unit: the distance of two steps)
"""
import json, sys
from multiprocessing import Pool
import numpy as np
from scipy.linalg import eigh
S, NF, G, NB, W = 28, 14, 9, 50, .20                       # places, flux quanta, twists in each direction, states kept, strength of the dirt (unit: distance of two steps)


def sheet(U, tx, ty):
    """The Hamiltonian, hopping 1, Landau gauge on a torus with a whole number of flux quanta; tx, ty = the twists of the boundary."""
    f = 2 * np.pi * NF / S ** 2; n = S * S; H = np.zeros((n, n), complex); I = lambda x, y: (x % S) * S + y % S
    for x in range(S):
        for y in range(S):
            a = np.exp(1j * f * x) * (np.exp(1j * ty) if y == S - 1 else 1)                                     # up: the clock turns by the field times x
            b = (np.exp(-1j * f * S * y) * np.exp(1j * tx) if x == S - 1 else 1)                                # to the right: the seam of the torus
            H[I(x, y + 1), I(x, y)] -= a; H[I(x + 1, y), I(x, y)] -= b
    H += H.conj().T; H[np.arange(n), np.arange(n)] = U.ravel() + 4; return H


def chip(seed):
    r = np.random.default_rng(seed); u = r.normal(size=(S, S)); u = (u + .6 * sum(np.roll(u, s, a) for s in (1, -1) for a in (0, 1))); w = 4 * np.pi * NF / S ** 2; u *= W * w / u.std(); u -= u.mean()
    T = 2 * np.pi * np.arange(G) / G; V = {}; E = []
    for i, a in enumerate(T):
        for j, b in enumerate(T): e, V[i, j] = eigh(sheet(u, a, b), subset_by_index=[0, NB - 1], driver='evr'); E.append(e / w)
    def link(p, q):
        m = V[p].conj().T @ V[q]; d = np.array([np.linalg.det(m[:k, :k]) for k in range(1, NB + 1)]); return d / abs(d)
    ux = {(i, j): link((i, j), ((i + 1) % G, j)) for i in range(G) for j in range(G)}; uy = {(i, j): link((i, j), (i, (j + 1) % G)) for i in range(G) for j in range(G)}
    F = sum(np.angle(ux[i, j] * uy[(i + 1) % G, j] / ux[i, (j + 1) % G] / uy[i, j]) for i in range(G) for j in range(G)) / (2 * np.pi); return F, np.array(E).mean(0)


if __name__ == '__main__':
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    with Pool(3) as p: R = p.map(chip, range(n), chunksize=1)
    C = np.array([r[0] for r in R]); E = np.array([r[1] for r in R]); assert abs(C - C.round()).max() < 1e-6; C = C.round(); s = np.sign(C[:, NF - 1].mean()); C *= s; m = C.mean(0)
    h, b = np.histogram(E.ravel(), 60, (0, 4)); nu = (np.arange(NB) + 1) / NF
    json.dump(dict(S=S, NF=NF, W=W, nu=nu.round(4).tolist(), s=m.round(4).tolist(), mid=np.median(C, 0).tolist(), err=(C.std(0) / np.sqrt(n)).round(4).tolist(), chips=C.astype(int).tolist(), hist=h.tolist(), bins=b.round(4).tolist()), open(sys.argv[1], 'w'))
    for k in range(1, NB + 1, 3): print('nu %.2f  sheets with dirt: mean %.2f, middle value %.1f' % (nu[k - 1], m[k - 1], np.median(C[:, k - 1])))
