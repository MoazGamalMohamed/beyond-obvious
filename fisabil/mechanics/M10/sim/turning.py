"""turning.py OUT.json: every simulation of Lecture 10 (the orbit that turns). Needs numpy and scipy; reads the files in the folder data beside it.
 1 circle   Newton's law alone, pull 1/r^2: the velocity arrow step by step; is its tip on a circle? the arrow e = v x ell/(GM mu) - r/|r|, does it stay?
 2 sphere   orbits of one energy: the velocity circles lifted to a sphere; do they lie in planes through its centre?
 3 power    pulls 1/r^p: how far the orbit turns in one round, beside 2 pi/sqrt(3 - p) for nearly circular orbits
 4 planets  Sun and planets from NASA/JPL places on 1 January 1900, 200 years, Newton alone and with the first correction of general relativity (1PN); Mercury of NASA/JPL beside it; each planet alone; each planet spread on a ring
 5 einstein the free fall in the space-time of Schwarzschild, from the metric alone: how far the orbit turns, beside 3 pi r_s/r0; then the star S2 with two bodies and 1PN"""
import json, os, sys
import numpy as np
from multiprocessing import Pool
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
OUT = sys.argv[1]; DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data'); r3 = lambda a, n=4: np.round(np.asarray(a, float), n).tolist()
SEC = 180 * 3600 / np.pi; GS, CL = 2.959122082841196e-4, 173.1446326742403          # G M of the Sun (au^3/day^2, DE440), speed of light (au/day)
NAMES = ['Sun', 'Mercury', 'Venus', 'Earth+Moon', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']; RATIO = np.array([1, 6023682.155, 408523.718657, 328900.5597, 3098703.59, 1047.348625, 3497.9018, 22902.944, 19412.237]); GM = GS / RATIO
START = np.array([[float(x) for x in l.split(',')[1:]] for l in open(f'{DATA}/start1900.csv') if l[0] != '#'])

def orbit(v0, T, p=2.0, n=2000):                                                   # a planet at (1, 0) with speed v0 upwards; pull 1/r^p; GM = 1
    o = solve_ivp(lambda t, s: [s[2], s[3], -s[0] / np.hypot(s[0], s[1]) ** (p + 1), -s[1] / np.hypot(s[0], s[1]) ** (p + 1)], (0, T), [1, 0, 0, v0], t_eval=np.linspace(0, T, n + 1), rtol=1e-12, atol=1e-13, method='DOP853'); return o.y
def arrow(s): r = np.hypot(s[0], s[1]); l = s[0] * s[3] - s[1] * s[2]; return np.array([s[3] * l - s[0] / r, -s[2] * l - s[1] / r])      # e, for GM = 1
def apsis(v0, p):                                                                  # angle from one nearest (or farthest) point to the next of the same kind
    ev = lambda t, s: s[0] * s[2] + s[1] * s[3]; ev.direction = -1 if v0 < 1 else 1                                                      # start: farthest if v0 < 1
    o = solve_ivp(lambda t, s: [s[2], s[3], -s[0] / np.hypot(s[0], s[1]) ** (p + 1), -s[1] / np.hypot(s[0], s[1]) ** (p + 1), (s[0] * s[3] - s[1] * s[2]) / (s[0] ** 2 + s[1] ** 2)], (0, 60), [1, 0, 0, v0, 0], events=ev, rtol=1e-12, atol=1e-13, method='DOP853')
    a = o.y_events[0][:, 4]; return a[a > 1][0]

def nbody(a):                                                                      # Sun, Mercury and the chosen planets; 1PN = the part of the Sun's mass alone
    idx, gr = a; g = GM[idx]; s = START[idx]; n = len(idx); E = np.eye(n)
    def f(t, y):
        x, v = y[:3 * n].reshape(n, 3), y[3 * n:].reshape(n, 3); d = x[None] - x[:, None]; q = (d ** 2).sum(2) + E; A = (g[None, :, None] * d / q[:, :, None] ** 1.5).sum(1)
        if gr: r, w = x[1:] - x[0], v[1:] - v[0]; R = np.sqrt((r * r).sum(1))[:, None]; A[1:] += GS / (CL ** 2 * R ** 3) * ((4 * GS / R - (w * w).sum(1)[:, None]) * r + 4 * (r * w).sum(1)[:, None] * w)
        return np.concatenate([v.ravel(), A.ravel()])
    T = 73048; t = np.arange(0, T, 44.); o = solve_ivp(f, (0, T), np.concatenate([s[:, :3].ravel(), s[:, 3:].ravel()]), t_eval=t, method='DOP853', rtol=1e-11, atol=1e-14).y; x, v = o[:3 * n].reshape(n, 3, -1), o[3 * n:].reshape(n, 3, -1)
    return (x[1] - x[0]).T, (v[1] - v[0]).T
def nearest(r, v):                                                                 # direction of the nearest point, measured inside the plane of the orbit (arcseconds): d omega + cos i d Omega
    l = np.cross(r, v); h = l / np.linalg.norm(l, axis=1)[:, None]; A = np.cross(v, l) / GS - r / np.linalg.norm(r, axis=1)[:, None]; N = np.cross([0, 0, 1.], h); Om = np.unwrap(np.arctan2(N[:, 1], N[:, 0])); N /= np.linalg.norm(N, axis=1)[:, None]
    w = np.unwrap(np.arctan2((np.cross(h, N) * A).sum(1), (N * A).sum(1))); c = .5 * (h[1:, 2] + h[:-1, 2]); return (w - w[0] + np.concatenate([[0], np.cumsum(c * np.diff(Om))])) * SEC
def ring(i, e=.2056, a=.38710):                                                    # planet i spread on a circle in the plane of Mercury's orbit: turn of the orbit in one century, from the mean of d e/dt over one round
    b = [0, 0, .72333, 1.00000, 1.52368, 5.20260, 9.55491, 19.2184, 30.1104][i]; E = (np.arange(720) + .5) * np.pi / 360; r = np.c_[a * (np.cos(E) - e), a * np.sqrt(1 - e * e) * np.sin(E)]; nn = np.sqrt(GS / a ** 3); dE = nn / (1 - e * np.cos(E)); v = np.c_[-a * np.sin(E) * dE, a * np.sqrt(1 - e * e) * np.cos(E) * dE]
    th = (np.arange(720) + .5) * np.pi / 360; P = b * np.c_[np.cos(th), np.sin(th)]; d = P[None] - r[:, None]; F = GM[i] * (d / ((d ** 2).sum(2) ** 1.5)[:, :, None]).mean(1); l = r[:, 0] * v[:, 1] - r[:, 1] * v[:, 0]; dl = r[:, 0] * F[:, 1] - r[:, 1] * F[:, 0]
    dey = (-F[:, 0] * l - v[:, 0] * dl) / GS; w = 1 - e * np.cos(E); return (dey * w).sum() / w.sum() / e * 36525 * SEC

def fall(x, e, turns=1):                                                           # free fall of a clock in Schwarzschild's space-time; units r0 = ell^2/(GM m^2) = 1, GM = 1 (so ell = 1 and c^2 = 2/x, x = r_s/r0). Only the metric goes in: H = (g^ab p_a p_b)/2
    c2 = 2 / x; f = lambda r: 1 - x / r; r = 1 / (1 + e); E2 = f(r) * c2 * (c2 + 1 / r ** 2)                                              # start at the nearest point, where p_r = 0
    def rhs(t, s): r, pr, ph = s; h = x / r ** 2; return [f(r) * pr, -.5 * (E2 / c2 * h / f(r) ** 2 + h * pr ** 2) + 1 / r ** 3, 1 / r ** 2]
    ev = lambda t, s: s[1]; ev.direction = 1; o = solve_ivp(rhs, (0, 7 * turns * (1 - e * e) ** -1.5 * (1 + 30 * x)), [r, 0, 0], events=ev, rtol=1e-13, atol=1e-15, method='DOP853', dense_output=True, max_step=.5); a = o.y_events[0][:, 2]; return a[a > 1], o

if __name__ == '__main__':
    R = {}
    # 1
    e0 = .5; v0 = np.sqrt(1 - e0); P = 2 * np.pi * (1 / (1 + e0)) ** 1.5; s = orbit(v0, P); l = s[0] * s[3] - s[1] * s[2]; A = np.c_[2 * s[2], 2 * s[3], np.ones(len(l))]; c = np.linalg.lstsq(A, s[2] ** 2 + s[3] ** 2, rcond=None)[0]; rad = np.sqrt(c[2] + c[0] ** 2 + c[1] ** 2); ee = arrow(s)
    s2 = orbit(v0, 8 * P, 2.1, 6000); q2 = arrow(s2); R['circle'] = {'x': r3(s[0, ::10]), 'y': r3(s[1, ::10]), 'vx': r3(s[2, ::10]), 'vy': r3(s[3, ::10]), 'c': r3(c[:2]), 'rad': float(rad), 'near': {'x': r3(s2[0, ::4], 3), 'y': r3(s2[1, ::4], 3), 'vx': r3(s2[2, ::4], 3), 'vy': r3(s2[3, ::4], 3), 'ex': r3(q2[0, ::4], 3), 'ey': r3(q2[1, ::4], 3)}}
    print('1 circle: tip of the velocity leaves a circle by at most %.1e; radius %.6f, GM mu/ell = %.6f; centre %.6f from the origin, e GM mu/ell = %.6f' % (np.abs(np.hypot(s[2] - c[0], s[3] - c[1]) - rad).max(), rad, 1 / l[0], np.hypot(*c[:2]), e0 / l[0])); print('  arrow e: length %.6f, moves by %.1e in one round; pull 1/r^2.1: length between %.3f and %.3f, and it turns' % (np.hypot(*ee[:, 0]), np.ptp(ee, axis=1).max(), np.hypot(*q2).min(), np.hypot(*q2).max()))
    # 2
    bad = 0
    for e in (0., .3, .6, .9):
        v = np.sqrt((1 - e) ) ; s = orbit(v, 2 * np.pi * (1 / (1 + e)) ** 1.5); k = np.sqrt(1 + e); w = s[2:] / k                          # rescaled so that every orbit has long half axis 1, energy -1/2, p0 = 1
        q = (w ** 2).sum(0); X = np.array([2 * w[0] / (q + 1), 2 * w[1] / (q + 1), (q - 1) / (q + 1)]); sv = np.linalg.svd(X.T, compute_uv=False); bad = max(bad, sv[2] / sv[0])
    print('2 sphere: four orbits of one energy lifted to the sphere leave their plane through the centre by at most %.1e' % bad)
    # 3
    p = np.array([1.0, 1.25, 1.5, 1.75, 1.9, 2.0, 2.1, 2.25, 2.5]); ang = [apsis(.99, x) for x in p]; far = [apsis(.7, x) for x in p]; th = 2 * np.pi / np.sqrt(3 - p); R['power'] = {'p': r3(p), 'sim': r3(np.degrees(ang), 2), 'far': r3(np.degrees(far), 2)}
    for nm, pw in (('slow', 1.9), ('fast', 2.1)): z = orbit(.7, 30, pw, 1500); R['power'][nm] = [r3(z[0], 3), r3(z[1], 3)]
    print('3 power: nearly circular, program against 2 pi/sqrt(3 - p), largest difference %.3f degrees; for p = 1.9, 2, 2.1:' % np.degrees(np.abs(ang - th)).max(), np.round(np.degrees(ang)[4:7], 1)); print('  long orbit (speed 0.7):', np.round(np.degrees(far)[4:7], 1))
    # 4
    J = np.array([[float(x) for x in l.split(',')[2:8]] for l in open(f'{DATA}/mercury_jpl.txt').read().split('$$SOE\n')[1].split('\n$$EOE')[0].split('\n')]); t = np.arange(len(J)) * 44. / 36525; sl = lambda w: float(np.polyfit(t[:len(w)], w, 1)[0])
    jobs = [(list(range(9)), 1), (list(range(9)), 0), ([0, 1], 1)] + [([0, 1, i], 0) for i in range(2, 9)]
    with Pool(min(4, os.cpu_count())) as pool: N = pool.map(nbody, jobs, 1)
    W = [nearest(*z) for z in N]; wj = nearest(J[:, :3], J[:, 3:]); S = [sl(w) for w in W]; rg = [ring(i) for i in range(2, 9)]; k = slice(None, None, 20)
    R['planets'] = {'names': NAMES[2:], 'each': r3(S[3:], 2), 'ring': r3(rg, 2), 'newton': S[1], 'full': S[0], 'jpl': sl(wj), 'pn': S[2], 't': r3(t[k] * 100 + 1900, 2), 'wj': r3(wj[k], 2), 'wn': r3(W[1][k], 2), 'wf': r3(W[0][k], 2)}
    print('4 planets, arcseconds in a century: NASA/JPL %.2f; Newton with all planets %.2f; with 1PN %.2f; Sun alone with 1PN %.2f' % (sl(wj), S[1], S[0], S[2])); print('  greatest distance between our Mercury and the one of JPL in 200 years: %.0f km with 1PN, %.0f km without' % tuple(np.linalg.norm(N[j][0] - J[:len(N[j][0]), :3], axis=1).max() * 1.495978707e8 for j in (0, 1)))
    print('  each planet alone:', dict(zip(NAMES[2:], np.round(S[3:], 1))), 'sum %.1f' % sum(S[3:])); print('  each planet as a ring:', np.round(rg, 1), 'sum %.1f' % sum(rg))
    # 5
    xs = np.geomspace(1e-4, .1, 13); tr = [fall(x, .5)[0][0] - 2 * np.pi for x in xs]; R['einstein'] = {'x': xs.tolist(), 'turn': tr}; rs = 2 * GS / CL ** 2; r0 = .387098 * (1 - .205630 ** 2); xm = rs / r0; m = fall(xm, .20563)[0][0] - 2 * np.pi; cen = 36525 / 87.9691
    print('5 einstein: program/formula at r_s/r0 = 1e-4: %.4f, 1e-2: %.3f, 0.1: %.2f' % (tr[0] / (3 * np.pi * xs[0]), np.interp(1e-2, xs, tr) / (3 * np.pi * 1e-2), tr[-1] / (3 * np.pi * .1))); print('  Mercury: r_s = %.2f km, r0 = %.3e km, turn in one round %.3e rad (formula %.3e), in a century %.2f arcseconds' % (rs * 1.495978707e8, r0 * 1.495978707e8, m, 3 * np.pi * xm, m * cen * SEC))
    o = fall(.06, .5, 5)[1]; u = np.linspace(0, o.t[-1], 1500); z = o.sol(u); R['einstein']['rose'] = [r3(z[0] * np.cos(z[2]), 3), r3(z[0] * np.sin(z[2]), 3)]
    # S2 (GRAVITY 2020, table E.1): P = 16.0455 years, e = 0.884649, M = 4.261e6 suns
    MS, Ps, es = 4.261e6, 16.0455 * 365.25, .884649; aS = (GS * MS * Ps ** 2 / 4 / np.pi ** 2) ** (1 / 3); q = aS * (1 - es); vq = np.sqrt(GS * MS * (1 + es) / q); gm = GS * MS; n = np.sqrt(gm / aS ** 3)
    def f(t, s): r, w = s[:2], s[2:4]; d = np.hypot(*r); g = -gm * r / d ** 3 + gm / (CL ** 2 * d ** 3) * ((4 * gm / d - w @ w) * r + 4 * (r @ w) * w); return np.concatenate([w, g, [(r[0] * w[1] - r[1] * w[0]) / d ** 2]])
    ev = lambda t, s: s[0] * s[2] + s[1] * s[3]; ev.direction = 1; o = solve_ivp(f, (0, 1.1 * Ps), [q, 0, 0, vq, 0], events=ev, rtol=1e-12, atol=1e-13, method='DOP853'); a = o.y_events[0][:, 4]; a = a[a > 1][0] - 2 * np.pi; fo = 6 * np.pi * gm / (CL ** 2 * aS * (1 - es ** 2))
    R['s2'] = {'turn': a * 180 * 60 / np.pi, 'q': q, 'v': vq * 1.495978707e8 / 86400, 'a': aS, 'e': es}; print('  S2: nearest %.0f au, %.0f km/s; turn in one round %.2f arcminutes (formula %.2f); measured / predicted = 1.10 +- 0.19 (GRAVITY 2020)' % (q, R['s2']['v'], R['s2']['turn'], fo * 180 * 60 / np.pi))
    Pd, ed, Md = .10225156, .0877775, 2.587; ad = (GS * Md * Pd ** 2 / 4 / np.pi ** 2) ** (1 / 3); wd = np.degrees(6 * np.pi * GS * Md / (CL ** 2 * ad * (1 - ed ** 2))) * 365.25 / Pd; R['pulsar'] = wd; print('  double pulsar J0737-3039: formula %.1f degrees in a year (measured 16.9)' % wd)
    json.dump(R, open(OUT, 'w')); print(OUT, os.path.getsize(OUT) // 1000, 'kB')
