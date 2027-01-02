"""slide.py OUT.json : the computer looks for the fastest ramp, and the found ramp is then tested in a race.

1. The search knows two things only: the energy gives the speed v = sqrt(2 g y), and a ramp is a chain of straight pieces. The time on a straight piece is exact
   (the acceleration along it is constant, so the mean speed is the mean of the two end speeds). The heights of the corners go down the slope of the total time.
   Neither the Euler-Lagrange equation nor the cycloid is used.
2. The race is Newton's law along the ramp, step by step in time, for five ramps.
3. The exam comes last: the cycloid of the board."""
import json, sys
import numpy as np
from scipy.optimize import brentq, minimize

G, A, B = 10., 1.5, 1.0                                        # m/s^2; the end lies A to the side and B below the start (m); y is measured downwards


def travel(x, y):
    """time on a chain of straight pieces that starts from rest at the height y = 0, and its slope with respect to the corners"""
    dx, dy = np.diff(x), np.diff(y); s = np.hypot(dx, dy); q = np.sqrt(np.maximum(y, 1e-12)); h = q[1:] + q[:-1]; c = np.sqrt(2 / G); t = c * s / h
    g = np.zeros_like(y); a = c * dy / (s * h); b = c * s / h**2; d = .5 / np.maximum(q, 1e-6); g[1:] += a - b * d[1:]; g[:-1] -= a + b * d[:-1]; return t.sum(), g


def search(n=60, seed=3):
    """corners at x = A (i/n)^2, closer together near the start, where the ramp is steep; rough heights at the beginning"""
    x = A * (np.arange(n + 1) / n) ** 2; r = np.random.default_rng(seed); y = np.r_[0, np.clip(B * x[1:-1] / A + .16 * r.standard_normal(n - 1) * np.sqrt(x[1:-1] / A), .02, None), B]; keep = [y.copy()]; T = [travel(x, y)[0]]
    f = lambda z: (lambda t, g: (t, g[1:-1]))(*travel(x, np.r_[0, z, B])); note = lambda z: (keep.append(np.r_[0, z, B].copy()), T.append(f(z)[0]))
    z = minimize(f, y[1:-1], jac=True, method='L-BFGS-B', bounds=[(1e-6, None)] * (n - 1), callback=note, options=dict(maxiter=3000, ftol=1e-15, gtol=1e-9, maxcor=30)); return x, np.r_[0, z.x, B], z.fun, keep, T


def fine(P, n=200001):
    """the same ramp as n points at nearly equal distances"""
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=1)))]; u = np.linspace(0, s[-1], n); return np.array([np.interp(u, s, P[0]), np.interp(u, s, P[1])])


def race(P, dt=2e-5, every=250):
    """Newton along the ramp: s'' = g * slope (velocity Verlet). Time of arrival and the place at equal steps of time"""
    d = np.diff(P, axis=1); ds = np.hypot(*d); s = np.r_[0, np.cumsum(ds)]; sl = G * d[1] / ds; acc = lambda q: float(sl[min(len(sl) - 1, max(0, int(np.searchsorted(s, q)) - 1))]); q = v = 0.; a = acc(0.); k = 0; out = []
    while q < s[-1]:
        if k % every == 0: out.append([float(np.interp(q, s, P[0])), float(np.interp(q, s, P[1]))])
        q0 = q; q += v * dt + .5 * a * dt * dt; b = acc(q); v += .5 * (a + b) * dt; a = b; k += 1
        assert k < 10**6 and (v > 0 or q < 1e-9)
    return (k - 1 + (s[-1] - q0) / (q - q0)) * dt, out, s[-1], v


def cycl(a, b, n=200001):
    th = brentq(lambda t: (t - np.sin(t)) / (1 - np.cos(t)) - a / b, .1, 6.2); r = b / (1 - np.cos(th)); t = np.linspace(0, th, n); return np.array([r * (t - np.sin(t)), r * (1 - np.cos(t))]), r, th


if __name__ == '__main__':
    x, y, T, keep, hist = search(); P, r, th = cycl(A, B); pick = [0, 2, 5, 10, 20, 40, 80, 160, 320, len(keep) - 1]; pick = sorted({min(i, len(keep) - 1) for i in pick})
    yc = np.interp(x, P[0], P[1]); print('search: %d steps, time %.5f s; largest distance from the cycloid %.1e m; exam time %.5f s' % (len(keep) - 1, T, np.abs(y - yc).max(), th * np.sqrt(r / G)))
    for n in (15, 30, 60, 120): q = search(n); print('  %3d pieces: time %.5f s, distance %.1e m' % (n, q[2], np.abs(q[1] - np.interp(q[0], P[0], P[1])).max()))
    R = (A * A + B * B) / (2 * A); a1 = np.arctan2(B, A - R); f = np.pi - np.linspace(0, 1, 200001) * (np.pi - a1); u = np.linspace(0, 1, 200001)
    ramps = dict(line=np.array([A * u, B * u]), circle=np.array([R + R * np.cos(f), R * np.sin(f)]), cycloid=P, found=fine(np.array([x, y])), deep=fine(np.array([[0, .02, 1.5], [0, .98, 1.0]])))
    out = dict(A=A, B=B, g=G, r=r, theta1=th, x=x.tolist(), y=y.tolist(), T=T, steps=[dict(n=i, y=np.round(keep[i], 4).tolist(), T=hist[i]) for i in pick], hist=np.round(hist, 5).tolist(), dt=2e-5 * 250, ramps={})
    for k, p in ramps.items(): t, pos, L, v = race(p); out['ramps'][k] = dict(T=t, L=L, v=v, pos=np.round(pos, 5).tolist(), shape=np.round(p[:, ::4000], 5).T.tolist()); print('%-8s length %.3f m, time %.4f s, speed at the end %.3f m/s' % (k, L, t, v))
    # the same curve down to its lowest point, released at rest from four places (Newton along the curve)
    t = np.linspace(0, np.pi, 200001); H = np.array([r * (t - np.sin(t)), r * (1 - np.cos(t))]); out['taut'] = []
    for a in (.02, .9, 1.6, 2.3): i = np.searchsorted(t, a); T1, pos, L, v = race(H[:, i:]); out['taut'].append(dict(theta0=a, T=T1, pos=np.round(pos, 5).tolist())); print('released at theta = %.2f: %.3f m to go, time %.4f s (pi sqrt(r/g) = %.4f)' % (a, L, T1, np.pi * np.sqrt(r / G))); assert abs(T1 - np.pi * np.sqrt(r / G)) < 3e-4
    # a long way: the fastest ramp goes below the end and climbs again
    P2, r2, th2 = cycl(3., .5); t, pos, L, v = race(P2); out['long'] = dict(A=3., B=.5, T=t, depth=float(P2[1].max()), pos=np.round(pos, 5).tolist(), shape=np.round(P2[:, ::4000], 5).T.tolist()); t1 = race(np.array([3. * u, .5 * u]))[0]; out['long']['Tline'] = t1; print('long way: cycloid %.3f s, line %.3f s, lowest point %.3f m' % (t, t1, P2[1].max()))
    assert abs(out['ramps']['cycloid']['T'] - th * np.sqrt(r / G)) < 2e-4 and np.abs(y - yc).max() < 5e-3 and all(out['ramps'][k]['T'] > out['ramps']['cycloid']['T'] for k in ('line', 'circle', 'deep')); json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':'))
