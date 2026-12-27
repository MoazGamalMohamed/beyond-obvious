"""problems.py OUT.json : the theorems and the problems of the notes of Lecture 23, checked by programs that do not use them.
 hand     nine speeds drawn by lot: the flux out of a cube round the point against the sign of det V (theorem of the charge)
 tilt     speeds and a tilt drawn by lot: does a direction exist in which both levels rise? Looked for direction by direction, against the length of the tilt vector (problem 2)
 states   the building at J = 1: states counted on a fine mesh, against E^2 / (2 pi^2 |det V|) for every point (theorem of the states)
 double   a point whose arrow turns twice: its charge, and the two points that a perturbation makes of it (problem 4)
 eight    the building: signs of the filled states at the eight special points against the number of the points (problem 5)
 film     a film of N floors: its Chern number from the curvature against the number of energies of a bare chain that lie below J (problem 7)
 vector   magnets with a centre drawn by lot: the mean Chern number of the slices along x, y, z against the places of the points (theorem of the Hall vector)
 dirac    a tap on top of a drain on the axis of a fourfold rotation: perturbations drawn by lot with and without the rotation (problem 10)
 angle    the building in a weak field: how many electrons does a flux quantum push out of a floor? Counted level by level, against the turn of the axion angle from floor to floor (theorem of the sloping angle)
 python3 problems.py OUT.json"""
import json, sys, time
import numpy as np
from model import *
from taps import census, wrap

PI = np.pi; T0 = time.time(); SG = np.array([sx, sy, sz])
def say(*a): print(*a, '%.0f s' % (time.time() - T0), flush=True)


def cube_flux(f, r=.5, n=14):
    """flux (in units of 2 pi) out of the cube |q| < r of the lower state of the 2 x 2 matrix f(q)"""
    t = np.linspace(-r, r, n + 1); s = 0.
    for a in range(3):
        b, c = [(1, 2), (2, 0), (0, 1)][a]
        for sign in (1, -1):
            K = np.zeros((n + 1, n + 1, 3)); K[..., a] = sign * r; K[..., b], K[..., c] = np.meshgrid(t, t, indexing='ij'); u = np.linalg.eigh(f(K))[1][..., :1]; x, y = link(u[:-1], u[1:]), link(u[:, :-1], u[:, 1:])
            s += sign * -np.angle(x[:, :-1] * y[1:] * x[:, 1:].conj() * y[:-1].conj()).sum() / (2 * PI)
    return float(s)


def hand(rng, n):
    bad = 0; up = 0
    for _ in range(n): V = rng.normal(size=(3, 3)); w = rng.normal(size=3); f = lambda q: np.einsum('...i,ijk->...jk', q @ V.T, SG) + (q @ w)[..., None, None] * s0; c = round(cube_flux(f)); bad += c != np.sign(np.linalg.det(V)); up += c == 1
    return dict(points=n, taps=int(up), wrong=int(bad))


def tilt(rng, n):
    """h(q) = w.q +- |V q|. Search for the largest |w.q| / |V q|: 40000 directions, then closer and closer round the best one; formula: length of (V^T)^-1 w"""
    i = np.arange(40000) + .5; th = np.arccos(1 - 2 * i / 40000); ph = PI * (1 + 5 ** .5) * i; D = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], -1); row = []
    for _ in range(n):
        V = rng.normal(size=(3, 3)); w = rng.normal(size=3) * rng.uniform(.1, 1.2); f = lambda D: np.abs(D @ w) / np.linalg.norm(D @ V.T, axis=1); b = D[f(D).argmax()]; s = .05
        for _ in range(40): X = np.vstack([b, b + s * rng.normal(size=(600, 3))]); b = X[f(X).argmax()]; s *= .7
        row.append([float(f(b[None])[0]), float(np.linalg.norm(np.linalg.solve(V.T, w)))])
    r = np.array(row); return dict(crystals=n, over=int((r[:, 1] > 1).sum()), same=int(((r[:, 0] > 1) == (r[:, 1] > 1)).sum()), worst=float(np.abs(r[:, 0] / r[:, 1] - 1).max()))


def states(n=121):
    """number of states per cell between -e and e"""
    h = building(1.); P = points(h); out = []
    for e in (.02, .04, .08, .16):
        N = 0.; F = 0.
        for k, q, s, d, E0 in P:
            V = cone(h, k, 2)[0]; r = 1.7 * e / np.linalg.svd(V)[1].min(); t = (np.arange(n) + .5) / n * 2 * r - r; G = np.stack(np.meshgrid(t, t, t, indexing='ij'), -1).reshape(-1, 3); E = np.concatenate([np.linalg.eigvalsh(bloch(h, k + g)) for g in np.array_split(G, 60)])
            N += (np.abs(E - E0) < e).sum() * (2 * r / n) ** 3 / (2 * PI) ** 3; F += 2 * 4 * PI / 3 * e ** 3 / (2 * PI) ** 3 / abs(np.linalg.det(V))
        out.append([e, float(N), float(F)])
    return dict(rows=out, points=len(P))


def double(d=.04):
    f = lambda x: lambda q: np.einsum('...i,ijk->...jk', np.stack([q[..., 0] ** 2 - q[..., 1] ** 2 + x, 2 * q[..., 0] * q[..., 1], q[..., 2]], -1), SG); g = f(d); r = np.sqrt(d); return dict(whole=round(cube_flux(f(0.), .5, 24), 6), after=round(cube_flux(g, .5, 24), 6), parts=[round(cube_flux(lambda q: g(q + np.array([0, s * r, 0])), .1), 6) for s in (1, -1)])


def eight():
    C = kr(sx, s0); out = []
    for J in (.3, .7, 1., 1.3, 1.7):
        h = building(J); worst = max(np.abs(C @ bloch(h, -k) @ C - bloch(h, k)).max() for k in np.random.default_rng(1).uniform(-3, 3, (5, 3))); s = 1
        for q in np.ndindex(2, 2, 2): u = np.linalg.eigh(bloch(h, PI * np.array(q)))[1][:, :2]; s *= int(np.sign(np.linalg.det(u.conj().T @ C @ u).real))
        out.append([J, s, len(points(h)), float(worst)])
    return out


def film(N, J, M=36):
    """N floors with a hard floor and roof. Chern number from the phases round the tiles; formula: minus the number of singular values of the bare chain (t1 on the floor, t2 between two floors) that are smaller than J"""
    h = building(J); s = {}
    for (a, b, c), x in h.items(): s[(a, b)] = s.get((a, b), 0) + kr(np.eye(N, k=-c), x)
    A = P['t1'] * np.eye(N) + P['t2'] * np.eye(N, k=-1); e = np.linalg.svd(A, compute_uv=False); g = np.linspace(-1, 1, 61) * .9; G = np.stack(np.meshgrid(g, [0.], indexing='ij'), -1)[:, 0]
    return dict(N=N, J=J, C=round(chern(s, N=M), 4), formula=-int((e < J).sum()), gap=float(direct(s, G).min()))


def vector(rng, n, M=72):
    """mean over the slices of the whole number of each slice; formula: number of the slice at k = 0 minus sum of charge x place / 2 pi"""
    row = []
    while len(row) < n:
        h = lot(rng, 'centre'); Q, bad = census(h, 2, 30)
        if bad: continue
        F, g = tiles(h, 2, M)
        for a in range(3): c = np.rint(F[a].sum(axis=tuple(i for i in range(3) if i != a))); f = c[0] + sum(b * (((2 * PI + g[a][0] - p[a]) % (2 * PI)) / 2 / PI) for p, b in Q); row.append([float(c.mean()), float(f)])
    r = np.array(row); return dict(rows=r.round(4).tolist(), worst=float(np.abs(r[:, 0] - r[:, 1]).max()))


def dirac(rng, n=40):
    """order s up, p up (it turns one time more), s down, p down. H = m(k) tau_z + sin kx sigma_z tau_x - sin ky tau_y, m = 2.5 - cos kx - cos ky - cos kz: on the axis the levels are +-(1/2 - cos kz), each of them twice, and they
    cross at kz = +- pi/3. A perturbation x0 + x1 sin kz, drawn by lot, is averaged over the film and the centre (tau_z), in the first group also over the fourfold rotation. The smallest gap is looked for in all three momenta"""
    from scipy.optimize import minimize
    tz, tx, ty = kr(s0, sz), kr(s0, sx), kr(s0, sy); R = np.diag(np.exp(-1j * PI / 4 * np.array([1, 3, -1, -3]))); U = kr(-1j * sy, s0); c = lambda a: np.asarray(a)[..., None, None]
    H = lambda k: c(2.5 - np.cos(k[..., 0]) - np.cos(k[..., 1]) - np.cos(k[..., 2])) * tz + c(np.sin(k[..., 0])) * (kr(sz, sx)) - c(np.sin(k[..., 1])) * ty
    q = rng.uniform(-3, 3, (6, 3)); rk = np.stack([-q[:, 1], q[:, 0], q[:, 2]], -1); out = dict(keeps=[float(np.abs(U @ H(q).conj() @ U.conj().T - H(-q)).max()), float(np.abs(tz @ H(q) @ tz - H(-q)).max()), float(np.abs(R @ H(q) @ R.conj().T - H(rk)).max())])
    even3 = lambda x, s: (x + s * U @ x.conj() @ U.conj().T) / 2; mid = lambda x, s: (x + s * tz @ x @ tz) / 2; z = np.linspace(0, PI, 801); axis = np.stack([0 * z, 0 * z, z], -1)
    for name in ('rotation kept', 'rotation broken'):
        g = []
        for _ in range(n):
            X = []
            for s in (1, -1):
                x = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); x = mid(even3(.15 * (x + x.conj().T) / 2, s), s)
                if name == 'rotation kept': x = sum(np.linalg.matrix_power(R, i) @ x @ np.linalg.matrix_power(R, i).conj().T for i in range(4)) / 4
                X.append(x)
            G = lambda k: (lambda E: E[..., 2] - E[..., 1])(np.linalg.eigvalsh(H(np.asarray(k)) + X[0] + c(np.sin(np.asarray(k)[..., 2])) * X[1])); b = axis[G(axis).argmin()]
            g.append(float(min(minimize(G, b + d, method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-11, maxiter=900)).fun for d in (np.zeros(3), np.array([.05, .02, 0]), np.array([-.03, .06, 0])))))
        out[name] = [min(g), max(g)]
    return out



def in_field(h, q, kz):
    """the crystal h with the flux 1/q (in units of h/e) in every cell, field along +z, charge -e, kx = ky = 0: a matrix of q cells along x for every k_z"""
    m = len(next(iter(h.values()))); kz = np.asarray(kz, float); H = np.zeros((len(kz), q * m, q * m), complex)
    for (dx, dy, dz), M in h.items():
        for x in range(q): y = (x + dx) % q; H[:, y * m:(y + 1) * m, x * m:(x + 1) * m] += (np.exp(-1j * kz * dz) * np.exp(-2j * PI / q * (x + dx / 2) * dy))[:, None, None] * M
    return H


def angle(J=1., qs=(12, 24, 48), nz=720):
    """electrons per cell of a floor below the points: two without a field; what a weak field adds, for every flux quantum"""
    K = float(np.arccos((J * J - P['t1'] ** 2 - P['t2'] ** 2) / (2 * P['t1'] * P['t2']))); kz = 2 * PI * (np.arange(nz) + .5) / nz; rows = []
    for q in qs:
        n = np.concatenate([(np.linalg.eigvalsh(in_field(building(J), q, z)) < 0).sum(1) for z in np.array_split(kz, 24)]); painted = (kz > K) & (kz < 2 * PI - K)
        rows.append(dict(q=q, added=float((n / q - 2).mean() * q), inside=int(np.median(n[painted] - 2 * q)), outside=int(np.median(n[~painted] - 2 * q))))
    return dict(J=J, K=K, formula=-(1 - K / PI), turn=-2 * (PI - K), rows=rows)

if __name__ == '__main__':
    rng = np.random.default_rng(23); res = {}
    res['hand'] = hand(rng, 200); say('hand', res['hand']); res['tilt'] = tilt(rng, 200); say('tilt', res['tilt']); res['double'] = double(); say('double', res['double']); res['eight'] = eight(); say('eight', res['eight'])
    res['dirac'] = dirac(rng); say('dirac', res['dirac']); res['states'] = states(); say('states', res['states'])
    res['film'] = [film(N, J) for J in (.8, 1.2) for N in range(1, 13)]; say('film', [(r['J'], r['N'], r['C'], r['formula'], round(r['gap'], 3)) for r in res['film']])
    res['angle'] = angle(); say('angle', res['angle'])
    res['vector'] = vector(rng, 24); say('vector', res['vector']['rows'][:6], res['vector']['worst']); json.dump(res, open(sys.argv[1], 'w'))
