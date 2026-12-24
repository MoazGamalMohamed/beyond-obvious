"""physarum.py OUT.npz : the slime mould's own rule on the map round Tokyo (Tero et al., Science 2010).

36 towns as food, the coast as the edge, mountains as light. Tubes that carry flow grow (f = Q^g / (1 + Q^g)), the others die.
Saved: P nodes (x, y in -1..1), E edges, D conductance per step (steps, edges), G arrival of the front 0..1 per node, C towns' node ids, R the real rail lines (pairs of town ids), coast.
"""
import sys

import numpy as np
from scipy.sparse import coo_matrix, csc_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.sparse.linalg import splu
from scipy.spatial import Delaunay

T = dict(tokyo=(35.68, 139.77), yokohama=(35.44, 139.64), kawasaki=(35.54, 139.67), chiba=(35.61, 140.12), narita=(35.78, 140.32), choshi=(35.74, 140.80), mito=(36.37, 140.47), tsuchiura=(36.08, 140.2),
         utsunomiya=(36.56, 139.88), oyama=(36.31, 139.80), takasaki=(36.32, 139.0), maebashi=(36.42, 139.08), kumagaya=(36.15, 139.39), omiya=(35.9, 139.62), hachioji=(35.64, 139.32), otsuki=(35.61, 138.94), kofu=(35.67, 138.57),
         odawara=(35.29, 139.16), atami=(35.10, 139.03), numazu=(35.12, 138.86), fujisawa=(35.35, 139.47), yokosuka=(35.27, 139.66), tateyama=(35.00, 139.88), kisarazu=(35.38, 139.94), mobara=(35.43, 140.28), katsuura=(35.17, 140.27),
         kashiwa=(35.86, 139.97), hitachi=(36.6, 140.62), nikko=(36.75, 139.6), kashima=(35.97, 140.62), chichibu=(35.99, 139.08), kawagoe=(35.92, 139.46), tachikawa=(35.72, 139.45), ome=(35.79, 139.25), kiryu=(36.41, 139.36), togane=(35.56, 140.37))
RAIL = """tokyo-kawasaki-yokohama-fujisawa-odawara-atami-numazu tokyo-tachikawa-hachioji-otsuki-kofu tokyo-omiya-kumagaya-takasaki-maebashi-kiryu-oyama omiya-oyama-utsunomiya-nikko tokyo-kashiwa-tsuchiura-mito-hitachi mito-oyama
mito-kashima tokyo-chiba-narita-kashima narita-choshi chiba-togane-choshi chiba-mobara-katsuura-tateyama chiba-kisarazu-tateyama yokohama-yokosuka-fujisawa yokohama-hachioji-kawagoe-omiya-kashiwa tachikawa-ome kumagaya-chichibu togane-mobara tokyo-kawagoe""".split()
COAST = [(141.05, 37.0), (140.80, 36.72), (140.68, 36.5), (140.62, 36.3), (140.70, 35.98), (140.90, 35.74), (140.62, 35.66), (140.45, 35.42), (140.42, 35.22), (140.30, 35.08), (140.05, 35.03), (139.88, 34.88), (139.77, 34.97), (139.83, 35.15), (139.82, 35.32), (139.94, 35.46), (140.07, 35.57),
         (139.98, 35.65), (139.82, 35.61), (139.77, 35.50), (139.72, 35.42), (139.70, 35.32), (139.73, 35.22), (139.62, 35.14), (139.57, 35.27), (139.45, 35.29), (139.25, 35.26), (139.16, 35.20), (139.12, 35.05), (139.12, 34.85), (138.95, 34.62), (138.76, 34.70), (138.79, 35.0), (138.84, 35.07), (138.65, 35.10), (138.52, 34.95), (138.3, 34.9), (138.3, 37.0)]
xy = lambda la, lo: ((lo - 139.68) / 1.30 * 1.0, (la - 35.82) / 1.30 * 1.228)          # one degree north is 1.228 times one degree east here


def inside(p, poly):
    x, y = p[:, 0], p[:, 1]
    c = np.zeros(len(p), bool)
    for (x1, y1), (x2, y2) in zip(poly, np.roll(poly, -1, 0)):
        c ^= ((y1 > y) != (y2 > y)) & (x < (x2 - x1) * (y - y1) / (y2 - y1 + 1e-12) + x1)
    return c


def main(out, n=1500, steps=420, g=1.8, I0=2., seed=3, dt=.06):
    q = np.random.default_rng(seed)
    co = np.array([xy(a, o) for o, a in COAST])
    tw = np.array([xy(*v) for v in T.values()])
    names = list(T)
    h = .048
    gx = np.array([(x + (j % 2) * h / 2, y) for j, y in enumerate(np.arange(-1.2, 1.2, h * .87)) for x in np.arange(-1.1, 1.1, h)])
    gx += q.normal(size=gx.shape) * h * .17
    gx = gx[inside(gx, co)]
    d = np.linalg.norm(gx[:, None] - tw[None], axis=2).min(1)
    P = np.vstack([tw, gx[d > h * .55]])
    S = np.vstack([Delaunay(P).simplices[:, [a, b]] for a, b in ((0, 1), (1, 2), (0, 2))])
    E = np.unique(np.sort(S, 1), axis=0)
    L = np.linalg.norm(P[E[:, 0]] - P[E[:, 1]], axis=1)
    mid = (P[E[:, 0]] + P[E[:, 1]]) / 2
    ok = (L < h * 2.2) & inside(mid, co)
    E, L, mid = E[ok], L[ok], mid[ok]
    N = len(P)
    hill = np.clip((-.35 - mid[:, 0] - .55 * (mid[:, 1] > .15) * 0) * 2.2, 0, 1) * np.clip(1.1 - np.abs(mid[:, 1] - .1), 0, 1) + np.clip((mid[:, 1] - .62) * 3, 0, 1)          # mountains west and north = light
    cost = L * (1 + 1.3 * np.clip(hill, 0, 1))
    A = coo_matrix((np.r_[cost, cost], (np.r_[E[:, 0], E[:, 1]], np.r_[E[:, 1], E[:, 0]])), (N, N)).tocsr()
    G = dijkstra(A, indices=0)
    live = np.isfinite(G)
    G = np.where(live, G, 9) / G[live].max()
    print(N, "nodes", len(E), "edges", "cut off:", (~live).sum(), "towns ok", live[:36].all())
    D = np.full(len(E), 1.) * q.uniform(.7, 1.3, len(E))
    H = [D.copy()]
    keep = np.unique(np.round(np.geomspace(4, steps, 40)).astype(int))
    k0 = 36
    r, c = E[:, 0], E[:, 1]
    for s in range(1, steps + 1):
        w = D / cost
        M = coo_matrix((np.r_[-w, -w, w, w, np.full(N, 1e-9)], (np.r_[r, c, r, c, np.arange(N)], np.r_[c, r, r, c, np.arange(N)])), (N, N)).tocsc()
        B = np.zeros((N, k0))                                  # every town sends to another one; the mean of all these journeys feeds the tubes
        to = (np.arange(k0) + q.integers(1, k0, k0)) % k0
        B[np.arange(k0), np.arange(k0)] += I0
        B[to, np.arange(k0)] -= I0
        p = splu(M).solve(B)
        Q = np.abs(w[:, None] * (p[r] - p[c])) ** g
        D = np.maximum(D + dt * ((Q / (1 + Q)).mean(1) * 2.2 - D), 1e-7)
        if s in keep:
            H.append(D.copy())
    R = np.array([(names.index(a), names.index(b)) for l in RAIL for a, b in zip(l.split("-"), l.split("-")[1:])])
    np.savez_compressed(out, P=P.astype(np.float32), E=E.astype(np.int16), D=np.array(H, np.float32), G=G.astype(np.float32), C=np.arange(36), R=R, coast=co.astype(np.float32))
    on = D > .02
    print("tubes left", on.sum(), "length", L[on].sum())


if __name__ == "__main__":
    main(sys.argv[1])
