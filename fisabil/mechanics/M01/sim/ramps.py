"""ramps.py OUT.json : three beads leave rest together and slide without friction on three ramps with the same start and the same end.

The ramps are only shapes: a straight line, a quarter-like arc of a circle and a cycloid, each given as a chain of points. The motion is Newton's law along
the ramp, s'' = g * (slope of the ramp at s), solved step by step in time. No formula for the time of descent is used; the formulas are the exam at the end."""
import json, sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

G, A, B = 10., 1.5, 1.0                                        # m/s^2; the end lies A to the side and B below the start (m)
n = 200001; u = np.linspace(0, 1, n)
line = np.array([A * u, B * u])
R = (A * A + B * B) / (2 * A); a1 = np.arctan2(B, A - R); f = np.pi - u * (np.pi - a1); circle = np.array([R + R * np.cos(f), R * np.sin(f)])      # leaves the start vertically
th = brentq(lambda t: (t - np.sin(t)) / (1 - np.cos(t)) - A / B, .1, 6); r = B / (1 - np.cos(th)); t = u * th; cycloid = np.array([r * (t - np.sin(t)), r * (1 - np.cos(t))])


def run(P, dt=2e-5, every=250):
    """Newton along the ramp (velocity Verlet). Gives the time of arrival and the place at equal steps of time"""
    d = np.diff(P, axis=1); ds = np.hypot(*d); s = np.r_[0, np.cumsum(ds)]; sl = G * d[1] / ds; mid = (s[1:] + s[:-1]) / 2
    smid, a = mid.tolist(), None; acc = lambda q: float(sl[min(len(sl) - 1, max(0, int(np.searchsorted(s, q)) - 1))]); q = v = 0.; k = 0; out = []; a = acc(0.)
    while q < s[-1]:
        if k % every == 0: out.append([float(np.interp(q, s, P[0])), float(np.interp(q, s, P[1]))])
        q0 = q; q += v * dt + .5 * a * dt * dt; b = acc(q); v += .5 * (a + b) * dt; a = b; k += 1
    return (k - 1 + (s[-1] - q0) / (q - q0)) * dt, out, s[-1], dt * every, v


if __name__ == '__main__':
    out = {'A': A, 'B': B, 'ramps': {}}
    for name, P in (('line', line), ('circle', circle), ('cycloid', cycloid)):
        T, pos, L, dt, v = run(P); out['dt'] = dt; out['ramps'][name] = {'T': T, 'L': L, 'pos': np.round(pos, 5).tolist(), 'shape': np.round(P[:, ::4000], 5).T.tolist()}; print('%-8s length %.3f m, time %.4f s, speed at the end %.4f m/s (sqrt(2 g B) = %.4f)' % (name, L, T, v, np.sqrt(2 * G * B)))
    q = out['ramps']; exact = {'line': np.sqrt(2 * (A * A + B * B) / (G * B)), 'cycloid': th * np.sqrt(r / G), 'circle': quad(lambda f: np.sqrt(R / (2 * G * np.sin(f))), a1, np.pi, points=None, limit=200)[0]}
    for k in q: print('%-8s exam: %.4f s' % (k, exact[k])); assert abs(exact[k] - q[k]['T']) < 2e-3
    assert q['cycloid']['T'] < q['circle']['T'] < q['line']['T'] and q['line']['L'] < min(q['circle']['L'], q['cycloid']['L']); json.dump(out, open(sys.argv[1], 'w'))
