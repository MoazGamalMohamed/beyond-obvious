"""magnet.py MODE OUT : arrows that may leave the plane, on a square lattice (Lecture 3).
Energy  E = -J sum m_i.m_j - D sum e_ij.(m_i x m_j) - b sum m_z - K sum m_z^2      |m_i| = 1, J = 1, lattice spacing a = 1, e_ij = unit vector of the bond
For smooth arrows this is  E = int [ (J/2)|grad m|^2 + D m.(curl m) + b(1 - m_z) ] d^2r + const.   Natural length J/D, pitch of the screw L_D = 2 pi J/D, natural field B_D: b = D^2/J at B = B_D. In the program bd = B/B_D = b J/D^2.
Modes (every number is printed next to its formula):
  count    Q of random arrows is an integer, the same for the area and for the layers over single points of the ball; the lift of a polynomial of degree k covers the ball k times; half a ball for a vortex with an upright core
  profile  one skyrmion: radius and energy against the field, on the lattice and from the radial equation
  bound    only J: energy of the solution of Belavin and Polyakov against 4 pi J, and its slow collapse on the lattice
  relax    from random arrows to the lattice of skyrmions by slow cooling, Q at every picture, and its diffraction pattern
  phases   energy per area of the screw, of the lattice of skyrmions and of the arrows all up: the two fields between which the skyrmions have the lowest energy
  death    the field on one skyrmion is raised until it dies"""
import sys, json, time, numpy as np
from numba import njit
from scipy.integrate import solve_bvp
from scipy.optimize import brentq, minimize_scalar
from scipy.special import ellipe
MODE, OUT = (sys.argv[1:3] + ['check', '/tmp/magnet'])[:2] if len(sys.argv) > 2 else (sys.argv[1] if len(sys.argv) > 1 else 'count', '/tmp/magnet')


def charge(m, open_=False):                                              # Berg and Luescher 1981: every small square is cut into two triangles, every triangle has an exact area on the ball
    a = m; b = np.roll(m, -1, 1); d = np.roll(m, -1, 0); c = np.roll(b, -1, 0); t = 0          # a = (x,y), b = (x+1,y), c = (x+1,y+1), d = (x,y+1); axis 1 is x
    dot = lambda u, v: (u * v).sum(-1); q = np.zeros(m.shape[:2])
    for u, v, w in ((a, b, c), (a, c, d)): q += 2 * np.arctan2(dot(u, np.cross(v, w)), 1 + dot(u, v) + dot(v, w) + dot(w, u))
    if open_: q = q[:-1, :-1]
    return q / (4 * np.pi)


def layers(m, p):                                                        # how many times the sheet lies over the point p of the ball: +1 for a triangle that shows its face, -1 for its back
    b = np.roll(m, -1, 1); d = np.roll(m, -1, 0); c = np.roll(b, -1, 0); n = 0; dot = lambda u, v: (u * v).sum(-1)
    for u, v, w in ((m, b, c), (m, c, d)): s = np.sign(dot(u, np.cross(v, w))); n += (s * ((s * (np.cross(v, w) @ p) > 0) & (s * (np.cross(w, u) @ p) > 0) & (s * (np.cross(u, v) @ p) > 0))).sum()
    return int(n)


@njit(cache=True)
def field(m, y, x, J, D, b, K):                                          # what one arrow feels: minus the derivative of the energy
    N, M = m.shape[:2]; r, l, u, d = m[y, (x + 1) % M], m[y, x - 1], m[(y + 1) % N, x], m[y - 1, x]
    # bond along x: D(m_r x ex) and D(ex x m_l); along y: D(m_u x ey) and D(ey x m_d)
    hx = J * (r[0] + l[0] + u[0] + d[0]) + D * (d[2] - u[2]); hy = J * (r[1] + l[1] + u[1] + d[1]) + D * (r[2] - l[2]); hz = J * (r[2] + l[2] + u[2] + d[2]) + D * (l[1] - r[1] + u[0] - d[0]) + b + 2 * K * m[y, x, 2]
    return hx, hy, hz


@njit(cache=True)
def energy(m, J, D, b, K):                                               # counted from the state with all arrows up
    N, M = m.shape[:2]; e = 0.
    for y in range(N):
        for x in range(M):
            c, r, u = m[y, x], m[y, (x + 1) % M], m[(y + 1) % N, x]
            e += J * (2 - c[0] * (r[0] + u[0]) - c[1] * (r[1] + u[1]) - c[2] * (r[2] + u[2])) - D * (c[1] * r[2] - c[2] * r[1] + c[2] * u[0] - c[0] * u[2]) + b * (1 - c[2]) + K * (1 - c[2] ** 2)
    return e


@njit(cache=True)
def seed(s): np.random.seed(s)


@njit(cache=True)
def bath(m, T, J, D, b, sweeps):                                         # heat bath: every arrow is drawn again from its exact distribution in the field of its neighbours
    N, M = m.shape[:2]
    for _ in range(sweeps * N * M):
        y, x = np.random.randint(N), np.random.randint(M); h = field(m, y, x, J, D, b, 0.); H = (h[0] ** 2 + h[1] ** 2 + h[2] ** 2) ** .5; k = H / T
        c = 1 + np.log(np.random.random() * (1 - np.exp(-2 * k)) + np.exp(-2 * k)) / k; c = max(-1., min(1., c)); s = (1 - c * c) ** .5; f = 2 * np.pi * np.random.random(); n = np.array([h[0] / H, h[1] / H, h[2] / H])
        p = np.array([-n[1], n[0], 0.]) if abs(n[2]) < .9 else np.array([0., -n[2], n[1]]); p /= (p ** 2).sum() ** .5; q = np.array([n[1] * p[2] - n[2] * p[1], n[2] * p[0] - n[0] * p[2], n[0] * p[1] - n[1] * p[0]])
        m[y, x] = c * n + s * (np.cos(f) * p + np.sin(f) * q)


@njit(cache=True)
def slide(m, J, D, b, K, dt, steps):                                     # downhill: every arrow turns towards the field it feels
    N, M = m.shape[:2]; h = np.empty((N, M, 3)); big = 0.
    for _ in range(steps):
        for y in range(N):
            for x in range(M): h[y, x, 0], h[y, x, 1], h[y, x, 2] = field(m, y, x, J, D, b, K)
        big = 0.
        for y in range(N):
            for x in range(M):
                c = m[y, x]; s = c[0] * h[y, x, 0] + c[1] * h[y, x, 1] + c[2] * h[y, x, 2]; t0, t1, t2 = h[y, x, 0] - s * c[0], h[y, x, 1] - s * c[1], h[y, x, 2] - s * c[2]; big = max(big, t0 * t0 + t1 * t1 + t2 * t2)
                c[0] += dt * t0; c[1] += dt * t1; c[2] += dt * t2; n = (c[0] ** 2 + c[1] ** 2 + c[2] ** 2) ** .5; c[0] /= n; c[1] /= n; c[2] /= n
    return big ** .5


@njit(cache=True)
def spin(m, J, D, b, K, al, dt, steps):                                  # Landau, Lifshitz and Gilbert: arrows precess and lose energy (strength al)
    N, M = m.shape[:2]; k1 = np.empty((N, M, 3)); k2 = np.empty((N, M, 3)); w = np.empty((N, M, 3))
    for _ in range(steps):
        for st in range(2):
            s = m if st == 0 else w; k = k1 if st == 0 else k2
            for y in range(N):
                for x in range(M):
                    h0, h1, h2 = field(s, y, x, J, D, b, K); a, c, d = s[y, x]; p0, p1, p2 = c * h2 - d * h1, d * h0 - a * h2, a * h1 - c * h0
                    k[y, x, 0] = -(p0 + al * (c * p2 - d * p1)) / (1 + al * al); k[y, x, 1] = -(p1 + al * (d * p0 - a * p2)) / (1 + al * al); k[y, x, 2] = -(p2 + al * (a * p1 - c * p0)) / (1 + al * al)
            for y in range(N):
                for x in range(M):
                    if st == 0: v = m[y, x] + dt * k1[y, x]; w[y, x] = v / (v ** 2).sum() ** .5
                    else: v = m[y, x] + .5 * dt * (k1[y, x] + k2[y, x]); m[y, x] = v / (v ** 2).sum() ** .5


def lift(w):                                                             # a complex number w becomes an arrow: w = 0 down, w = infinity up (stereographic picture of the plane on the ball)
    a = np.abs(w) ** 2; return np.stack([2 * w.real, 2 * w.imag, a - 1], -1) / (a + 1)[..., None]


def grid(N, M=None): y, x = np.mgrid[0:N, 0:(M or N)].astype(float); return x - ((M or N) - 1) / 2, y - (N - 1) / 2


def one(N, R, g=np.pi / 2, n=1):                                         # a first guess for one skyrmion: down in the middle, up outside
    x, y = grid(N); r = np.hypot(x, y); be = np.pi * np.exp(-(r / R) ** 1.5 * np.log(2)); t = n * np.arctan2(y, x) + g; return np.stack([np.sin(be) * np.cos(t), np.sin(be) * np.sin(t), np.cos(be)], -1)


def middle(m): w = 1 - m[..., 2]; y, x = np.indices(w.shape); return (w * x).sum() / w.sum(), (w * y).sum() / w.sum()        # centre of the turned-over region (one knot far from the edge)


def radius(m):                                                           # radius of the circle on which the arrows lie in the plane: four distances from the arrow that looks down most to m_z = 0, corrected for the place of the centre between the sites
    z = m[..., 2]; N, M = z.shape; j, i = np.unravel_index(z.argmin(), z.shape); o = []
    for line in (z[j, i:], z[j, i::-1], z[j:, i], z[j::-1, i]):
        k = np.flatnonzero(line > 0)
        if len(k) and k[0] > 0: k = k[0]; o.append(k - 1 + line[k - 1] / (line[k - 1] - line[k]))
    return (((o[0] + o[1]) ** 2 + (o[0] - o[1]) ** 2 + (o[2] + o[3]) ** 2 + (o[2] - o[3]) ** 2) / 8) ** .5 if len(o) == 4 else 0.


def radial(bd, guess=None):                                               # continuum, length J/D, energy J, bd = B/B_D: tilt be(r) from the vertical, be(0) = pi, be(inf) = 0
    r = np.geomspace(1e-3, 40, 700)
    F = lambda r, u: np.stack([u[1], -u[1] / r + np.sin(2 * u[0]) / (2 * r * r) - 2 * np.sin(u[0]) ** 2 / r + bd * np.sin(u[0])]); B = lambda a, c: np.array([a[0] - np.pi - a[1] * 1e-3, c[0]])
    g = guess(r) if guess else np.stack([np.pi * np.exp(-r / 1.2), -np.pi / 1.2 * np.exp(-r / 1.2)]); s = solve_bvp(F, B, r, g, tol=1e-7, max_nodes=100000); assert s.success, (bd, s.message)
    r = np.linspace(1e-3, 40, 80001); be, dbe = s.sol(r); f = .5 * (dbe ** 2 + np.sin(be) ** 2 / r ** 2), dbe + np.sin(be) * np.cos(be) / r, bd * (1 - np.cos(be)); I = [2 * np.pi * np.trapezoid(q * r, r) for q in f]
    return dict(bd=bd, R=float(np.interp(0, np.cos(be), r)), E=float(sum(I)), Ex=float(I[0]), ED=float(I[1]), Eb=float(I[2])), s.sol


def settle(m, J, D, b, K=0., tol=1e-6, dt=.12, most=400):
    for _ in range(most):
        if slide(m, J, D, b, K, dt, 250) < tol: break
    return m


def lone(bd):                                                             # energy of one skyrmion in the continuum, reached from bd = 0.6 in small steps
    g = None
    for v in np.linspace(.6, bd, 5): c, g = radial(float(v), g)
    return c['E']


def screw(p, bd, J=1.):                                                   # the screw state under a field, one period of n sites, n chosen for the lowest energy per site
    D = J * np.tan(2 * np.pi / p); best = 0
    for n in range(int(.9 * p), int(2.1 * p)): m = np.zeros((2, n, 3)); q = 2 * np.pi * np.arange(n) / n; m[..., 1] = -np.sin(q); m[..., 2] = np.cos(q); settle(m, J, D, bd * D * D / J); best = min(best, energy(m, J, D, bd * D * D / J, 0.) / (2 * n))
    return best


def crystal(p, bd, n, J=1.):                                              # lattice of skyrmions: two in a cell of n x (about sqrt(3) n) sites; n starts from the given guess and walks to the lowest energy per site
    D = J * np.tan(2 * np.pi / p); b = bd * D * D / J; seen = {}
    def e(n):
        if n in seen: return seen[n]
        M = 2 * round(n * 3 ** .5 / 2); y, x = np.mgrid[0:M, 0:n].astype(float); m = np.zeros((M, n, 3)); m[..., 2] = 1
        for cx, cy in ((0, 0), (n / 2, M / 2)): X = (x - cx + n / 2) % n - n / 2; Y = (y - cy + M / 2) % M - M / 2; r = np.hypot(X, Y); be = np.pi * np.exp(-(r / (.24 * n)) ** 1.6 * np.log(2)); t = np.arctan2(Y, X) + np.pi / 2; k = r < n / 2 + .01; m[k] = np.stack([np.sin(be) * np.cos(t), np.sin(be) * np.sin(t), np.cos(be)], -1)[k]
        settle(m, J, D, b, tol=1e-5, most=60); seen[n] = energy(m, J, D, b, 0.) / (M * n) if round(charge(m).sum()) == -2 else 9.; return seen[n]
    while True:
        k = min((n - 1, n, n + 1), key=e)
        if k == n: return e(n), n
        n = k


def pendulum(bd):                                                         # continuum, energy per area in D^2/J of the best screw, exact: k/E(k^2) = 4 sqrt(bd)/pi, energy 2 bd - 2 bd/k^2; above pi^2/16 there is no screw
    return 0. if bd >= np.pi ** 2 / 16 else (lambda k: 2 * bd - 2 * bd / k ** 2)(brentq(lambda k: k / ellipe(k * k) - 4 * bd ** .5 / np.pi, 1e-9, 1 - 1e-15))


def hexagon(bd, m=None, shape=(48, 84)):                                  # continuum, the same for the lattice of skyrmions: cell L x sqrt(3) L with two knots, derivatives by Fourier transform, L is the best one at every step (energy A/L^2 + B/L + C)
    Nx, Ny = shape; s3 = 3 ** .5; X, Y = np.meshgrid(np.arange(Nx) / Nx, np.arange(Ny) / Ny * s3, indexing='ij'); kx = 2 * np.pi * np.fft.fftfreq(Nx, 1 / Nx)[:, None]; ky = 2 * np.pi * np.fft.fftfreq(Ny, 1 / Ny)[None] / s3; k2 = kx ** 2 + ky ** 2; dx, dy = 1j * kx * (abs(kx) < np.pi * Nx - 1), 1j * ky * (abs(ky) < np.pi * Ny / s3 - 1e-6); f, g = np.fft.fft2, lambda a: np.fft.ifft2(a).real
    if m is None:
        m = np.zeros((3, Nx, Ny)); m[2] = 1
        for cx, cy in ((0, 0), (.5, s3 / 2)): x = (X - cx + .5) % 1 - .5; y = (Y - cy + s3 / 2) % s3 - s3 / 2; r = np.hypot(x, y); be = np.pi * np.exp(-(r / .26) ** 1.6 * np.log(2)); t = np.arctan2(y, x) + np.pi / 2; k = r < .5; m[:, k] = np.stack([np.sin(be) * np.cos(t), np.sin(be) * np.sin(t), np.cos(be)])[:, k]
    for _ in range(20000):
        F = f(m); c = np.stack([g(dy * F[2]), -g(dx * F[2]), g(dx * F[1] - dy * F[0])]); A = .5 * (k2 * abs(F) ** 2).sum() / (Nx * Ny) ** 2; B = (m * c).sum() / Nx / Ny; L = -2 * A / B; H = -g(k2 * F) / L ** 2 - 2 * c / L; H[2] += bd; T = H - (H * m).sum(0) * m
        if abs(T).max() < 1e-7: return float(bd * (1 - m[2]).mean() - B * B / 4 / A), float(L), m
        m = m + 1.5 * g(f(T) / (1 + 1.5 * k2 / L ** 2)); m = m / np.sqrt((m ** 2).sum(0))
    raise RuntimeError('no rest at %g' % bd)


def disc(bd):                                                             # continuum, the hexagon replaced by a circle of radius R with be(R) = 0, the best R: the approximation behind the published first field
    def e(R):
        r = np.linspace(1e-3, R, 400); F = lambda r, u: np.stack([u[1], -u[1] / r + np.sin(2 * u[0]) / (2 * r * r) - 2 * np.sin(u[0]) ** 2 / r + bd * np.sin(u[0])]); s = solve_bvp(F, lambda a, c: np.array([a[0] - np.pi - a[1] * 1e-3, c[0]]), r, np.stack([np.pi * (1 - r / R), 0 * r - np.pi / R]), tol=1e-7, max_nodes=40000)
        r = np.linspace(1e-3, R, 20001); be, d = s.sol(r); return 2 * np.trapezoid((.5 * (d ** 2 + np.sin(be) ** 2 / r ** 2) + d + np.sin(be) * np.cos(be) / r + bd * (1 - np.cos(be))) * r, r) / R ** 2
    return minimize_scalar(e, bracket=(3.8, 4.1), tol=1e-7).fun


def zero(f, a, b):                                                        # root of a smooth function: straight line through two points, then a parabola through three
    x = [a, b]; y = [f(a), f(b)]; x.append(x[0] - y[0] * (x[1] - x[0]) / (y[1] - y[0])); y.append(f(x[2])); r = np.roots(np.polyfit(x, y, 2)); return float(r[abs(r - x[2]).argmin()].real)


if __name__ == '__main__':
    t0 = time.time(); quick = 'quick' in sys.argv; out = {}
    if MODE == 'count':
        g = np.random.default_rng(1); worst = 0; same = 0; ps = g.normal(size=(20, 3)); ps /= np.linalg.norm(ps, axis=1, keepdims=True); ps[0] = (1e-9, 2e-9, -1); T = 200 if quick else 500
        for _ in range(T): m = g.normal(size=(24, 24, 3)); m /= np.linalg.norm(m, axis=-1, keepdims=True); q = charge(m).sum(); worst = max(worst, abs(q - round(q))); same += all(layers(m, p) == round(q) for p in ps)
        print('%d sheets of random arrows (edges joined): largest distance of Q from an integer = %.1e;  the number of layers over 20 points of the ball is this same Q in %d of them' % (T, worst, same)); out.update(sheets=T, worst=worst, same=same)
        x, y = grid(801); z = (x + 1j * y) / 60; r = np.random.default_rng(5); out['poly'] = []
        for k in (1, 2, 3, 5): p = np.poly(r.normal(size=k) + 1j * r.normal(size=k)); m = lift(np.polyval(p, z)); q = charge(m, True).sum(); out['poly'].append([k, float(q)]); print('polynomial of degree %d: Q = %.4f    formula: -%d + (part of the ball left outside the sheet)' % (k, q, k))
        x, y = grid(401); r_ = np.hypot(x, y); mz = 1 / np.cosh(r_ / 8); t = np.arctan2(y, x); m = np.stack([np.sqrt(1 - mz ** 2) * np.cos(t), np.sqrt(1 - mz ** 2) * np.sin(t), mz], -1); out['meron'] = float(charge(m, True).sum()); print('vortex with an upright core (meron): Q = %.5f    formula 1/2' % out['meron'])
    if MODE == 'profile':
        p, N = (24, 96) if quick else (40, 180); D = np.tan(2 * np.pi / p); LD = 2 * np.pi / D; out = dict(p=p, D=D, lattice=[], curve=[], shape=[]); g = None; m = one(N, .22 * p)
        for bd in (.6, .8, 1., 1.25, 1.6, 2., 2.5): 
            settle(m, 1., D, bd * D * D); q = charge(m).sum(); R = radius(m); E = energy(m, 1., D, bd * D * D, 0.); ex, ed, eb = energy(m, 1., 0., 0., 0.), energy(m, 0., D, 0., 0.), energy(m, 0., 0., bd * D * D, 0.)
            c, g = radial(bd, g); out['lattice'].append(dict(bd=bd, R=R / LD, E=E, Ex=ex, ED=ed, Eb=eb, Q=float(q))); print('B/B_D = %.2f:  R/L_D = %.4f (radial equation %.4f)   E/J = %.3f (%.3f)   Q = %.6f   screw + 2 field = %.3f (formula 0)' % (bd, R / LD, c['R'] / 2 / np.pi, E, c['E'], q, ed + 2 * eb))
            if bd == .8: cx, cy = middle(m); y, x = np.indices((N, N)); r = np.hypot(x - cx, y - cy).ravel(); i = np.argsort(r); i = i[r[i] < 1.2 * LD]; rc = np.linspace(1e-3, 14, 300); out['shape'] = dict(r=(r[i] / LD).tolist(), mz=m[..., 2].ravel()[i].tolist(), rc=rc.tolist(), mzc=np.cos(g(rc)[0]).tolist())
        g = None
        for bd in np.linspace(.6, 2.5, 39): c, g = radial(float(bd), g); out['curve'].append(c)
    if MODE == 'bound':
        out = dict(size=[]); x, y = grid(600); B = lambda a: sum(((np.roll(a, -1, k) - 2 * a + np.roll(a, 1, k))[1:-1, 1:-1] ** 2).sum() for k in (0, 1))
        c = B(lift((x + 1j * y) / 40)) * 40 ** 2 / 24 / (4 * np.pi)                                                 # next term of the lattice energy: -(J/24) int |d_x^2 m|^2 + |d_y^2 m|^2, for size 1
        for l in (1.5, 2, 3, 4, 6, 8, 12, 16, 24, 32): m = lift((x + 1j * y) / l); E = ((1 - (m[:, 1:] * m[:, :-1]).sum(-1)).sum() + (1 - (m[1:] * m[:-1]).sum(-1)).sum()) / 4 / np.pi; q = -charge(m, True).sum(); out['size'].append([l, float(E / q)]); print('size %4.1f a: E/(4 pi J |Q|) = %.5f    formula 1 - %.3f (a/size)^2 = %.5f' % (l, E / q, c, 1 - c / l / l))
        out['c'] = float(c); m = np.random.default_rng(104).normal(size=(64, 64, 3)); m /= np.linalg.norm(m, axis=-1, keepdims=True); t = 0; st = []; F = []                                             # random arrows run downhill, only J acts: the staircase
        while t < 2000 and (len(st) < 9 or st[-1][1] > .01): n = max(2, int(.02 * t / .1)); q = charge(m).sum(); st.append([t, energy(m, 1., 0., 0., 0.) / 4 / np.pi, float(q)]); F.append(np.rint(m * 127).astype(np.int8)); slide(m, 1., 0., 0., 0., .1, n); t += n * .1
        out['stairs'] = st; z = np.array(st); np.savez_compressed(OUT + '_stairs.npz', m=np.array(F), line=z); k = [np.median(z[(abs(z[:, 2]).round() == q) & (z[:, 1] < q + .12), 1]) for q in (2, 1)]
        print('arrows that run downhill from chaos: |Q| goes %s; energy on the last steps %.3f and %.3f x 4 pi J (formula 2 and 1); lowest E/(4 pi J |Q|) on the way %.3f' % (' '.join('%d' % v for v in [abs(round(x[2])) for i, x in enumerate(st) if x[0] > 15 and abs(round(x[2])) != abs(round(st[i - 1][2]))]), *k, min(x[1] / abs(round(x[2])) for x in st if round(x[2]))))
        N = 72; x, y = grid(N); w = (x + 1j * y) / 4 * np.exp(1j * np.pi / 2); m = lift(w); k = np.clip((np.hypot(x, y) - 24) / 11, 0, 1)[..., None]; m = m * (1 - k) + np.array([0, 0, 1.]) * k; m /= np.linalg.norm(m, axis=-1, keepdims=True); film = []; line = []; t = 0
        while t < 3000 and len(line) < 2000:                                                                          # one covering with only J on the lattice: it shrinks and falls between the atoms
            q = charge(m).sum(); line.append([t, radius(m), energy(m, 1., 0., 0., 0.) / 4 / np.pi, float(q)]); film.append(m.astype(np.float32).copy()); R = radius(m); n = 5 if R < 1.8 else 20 if R < 3 else 60; spin(m, 1., 0., 0., 0., .5, .05, n); t += n * .05
            if round(q) == 0 and len(line) > 25 and round(line[-20][3]) == 0: break
        out['fall'] = line; np.savez_compressed(OUT + '_fall.npz', m=np.array(film)[:, 12:60, 12:60], line=np.array(line)); print('one covering on the lattice, only J: radius %.1f a at the start, gone after t = %.0f; energy before the fall %.3f x 4 pi J' % (line[0][1], next((l[0] for l in line if round(l[3]) == 0), -1), next((a[2] for a, b_ in zip(line, line[1:]) if round(b_[3]) == 0), -1)))
    if MODE == 'relax':
        p, Ny, Nx, bd, S = 12, 68, 65, .5, int(next((a[4:] for a in sys.argv if a.startswith('seed')), 3)); D = np.tan(2 * np.pi / p); b = bd * D * D; seed(S); g = np.random.default_rng(S); m = g.normal(size=(Ny, Nx, 3)); m /= np.linalg.norm(m, axis=-1, keepdims=True); fr = 240; per = 6 if quick else 40; Ts = np.geomspace(1.6, .03, fr); F = []; Q = []; E = []
        for T in Ts: bath(m, T, 1., D, b, per); F.append(m.astype(np.float32).copy()); q = charge(m).sum(); assert abs(q - round(q)) < 1e-6; Q.append(int(round(q))); E.append(energy(m, 1., D, b, 0.) / Ny / Nx)
        settle(m, 1., D, b); q = round(charge(m).sum()); k = abs(np.fft.fftshift(np.fft.fft2(m[..., 2] - m[..., 2].mean()))) ** 2; np.savez_compressed(OUT + '.npz', m=np.array(F, np.float16), Q=np.array(Q), T=Ts, E=np.array(E), last=m, S=k, p=p, bd=bd); i = np.unravel_index(k.argmax(), k.shape)
        print('cooling from chaos: Q in the pictures from %d over %d to %d; at rest Q = %d; the strongest spot of the Fourier transform at |k| = %.3f (2 pi/p = %.3f)' % (Q[0], Q[len(Q) // 2], Q[-1], q, 2 * np.pi * np.hypot((i[0] - Ny // 2) / Ny, (i[1] - Nx // 2) / Nx), 2 * np.pi / p)); out = dict(Q=Q, T=Ts.tolist(), E=E)
    if MODE == 'phases':
        p, hs, ps = (12, (.2, .4, .6), (10, 14)) if quick else (28, (.1, .15, .2, .25, .3, .4, .5, .6, .7, .76), (12, 16, 20, 28)); out = dict(p=p, rows=[], line=[], cross=[]); m = None; D2 = lambda p: np.tan(2 * np.pi / p) ** 2
        for bd in np.linspace(.08, .78, 36): e, L, m = hexagon(bd, m); out['line'].append([float(bd), pendulum(bd), e, L / 2 / np.pi])
        C = np.array(out['line']); G = lambda p, bd: round(p * np.interp(bd, C[:, 0], C[:, 3]))                         # the distance found in the continuum is only the place where the search on the lattice starts
        for bd in hs: a, (c, n) = screw(p, bd) / D2(p), crystal(p, bd, G(p, bd)); c /= D2(p); out['rows'].append([bd, a, c, n / p]); print('B/B_D = %.2f: energy per area in D^2/J:  screw %.4f (continuum %.4f)   skyrmions %.4f (%.4f), distance %.2f L_D' % (bd, a, pendulum(bd), c, np.interp(bd, C[:, 0], C[:, 2]), n / p), flush=True)
        for q in ps:                                                                                                  # the two fields between which the skyrmions have the lowest energy, for screws of different length
            D = np.tan(2 * np.pi / q); N = 2 * round(1.6 * q); one_ = lambda bd: energy(settle(one(N, .22 * q), 1., D, bd * D * D), 1., D, bd * D * D, 0.)
            out['cross'].append([q, zero(lambda bd: (screw(q, bd) - crystal(q, bd, G(q, bd))[0]) / D2(q), .18, .23), zero(one_, .76, .82)]); print('   screw of %d a: skyrmions have the lowest energy between B/B_D = %.4f and %.4f' % tuple(out['cross'][-1]), flush=True)
        z = np.array(out['cross']); out['limit'] = [float(np.polyfit(z[:, 0] ** -2., z[:, i], 1)[1]) for i in (1, 2)]
        out['continuum'] = [zero(lambda bd: pendulum(bd) - hexagon(bd)[0], .21, .25), zero(lone, .76, .82)]; out['disc'] = zero(lambda bd: pendulum(bd) - disc(bd), .2, .23)
        print('   carried to an endless number of sites: %.4f and %.4f' % tuple(out['limit'])); print('   continuum, no lattice at all: %.4f and %.4f;  with a circle in place of the hexagon the first one is %.4f (published with that approximation: 0.2168; published second field 0.8013)' % (*out['continuum'], out['disc']))
    if MODE == 'death':
        p, N = 16, 64; D = np.tan(2 * np.pi / p); LD = 2 * np.pi / D; bd = .8; m = settle(one(N, .22 * p), 1., D, bd * D * D); film = []; line = []
        while len(line) < 400:
            R = radius(m); q = charge(m).sum(); line.append([bd, R / LD, energy(m, 1., D, bd * D * D, 0.), float(q)]); film.append(m.astype(np.float32).copy())
            if round(q) == 0: break
            bd *= 1.006; settle(m, 1., D, bd * D * D, tol=1e-5, most=30)
        np.savez_compressed(OUT + '.npz', m=np.array(film), line=np.array(line)); out = dict(p=p, line=line); print('one skyrmion in a growing field: Q = %d until B/B_D = %.2f, radius there %.2f a, then Q = 0' % (round(line[0][3]), line[-2][0], line[-2][1] * LD))
    json.dump(out, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
