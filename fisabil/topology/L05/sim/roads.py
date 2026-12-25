"""roads.py OUT : when are two insulators the same? (Lecture 5)
A square lattice with two orbitals on every atom. A material is a table of bridges: H(k) = d(k).sigma with d(k) = c_0 + sum_R [ c_R cos(k.R) + c'_R sin(k.R) ], R = the nearest and next nearest atoms; every c is an arrow drawn at random.
k = (k_x a, k_y a) are the two angles per step, both on a circle: a torus. The lower band is full; the gap is the smallest 2|d(k)| on the torus.
  pull    many random materials with a gap. The computer tries to pull the atoms of each one apart: it changes all bridges little by little so that their part of the energy shrinks, goes round every place where the
          gap becomes small, and may never close the gap on the way. That is proved for every step: between the points of the grid d cannot change by more than its largest slope times half the diagonal of a cell.
          Which materials end as single atoms? Only afterwards the arrow d/|d| is followed over the torus and its coverings Q of the ball are counted (signed area of the triangles / 4 pi), at the start and at the end
  walls   roads between materials of different Q: Newton's method finds the place (k_x, k_y, s) where the gap is zero; how many of all roads have one
  straight the same without detours: all bridges shrink to zero together. Is there a place without a gap on the way?
  map     a flat cut through the space of materials, 240 x 135 of them: the bridges are the same everywhere, the arrow c_0 of the atoms alone changes from place to place (its x part to the right, its y part upwards).
          The gap and Q of each; far from the middle the atoms win. Q of neighbours differs only where the gap between them closes
The program draws tables and measures gaps; it knows no theorem."""
import sys, json, time, base64, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/roads'; quick = 'quick' in sys.argv; Rs = [(1, 0), (0, 1), (1, 1), (1, -1)]; n = 1 + 2 * len(Rs)


def waves(x, y): return np.stack([np.ones_like(x)] + [f(x * r[0] + y * r[1]) for r in Rs for f in (np.cos, np.sin)], -1)                             # the nine functions of the angles that the bridges make
def slopes(x, y): return np.stack([np.stack([0 * x] + [g * f(x * r[0] + y * r[1]) for r in Rs for f, g in ((np.sin, -r[i]), (np.cos, r[i]))], -1) for i in (0, 1)])     # their derivatives along k_x and k_y
def torus(N): q = np.arange(N) * 2 * np.pi / N; return [v.ravel() for v in np.meshgrid(q, q, indexing='ij')]
def near(A, B):                                                                                  # smallest distance from the origin to the pieces of line from A to B (one for every place k)
    u = B - A; s = np.clip(-(A * u).sum(-1) / np.maximum((u * u).sum(-1), 1e-30), 0, 1); return np.sqrt((((A + s[..., None] * u)) ** 2).sum(-1)), s


def cover(D, N):                                                                                 # coverings of the ball by d/|d|; D: ... x N*N x 3
    m = (D / np.linalg.norm(D, axis=-1, keepdims=True)).reshape(*D.shape[:-2], N, N, 3); a, b, e, f = m, np.roll(m, -1, -3), np.roll(np.roll(m, -1, -3), -1, -2), np.roll(m, -1, -2); dot = lambda a, b: (a * b).sum(-1)
    om = lambda a, b, c: 2 * np.arctan2(dot(a, np.cross(b, c)), 1 + dot(a, b) + dot(b, c) + dot(c, a)); return (om(a, b, e) + om(a, e, f)).sum((-1, -2)) / 4 / np.pi


def zero(ca, cb, x, y, s):                                                                       # Newton: solve d(k_x, k_y, s) = 0 on the road from ca to cb
    for _ in range(40):
        c = (1 - s) * ca + s * cb; X, Y = np.array(x), np.array(y); d = waves(X, Y) @ c; g = slopes(X, Y); J = np.stack([g[0] @ c, g[1] @ c, waves(X, Y) @ (cb - ca)], 1)
        if np.linalg.norm(d) < 1e-13: break
        st = np.linalg.lstsq(J, -d, rcond=None)[0]; st *= min(1, .3 / np.abs(st).max()); x, y, s = x + st[0], y + st[1], s + st[2]
    return np.linalg.norm(d), s


size2 = lambda c: (c[:, 0] ** 2).sum(-1) + (c[:, 1:] ** 2).sum((-1, -2)) / 2                                # mean of |d|^2 over the torus
share = lambda c: (c[:, 1:] ** 2).sum((-1, -2)) / 2 / size2(c)                                       # part of it that belongs to the bridges: 0 = only atoms


def pull(C, W, SL, h, steps, frames, want=1.5):
    c = C / np.sqrt(size2(C))[:, None, None]; M = len(c); eta = np.full(M, .05); D = np.matmul(W, c); F = []; mask = np.r_[1., np.full(n - 1, .5)][None, :, None]
    slope = lambda c: np.sqrt(sum((np.matmul(s, c) ** 2).sum(-1) for s in SL)).max(1) * 1.03                                      # largest slope of d (3 percent in hand for places between the grid points)
    L = slope(c); old = np.full(M, -9.)
    for i in range(steps + 1):
        r2 = (D ** 2).sum(-1)
        if i % (steps // frames) == 0: F.append((share(c), 2 * np.sqrt(r2.min(1))))
        if i == steps: break
        b = 6 + 114 * (i / steps) ** 2; w = np.exp(-b * (r2 - r2.min(1, keepdims=True))); w /= w.sum(1, keepdims=True); g = 2 * np.matmul(W.T, w[..., None] * D) / mask - want * np.where(mask < 1, c, 0); g -= (g * c * mask).sum((1, 2))[:, None, None] * c; g /= np.sqrt(size2(g))[:, None, None] + 1e-12      # smaller bridges and a larger smallest gap, along the sphere of fixed mean energy
        new = c + eta[:, None, None] * g; new /= np.sqrt(size2(new))[:, None, None]; E = np.matmul(W, new); L2 = slope(new); u = E - D; s = np.clip(-(D * u).sum(-1) / np.maximum((u * u).sum(-1), 1e-30), 0, 1); low = np.sqrt(((D + s[..., None] * u) ** 2).sum(-1)).min(1)
        ok = low > np.maximum(L, L2) * h; c[ok], D[ok], L[ok] = new[ok], E[ok], L2[ok]; good = lambda c, D: (D ** 2).sum(-1).min(1) - want * share(c) / 2
        a = good(new, E); worse = a < old; old = np.where(ok, a, old); eta = np.where(ok & ~worse, np.minimum(eta * 1.1, .08), np.maximum(eta * .6, 1e-4))
    return c, D, F


def chart(nx, ny, seed=52, fine=48):                                                              # the map: gap and Q of nx x ny materials that share their bridges; the gap is followed from the best grid point down to its bottom (Gauss-Newton)
    rg = np.random.default_rng(seed); c = rg.normal(size=(n - 1, 3)) * .5; c /= np.sqrt((c ** 2).sum() / 2); X, Y = np.linspace(-2, 2, nx), np.linspace(-1.125, 1.125, ny); G, K = np.zeros((ny, nx)), np.zeros((ny, nx), int)
    q = torus(fine); part = (q[0] // (np.pi / 2) * 4 + q[1] // (np.pi / 2)).astype(int); b, bf = [(waves(*g)[:, 1:] @ c).astype(np.float32) for g in (torus(24), q)]
    for j in range(ny):
        P = np.stack([X, np.full(nx, Y[j]), 0 * X], -1)[:, None].astype(np.float32); K[j] = cover(b + P, 24).round(); r = np.linalg.norm(bf + P, axis=-1); r = np.where(part[None] == np.arange(16)[:, None, None], r[None], 9).argmin(-1).ravel(); P, x, y, best = np.tile(P, (16, 1, 1)), q[0][r], q[1][r], np.full(16 * nx, 9.)      # one start in each of 16 parts of the torus
        for _ in range(7):
            d = waves(x, y)[:, 1:] @ c + P[:, 0]; best = np.minimum(best, np.linalg.norm(d, axis=-1)); J = np.stack([g[:, 1:] @ c for g in slopes(x, y)], -1); A = np.einsum('kiu,kiv->kuv', J, J) + 1e-6 * np.eye(2); st = -np.linalg.solve(A, np.einsum('kiu,ki->ku', J, d)[..., None])[..., 0]; st *= np.minimum(1, .1 / np.maximum(np.abs(st).max(-1), 1e-9))[:, None]; x, y = x + st[:, 0], y + st[:, 1]
        G[j] = 2 * best.reshape(16, nx).min(0)
    b64 = lambda a: base64.b64encode(np.asarray(a, np.uint8).tobytes()).decode(); coast = max(np.minimum(G[:, 1:], G[:, :-1])[K[:, 1:] != K[:, :-1]].max(), np.minimum(G[1:], G[:-1])[K[1:] != K[:-1]].max())
    return dict(nx=nx, ny=ny, X=2.0, Y=1.125, gap=b64(np.clip(G, 0, 1) * 255), Q=b64(K + 8)), 'map: %d materials, Q from %d to %d, shares %s; gap where neighbours differ in Q: at most %.2f (whole map: up to %.2f)' % (nx * ny, K.min(), K.max(), {int(v): round(float((K == v).mean()), 3) for v in np.unique(K)}, coast, G.max())


if __name__ == '__main__':
    t0 = time.time(); clock = []; rg = np.random.default_rng(5); N = 40; kx, ky = torus(N); W = waves(kx, ky); SL = slopes(kx, ky); h = np.pi / N * np.sqrt(2); want = 100 if quick else 300; weight = np.r_[.42, np.full(n - 1, .5)][:, None]; C = []; tries = 0; slope1 = lambda c: np.sqrt(sum(((s @ c) ** 2).sum(-1) for s in SL)).max() * 1.03
    while len(C) < want:
        c = rg.normal(size=(n, 3)) * weight; c /= np.sqrt(size2(c[None]))[0]; tries += 1
        if np.linalg.norm(W @ c, axis=1).min() > slope1(c) * h: C.append(c)
    C = np.array(C); D = np.einsum('kn,mni->mki', W, C); steps = 240 if quick else 420; E, De, F = pull(C, W, SL, h, steps, 60); q0, q1 = cover(D, N), cover(De, N); Q = q0.round().astype(int); sh, g1 = F[-1]
    clock.append('pull %.0f s' % (time.time() - t0)); print('%d random materials with a proved gap (%d drawn). After %d proved steps:' % (want, tries, steps)); print('   Q is whole up to %.1e; Q at the end equals Q at the start: %d of %d' % (max(np.abs(q0 - q0.round()).max(), np.abs(q1 - q1.round()).max()), (q1.round() == Q).sum(), want))
    for v in sorted(set(np.abs(Q))): m = np.abs(Q) == v; print('   |Q| = %d: %3d materials, part of the bridges at the end %.3f to %.3f, gap %.2f to %.2f (single atoms: 2)' % (v, m.sum(), sh[m].min(), sh[m].max(), g1[m].min(), g1[m].max()))
    R = dict(Q=Q.tolist(), share=np.round([f[0] for f in F], 3).tolist(), gap=np.round([f[1] for f in F], 3).tolist()); pairs = [(i, j) for i in range(want) for j in range(i + 1, want)]; rg.shuffle(pairs); found = {'equal': [0, 0], 'different': [0, 0]}
    for i, j in pairs[:200 if quick else 800]:
        kind = 'equal' if Q[i] == Q[j] else 'different'; found[kind][1] += 1; v, s = near(D[i], D[j]); best = 1.
        for k in np.argsort(v)[:200:8]:
            r, s1 = zero(C[i], C[j], kx[k], ky[k], s[k])
            if r < 1e-9 and 0 <= s1 <= 1: best = r; break
        found[kind][0] += int(best < 1e-9)
    clock.append('roads %.0f s' % (time.time() - t0)); print('straight roads between two materials: different Q: a place without a gap found on %d of %d; equal Q: on %d of %d' % (*found['different'], *found['equal'])); R['walls'] = found
    tab = {}
    for i in range(want): c = C[i].copy(); c[1:] = 0; v, s = near(D[i], np.broadcast_to(c[0], D[i].shape)); hit = any((lambda z: z[0] < 1e-9 and 0 <= z[1] <= 1)(zero(C[i], c, kx[k], ky[k], s[k])) for k in np.argsort(v)[:200:8]); tab.setdefault(abs(int(Q[i])), [0, 0]); tab[abs(int(Q[i]))][0] += int(hit); tab[abs(int(Q[i]))][1] += 1
    print('atoms pulled straight apart: the gap closes on the way: ' + '; '.join('|Q| = %d: %d of %d' % (k, *v) for k, v in sorted(tab.items()))); R['straight'] = {str(k): v for k, v in tab.items()}
    R['map'], line = chart(120 if quick else 240, 68 if quick else 135); print(line); clock.append('map %.0f s' % (time.time() - t0))
    print(' '.join(clock)); json.dump(R, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
