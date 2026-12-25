"""magnet.py MODE OUT : arrows that may leave the plane, on a square lattice (Lecture 3).
Energy  E = -J sum m_i.m_j - D sum e_ij.(m_i x m_j) - b sum m_z - K sum m_z^2      |m_i| = 1, J = 1, lattice spacing a = 1, e_ij = unit vector of the bond
For smooth arrows this is  E = int [ (J/2)|grad m|^2 + D m.(curl m) + b(1 - m_z) ] d^2r + const.   Natural length J/D, natural field D^2/J, pitch of the screw L_D = 2 pi J/D.
Modes (every number is printed next to its formula):
  count    Q of random arrows is an integer; the lift of a polynomial of degree k covers the ball k times; half a ball for a vortex with an upright core
  profile  one skyrmion: radius and energy against the field, on the lattice and from the radial equation
  bound    only J: energy of the solution of Belavin and Polyakov against 4 pi J, and its slow collapse on the lattice
  relax    from random arrows to the lattice of skyrmions by slow cooling, Q at every picture, and its diffraction pattern
  death    the field on one skyrmion is raised until it dies"""
import sys, json, numpy as np
from numba import njit
from scipy.integrate import solve_bvp
MODE, OUT = (sys.argv[1:3] + ['check', '/tmp/magnet'])[:2] if len(sys.argv) > 2 else (sys.argv[1] if len(sys.argv) > 1 else 'count', '/tmp/magnet')


def charge(m, open_=False):                                              # Berg and Luescher 1981: every small square is cut into two triangles, every triangle has an exact area on the ball
    a = m; b = np.roll(m, -1, 1); d = np.roll(m, -1, 0); c = np.roll(b, -1, 0); t = 0          # a = (x,y), b = (x+1,y), c = (x+1,y+1), d = (x,y+1); axis 1 is x
    dot = lambda u, v: (u * v).sum(-1); q = np.zeros(m.shape[:2])
    for u, v, w in ((a, b, c), (a, c, d)): q += 2 * np.arctan2(dot(u, np.cross(v, w)), 1 + dot(u, v) + dot(v, w) + dot(w, u))
    if open_: q = q[:-1, :-1]
    return q / (4 * np.pi)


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


def radius(m):                                                           # radius of the circle on which the arrows lie in the plane, from the area with m_z < 0 (linear interpolation along the axes)
    z = m[..., 2]; N, M = z.shape; j, i = np.unravel_index(z.argmin(), z.shape); out = []
    for line in (z[j, i:], z[j, i::-1], z[j:, i], z[j::-1, i]):
        k = np.flatnonzero(line > 0)
        if len(k) and k[0] > 0: k = k[0]; out.append(k - 1 + line[k - 1] / (line[k - 1] - line[k]))
    if len(out) < 4: return 0.
    return ((out[0] + out[1]) * (out[2] + out[3])) ** .5 / 2


def radial(h, guess=None):                                               # continuum, length J/D, energy J, h = b J/D^2: tilt be(r) from the vertical, be(0) = pi, be(inf) = 0
    r = np.geomspace(1e-3, 40, 700)
    F = lambda r, u: np.stack([u[1], -u[1] / r + np.sin(2 * u[0]) / (2 * r * r) - 2 * np.sin(u[0]) ** 2 / r + h * np.sin(u[0])]); B = lambda a, c: np.array([a[0] - np.pi - a[1] * 1e-3, c[0]])
    g = guess(r) if guess else np.stack([np.pi * np.exp(-r / 1.2), -np.pi / 1.2 * np.exp(-r / 1.2)]); s = solve_bvp(F, B, r, g, tol=1e-7, max_nodes=100000); assert s.success, (h, s.message)
    r = np.linspace(1e-3, 40, 80001); be, dbe = s.sol(r); f = .5 * (dbe ** 2 + np.sin(be) ** 2 / r ** 2), dbe + np.sin(be) * np.cos(be) / r, h * (1 - np.cos(be)); I = [2 * np.pi * np.trapezoid(q * r, r) for q in f]
    return dict(h=h, R=float(np.interp(0, np.cos(be), r)), E=float(sum(I)), Ex=float(I[0]), ED=float(I[1]), Eb=float(I[2])), s.sol


if __name__ == '__main__' and MODE == 'count':
    g = np.random.default_rng(1); worst = 0
    for _ in range(2000): m = g.normal(size=(24, 24, 3)); m /= np.linalg.norm(m, axis=-1, keepdims=True); q = charge(m).sum(); worst = max(worst, abs(q - round(q)))
    print('2000 sheets of random arrows (edges joined): largest distance of Q from an integer = %.1e' % worst)
    x, y = grid(801); z = (x + 1j * y) / 60; r = np.random.default_rng(5)
    for k in (1, 2, 3, 5): p = np.poly(r.normal(size=k) + 1j * r.normal(size=k)); q = charge(lift(np.polyval(p, z)), True).sum(); print('polynomial of degree %d: Q = %.4f    formula: -%d + (part of the ball left outside the sheet)' % (k, q, k))
    x, y = grid(401); r_ = np.hypot(x, y); mz = 1 / np.cosh(r_ / 8); t = np.arctan2(y, x); m = np.stack([np.sqrt(1 - mz ** 2) * np.cos(t), np.sqrt(1 - mz ** 2) * np.sin(t), mz], -1); print('vortex with an upright core (meron): Q = %.5f    formula 1/2' % charge(m, True).sum())
