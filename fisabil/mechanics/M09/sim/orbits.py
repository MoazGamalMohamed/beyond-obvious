"""orbits.py OUT.json: every simulation and every table of Lecture 9 (two bodies that pull each other). Needs numpy and scipy; reads the files in the folder data beside it.
 1 pair     two bodies, a force between them and Newton's law, six coordinates in the plane case four; nobody tells the program about the centre of mass or the reduced mass.
            Beside it a second program: one body of the reduced mass around a fixed point. The two are compared only at the end
 2 earth    the real Earth, day by day (NASA/JPL Horizons): distance, speed, area that the line from the Sun sweeps in one day
 3 valley   the distance alone as a ball in the effective potential, beside the distance from program 1; and the trap: the sign turned round
 4 shape    the orbit for the pull 1/r^2, for five first speeds, compared with r0/(1 + e cos phi); then the pull 1/r^2.1: the orbit does not close
 5 planets  half the long axis and the time of one turn of the eight planets (Standish, JPL): slope of the line; two orbits with one long axis and different shape
 6 star     51 Pegasi: the velocities measured at the Observatoire de Haute-Provence (Naef et al. 2004). A search over all periods, no first guess; then the planet is weighed"""
import json, os, sys
import numpy as np
from scipy.integrate import solve_ivp
OUT = sys.argv[1]; DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data'); R = {}; r3 = lambda a, n=4: np.round(np.asarray(a, float), n).tolist()
G, AU, MSUN, MJUP, YEAR = 6.6743e-11, 1.495979e11, 1.98841e30, 1.89813e27, 365.25 * 86400

# ---------- 1: two bodies ----------  units: G = 1
def two(m1, m2, r1, v1, r2, v2, T, n, power=2.0):
    def f(t, s):
        d = s[:2] - s[2:4]; r = np.hypot(*d); F = -m1 * m2 * d / r ** (power + 1); return np.concatenate([s[4:], F / m1, -F / m2])
    return solve_ivp(f, (0, T), np.concatenate([r1, r2, v1, v2]), t_eval=np.linspace(0, T, n + 1), rtol=1e-11, atol=1e-12, method='DOP853').y
m1, m2 = 1.0, 2.5; T = 20.0; S = two(m1, m2, np.array([-1.2, 1.5]), np.array([-.85, .22]), np.array([-1.2, -.6]), np.array([.15, .03]), T, 1700); M = m1 + m2; mu = m1 * m2 / M
c = (m1 * S[:2] + m2 * S[2:4]) / M; d = S[:2] - S[2:4]; t = np.linspace(0, T, c.shape[1]); dev = max(np.abs(c[i] - np.polyval(np.polyfit(t, c[i], 1), t)).max() for i in (0, 1))
one = solve_ivp(lambda t, s: np.concatenate([s[2:], -m1 * m2 * s[:2] / np.hypot(s[0], s[1]) ** 3 / mu]), (0, T), np.concatenate([d[:, 0], S[4:6, 0] - S[6:8, 0]]), t_eval=t, rtol=1e-11, atol=1e-12, method='DOP853').y
w = S[4:6] - S[6:8]; ell = mu * (d[0] * w[1] - d[1] * w[0]); r = np.hypot(*d); tot = .5 * m1 * (S[4:6] ** 2).sum(0) + .5 * m2 * (S[6:8] ** 2).sum(0); V = (m1 * S[4:6] + m2 * S[6:8]) / M; split = .5 * M * (V ** 2).sum(0) + .5 * mu * (w ** 2).sum(0)
R['pair'] = {'m': [m1, m2], 'a': r3(S[:2, ::4], 3), 'b': r3(S[2:4, ::4], 3), 'c': r3(c[:, ::4], 3), 'd': r3(d[:, ::4], 3), 'one': r3(one[:2, ::4], 3), 'T': T}
print('1 pair: centre of mass leaves a straight line by at most %.1e; arrow between the bodies against one body of mass mu: %.1e' % (dev, np.hypot(*(d - one[:2])).max())); print('  kinetic energy of two bodies minus (M V^2 + mu v^2)/2: %.1e; angular momentum %.6f changes by %.1e; distance %.3f to %.3f' % (np.abs(tot - split).max(), ell[0], np.ptp(ell), r.min(), r.max()))

# ---------- 2: the real Earth ----------
rows = [l.split(',') for l in open(f'{DATA}/earth2027.txt').read().split('$$SOE')[1].split('$$EOE')[0].strip().split('\n')]; E = np.array([[float(x) for x in a[2:8]] for a in rows]); re, ve = np.linalg.norm(E[:, :3], axis=1), np.linalg.norm(E[:, 3:], axis=1); ar = .5 * np.linalg.norm(np.cross(E[:, :3], E[:, 3:]), axis=1) * 86400
n = 366; i, j = re[:60].argmin(), re[:n].argmax(); R['earth'] = {'r': r3(re[:n] / 1e6, 4), 'v': r3(ve[:n], 4), 'area': r3(ar[:n] / ar[:n].mean(), 6), 'day0': rows[0][1].strip()}
print('2 earth: nearest', rows[i][1][6:17], '%.1f million km, %.2f km/s; farthest' % (re[i] / 1e6, ve[i]), rows[j][1][6:17], '%.1f million km, %.2f km/s' % (re[j] / 1e6, ve[j])); print('  area in one day %.3e km^2, changes by %.1e of itself in the year; distance by %.1e, speed by %.1e' % (ar[:n].mean(), np.ptp(ar[:n]) / ar.mean(), np.ptp(re[:n]) / re.mean(), np.ptp(ve[:n]) / ve.mean()))

# ---------- 3: the valley ----------
L = ell[0]; k = m1 * m2; Ue = lambda x, s=1: -k / x + s * L ** 2 / (2 * mu * x ** 2); dU = lambda x, s=1: k / x ** 2 - s * L ** 2 / (mu * x ** 3)
def ball(s, T): e = lambda t, q: q[0] - .05; e.terminal = True; return solve_ivp(lambda t, q: [q[1], -dU(q[0], s) / mu], (0, T), [r[0], (d[:, 0] @ w[:, 0]) / r[0]], t_eval=np.linspace(0, T, 1701), events=e, rtol=1e-11, atol=1e-12, method='DOP853')
g, h = ball(1, T), ball(-1, T); R['valley'] = {'L': L, 'mu': mu, 'k': k, 'E': float(.5 * mu * (w[:, 0] ** 2).sum() - k / r[0]), 'r': r3(r[::4], 4), 'ball': r3(g.y[0][::4], 4), 'trap': r3(h.y[0][::4], 4), 't_trap': float(h.t[-1]), 'r0': L ** 2 / (k * mu)}
print('3 valley: ball in U_eff against the two bodies: %.1e; with the sign turned round the distance falls to %.2f at t = %.2f' % (np.abs(g.y[0] - r).max(), h.y[0][-1], h.t[-1]))

# ---------- 4: shape ----------
def orbit(v0, T, power=2.0, n=1600): s = two(1e-9, 1.0, np.array([1.0, 0]), np.array([0, v0]), np.zeros(2), np.zeros(2), T, n, power); return s[:2] - s[2:4], s[4:6] - s[6:8]
SH = []
for v0 in (1.0, 1.15, 1.3, 2 ** .5, 1.6):
    a_ = 1 / (2 - v0 ** 2) if v0 < 1.41 else None; q, u = orbit(v0, 2 * np.pi * a_ ** 1.5 if a_ else 14); l = q[0] * u[1] - q[1] * u[0]; r0 = l[0] ** 2; e = v0 ** 2 - 1; rr = np.hypot(*q); f = np.arctan2(q[1], q[0]); SH.append({'v': v0, 'e': e, 'p': r3(q[:, ::8], 3)}); print('4 shape: first speed %.3f, e = %.3f, r against r0/(1 + e cos phi): %.1e' % (v0, e, np.abs(rr * (1 + e * np.cos(f)) / r0 - 1).max()) + (', end to start %.1e' % np.hypot(*(q[:, -1] - q[:, 0])) if a_ else ', never returns'))
q, _ = orbit(1.25, 150, 2.1, 15000); rr = np.hypot(*q); ph = np.unwrap(np.arctan2(q[1], q[0])); near = [x for x in range(1, len(rr) - 1) if rr[x] < rr[x - 1] and rr[x] <= rr[x + 1]]; q2, _ = orbit(1.25, 150, 2.0, 15000); R['shape'] = {'L': SH, 'rose': r3(q[:, ::10], 3), 'same': r3(q2[:, ::10], 3)}
print('  pull 1/r^2.1: nearest point to nearest point %.1f degrees; pi/sqrt(0.9) * 2 = %.1f for a nearly round orbit' % (np.degrees(np.mean(np.diff([0] + [ph[x] for x in near]))), 360 / .9 ** .5))

# ---------- 5: planets ----------
EL = [('Mercury', .38709927, 149472.67411175), ('Venus', .72333566, 58517.81538729), ('Earth', 1.00000261, 35999.37244981), ('Mars', 1.52371034, 19140.30268499), ('Jupiter', 5.202887, 3034.74612775), ('Saturn', 9.53667594, 1222.49362201), ('Uranus', 19.18916464, 428.48202785), ('Neptune', 30.06992276, 218.45945325)]      # half the long axis in AU, degrees in a century of 36525 days (Standish, JPL, 1800 to 2050)
a = np.array([x[1] for x in EL]); ty = np.array([36000 / x[2] for x in EL]); slope = np.polyfit(np.log10(a), np.log10(ty), 1)[0]; R['planets'] = {'name': [x[0] for x in EL], 'a': r3(a, 4), 't': r3(ty, 4)}
print('5 planets: slope of the line %.5f; a^3/tau^2 from %.5f to %.5f' % (slope, (a ** 3 / ty ** 2).min(), (a ** 3 / ty ** 2).max())); ms = 4 * np.pi ** 2 * AU ** 3 / (G * YEAR ** 2); print('  mass of the Sun from the year and the distance %.3e kg' % ms)
def period(e): s, _ = orbit((1 - 0 * e) * 0 + np.sqrt((1 + e)), 1.05 * 2 * np.pi * (1 / (1 - e)) ** 1.5, 2.0, 40000); p = np.unwrap(np.arctan2(s[1], s[0])); t = np.linspace(0, 1.05 * 2 * np.pi * (1 / (1 - e)) ** 1.5, 40001); return np.interp(2 * np.pi, p, t) * (1 - e) ** 1.5                                      # nearest distance 1; scaled to one and the same long axis
print('  time of one turn for the same long axis, e = 0, 0.5, 0.9, over 2 pi:', r3([period(e) / 2 / np.pi for e in (0, .5, .9)], 6))

# ---------- 6: the star 51 Pegasi ----------
D = np.array([[float(x) for x in l.split()] for l in open(f'{DATA}/51peg_elodie.tbl') if l[0] == ' ' and l.split()[0][0].isdigit()]); t, v, s = D.T; W = 1 / s ** 2
def fit(P): X = np.c_[np.ones_like(t), np.cos(2 * np.pi * t / P), np.sin(2 * np.pi * t / P)]; Y = X * W[:, None]; b = np.linalg.solve(Y.T @ X, Y.T @ v); return ((v - X @ b) ** 2 * W).sum(), b
fr = np.arange(1 / 30, 1 / 1.5, .05 / np.ptp(t)); chi = np.array([fit(1 / x)[0] for x in fr]); x0 = fr[chi.argmin()]; fine = np.linspace(x0 - .1 / np.ptp(t), x0 + .1 / np.ptp(t), 801); P = 1 / fine[np.argmin([fit(1 / x)[0] for x in fine])]; ch, b = fit(P); K = np.hypot(b[1], b[2]); ph = np.arctan2(b[2], b[1]); fo = ((t / P - ph / 2 / np.pi) % 1)
Ms = 1.1 * MSUN; ap = (G * Ms * (P * 86400) ** 2 / 4 / np.pi ** 2) ** (1 / 3); vp = 2 * np.pi * ap / (P * 86400); mp = Ms * K / vp; z = np.sort(chi)
sel = slice(None, None, max(1, len(fr) // 900)); R['star'] = {'t': r3(t - t[0], 3), 'v': r3(v - b[0], 1), 's': r3(s, 1), 'P': P, 'K': K, 'phase': r3(fo, 4), 'per': r3(1 / fr, 4)[::1] if len(fr) < 1200 else None, 'n': len(t)}
B = np.linspace(1 / 30, 1 / 1.5, 701); best = [chi[(fr >= lo) & (fr < hi)].min() if ((fr >= lo) & (fr < hi)).any() else np.nan for lo, hi in zip(B[:-1], B[1:])]; flat = ((v - (v * W).sum() / W.sum()) ** 2 * W).sum(); R['star']['search'] = [r3((B[1:] + B[:-1]) / 2, 5), r3(1 - np.array(best) / flat, 4)]; del R['star']['per']
print('6 star: %d measurements; best period %.4f days, speed of the star %.1f m/s, scatter around the curve %.1f m/s (errors %.1f)' % (len(t), P, K, np.std(v - b[0] - K * np.cos(2 * np.pi * fo)), np.median(s))); print('  distance %.4f AU, speed of the planet %.0f km/s, mass at least %.2f of Jupiter; nearer than Mercury %.1f times' % (ap / AU, vp / 1e3, mp / MJUP, .3871 / (ap / AU)))
json.dump(R, open(OUT, 'w'), separators=(',', ':')); print('saved', OUT, round(len(json.dumps(R)) / 1e6, 2), 'MB')
