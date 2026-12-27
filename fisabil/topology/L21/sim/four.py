"""four.py OUT.json [HOWMANY] [SEED] : crystals drawn by lot; five programs that share nothing but the crystal say odd or even.
1 flow      places of the packets on the ring, k from 0 to pi, counted with the jumping line of Soluyanov and Vanderbilt
2 middle    Fu and Kane's formula, read as the middle between the partners: Pfaffians at the four special momenta
3 tiles     Fukui and Hatsugai: whole numbers on the tiles of half of the doughnut
4 edge      Schroedinger's equation for a sheet with a border: electrons that leave or enter the filled sea at the border, k from 0 to pi
5 signs     only if the crystal has a centre of symmetry: the product of the signs of the filled pairs at the four special momenta"""
import json, os, sys
import numpy as np
from model import *


def tiles(h, N=40):
    """Fukui and Hatsugai 2007. k1 = 2 pi i / N, i = 0..N, k2 = pi j / (N/2), j = 0..N/2. On the lines j = 0 and N/2 the states at -k1 are the film played backwards of those at k1."""
    J = N // 2; k1 = 2 * np.pi * np.arange(N) / N; k2 = np.pi * np.arange(J + 1) / J; u = filled(h, k1[:, None], k2[None, :]); n = u.shape[-1]; U = turn(u.shape[-2] // 2)
    for j in (0, J):
        for i in (0, N // 2):                                            # special momentum: second of the pair = film played backwards of the first
            v = u[i, j]; out = []
            while len(out) < n:
                for c in v.T:
                    for o in out: c = c - o * (o.conj() @ c)
                    if np.linalg.norm(c) > 1e-6: break
                a = c / np.linalg.norm(c); out += [a, U @ a.conj()]
            u[i, j] = np.array(out).T
        for i in range(1, N // 2): u[N - i, j] = U @ u[i, j].conj()
    d = lambda a, b: np.linalg.det(a.conj().swapaxes(-1, -2) @ b); r = np.roll(u, -1, 0)
    L1, L2 = d(u, r), d(u[:, :-1], u[:, 1:]); L1 /= abs(L1); L2 /= abs(L2); A1, A2 = np.angle(L1), np.angle(L2)
    for j in (0, J): A1[J:, j] = A1[:J, j][::-1]                             # the step from -k1 - 1 to -k1 is the film of the step from k1 to k1 + 1: the same angle, also when it is exactly pi and rounding would choose the sign
    F = np.angle(L1[:, :-1] * np.roll(L2, -1, 0) * L1[:, 1:].conj() * L2.conj()); C = np.roll(A2, -1, 0) - A2 - (A1[:, 1:] - A1[:, :-1]); return int(np.rint((F - C) / (2 * np.pi)).sum()) % 2


def edge(h, W=36, N=361):
    """Charge of the filled states in the upper half of the sheet: it changes slowly with k, and jumps by one whenever a state of the border passes the chosen energy."""
    g = 2 * np.pi * np.arange(24) / 24; E = np.linalg.eigvalsh(bloch(h, g[:, None], g[None, :])); n = E.shape[-1] // 2; lo, hi = E[..., n - 1].max(), E[..., n].min(); mu = (lo + hi) / 2
    q = 2 * n; Q = []
    for k in np.linspace(0, np.pi, N):
        e, v = np.linalg.eigh(strip(h, k, W, {W - 1: .37 * (hi - lo) * np.eye(q)})); f = v[:, e < mu]; Q.append(float((abs(f[:W * q // 2]) ** 2).sum()))
    d = np.abs(np.diff(Q)); near = float(np.abs(d - np.rint(d)).max()); return int(np.rint(d).sum()) % 2, near


def one(i, seed, centre):
    rng = np.random.default_rng([seed, i, int(centre)]); n = 2
    while True:
        x = chance(rng, n, size=rng.uniform(.3, 1.1), centre=centre); h, P = x if centre else (x, None)
        if i % 4: a = rng.uniform(1, 2.5); s = sandwich(rng.uniform(-9.5, 1.5) * a, a, rng.uniform(1, 2) * a); h = {d: h[d] + s.get(d, 0) for d in h}     # three of four: the sandwich of Lecture 20 plus bridges drawn by lot
        g = gap(h)
        if g[0] > .8: break
    K = np.linspace(0, np.pi, 121); r = dict(gap=round(float(g[0]), 3), flow=crossings([places(h, k, 48) for k in K])[0], middle=midpoint(h, 48, 81)[0], tiles=tiles(h)); r['edge'], r['near'] = edge(h)
    if centre:
        s = 1
        for a in (0, np.pi):
            for b in (0, np.pi):
                u = filled(h, a, b); x = np.sort(np.linalg.eigvalsh(u.conj().T @ np.diag(P) @ u)); s *= np.prod(np.sign(x[::2]))
        r['signs'] = int(s < 0)
    r['turn'] = round(max(float(np.abs(x[:n, n:]).max()) for x in h.values()), 2); return r


if __name__ == '__main__':
    out = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 100; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    from multiprocessing import Pool
    with Pool(int(os.environ.get('JOBS', '2'))) as p: A = p.starmap(one, [(i, seed, c) for c in (False, True) for i in range(N)])
    G, C = A[:N], A[N:]; keys = ['flow', 'middle', 'tiles', 'edge']
    for name, S, ks in (('no centre', G, keys), ('with a centre', C, keys + ['signs'])):
        bad = [i for i, r in enumerate(S) if len({r[k] for k in ks}) > 1]
        print(f"{name}: {len(S)} crystals, odd {sum(r['flow'] for r in S)}, even {sum(1 - r['flow'] for r in S)}; programs {len(ks)}; crystals on which they differ: {bad}; largest distance of a jump at the border from a whole number {max(r['near'] for r in S):.2f}; smallest gap {min(r['gap'] for r in S)}")
        for i in bad: print('   ', i, S[i])
    json.dump({'free': G, 'centre': C}, open(out, 'w'))
