"""wrap.py : who lives on the skin of a cut block (step 2 of Lecture 22).
A block of N x N x N cells with hard walls; all its levels near the middle of the gap; how often the electrons of these levels are met in every cell.
 strong   signs + - - - - - - - : all six faces glow
 broken   the same block after a cut through its middle: the two new faces glow as well
 weak     a pile of odd sheets, weakly bound: four sides glow, the top and the bottom are silent
 python3 wrap.py OUT.json [N]"""
import json, sys, time
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from model import *

STRONG = dict(m=-2., v=(2., 2., 2.)); WEAK = dict(m=-2., b=(1., 1., .15), v=(2., 2., .3))


def big(h, shape):
    """the cut block as a sparse matrix, hard walls"""
    N = int(np.prod(shape)); idx = np.arange(N).reshape(shape); n = next(iter(h.values())).shape[0]; H = sp.csr_matrix((N * n, N * n), dtype=complex)
    for d, x in h.items():
        a = tuple(slice(max(0, -q), s - max(0, q)) for q, s in zip(d, shape)); b = tuple(slice(max(0, q), s - max(0, -q)) for q, s in zip(d, shape)); i = idx[a].ravel(); j = idx[b].ravel()
        H = H + sp.kron(sp.csr_matrix((np.ones(len(i)), (j, i)), shape=(N, N)), sp.csr_matrix(x), format='csr')
    return H


def skin(h, shape, count, near=1e-3):
    """at least count levels nearest to the middle of the gap, and the density of their electrons in every cell (its mean over the levels)"""
    H = big(h, shape); lu = sl.splu(sp.csc_matrix(H - near * sp.identity(H.shape[0])), permc_spec='MMD_AT_PLUS_A')
    E, V = sl.eigsh(H, k=count + 24, sigma=near, OPinv=sl.LinearOperator(H.shape, matvec=lu.solve, dtype=complex)); o = np.argsort(np.abs(E - near)); E = E[o]; V = V[:, o]
    a = np.sort(np.abs(E)); n = next(i for i in range(count, len(a)) if a[i] - a[i - 1] > 1e-6)          # levels of equal energy belong together: none of them is left out
    o = np.argsort(np.abs(E))[:n]; o = o[np.argsort(E[o])]; E = E[o]; V = np.linalg.qr(V[:, o])[0]              # the solver does not make states of equal energy orthogonal, so it is done here
    return E, (np.abs(V) ** 2).reshape(tuple(shape) + (H.shape[0] // int(np.prod(shape)), -1)).sum(3).mean(-1)


def layers(W):
    """share of the electrons by the depth of the cell under the nearest face: 0 = the outermost cells"""
    I = np.indices(W.shape); d = np.minimum.reduce([np.minimum(I[a], W.shape[a] - 1 - I[a]) for a in range(3)]); return [float(W[d == k].sum()) for k in range(d.max() + 1)]


def face(W):
    """mean density on the six faces, away from their edges: left right front back bottom top"""
    n = [max(2, s // 4) for s in W.shape]; c = tuple(slice(a, s - a) for a, s in zip(n, W.shape)); out = []
    for a in range(3):
        for e in (0, -1): s = list(c); s[a] = e; out.append(float(W[tuple(s)].mean()))
    return out


if __name__ == '__main__':
    out = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 14; t = time.time(); res = {}
    for name, par, shape, count in (('strong', STRONG, (N, N, N), 24), ('broken', STRONG, (N, N, N // 2), 24), ('weak', WEAK, (N, N, N), 48)):
        h = block(**par); E, W = skin(h, shape, count); s = parities(h); f = face(W); L = layers(W); G = gap(h)
        print(name, 'signs', s, 'kind', '%d;%d%d%d' % strong(s), 'gap', round(G, 2), 'levels between', round(E[0], 3), round(E[-1], 3), 'share by depth', np.round(L, 3).tolist(), 'faces (mean = 1)', np.round(np.array(f) * W.size, 2).tolist(), 'deep inside', round(float(W[tuple(slice(x // 2 - 1, x // 2 + 1) for x in shape)].mean() * W.size), 4), '%.0f s' % (time.time() - t), flush=True)
        res[name] = dict(signs=s, kind=strong(s), gap=G, E=np.round(E, 4).tolist(), share=np.round(L, 4).tolist(), faces=np.round(np.array(f) * W.size, 3).tolist(), shape=shape, W=np.round(W * W.size, 3).tolist())
    json.dump(res, open(out, 'w'))
