"""gyro.py OUT.json : a sheet of small spinning tops joined by springs; every top hangs and its end moves in a plane (Nash and others 2015).
A spring pulls straight, but a spinning top moves at a right angle to the pull. With psi = x + i y for the place of the end of a top:
   i d psi_p/dt = W psi_p + (K/2) sum over neighbours q of [ (psi_p - psi_q) + exp(2 i a_pq) (psi_p* - psi_q*) ],     a_pq = direction of the spring.
1. frequencies of a honeycomb sheet and of a sheet without any order (three springs at every top, places drawn at random; Mitchell and others 2018), and where every vibration sits.
2. film: one top on the edge is shaken with a frequency inside the gap; the edge has a bite. Only the equations of motion are used, no Chern number."""
import json
import os
import sys
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
from scipy.spatial import Delaunay

W, K = 1., 1.; rng = np.random.default_rng(5)


def honeycomb(R0=13.):
    a1, a2 = np.array([3 ** .5, 0]), np.array([3 ** .5 / 2, 1.5]); P = np.array([i * a1 + j * a2 + s for i in range(-20, 21) for j in range(-20, 21) for s in (np.zeros(2), np.array([0, 1.]))]); return P[np.linalg.norm(P, axis=1) < R0]


def random_sheet(R0=13.):
    """points spread at random with a smallest distance; the centres of the triangles between them get three springs each (their edges are the edges of the cells)"""
    S = []
    for q in rng.uniform(-R0 - 2, R0 + 2, (6000, 2)):
        if np.hypot(*q) < R0 + 2 and (not S or np.hypot(*(np.array(S) - q).T).min() > 1.24): S.append(q)
    S = np.array(S)
    for _ in range(3):                                                                                       # Lloyd: every point moves to the middle of its neighbours
        T = Delaunay(S); I, J = T.vertex_neighbor_vertices; S = np.array([S[J[I[k]:I[k + 1]]].mean(0) if np.hypot(*S[k]) < R0 else S[k] for k in range(len(S))])
    T = Delaunay(S); C = S[T.simplices].mean(1); N = {tuple(sorted((i, int(j)))) for i, x in enumerate(T.neighbors) for j in x if j >= 0}; return C, N


def cut(P, bonds, R0=12.):
    """a round sheet with a bite; tops with fewer than two springs are taken away"""
    ok = (np.linalg.norm(P, axis=1) < R0) & ~((np.linalg.norm(P - np.array([R0, 0]), axis=1) < 4.6))
    while True:
        deg = np.zeros(len(P), int)
        for i, j in bonds:
            if ok[i] and ok[j]: deg[i] += 1; deg[j] += 1
        bad = ok & (deg < 2)
        if not bad.any(): break
        ok &= ~bad
    new = np.cumsum(ok) - 1; return P[ok], [(int(new[i]), int(new[j])) for i, j in bonds if ok[i] and ok[j]]


def matrix(P, bonds):
    n = len(P); A = np.zeros((n, n), complex); B = np.zeros((n, n), complex); A[range(n), range(n)] = W
    for i, j in bonds:
        t = np.exp(2j * np.arctan2(*(P[j] - P[i])[::-1]))
        for p, q in ((i, j), (j, i)): A[p, p] += K / 2; A[p, q] -= K / 2; B[p, p] += K / 2 * t; B[p, q] -= K / 2 * t
    return A, B


R = {}
for name in ('honeycomb', 'random'):
    if name == 'honeycomb':
        P = honeycomb(); D = np.linalg.norm(P[:, None] - P[None], axis=-1); bonds = [(int(i), int(j)) for i, j in zip(*np.where(np.triu(abs(D - 1) < .01)))]
    else: P, bonds = random_sheet()
    P, bonds = cut(P, bonds); A, B = matrix(P, bonds); n = len(P); k2, U = np.linalg.eigh(np.block([[A, B], [B.conj(), A.conj()]])); assert k2.min() > 0
    root = (U * k2 ** .5) @ U.conj().T; sign = np.r_[np.ones(n), -np.ones(n)]; e, x = np.linalg.eigh(root @ (sign[:, None] * root)); w = sign[:, None] * (root @ x)      # the energy is positive, so all frequencies are real
    s = np.argsort(e); s = s[e[s] > 0]; f = e[s]; p = abs(w[:n, s]) ** 2 + abs(w[n:, s]) ** 2; p /= p.sum(0)
    deg = np.zeros(n, int); nb = [[] for _ in range(n)]
    for i, j in bonds: deg[i] += 1; deg[j] += 1; nb[i].append(j); nb[j].append(i)
    edge = deg < 3; near = edge.copy()
    for _ in range(3): near = near | np.array([any(near[q] for q in x) for x in nb])
    at = p[near].sum(0); inside = f[at < .5]; g = np.diff(np.sort(inside)); j = np.argmax(np.where((np.sort(inside)[:-1] > 1.5) & (np.sort(inside)[1:] < 3.2), g, 0)); lo, hi = np.sort(inside)[j], np.sort(inside)[j + 1]
    print(name, 'tops', n, 'frequencies', f.min().round(3), f.max().round(3), 'gap of the inner vibrations', lo.round(3), hi.round(3), 'vibrations inside it', int(((f > lo) & (f < hi)).sum()), 'all near the edge:', at[(f > lo) & (f < hi)].min().round(2))
    f0 = (lo + hi) / 2; start = int(np.argmin(np.where(edge, np.linalg.norm(P - np.array([0, -12.]), axis=1), 99))); frames, angle = [], []; dt = .05; t = np.arange(0, 150 + dt / 2, dt)
    # forward in time: the equations are linear, so every vibration answers the shaking on its own (sum over small steps of time), and the sum of all vibrations is the movement of the sheet
    push = .5 * np.exp(-((t - 13) / 5) ** 2) * np.exp(-1j * f0 * t); inv = x.conj().T @ ((U / k2 ** .5) @ U.conj().T) * sign; a0, b0 = -1j * inv[:, start], 1j * inv[:, n + start]; rot = np.exp(-1j * e * dt); c = np.zeros(2 * n, complex)
    for step in range(len(t)):
        if step % 60 == 0:
            psi = (w @ c)[:n]; q = abs(psi) ** 2; frames.append(np.round(100 * abs(psi) / max(1e-9, abs(psi).max()) * min(1, t[step] / 9)).astype(int).tolist()); angle.append([float(t[step]), float(np.angle((q * np.exp(1j * np.arctan2(P[:, 1], P[:, 0]))).sum())), float(q[near].sum() / max(q.sum(), 1e-12))])
        if step + 1 < len(t): f1 = lambda k: a0 * push[k] + b0 * push[k].conj(); c = rot * (c + dt / 2 * f1(step)) + dt / 2 * f1(step + 1)
    print('  angle of the wave (turns)', np.round(np.unwrap([a[1] for a in angle[4:]]) / 2 / np.pi, 2)[::4].tolist(), 'share near the edge at the end', round(angle[-1][2], 3))
    R[name] = dict(P=P.round(2).tolist(), bonds=bonds, f=[[round(float(x), 4), round(float(y), 2)] for x, y in zip(f, at)], gap=[float(lo), float(hi)], drive=float(f0), start=start, frames=frames, angle=angle)
json.dump(R, open(sys.argv[1], 'w'), separators=(',', ':'))
