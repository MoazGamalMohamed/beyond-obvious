"""haldane.py OUT.json : a row of N atoms, each with spin 1, and neighbours that prefer opposite directions: H = sum S_i . S_{i+1}. Solved exactly for N up to 12; the program knows only this rule.
Closed ring: the gap. Open row: the lowest four levels and the place of the magnetization. Then a field that points up on one atom and down on the next, which breaks the symmetries that protect the ends."""
import json
import sys
import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh


def states(N, Sz):
    d = np.arange(3 ** N); s = sum((d // 3 ** k) % 3 for k in range(N)) - N; return d[s == Sz]


def ham(N, Sz, ring=False, stag=0., aklt=0.):
    st = states(N, Sz); m = np.stack([(st // 3 ** k) % 3 for k in range(N)]) - 1; D = len(st); A = coo_matrix((D, D)).tocsr()
    for i in range(N if ring else N - 1):
        j = (i + 1) % N; up = np.where((m[i] < 1) & (m[j] > -1))[0]; to = np.searchsorted(st, st[up] + 3 ** i - 3 ** j)      # S+ S- with sqrt2 sqrt2 / 2 = 1
        b = coo_matrix((np.ones(len(up)), (to, up)), shape=(D, D)).tocsr(); b = b + b.T + diags((m[i] * m[j]).astype(float)); A = A + b
        if aklt: A = A + aklt * (b @ b)
    if stag: A = A + stag * diags(sum((-1.) ** i * m[i] for i in range(N)).astype(float))
    return A.tocsr(), m


low = lambda A, k: np.sort(eigsh(A, k, which='SA', return_eigenvectors=False)) if A.shape[0] > 60 else np.linalg.eigvalsh(A.toarray())[:k]

if __name__ == '__main__':
    R = {'ring': [], 'row': []}
    for N in (4, 6, 8, 10, 12):
        g = low(ham(N, 0, True)[0], 1)[0]; t = low(ham(N, 1, True)[0], 1)[0]; R['ring'].append((N, float(t - g))); print('ring', N, 'gap', round(t - g, 4), flush=True)
    for N in (4, 6, 8, 10, 12):
        a = low(ham(N, 0)[0], 3); b = low(ham(N, 1)[0], 2); R['row'].append(dict(N=N, singlet_triplet=float(abs(b[0] - a[0])), next=float(b[1] - min(a[0], b[0])))); print('row', N, 'four levels within', round(abs(b[0] - a[0]), 5), 'next above', round(b[1] - min(a[0], b[0]), 4), flush=True)
    A, m = ham(12, 1); e, v = eigsh(A, 1, which='SA'); sz = (m * v[:, 0] ** 2).sum(1); R['sz'] = sz.tolist(); print('Sz of every atom', np.round(sz, 3), 'left half', round(sz[:6].sum(), 4))
    m1 = m; q = v[:, 0] ** 2; R['string'] = [float(-(m1[2] * np.where(m1[3:2 + r].sum(0) % 2, -1, 1) * m1[2 + r] * q).sum()) if r > 1 else float(-(m1[2] * m1[3] * q).sum()) for r in range(1, 8)]; R['plain'] = [float((m1[2] * m1[2 + r] * q).sum()) for r in range(1, 8)]; print('hidden order', np.round(R['string'], 3), 'plain order', np.round(R['plain'], 3))
    R['stag'] = []
    for h in (0, .05, .1, .2, .4):
        lv = np.sort(np.concatenate([low(ham(10, s, stag=h)[0], 2) for s in (0, 1, -1)])); R['stag'].append(dict(h=h, levels=(lv - lv[0]).tolist())); print('field', h, np.round(lv - lv[0], 4))
    json.dump(R, open(sys.argv[1], 'w'))
