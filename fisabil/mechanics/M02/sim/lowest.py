"""lowest.py OUT.json : is the true path always the one of smallest action? A mass on a spring, U = k x^2 / 2, with fixed ends of the trip.
The program adds small bends to the true path and only adds up (T - U) dt. It never uses the criterion of the board (half a period)."""
import json, sys
import numpy as np

m, om = 1., 2 * np.pi                                          # kg, rad/s: one period lasts 1 s; the spring constant is k = m om^2


def action(x, t): d = np.diff(t); v = np.diff(x) / d; q = (x[1:] + x[:-1]) / 2; return float(((m * v * v / 2 - m * om**2 * q * q / 2) * d).sum())


def true(t, tau, x0=0., x1=.1): return x0 * np.cos(om * t) + (x1 - x0 * np.cos(om * tau)) / np.sin(om * tau) * np.sin(om * t)


if __name__ == '__main__':
    n = 4000; eps = .01; out = dict(rows=[], curve=[]); rng = np.random.default_rng(1)
    for tau in np.round(np.arange(.1, .96, .025), 4):
        if abs(tau - .5) < .01: continue
        t = np.linspace(0, tau, n + 1); x = true(t, tau); S = action(x, t); d1 = action(x + eps * np.sin(np.pi * t / tau), t) - S; out['curve'].append([float(tau), d1])
    for tau in (.3, .8):
        t = np.linspace(0, tau, n + 1); x = true(t, tau); S = action(x, t); D = [action(x + sum(a * np.sin((j + 1) * np.pi * t / tau) for j, a in enumerate(rng.normal(size=6) * eps)), t) - S for _ in range(400)]; D1, D2 = (action(x + eps * np.sin(j * np.pi * t / tau), t) - S for j in (1, 2)); out['rows'].append(dict(tau=tau, S=S, up=int(sum(d > 0 for d in D)), down=int(sum(d < 0 for d in D)), one=D1, two=D2)); print('tau = %.1f period: S = %.4f; of 400 random bends %d raise S, %d lower it; one hump %.2e, two humps %.2e' % (tau, S, out['rows'][-1]['up'], out['rows'][-1]['down'], D1, D2))
    s = np.array(out['curve']); i = np.where(np.diff(np.sign(s[:, 1])))[0][0]; z = s[i, 0] - s[i, 1] * (s[i + 1, 0] - s[i, 0]) / (s[i + 1, 1] - s[i, 1]); out['zero'] = float(z); print('the single hump stops raising S at tau = %.3f period' % z); assert abs(z - .5) < .01
    # the sphere: lengths of the two arcs of a great circle when they are pushed aside (numbers on a globe of radius 1)
    def length(c, e, k=1, n=4001): s = np.linspace(0, 1, n); th = e * np.sin(k * np.pi * s); f = c * s; P = np.array([np.cos(th) * np.cos(f), np.cos(th) * np.sin(f), np.sin(th)]); return float(np.sqrt((np.diff(P, axis=1) ** 2).sum(0)).sum())
    out['sphere'] = [dict(deg=d, L=length(np.radians(d), 0), bent=length(np.radians(d), .2)) for d in (120, 240)]; out['sphere_curve'] = [[float(d), (length(np.radians(d), .02) - length(np.radians(d), 0)) / .02 ** 2] for d in range(40, 351, 10)]; print(out['sphere']); assert out['sphere'][0]['bent'] > out['sphere'][0]['L'] and out['sphere'][1]['bent'] < out['sphere'][1]['L']
    json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':'))
