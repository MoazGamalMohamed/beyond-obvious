"""torus.py OUT.json : N electrons that repel each other by 1/r on a torus pierced by 3 N flux quanta, with weak impurities at random places. All in the lowest Landau level, solved exactly.
Two shapes with the same area: a square torus (a liquid) and a very thin one (the electrons stand in a row, a crystal). Both have three lowest states without impurities.
What is measured: how far the impurities pull the three states apart, and how much they shift them together. No fraction and no topology are put in.
Energies in e^2/(4 pi epsilon l), lengths in magnetic lengths."""
import itertools
import json
import sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh


def pair(Ns, L1, L2):
    """V[n, d]: two electrons in orbitals j and k = j - d go to j + n and k - n"""
    A = L1 * L2; V = np.zeros((Ns, Ns)); d = np.arange(Ns)
    for n in range(-6 * Ns, 6 * Ns + 1):
        for m in range(-6 * Ns, 6 * Ns + 1):
            q2 = (2 * np.pi * m / L1) ** 2 + (2 * np.pi * n / L2) ** 2
            if 0 < q2 < 60: V[n % Ns] += 2 * np.pi / np.sqrt(q2) * np.exp(-q2 / 2) / (2 * A) * np.cos(2 * np.pi * m * (d + n) / Ns)
    return V


def impurities(Ns, L1, L2, r, u):
    """U[a, b]: potential of point impurities of strength u at the places r, between orbitals b and a"""
    A = L1 * L2; U = np.zeros((Ns, Ns), complex); j = np.arange(Ns)
    for n in range(-4 * Ns, 4 * Ns + 1):
        for m in range(-4 * Ns, 4 * Ns + 1):
            qx, qy = 2 * np.pi * m / L1, 2 * np.pi * n / L2; q2 = qx * qx + qy * qy
            if q2 < 50: U[(j + n) % Ns, j] += (u * np.exp(-1j * (qx * r[:, 0] + qy * r[:, 1]))).sum() / A * np.exp(-q2 / 4) * np.exp(2j * np.pi * m * (j + n / 2) / Ns)
    return (U + U.conj().T) / 2


def basis(N, Ns):
    s = np.array([sum(1 << b for b in c) for c in itertools.combinations(range(Ns), N)], dtype=np.int64); s.sort(); return s


def repulsion(s, N, Ns, V):
    """the sum over all pairs, as a sparse matrix; signs from the exchange of electrons"""
    bits = ((s[:, None] >> np.arange(Ns)) & 1).astype(np.int8); I, J, X = [], [], []; low = lambda st, a: sum(((st >> b) & 1) for b in range(a)) if a else np.zeros(len(st), np.int64)
    below = np.concatenate([np.zeros((len(s), 1), int), np.cumsum(bits, 1)], 1)
    for j in range(Ns):
        for k in range(Ns):
            if j == k: continue
            row = np.where((bits[:, j] == 1) & (bits[:, k] == 1))[0]; t = s[row]; g1 = below[row, j]; t = t ^ (1 << j); g2 = below[row, k] - (j < k); t = t ^ (1 << k)
            for n in range(Ns):
                a, b = (j + n) % Ns, (k - n) % Ns
                if a == b: continue
                v = V[n, (j - k) % Ns]
                if abs(v) < 1e-9: continue
                ok = ((t >> a) & 1 == 0) & ((t >> b) & 1 == 0); w = t[ok]; mb = np.bitwise_count((w & ((1 << b) - 1)).astype(np.uint64)).astype(int); w2 = w | (1 << b); ma = np.bitwise_count((w2 & ((1 << a) - 1)).astype(np.uint64)).astype(int)
                I.append(np.searchsorted(s, w2 | (1 << a))); J.append(row[ok]); X.append(v * (1. - 2. * ((g1[ok] + g2[ok] + mb + ma) % 2)))
    return coo_matrix((np.concatenate(X), (np.concatenate(I), np.concatenate(J))), shape=(len(s),) * 2).tocsr()


def single(s, Ns, U):
    I, J, X = [], [], []
    for b in range(Ns):
        row = np.where((s >> b) & 1)[0]; t = s[row] ^ (1 << b); g = np.bitwise_count((t & ((1 << b) - 1)).astype(np.uint64)).astype(int)
        for a in range(Ns):
            ok = (t >> a) & 1 == 0; w = t[ok]; g2 = np.bitwise_count((w & ((1 << a) - 1)).astype(np.uint64)).astype(int); I.append(np.searchsorted(s, w | (1 << a))); J.append(row[ok]); X.append(U[a, b] * (1. - 2. * ((g[ok] + g2) % 2)))
    return coo_matrix((np.concatenate(X), (np.concatenate(I), np.concatenate(J))), shape=(len(s),) * 2).tocsr()


if __name__ == '__main__':
    out = []; shapes = {'square': 1., 'thin': None}
    for N in (3, 4, 5, 6):
        Ns = 3 * N; A = 2 * np.pi * Ns; s = basis(N, Ns)
        for name in shapes:
            L1 = np.sqrt(A) if name == 'square' else 2.0                     # the thin torus is 2 magnetic lengths round
            if name == 'thin': L1, L2 = A / 2.0, 2.0
            else: L2 = A / L1
            H = repulsion(s, N, Ns, pair(Ns, L1, L2)); e0 = np.linalg.eigvalsh(H.toarray())[:6] if len(s) < 600 else np.sort(eigsh(H, 6, which='SA', return_eigenvectors=False)); shift, split = [], []
            for seed in range(8 if N < 6 else 6):
                rng = np.random.default_rng(100 * N + seed); r = rng.random((2 * N, 2)) * [L1, L2]; u = .15 * np.where(np.arange(2 * N) % 2, 1, -1)
                h = H + single(s, Ns, impurities(Ns, L1, L2, r, u)); e = np.linalg.eigvalsh(h.toarray())[:6] if len(s) < 600 else np.sort(eigsh(h, 6, which='SA', return_eigenvectors=False))
                split.append(float(e[2] - e[0])); shift.append(float(abs(e[:3].mean() - e0[:3].mean())))
                if seed == 0: one = (e - e[0]).tolist()
            out.append(dict(N=N, shape=name, clean=(e0 - e0[0]).tolist(), one=one, split=split, shift=shift)); print(N, name, 'clean levels', np.round(e0 - e0[0], 4), 'pulled apart by', np.round(np.mean(split), 5), 'moved together by', np.round(np.mean(shift), 5), flush=True)
    json.dump(dict(rows=out), open(sys.argv[1], 'w'))
