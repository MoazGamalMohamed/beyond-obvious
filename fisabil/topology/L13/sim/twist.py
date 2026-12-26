"""twist.py OUT.json : no crystal, no momentum. Dirty sheets glued to a doughnut, with a flux through each of its two holes (the two twist angles).

A lattice of S x S places with NF flux quanta through the sheet, hopping 1, charge -e, dirt by dice, NF electrons (the first step is full). The two angles a, b turn the clock of
every hop to the right by a / S and of every hop upwards by b / S. For all electrons together the program computes
  curvature  F(a, b) from the sum over full and empty states of the two matrix elements over the energy difference squared; 2 pi F is the Hall conductance in units of e^2 / h
             for a push along the first direction while the angles stand at (a, b)
  whole      its sum over all angles over 2 pi: a whole number for every sheet
  flat       how much 2 pi F changes with the angles, against the size of the sheet
  push       four electrons that also push each other (exact ground state of the many-electron Schroedinger equation): the whole number by tiles over the two angles
"""
import itertools, json, os, sys
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
import numpy as np
from multiprocessing import Pool
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh

SIZES, PER, HILLS, GRID, SHEETS = (4, 8, 12, 16, 20, 24), 16, .2, 8, 12                    # sides, places for one flux quantum, rms of the dirt over hbar w, angles on a side, sheets for each size


def dirt(S, rng, reach=1.6):
    k = np.fft.fftfreq(S) * 2 * np.pi; g = np.exp(-(k[:, None]**2 + k**2) * reach**2 / 4); v = np.fft.ifft2(np.fft.fft2(rng.normal(size=(S, S))) * g).real; v -= v.mean(); return v / v.std()


def hops(S, NF):
    """phases of the field for the hops to the right and upwards (charge -e, field out of the sheet), the closing column carries the whole field"""
    X, Y = np.meshgrid(np.arange(S), np.arange(S), indexing='ij'); f = 2 * np.pi * NF / S**2; ux = np.ones((S, S), complex); uy = np.exp(-1j * f * X); ux[-1] = np.exp(1j * f * S * Y[-1]); return ux, uy, f


def parts(S, NF):
    I = np.arange(S * S).reshape(S, S); ux, uy, f = hops(S, NF); A = np.zeros((S * S, S * S), complex); B = A.copy(); A[np.roll(I, -1, 0).ravel(), I.ravel()] = -ux.ravel(); B[np.roll(I, -1, 1).ravel(), I.ravel()] = -uy.ravel(); return A, B, f


def bend(A, B, V, a, b, S, n):
    """curvature over the two angles of the n lowest states together, and the gap above them"""
    pa, pb = np.exp(1j * a / S), np.exp(1j * b / S); H = pa * A; H = H + H.conj().T; K = pb * B; H = H + K + K.conj().T + np.diag(V); e, u = eigh(H)
    J = 1j / S * pa * A; J = J + J.conj().T; Q = 1j / S * pb * B; Q = Q + Q.conj().T; o, m = u[:, :n], u[:, n:]; x = o.conj().T @ J @ m; y = o.conj().T @ Q @ m; g = e[n:][None] - e[:n][:, None]
    return float(-2 * (x * y.conj() / g**2).imag.sum()), float(e[n] - e[n - 1])


def sheet(job):
    S, seed = job; NF = S * S // PER; A, B, f = parts(S, NF); V = HILLS * 2 * f * dirt(S, np.random.default_rng(1000 * S + seed)).ravel(); t = (np.arange(GRID) + .5) * 2 * np.pi / GRID
    R = np.array([[bend(A, B, V, a, b, S, NF) for b in t] for a in t]); return S, seed, 2 * np.pi * R[..., 0], R[..., 1].min() / (2 * f)


def many(job):
    """electrons that push each other: N = NF = 4 on 5 x 5 places, dirt, repulsion u between neighbours: ground state of all electrons, whole number by tiles over the angles, smallest gap"""
    u, seed = job; S, N = 5, 4; A, B, f = parts(S, N); V = HILLS * 2 * f * dirt(S, np.random.default_rng(seed)).ravel(); n = S * S; C = np.array(list(itertools.combinations(range(n), N))); where = {tuple(c): i for i, c in enumerate(C)}; I = np.arange(n).reshape(S, S)
    near = np.zeros((n, n)); near[I.ravel(), np.roll(I, -1, 0).ravel()] = near[I.ravel(), np.roll(I, -1, 1).ravel()] = 1; near += near.T; D = V[C].sum(1) + u * sum(near[C[:, i], C[:, j]] for i in range(N) for j in range(i)); L = {}
    for name, M in (('a', A), ('b', B)):
        r, c, w = [], [], []; to = {int(j): (int(i), M[i, j]) for i, j in zip(*np.nonzero(M))}
        for i, s in enumerate(C):
            for k, j in enumerate(s):
                q, z = to[int(j)]
                if q in s: continue
                l = [x for x in s if x != j]; p = sum(x < q for x in l); l.insert(p, q); r.append(where[tuple(int(x) for x in l)]); c.append(i); w.append(z * (-1)**(k + p))
        L[name] = coo_matrix((w, (r, c)), shape=(len(C), len(C))).tocsr()
    T = 6; G = {}; gaps = []; from scipy.sparse import diags
    for i in range(T):
        for j in range(T):
            H = np.exp(2j * np.pi * i / T / S) * L['a'] + np.exp(2j * np.pi * j / T / S) * L['b']; e, v = eigsh((H + H.conj().T + diags(D)).tocsr(), 2, which='SA', v0=np.ones(len(C)) + 0j); o = np.argsort(e); gaps.append(e[o[1]] - e[o[0]]); G[i, j] = v[:, o[0]]
    X = np.array([[(x % n) // S for x in s] for s in C]).sum(1); Y = np.array([[(x % n) % S for x in s] for s in C]).sum(1)                # after a whole turn the hops of the bulk look turned: the same state seen with clocks turned by 2 pi x / S
    st = lambda i, j: G[i % T, j % T] * np.exp(1j * 2 * np.pi * (X * (i // T) + Y * (j // T)) / S); l = lambda p, q: (p.conj() * q).sum()
    s = sum(-np.angle(l(st(i, j), st(i + 1, j)) * l(st(i + 1, j), st(i + 1, j + 1)) * l(st(i + 1, j + 1), st(i, j + 1)) * l(st(i, j + 1), st(i, j))) for i in range(T) for j in range(T)); return u, seed, float(s / 2 / np.pi), float(min(gaps) / (2 * f))


if __name__ == '__main__':
    import time; t0 = time.time(); out = dict(sizes=SIZES, PER=PER, HILLS=HILLS, GRID=GRID, flat=[], gap=[], whole=[], maps={})
    with Pool(int(os.environ.get('JOBS', 4))) as P:
        R = P.map(sheet, [(S, k) for S in SIZES[::-1] for k in range(SHEETS if S < 24 else SHEETS // 2)], chunksize=1); print('%.0f s' % (time.time() - t0))
        for S in SIZES:
            M = [r for r in R if r[0] == S]; w = [r[2].mean() for r in M]; d = [r[2].std() for r in M]; out['flat'].append(float(np.sqrt(np.mean(np.square(d))))); out['gap'].append(float(min(r[3] for r in M))); out['whole'].append(float(max(abs(x - 1) for x in w))); out['maps'][str(S)] = M[0][2].round(5).tolist()
            print('side %2d (%4.1f l), %2d electrons: conductance %.6f to %.6f after all angles, changes with the angles by %.1e, smallest gap %.2f hbar w' % (S, S / (PER / 2 / np.pi)**.5, S * S // PER, min(w), max(w), out['flat'][-1], out['gap'][-1]))
        Q = P.map(many, [(u, k) for u in (0., 1., 3.) for k in (1, 2)], chunksize=1); out['many'] = Q
        for u, k, c, g in Q: print('four electrons with repulsion %.0f, dirt %d: %.6f, smallest gap %.2f hbar w' % (u, k, c, g))
    json.dump(out, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
