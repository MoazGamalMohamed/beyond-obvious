"""corner.py OUT.json : charges at corners, counted from the density of the electrons. No topological number is used.

(a) square sheet with quarter turns (Benalcazar-Bernevig-Hughes 2017): four orbitals in a cell, hoppings gamma inside, lambda between cells, half a flux quantum through every square.
Results: energies of a finite piece, the charge in every quarter of the sheet after the energies are filled, the number of states below the gap,
and the same with random energies of the atoms that keep the quarter turns or break them."""
import json
import sys
import numpy as np


def quad(N, g, l, dis=None, stag=0., eps=1e-4):
    """cell orbitals: 1 (0,0), 2 (1,0), 3 (1,1), 4 (0,1); one bond in every square has a minus sign (flux one half)"""
    idx = lambda x, y, a: 4 * (x * N + y) + a; H = np.zeros((4 * N * N,) * 2); pos = np.zeros((4 * N * N, 2))
    def b(i, j, t): H[i, j] += t; H[j, i] += t
    for x in range(N):
        for y in range(N):
            i = [idx(x, y, a) for a in range(4)]; b(i[0], i[1], g); b(i[3], i[2], -g); b(i[0], i[3], g); b(i[1], i[2], g)
            for a, p in enumerate(((0, 0), (.5, 0), (.5, .5), (0, .5))): pos[i[a]] = (x + p[0], y + p[1])
            if x + 1 < N: b(i[1], idx(x + 1, y, 0), l); b(i[2], idx(x + 1, y, 3), -l)
            if y + 1 < N: b(i[3], idx(x, y + 1, 0), l); b(i[2], idx(x, y + 1, 1), l)
    s = np.tile([1, -1, 1, -1], N * N); H += np.diag((stag + eps) * s); H += np.diag(dis) if dis is not None else 0; return H, pos, s


def bloch4(kx, ky, g, l):
    """the same sheet without borders, H(k), orbitals 1 2 3 4 as above"""
    a, b = g + l * np.exp(-1j * kx), g + l * np.exp(-1j * ky); H = np.zeros((4, 4), complex); H[0, 1] = a; H[3, 2] = -a; H[0, 3] = b; H[1, 2] = b; return H + H.conj().T


def nested(g, l, n=48):
    """centres nu_x(ky) of the two filled bands from the Wilson loop along x, then the loop along y of the band of centres with 0 < nu_x < 1/2 alone"""
    k = 2 * np.pi * np.arange(n) / n; F = np.array([[np.linalg.eigh(bloch4(x, y, g, l) + 1e-9 * np.diag([1, -1, 1, -1]))[1][:, :2] for y in k] for x in k]); nu = np.zeros((n, 2)); W = np.zeros((n, 4), complex)
    for j in range(n):
        P = np.eye(2, dtype=complex)
        for i in range(n): u, _, v = np.linalg.svd(F[(i + 1) % n, j].conj().T @ F[i, j]); P = u @ v @ P
        w, x = np.linalg.eig(P); f = np.angle(w) / (2 * np.pi); o = np.argsort(f); nu[j] = f[o]; W[j] = F[0, j] @ x[:, o[1]]; W[j] /= np.linalg.norm(W[j])
    p = np.angle(np.prod([np.vdot(W[(j + 1) % n], W[j]) for j in range(n)])) / (2 * np.pi); return k, nu, p % 1


if __name__ == '__main__':
    R = {}; N = 12; rng = np.random.default_rng(28)
    def corner(H, n, ion): e, v = np.linalg.eigh(H); rho = (v[:, :n] ** 2).sum(1); return e, v, ion - rho                            # charge: ions minus electrons
    q = lambda c: c.reshape(N, N, 4).sum(2)
    for name, g, l in (('empty', 1., .4), ('full', .4, 1.)):
        H, pos, s = quad(N, g, l); e, v, c = corner(H, 2 * N * N, .5); c4 = q(c); n0 = 2 * N * N
        R[name] = dict(levels=e[n0 - 30:n0 + 30].tolist(), corners=[float(c4[a, b].sum()) for a in (slice(0, 6), slice(6, 12)) for b in (slice(0, 6), slice(6, 12))], map=np.round(c4, 5).tolist(), states=np.round((v[:, n0 - 2:n0 + 2] ** 2).sum(1).reshape(N, N, 4).sum(2), 5).tolist()); print(name, np.round(R[name]['corners'], 5), 'four middle levels', e[n0 - 2:n0 + 2], 'next', e[n0 + 2])
    H, pos, s = quad(N, .4, 1.); R['gammas'] = []
    for g in np.round(np.arange(0, 2.01, .1), 2):
        M = 16; H, pos, s = quad(M, g, 1.); e, v = np.linalg.eigh(H); c = (.5 - (v[:, :2 * M * M] ** 2).sum(1)).reshape(M, M, 4).sum(2)[:M // 2, :M // 2].sum(); R['gammas'].append([float(g), float(abs(c)), float(e[2 * M * M + 2] - e[2 * M * M + 1]), float(e[2 * M * M])])
    print('gamma scan', [(a, round(b, 3)) for a, b, *_ in R['gammas']])
    R['dis'] = []
    for w in (0, .2, .4, .6):                                              # random energies: the corner charge is no longer exactly one half (nothing fixes it), and the levels leave the middle
        x = []
        for t in range(6):
            H, pos, s = quad(N, .4, 1., dis=w * (rng.random(4 * N * N) - .5)); e, v, c = corner(H, 2 * N * N, .5); x.append([abs(float(q(c)[:6, :6].sum())), float(abs(e[2 * N * N - 2:2 * N * N + 2]).max())])
        R['dis'].append([w, float(np.mean(x, 0)[0]), float(np.std(x, 0)[0]), float(np.mean(x, 0)[1])])
    print('random energies', R['dis'])
    # counting: random energies that keep the quarter turns, and random energies that do not. How many states lie below the gap, and which charge stands in each quarter?
    R['count'] = []
    for keep in (True, False):
        for t in range(6):
            d = rng.random((2 * N, 2 * N)) - .5
            if keep: d = sum(np.rot90(d, j) for j in range(4)) / 2
            H, pos, s = quad(N, .4, 1., eps=0.); H += np.diag(.6 * d[(2 * pos[:, 0]).astype(int), (2 * pos[:, 1]).astype(int)]); e, v = np.linalg.eigh(H); full = int(np.argmax(np.diff(e[n0 - 12:n0]))) + n0 - 11; c4 = q(.5 - (v[:, :full] ** 2).sum(1))
            R['count'].append(dict(keep=keep, missing=n0 - full, corners=[round(float(c4[a, b].sum()), 6) for a in (slice(0, 6), slice(6, 12)) for b in (slice(0, 6), slice(6, 12))], gap=float(e[full] - e[full - 1]))); print(R['count'][-1])
    R['nested'] = {}
    for name, g, l in (('empty', 1., .4), ('full', .4, 1.)): k, nu, p = nested(g, l); R['nested'][name] = dict(k=k.tolist(), nu=nu.tolist(), p=float(p)); print('nested loop', name, 'centres at ky = 0:', nu[0], 'second loop:', p)
    json.dump(R, open(sys.argv[1], 'w'))
