"""source.py OUT : where the curvature comes from, when the whole number changes, and what the curvature does (Lecture 7; Dirac 1931, Berry 1984, Roushan et al. and Schroer et al. 2014).
  lamp     one touching point, H = x sigma_x + y sigma_y + z sigma_z. 300 closed bodies, dented by dice, some with the point inside, some without: sum of the phases of their 1280 triangles; whether the point is inside is decided by a ray that counts walls
  tables   four levels, H = A0 + x A1 + y A2 + z A3 with random tables. All points where the two lowest levels touch are searched for; whole number of the lowest level on balls of growing radius against the points inside
  knob     the crystal of tiles.py: whole number and smallest gap against the knob delta, also with the bridges of the article of 2023 (Yi et al.) (t0 = 0.09, tso = 0.05)
  push     Schroedinger's equation: in a random crystal with three levels kx moves at the constant speed v. The sideways push on ky, <dH/dky> less the slope of the energy, against hbar v times the curvature; its sum over the whole surface"""
import sys, json, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tiles import np, PI, S, sheet, dice, tiles, net, states, curvature, nearest
from boxes import ball
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/source'; quick = 'quick' in sys.argv; (B3, T3), (B4, T4) = ball(3), ball(4)


def number(H, V, T):
    """whole number of the lowest level on a closed body made of triangles"""
    n = np.linalg.eigh(H(V))[1][..., 0]; o = lambda i, j: (n[T[:, i]].conj() * n[T[:, j]]).sum(-1); return float(-np.angle(o(0, 1) * o(1, 2) * o(2, 0)).sum() / 2 / PI)


def inside(p, V, T, rng):
    """a ray from p in a direction by dice: odd number of walls = inside"""
    d = rng.normal(size=3); a, u, w = V[T[:, 0]], V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]; h = np.cross(d, w); q = 1 / (u * h).sum(1); s = p - a; x = q * (s * h).sum(1); c = np.cross(s, u); y = q * (c @ d); t = q * (w * c).sum(1); return int(((x > 0) & (y > 0) & (x + y < 1) & (t > 0)).sum()) % 2


def touching(A, rng, starts, R):
    """points where the two lowest levels of A0 + x A1 + y A2 + z A3 are equal: Newton steps in the plane of these two states"""
    P = rng.normal(size=(starts, 3)) * R / 1.5
    for _ in range(60):
        V = np.linalg.eigh(A[0] + np.einsum('pi,ijk->pjk', P, A[1:]))[1][..., :2]; h = np.einsum('pji,kjl,plm->pkim', V.conj(), A, V); dv = lambda M: np.stack([M[..., 0, 1].real, -M[..., 0, 1].imag, (M[..., 0, 0] - M[..., 1, 1]).real / 2], -1); d = dv(h[:, 0] + np.einsum('pi,pijk->pjk', P, h[:, 1:])); J = np.swapaxes(dv(h[:, 1:]), 1, 2); s = np.linalg.solve(J, d[..., None])[..., 0]; P = P - s * np.minimum(1, .5 / np.maximum(np.linalg.norm(s, axis=1), 1e-300))[:, None]
    E = np.linalg.eigvalsh(A[0] + np.einsum('pi,ijk->pjk', P, A[1:])); ok = (E[:, 1] - E[:, 0] < 1e-9) & (np.linalg.norm(P, axis=1) < R); out = []
    for p in P[ok]:
        if all(np.linalg.norm(p - q) > 1e-5 for q in out): out.append(p)
    return np.array(out).reshape(-1, 3)


def pushed(H, level, v, my, steps):
    """kx = v tau for one whole round after a smooth start; <dyH> - dyE at every moment"""
    ky = 2 * PI * np.arange(my) / my + .1; warm = 60.; T = 2 * PI / v; dt = (T + warm) / steps; kx = -v * warm / 2; E, V = states(H, np.full(my, kx), ky); p = V[..., level]; X, f = [], []
    for i in range(steps):
        t = (i + .5) * dt; vel = v * (1 if t > warm else (t / warm - np.sin(2 * PI * t / warm) / 2 / PI)); mid = kx + vel * dt / 2; E, V = states(H, np.full(my, mid), ky); half = lambda p: (V @ (np.exp(-.5j * E * dt)[..., None] * (np.conj(np.swapaxes(V, -1, -2)) @ p[..., None])))[..., 0]; p = half(p)
        if t > warm: D = H(np.full(my, mid), ky, 1); X.append(mid); f.append((np.einsum('pi,pij,pj->p', p.conj(), D, p) - np.einsum('pi,pij,pj->p', V[..., level].conj(), D, V[..., level])).real / v)
        p = half(p); kx += vel * dt
    return np.array(X), ky, np.array(f)


if __name__ == '__main__':
    t0 = time.time(); R = {}; rng = np.random.default_rng(1931); one = lambda P: np.einsum('pi,ijk->pjk', P, S); L = []
    for _ in range(60 if quick else 300): V = B3 * np.exp(.12 * rng.normal(size=len(B3)))[:, None] * rng.uniform(.6, 1.6, 3) + rng.normal(size=3) * .7; L.append([number(one, V, T3), inside(np.zeros(3), V, T3, rng), float(np.linalg.norm(V, axis=1).min()), float(np.linalg.norm(V, axis=1).max())])
    L = np.array(L); R['lamp'] = L.tolist(); print('%d dented bodies, touching point inside %d: sum of the phases / 2 pi with the point inside %.9f to %.9f, outside %.0e at most' % (len(L), L[:, 1].sum(), L[L[:, 1] == 1, 0].min(), L[L[:, 1] == 1, 0].max(), abs(L[L[:, 1] == 0, 0]).max())); R['tables'] = []; good = tot = 0
    for k in range(3 if quick else 12):
        g = rng.normal(size=(4, 4, 4)) + 1j * rng.normal(size=(4, 4, 4)); A = (g + np.conj(np.swapaxes(g, 1, 2))) / 2; H = lambda P: A[0] + np.einsum('pi,ijk->pjk', P, A[1:]); Q = touching(A, rng, 150 if quick else 400, 4.); c = [round(number(H, q + .02 * B3, T3)) for q in Q]; r = np.linalg.norm(Q, axis=1); rad = np.linspace(.1, 3.5, 35 if quick else 69); C = [number(H, B4 * x, T4) for x in rad]; want = [sum(s for s, z in zip(c, r) if z < x) for x in rad]; far = np.array([abs(r - x).min() > .03 if len(r) else True for x in rad]); good += int((np.round(C) == want)[far].sum()); tot += int(far.sum()); R['tables'].append(dict(radius=rad.tolist(), C=C, want=want, points=[[*map(float, q), s] for q, s in zip(Q, c)]))
    print('random tables with four levels: %d touching points, whole number on the ball = sum of the points inside for %d of %d balls' % (sum(len(q['points']) for q in R['tables']), good, tot)); R['knob'] = {}
    for name, b, a, D in (('ours', 1., 1., np.linspace(-6, 6, 60 if quick else 240)), ('article', .18, .1, np.linspace(-1, 1, 40 if quick else 160))):
        C = [float(tiles(states(sheet(d, b, a), *net(40, .013, .017))[1])[..., 0].sum() / 2 / PI) for d in D]; g = [float(min(np.diff(states(sheet(d, b, a), *net(40))[0], axis=-1).min(), 1e9)) for d in D]; R['knob'][name] = dict(delta=D.tolist(), C=C, gap=g); j = [i for i in range(len(D) - 1) if round(C[i]) != round(C[i + 1])]; print('knob, bridges %s: whole number jumps between' % name, ', '.join('%.3f and %.3f (%d to %d)' % (D[i], D[i + 1], round(C[i]), round(C[i + 1])) for i in j), '; the gap closes near', ', '.join('%.2f' % D[i] for i in range(1, len(D) - 1) if g[i] < g[i - 1] and g[i] <= g[i + 1] and g[i] < .1 * max(g)))
    H = dice(3, np.random.default_rng(8)); R['push'] = {}
    for level in (0, 1):
        X, ky, f = pushed(H, level, .02, 12 if quick else 40, 3000 if quick else 9000); F = curvature(H, *np.meshgrid(X, ky, indexing='ij'), H)[0][..., level]; C = f.mean() * 2 * PI; R['push'][str(level)] = dict(sum=float(C), formula=float(F.mean() * 2 * PI), rms=float(np.sqrt(((f - F) ** 2).mean())), largest=float(abs(F).max()), kx=X[::60].tolist(), ky=ky.tolist(), push=np.round(f[::60, ::4], 4).tolist(), F=np.round(F[::60, ::4], 4).tolist()); q = R['push'][str(level)]; print('sideways push, level %d: sum over the surface %.4f (curvature formula %.4f); point by point: distance %.3f of values up to %.2f' % (level + 1, q['sum'], q['formula'], q['rms'], q['largest']))
    json.dump(R, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
