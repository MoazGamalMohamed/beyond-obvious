"""problems.py OUT : the answers of the six problems of Lecture 7, each worked out by the computer without the formula of the solution.
  footballs  a ball of triangles cut finer and finer; its corners become the faces of a football with three faces at every corner: how many have five sides?
  circle     straight walks of 1000 km from one point of a ball as large as the Earth; the ends are joined by a line and the line is measured
  spins      H = d.S with S = 1/2, 1, 3/2 on a closed surface round d = 0, tile phases of every level
  dwave      d = ( cos kx - cos ky, sin kx sin ky, delta/2 + cos kx + cos ky ), lower level, against delta; with a small number eps added to d_x: the touching points and the number on a small ball round each of them
  slip       lower level of the crystal of the lecture, delta = 1: sideways slip in one Bloch period for electrons with different ky, and its mean; period and mean speed for 0.5 nm and 1000 V/m
  price      ceiling 2 pi hbar^2 rho / (m |C|) in numbers; a level (1, f) with f a polynomial in kx + i ky: curvature against the metric at random momenta"""
import sys, json, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tiles import np, PI, S, sheet, tiles, net, states, curvature, dsheet
from price import metric
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/problems'; quick = 'quick' in sys.argv


def ball(H, n, at=(0, 0, 0), r=1.):
    """numbers of all levels on a closed surface of n x 2n tiles round the point at, seen from outside; both poles are single points"""
    t, p = np.meshgrid(PI * np.arange(n + 1) / n, PI * np.arange(2 * n) / n, indexing='ij'); q = np.array(at) + r * np.stack([np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)], -1); V = np.linalg.eigh(H(q))[1]; V[0], V[-1] = V[0, :1], V[-1, :1]
    o = lambda a, b: (a.conj() * b).sum(-2); a, b = V[:-1], V[1:]; c, d = np.roll(b, -1, 1), np.roll(a, -1, 1); return -np.angle(o(a, b) * o(b, c) * o(c, d) * o(d, a)).sum((0, 1)) / 2 / PI


def spin(s):
    m = np.arange(s, -s - 1, -1); up = np.diag(np.sqrt(s * (s + 1) - m[1:] * (m[1:] + 1)), 1); M = np.array([(up + up.T) / 2, (up - up.T) / 2j, np.diag(m)], complex); return lambda q: np.einsum('...i,ijk->...jk', q, M)


def dwave(delta, eps=0.):
    d = lambda x, y, z: np.stack(np.broadcast_arrays(eps + np.cos(x) - np.cos(y), np.sin(x) * np.sin(y), z / 2 + np.cos(x) + np.cos(y)), -1); H = lambda x, y: np.einsum('...i,ijk->...jk', d(x, y, delta), S); H.at = lambda q: np.einsum('...i,ijk->...jk', d(q[..., 0], q[..., 1], q[..., 2]), S); H.d = d; return H


if __name__ == '__main__':
    t0 = time.time(); R = {}
    g = (1 + 5 ** .5) / 2; V = [(0, a, b * g) for a in (-1, 1) for b in (-1, 1)]; V = np.array(V + [(y, z, x) for x, y, z in V] + [(z, x, y) for x, y, z in V], float); D = lambda i, j: ((V[i] - V[j]) ** 2).sum()
    F = [(i, j, k) for i in range(12) for j in range(i) for k in range(j) if max(D(i, j), D(j, k), D(i, k)) < 4.1]; count = 12; R['footballs'] = []
    for cut in range(4 if quick else 6):
        mid = {}; new = []; at = lambda i, j: mid.setdefault((min(i, j), max(i, j)), count + len(mid))
        for i, j, k in F: a, b, c = at(i, j), at(j, k), at(i, k); new += [(i, a, c), (j, a, b), (k, b, c), (a, b, c)]
        F = new; count += len(mid); sides = np.bincount(np.array(F).ravel()); R['footballs'].append([int((sides == 5).sum()), int((sides == 6).sum())])
    print('footballs (five sides, six sides):', R['footballs'])
    Re, r = 6371., 1000.; f = np.linspace(0, 2 * PI, 100001); P = np.array([0, 0, Re]); u = np.stack([np.cos(f), np.sin(f), 0 * f], -1); n = 1000
    q = np.broadcast_to(P, u.shape).copy(); v = u.copy()                                                                      # walk straight: small steps along the ground, no turning
    for _ in range(n): q = q + v * r / n; q *= Re / np.linalg.norm(q, axis=1)[:, None]; h = q / Re; v = v - (v * h).sum(1)[:, None] * h; v /= np.linalg.norm(v, axis=1)[:, None]
    c = np.linalg.norm(np.diff(q, axis=0), axis=1).sum(); R['circle'] = dict(missing=2 * PI * r - c, curvature=3 * (2 * PI * r - c) / PI / r ** 3 * Re ** 2); print('circle of 1000 km on the Earth: %.1f km shorter than on paper; 3 x missing / (pi r^3) = %.3f / R^2' % (R['circle']['missing'], R['circle']['curvature']))
    R['spins'] = {str(s): ball(spin(s), 24 if quick else 60).tolist() for s in (.5, 1, 1.5)}; print('numbers of the levels, lowest first:', {k: np.round(v, 6).tolist() for k, v in R['spins'].items()})
    R['dwave'] = {str(d): float(tiles(states(dwave(d), *net(48, .1))[1])[..., 0].sum() / 2 / PI) for d in (-5., -3., -1., 1., 3., 5.)}; print('d-wave crystal, lower level:', {k: round(v, 6) for k, v in R['dwave'].items()})
    eps = .1; H = dwave(0, eps); R['split'] = []
    for start in ((.5, 0, -4), (-.5, 0, -4)):                                                                                  # Newton's method on d(kx, ky, delta) = 0
        q = np.array(start, float)
        for _ in range(30): J = np.stack([(H.d(*(q + e)) - H.d(*(q - e))) / 2e-5 for e in 1e-5 * np.eye(3)], -1); q = q - np.linalg.solve(J, H.d(*q))
        R['split'].append([q.tolist(), float(ball(H.at, 40, q, .1)[0])]); print('eps = %.1f: touching point (%.3f, %.3f) at delta = %.3f, sqrt(2 eps) = %.3f; number on a small ball round it %.6f' % (eps, *q, np.sqrt(2 * eps), R['split'][-1][1]))
    H = sheet(1.); m = 100 if quick else 300; x, y = net(m, .1); f = curvature(H, x, y, dsheet(H))[0][..., 0].sum(0) * 2 * PI / m; Tb = 6.62607e-34 / (1.602177e-19 * 1e3 * .5e-9)
    R['slip'] = dict(least=f.min(), most=f.max(), mean=f.mean(), period=Tb, speed=.5e-9 / Tb); print('slip in one Bloch period, in cells: from %.2f to %.2f, mean %.6f; period %.1e s, mean speed %.2f m/s' % (f.min(), f.max(), f.mean(), Tb, .5e-9 / Tb))
    h2 = .0761996; cell = np.sqrt(3) / 2 * (.352 / 2 / np.sin(np.radians(2.1) / 2)) ** 2; R['price'] = dict(atoms=2 * PI * h2 / .4 ** 2, layers=2 * PI * h2 / .62 / cell); rng = np.random.default_rng(31); a = rng.normal(size=4) + 1j * rng.normal(size=4); far = 0.   # hbar^2 / m_e = 0.0762 eV nm^2

    def H(x, y): z = x + 1j * y; n = np.stack([np.ones_like(z), np.polyval(a, z)], -1); return -n[..., :, None] * n[..., None, :].conj() / (abs(n) ** 2).sum(-1)[..., None, None]
    x, y = rng.uniform(-1.5, 1.5, (2, 200)); gx, gy, gxy = metric(H, x, y); F = curvature(H, x, y, dsheet(H))[0][..., 0]; R['price']['equal'] = float(abs(F + gx + gy).max() / abs(F).max())
    print('ceiling: atoms 0.4 nm apart %.2f eV, twisted layers %.1f meV; level (1, f): curvature + (g_xx + g_yy) at most %.0e of the largest curvature' % (R['price']['atoms'], R['price']['layers'] * 1e3, R['price']['equal']))
    json.dump(R, open(OUT + '.json', 'w'), default=float); print('%.0f s' % (time.time() - t0))
