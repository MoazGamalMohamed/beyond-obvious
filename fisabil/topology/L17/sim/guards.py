"""guards.py OUT.json [quick]: sheet 2, two atoms in every house. A ferromagnet, an antiferromagnet and an altermagnet differ only in the arrows and in the surroundings of the second atom. Which of them drives its electrons sideways?

1. split     the seas of the electrons with spin up and with spin down, without the bridge that turns the spin. Theory near the centre: ellipses, energy t1 k_x^2 + t2 k_y^2 for the first atom and turned by a quarter turn for the second.
2. flower    curvature of the lowest band near the centre of the momentum cake. Theory (two states: first atom with its arrow, second atom with its arrow):
             F = -a b d (k_x^2 - k_y^2) / (2 (a^2 k_x^2 + b^2 k_y^2 + (d (k_x^2 - k_y^2) - c k_y)^2)^(3/2)),  d = (t1 - t2) / 2,  a = sqrt(2) s,  b = a cos(theta) when the arrow leans by theta towards x,
             c = 4 t a sin(theta) / J, a small correction from the spin-keeping bridge t between the two atoms (zero for the upright arrow).
3. level     Hall conductivity against the Fermi level.
4. turn      the arrow leans by 55 degrees and is led once round the axis; by the sum of the curvature and by the phases on the borders of the two seas (no state inside a sea is used).
5. film      the curvature of all occupied states while the arrow leans over and is led round once, with the borders of the two seas and the Hall conductivity of every picture.
6. map       all directions of the arrow, three magnets. The guards allow for the altermagnet only n_z (n_x^2 - n_y^2) and higher harmonics of the same symmetry; no symmetry is used in the program.
Units of sheet.py. Conductivities in e^2 / h at the temperature T = 0.02 t1 (Fermi's function), so that the sum over a finite grid is smooth."""
import json, sys, time
import numpy as np
from sheet import two, grid, bands, arrow

PAR, MU, T, TILT = dict(t=.1, t1=1., t2=.2, J=2.5, s=.5), -4.5, .02, 55
fermi = lambda E, mu: 1 / (1 + np.exp(np.clip((E - mu) / T, -60, 60)))


def sigma(n, mu=MU, N=120, kind='alter', **q):
    X, Y = grid(N); E, _, F, _ = bands(lambda a, b: two(a, b, n, kind, **dict(PAR, **q)), X, Y); w = 2 * np.pi / N**2; return (np.array([(F * fermi(E, m)).sum() * w for m in mu]) if np.ndim(mu) else float((F * fermi(E, mu)).sum() * w)), E


def border(band, n, mu=MU, turns=720, **q):
    """radius of the sea of one band in every direction from the centre, and the states there"""
    a = np.arange(turns) * 2 * np.pi / turns; lo, hi = np.zeros(turns), np.full(turns, np.pi); H = lambda r: two(r * np.cos(a), r * np.sin(a), n, **dict(PAR, **q))
    for _ in range(40): mid = (lo + hi) / 2; b = np.linalg.eigvalsh(H(mid))[..., band] < mu; lo, hi = np.where(b, mid, lo), np.where(b, hi, mid)
    return a, lo, np.linalg.eigh(H(lo))[1][..., band]


def shore(n, **q):
    """phases round the borders of the two seas, over 2 pi. A phase is known only up to whole turns, so the result is known only up to an integer: the value nearest to zero is given"""
    x = sum(-np.angle(np.prod((u.conj() * np.roll(u, -1, 0)).sum(-1))) for u in (border(b, n, **q)[2] for b in (0, 1))) / (2 * np.pi); return float((x + .5) % 1 - .5)


def egg(spin, turns=72):
    """radius of the sea of one spin (0 up, 1 down) in every direction, without the turning bridge: the spin is conserved, so the two spins are two separate problems of two amplitudes each"""
    a = np.arange(turns) * 2 * np.pi / turns; lo, hi = np.zeros(turns), np.full(turns, np.pi); q = np.ix_((spin, spin + 2), (spin, spin + 2)); en = lambda r: np.linalg.eigvalsh(two(r * np.cos(a), r * np.sin(a), arrow(0, 0), **dict(PAR, s=0.))[:, q[0], q[1]])[:, 0]
    for _ in range(40): mid = (lo + hi) / 2; b = en(mid) < MU; lo, hi = np.where(b, mid, lo), np.where(b, hi, mid)
    return lo.tolist()


def flower(x, y, theta=0., first=True):
    th = np.radians(theta); d, a = (PAR['t1'] - PAR['t2']) / 2, np.sqrt(2) * PAR['s']; b, c = a * np.cos(th), 4 * PAR['t'] * a * np.sin(th) / PAR['J'] * first; return -a * b * d * (x**2 - y**2) / (2 * (a**2 * x**2 + b**2 * y**2 + (d * (x**2 - y**2) - c * y)**2)**1.5)


def net(n, half=2., N=72):
    """curvature of all occupied states at every momentum of the window |k_x|, |k_y| < half, and the borders of the two seas"""
    q = (np.arange(N) + .5) * 2 * half / N - half; X, Y = np.meshgrid(q, q, indexing='ij'); E, _, F, _ = bands(lambda a, b: two(a, b, n, **PAR), X, Y); return (F * fermi(E, MU)).sum(-1), [border(b, n, turns=72)[1] for b in (0, 1)]


if __name__ == '__main__':
    t0 = time.time(); R = dict(par=dict(PAR, mu=MU, T=T, tilt=TILT)); z, lean = arrow(0, 0), arrow(TILT, 0); quick = len(sys.argv) > 2
    # 1
    R['egg'] = [egg(0), egg(1)]; print('radius of the sea of spin up along x and along y: %.3f %.3f' % (R['egg'][0][0], R['egg'][0][18])); X, Y = grid(240); E, U = np.linalg.eigh(two(X, Y, z, **dict(PAR, s=0.))); up = (abs(U[..., 0, :])**2 + abs(U[..., 2, :])**2); R['count'] = [float((fermi(E, MU) * w).sum() / 240**2) for w in (up, 1 - up)]; print('electrons per house, spin up and spin down (no turning bridge): %.4f %.4f' % tuple(R['count']))
    # 2
    q = np.linspace(.02, 1.4, 70); H = lambda n: (lambda a, b: two(a, b, n, **PAR)); R['petal'] = []
    for th in (0, TILT):
        fx, fy = (bands(H(arrow(th, 0)), a, b)[2][..., 0] for a, b in ((q, 0 * q), (0 * q, q))); R['petal'].append([[float(v) for v in z_] for z_ in (q, fx, flower(q, 0, th), fy, flower(0 * q, q, th))]); print('leaning by %2d: curvature at 0.3 along x %.3f (theory %.3f), along y %.3f (theory %.3f)' % (th, *(np.interp(.3, q, v) for v in (fx, flower(q, 0, th), fy, flower(0 * q, q, th)))))
    # 3
    mus = np.linspace(-5.4, -3.6, 37); R['level'] = dict(mu=mus.tolist(), **{k: np.round(sigma(n, mus, kind=k)[0], 5).tolist() for k, n in (('alter', lean), ('antiferro', lean), ('ferro', lean))}, straight=np.round(sigma(z, mus)[0], 5).tolist()); print('level', [(k, round(max(R['level'][k], key=abs), 4)) for k in ('alter', 'straight', 'antiferro', 'ferro')])
    # 4
    R['turn'] = [[p, sigma(arrow(TILT, p))[0], shore(arrow(TILT, p))] for p in range(0, 361, 15)]; print('led round: angle, sum, borders', np.round(R['turn'][:7], 4).tolist())
    for N in (80, 120, 200): print('grid %d: %.5f' % (N, sigma(lean, N=N)[0]))
    # 5: 13 steps of leaning over, then 48 steps round
    R['film'] = []
    for th, ph in [(a, 0) for a in np.linspace(0, TILT, 13)] + [(TILT, p) for p in np.arange(7.5, 361, 7.5)]:
        n = arrow(th, ph); a, b = net(n, 1.8, 24 if quick else 60); R['film'].append(dict(theta=float(th), phi=float(ph), s=sigma(n, N=60)[0], F=np.round(a, 3).tolist(), shore=np.round(b, 3).tolist()))
    print('film: %d pictures, curvature from %.2f to %.2f' % (len(R['film']), min(np.min(v['F']) for v in R['film']), max(np.max(v['F']) for v in R['film'])))
    # the lowest two energies on the path centre - (pi,0) - (pi,pi) - (0,pi) - centre, without the turning bridge, spin up and spin down apart
    c = np.array([(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)]) * np.pi; u = np.linspace(0, 4, 161); w = np.minimum(u.astype(int), 3); x, y = (c[w] + (u - w)[:, None] * (c[w + 1] - c[w])).T; R['path'] = dict(u=u.tolist())
    for kind in ('antiferro', 'alter'):
        E, U = np.linalg.eigh(two(x, y, z, kind, **dict(PAR, s=0.))); up = abs(U[..., 0, :])**2 + abs(U[..., 2, :])**2 > .5
        if kind == 'alter': R['path'][kind] = [[float(E[i][m][0]) for i, m in enumerate(v)] for v in (up, ~up)]
        else: R['path'][kind] = [E[:, 0].tolist(), E[:, 1].tolist()]
    # 6
    if not quick:
        th, ph = np.arange(0, 181, 15), np.arange(0, 360, 15); R['map'] = {k: [[round(sigma(arrow(a, b), N=60, kind=k)[0], 5) for b in ph] for a in th] for k in ('alter', 'antiferro', 'ferro')}; R['fine'] = [[round(sigma(arrow(a, b), N=60)[0], 5) for b in np.arange(0, 360, 7.5)] for a in np.arange(0, 181, 7.5)]; M = np.array(R['map']['alter']); n = np.array([[arrow(a, b) for b in ph] for a in th]); g = n[..., 2] * (n[..., 0]**2 - n[..., 1]**2); c = float((M * g).sum() / (g * g).sum()); R['fit'] = c
        print('map: altermagnet largest %.4f, best factor %.4f, rest %.4f; antiferromagnet largest %.1e; ferromagnet along z %.4f' % (abs(M).max(), c, abs(M - c * g).max(), abs(np.array(R['map']['antiferro'])).max(), R['map']['ferro'][0][0]))
    json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
