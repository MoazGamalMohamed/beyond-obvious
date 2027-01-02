"""voyage.py OUT.json : tests of the ten answers of problem session 4 (a voyage between the planets). No test uses the formula that it tests:
motions come from Newton's law with gravity or with the electric push, the light rays come from the law of reflection; nobody tells the programs the shape of a path, its period or what stays constant.
The comparison with the answers of the session comes at the end of every test (`near(...)` stops the program if they disagree)."""
import json, sys, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
J = {}; T0 = time.time(); PI = np.pi
def say(n, *a): print(f'{n:2d} [{time.time() - T0:4.1f} s]', *a, flush=True)
def near(a, b, e): assert abs(a - b) <= e * max(abs(b), 1e-300), (a, b)
def ode(f, y, T, n=400, tol=1e-10, **k): return solve_ivp(f, (0, T), y, method='DOP853', t_eval=np.linspace(0, T, n) if n else None, rtol=tol, atol=k.pop('atol', 1e-9), **k)
R_ = lambda a, n=4: np.round(np.asarray(a, float), n).tolist()
G = 6.674e-11; GE, RE = 3.986e14, 6.371e6; GS, AU, day = 1.327e20, 1.496e11, 86400.; GJ, RJ, VJ = 1.267e17, 7.149e7, 1.306e4
pull = lambda K: (lambda t, y: np.r_[y[2:4], -K * y[:2] / np.hypot(*y[:2]) ** 3])

# ---- 1. a ship 50 km behind a station on the same circle slows down by 3 m/s. Two bodies, gravity only; where is the ship when the station has gone round once?
r0 = RE + 4e5; v0 = np.sqrt(GE / r0); gap = 5e4; turn = lambda t, y: y[1]; turn.direction = 1; turn.terminal = False
c = solve_ivp(pull(GE), (0, 8000), [r0, 0, 0, v0], method='DOP853', rtol=1e-11, atol=1e-6, events=turn); tau = c.t_events[0][-1]
def chase(dv, n=400):
    f = -gap / r0; s = ode(pull(GE), [r0 * np.cos(f), r0 * np.sin(f), -(v0 + dv) * np.sin(f), (v0 + dv) * np.cos(f)], tau, n, atol=1e-6); a = np.unwrap(np.arctan2(s.y[1], s.y[0])) - 2 * PI * s.t / tau
    return s.t, r0 * a, np.hypot(s.y[0], s.y[1]) - r0                                                    # time, distance along the circle from the station (negative = behind), height
t, x, h = chase(-3.); t, x2, h2 = chase(3.); J['chase'] = {'tau_min': tau / 60, 'x': R_(x[::8] / 1e3), 'h': R_(h[::8] / 1e3), 'x2': R_(x2[::8] / 1e3), 'h2': R_(h2[::8] / 1e3), 'end_m': float(x[-1]), 'end2_km': float(x2[-1] / 1e3)}
near(x[-1] + gap, 3 * tau * 3., 2e-2); say(1, 'period %.1f min; braking 3 m/s: %.0f m from the station after one turn; pushing 3 m/s: %.0f km' % (tau / 60, x[-1], x2[-1] / 1e3))

# ---- 2. the ellipse that turns: the Earth = a ball and a thin layer (the bulge at the equator, the lack at the poles) made of 18432 point masses; only the pull of these masses acts
J2, Re = 1.0826e-3, 6.378e6; z, wz = np.polynomial.legendre.leggauss(96); ph = np.arange(192) * 2 * PI / 192; mm = -(wz / 2)[:, None] * (3 * z ** 2 - 1)[:, None] / 2 * np.ones(192) / 192; mm *= J2 / -np.sum(mm * (3 * z[:, None] ** 2 - 1) / 2)          # share of the mass of the Earth in every point
P = np.stack([np.sqrt(1 - z ** 2)[:, None] * np.cos(ph), np.sqrt(1 - z ** 2)[:, None] * np.sin(ph), z[:, None] * np.ones(192)], -1) * Re
def extra(r): d = np.array([r, 0, 0]) - P; return -GE * np.sum(mm * d[..., 0] / np.sum(d * d, -1) ** 1.5)
rr = np.linspace(6.5e6, 7.6e6, 60); ex = np.polynomial.Chebyshev.fit(rr, [extra(r) for r in rr], 12); p0, ecc = 7.0e6, .05; q = p0 / (1 + ecc)
fl = lambda t, y: (lambda r: np.r_[y[2:4], (-GE / r ** 2 + ex(r)) * y[:2] / r])(np.hypot(*y[:2]))
low = lambda t, y: y[0] * y[2] + y[1] * y[3]; low.direction = 1
s = solve_ivp(fl, (0, 4.2 * day), [q, 0, 0, np.sqrt(GE * (1 + ecc) / q)], method='DOP853', rtol=1e-11, atol=1e-6, events=low); te, ye = s.t_events[0], s.y_events[0]; te, ye = (te[1:], ye[1:]) if te[0] < 100 else (te, ye); an = np.unwrap(np.arctan2(ye[:, 1], ye[:, 0])); n = len(te)
k = np.polyfit(np.arange(n), an, 1)[0]; per = np.polyfit(np.arange(n), te, 1)[0]; pred = 3 * PI * J2 * (Re / p0) ** 2
J['bulge'] = {'deg_turn': np.degrees(k), 'pred': np.degrees(pred), 'deg_day': np.degrees(k) * day / per, 'days': 360 / (np.degrees(k) * day / per), 'n': R_(np.arange(1, n + 1), 0), 'ang': R_(np.degrees(an - an[0] + k), 3), 'extra': float(-ex(p0) / (GE / p0 ** 2))}
near(k, pred, 2e-2); say(2, 'the ellipse turns %.3f deg in one turn (formula %.3f), %.1f deg in a day, once round in %.0f days; the additional pull is %.2e of the pull' % (np.degrees(k), np.degrees(pred), J['bulge']['deg_day'], J['bulge']['days'], J['bulge']['extra']))

# ---- 3. 200 000 rays fall on a mirror ball, spread evenly over a square; every ray is reflected on the normal at the point that it meets; count the directions
g = np.random.default_rng(4); R = .564; N = 200000; A = (2 * R) ** 2; X = g.uniform(-R, R, (N, 2)); hit = np.sum(X * X, 1) < R * R; X = X[hit]; nrm = np.c_[X, -np.sqrt(R * R - np.sum(X * X, 1))] / R; d = np.array([0, 0, 1.]); out = d - 2 * (nrm @ d)[:, None] * nrm; ct = out[:, 2]
cnt, ed = np.histogram(ct, np.linspace(-1, 1, 11)); ds = cnt / N * A / (2 * PI * .2); tot = hit.mean() * A
J['ball'] = {'ct': R_((ed[1:] + ed[:-1]) / 2), 'ds': R_(ds / (R * R / 4), 4), 'total': tot, 'shots': int(hit.sum())}; near(tot, PI * R * R, 1e-2); assert np.all(abs(ds / (R * R / 4) - 1) < .04); say(3, 'total area %.3f m^2; area per direction / (R^2/4) between %.3f and %.3f' % (tot, *(lambda u: (u.min(), u.max()))(ds / (R * R / 4))))

# ---- 4. the net of the Earth: stones come from far away with the same speed and different distances b from the line through the centre; which ones touch the ground?
def lowest(b, v, K, R0): L = 400 * R0; s = solve_ivp(pull(K), (0, 2.5 * L / v), [-L, b, v, 0], method='DOP853', rtol=1e-10, atol=1e-3, events=low); return np.hypot(*s.y_events[0][0][:2])
def net(v, K=GE, R0=RE): b = brentq(lambda b: lowest(b, v, K, R0) - R0, .5 * R0, 12 * R0, xtol=1e-4 * R0); return (b / R0) ** 2
vs = np.array([3., 4, 5, 7, 10, 15, 20, 30]); ar = np.array([net(v * 1e3) for v in vs]); ve = np.sqrt(2 * GE / RE) / 1e3; paths = []
for b in (0, .8, 1.6, 2.35, 2.55, 3.2): s = ode(pull(GE), [-8 * RE, b * RE, 5e3 * np.sqrt(1 + (ve / 5) ** 2 / 8), 0], 2.2e4, 300, atol=1e-2); rr_ = np.hypot(s.y[0], s.y[1]); i = np.argmax(rr_ < RE) if (rr_ < RE).any() else len(rr_); paths.append({'b': b, 'x': R_(s.y[0][:i:4] / RE, 3), 'y': R_(s.y[1][:i:4] / RE, 3)})
J['net'] = {'v': R_(vs, 1), 'area': R_(ar, 3), 've': ve, 'at5': float(ar[2]), 'paths': paths}; [near(a, 1 + (ve / v) ** 2, 5e-3) for a, v in zip(ar, vs)]; say(4, 'escape speed %.1f km/s; net at 5 km/s: %.2f discs; at 20 km/s: %.2f' % (ve, ar[2], ar[6]))

# ---- 5. the road to Mars: gravity of the Sun only; we look for the smallest push along the orbit of the Earth that touches the orbit of Mars, then read the clock
RM, TM = 1.524 * AU, 686.98 * day; vE = np.sqrt(GS / AU); far = lambda t, y: y[0] * y[2] + y[1] * y[3]; far.direction = -1; far.terminal = True
def top(v): s = solve_ivp(pull(GS), (1e-3, 900 * day), [AU, 0, 0, v], method='DOP853', rtol=1e-11, atol=1., events=far); return s.t_events[0][0], s.y_events[0][0]
vl = brentq(lambda v: np.hypot(*top(v)[1][:2]) - RM, vE * 1.02, vE * 1.2, xtol=1e-3); tf, yf = top(vl); s = ode(pull(GS), [AU, 0, 0, vl], tf, 120, atol=1.)
lead = 180 - 360 * tf / TM; wait = (360 - 2 * (360 * tf / (365.25 * day) - 180)) / (360 / 365.25 - 360 * day / TM); syn = 1 / (1 / 365.25 - day / TM)
J['mars'] = {'x': R_(s.y[0] / AU), 'y': R_(s.y[1] / AU), 'days': tf / day, 'dv': (vl - vE) / 1e3, 'lead': lead, 'wait': wait, 'window': syn}; near(tf / day, 365.25 * 1.262 ** 1.5 / 2, 2e-3); say(5, 'push %.2f km/s, %.0f days, Mars must be %.0f deg ahead; window every %.0f days; wait on Mars %.0f days' % ((vl - vE) / 1e3, tf / day, lead, syn, wait))

# ---- 6. the element in the stone: an alpha particle flies straight at a nucleus that is at rest and free; only the electric push between them
e, u_, ke = 1.602e-19, 1.6605e-27, 8.988e9
def back(A, Z, E=6.1e6): m, M, k, L = 4 * u_, A * u_, ke * 2 * Z * e * e, 1e-11; v = np.sqrt(2 * E * e / m); f = lambda t, y: [y[2], y[3], -k / (y[1] - y[0]) ** 2 / m, k / (y[1] - y[0]) ** 2 / M]; s = solve_ivp(f, (0, 2 * L / v * 2.2), [-L, 0, v, 0], method='DOP853', rtol=1e-11, atol=1e-20); return float(np.sign(s.y[2][-1]) * -1 * (s.y[2][-1] / v) ** 2)
EL = [('C', 12, 6), ('O', 16, 8), ('Al', 27, 13), ('Si', 28, 14), ('Fe', 56, 26)]; J['stone'] = {n: [A, back(A, Z), ((A - 4) / (A + 4)) ** 2] for n, A, Z in EL}; [near(a, b, 3e-3) for _, a, b in J['stone'].values()]; say(6, 'energy that comes back:', ', '.join('%s %.2f' % (n, v[1]) for n, v in J['stone'].items()))

# ---- 7. past Jupiter: ship and planet move freely under the pull between them, seen from the Sun; the ship comes across the road of the planet
MJ, ms, vr, b = GJ / G, 800., 1e4, GJ / 1e8
def swing(b, L=2e12): f = lambda t, y: (lambda d: np.r_[y[4:8], G * MJ * d / np.hypot(*d) ** 3, -G * ms * d / np.hypot(*d) ** 3])(y[2:4] - y[0:2]); return solve_ivp(f, (0, 2 * L / vr), [-L, -b, 0, 0, vr, VJ, 0, VJ], method='DOP853', rtol=1e-11, atol=1e-3, dense_output=True)
s = swing(b); vi, vf = np.hypot(vr, VJ), np.hypot(*s.y[4:6, -1]); rel = s.y[4:6, -1] - s.y[6:8, -1]; th = np.degrees(np.arctan2(rel[1], rel[0])); tt = 2e12 / vr + np.linspace(-3e6, 1e6, 4001); W = s.sol(tt); t0 = tt[np.argmin(np.hypot(*(W[0:2] - W[2:4])))]; tt = t0 + np.linspace(-6e5, 6e5, 24001); W = s.sol(tt); D = W[0:2] - W[2:4]; rm = np.hypot(*D); i = np.argmin(rm); w = slice(max(0, i - 5200), i + 5201, 80); s.y, s.t = W, tt
J['swing'] = {'b_km': b / 1e3, 'b_RJ': b / RJ, 'near_RJ': float(rm.min() / RJ), 'angle': abs(th), 'rel_out': float(np.hypot(*rel) / 1e3), 'v_in': vi / 1e3, 'v_out': vf / 1e3, 'esc': np.sqrt(2 * GS / (5.203 * AU)) / 1e3, 'x': R_(D[0][w] / RJ, 2), 'y': R_(D[1][w] / RJ, 2), 'v': R_(np.hypot(*s.y[4:6])[w] / 1e3, 3), 't_h': R_((s.t[w] - s.t[i]) / 3600, 2), 'px': R_((s.y[2][w] - s.y[2][i]) / RJ, 2), 'py': R_((s.y[3][w] - s.y[3][i]) / RJ, 2)}
say(7, 'b = %.2e km = %.0f R_J, nearest %.1f R_J, turned by %.1f deg, speed from the Sun %.1f -> %.1f km/s (escape there %.1f)' % (b / 1e3, b / RJ, rm.min() / RJ, th, vi / 1e3, vf / 1e3, J['swing']['esc'])); near(abs(th), 90, 1e-2); near(vf, VJ + vr, 1e-2)

# ---- 8. Pluto and Charon: two bodies with the masses that NASA gives; we start them on a circle and read the clock and the size of the circle of Pluto, as an observer does
MP, MC, D0 = 1.303e22, 1.586e21, 1.9596e7
def two(v, T=8 * day, n=2000): f = lambda t, y: (lambda d: np.r_[y[4:8], G * MC * d / np.hypot(*d) ** 3, -G * MP * d / np.hypot(*d) ** 3])(y[2:4] - y[0:2]); return ode(f, [0, 0, D0, 0, 0, -v * MC / (MP + MC), 0, v * MP / (MP + MC)], T, n, atol=1e-3)
vc = brentq(lambda v: np.hypot(*(lambda s: s.y[2:4, -1] - s.y[0:2, -1])(two(v, 3.2 * day, 50))) - D0, 180, 260); s = two(vc); an = np.unwrap(np.arctan2(s.y[3] - s.y[1], s.y[2] - s.y[0])); tp = np.interp(2 * PI, an, s.t); rP = (s.y[0, :np.searchsorted(an, 2 * PI)].max() - s.y[0, :np.searchsorted(an, 2 * PI)].min()) / 2
tot = 4 * PI ** 2 * D0 ** 3 / (G * tp ** 2); mc = tot * rP / D0; J['pluto'] = {'days': tp / day, 'rP_km': rP / 1e3, 'total': tot, 'charon': mc, 'pluto': tot - mc, 'density': (tot - mc) / (4 / 3 * PI * 1.188e6 ** 3)}; near(tp / day, 6.387, 2e-3); near(mc, MC, 1e-2); say(8, 'one turn %.3f days, circle of Pluto %.0f km -> sum %.2e, Charon %.2e, Pluto %.2e kg, density %.0f' % (tp / day, rP / 1e3, tot, mc, tot - mc, J['pluto']['density']))

# ---- 9. the fall into the Sun: start at rest, gravity only
def fall(R0): hitS = lambda t, y: y[0] - 6.96e8; hitS.terminal = True; s = solve_ivp(lambda t, y: [y[1], -GS / y[0] ** 2], (0, 1e9), [R0, 0], method='DOP853', rtol=1e-11, atol=1., events=hitS, dense_output=True); return s.t[-1], s
t1, s = fall(AU); t4, _ = fall(4 * AU); tt = np.linspace(0, t1, 60); J['fall'] = {'days': t1 / day, 'days4': t4 / day, 't': R_(tt / day, 2), 'r': R_(s.sol(tt)[0] / AU)}; near(t1 / day, 365.25 / 2 ** 2.5, 3e-3); near(t4, 8 * t1, 3e-3); say(9, 'from the Earth %.1f days, from four times as far %.0f days' % (t1 / day, t4 / day))

# ---- 10. the visitor: a stone comes from very far with 26.33 km/s; we look for the aim that brings it to 0.2559 AU from the Sun, then look at what goes out
def visit(b, n=0, L=3e3 * AU, v=2.633e4): vv = np.sqrt(v * v + 2 * GS / L); return solve_ivp(pull(GS), (0, 2 * L / v), [-L, b, vv, 0], method='DOP853', rtol=1e-11, atol=1e2, events=low, dense_output=bool(n))
b = brentq(lambda b: np.hypot(*visit(b).y_events[0][0][:2]) - .255916 * AU, .3 * AU, 3 * AU, xtol=1e3); s = visit(b, 1); i = s.t_events[0][0]; ye = s.y_events[0][0]; vo = s.y[2:4, -1]; ang = np.degrees(np.arctan2(vo[1], vo[0])); tt = i + np.sinh(np.linspace(-3.2, 3.2, 161)) * 12 * day; W = s.sol(tt); rl = np.hypot(*s.y[:2, -1])
J['visit'] = {'b_AU': b / AU, 'angle': abs(ang), 'v_near': float(np.hypot(*ye[2:4]) / 1e3), 'v_out': float(np.sqrt(np.hypot(*vo) ** 2 - 2 * GS / rl) / 1e3), 'hand': np.sqrt(GS * .20113 / (.255916 * AU)) / 1e3, 't': R_((tt - i) / day, 2), 'x': R_(W[0] / AU), 'y': R_(W[1] / AU), 'v': R_(np.hypot(W[2], W[3]) / 1e3, 2)}
near(abs(ang), 2 * np.degrees(np.arcsin(1 / 1.20113)), 1e-2); near(J['visit']['v_out'], 26.33, 2e-3); say(10, 'aim %.2f AU, turned by %.0f deg, %.1f km/s at the nearest point, out with %.2f km/s; by hand %.1f km/s' % (b / AU, abs(ang), J['visit']['v_near'], J['visit']['v_out'], J['visit']['hand']))
json.dump(J, open(sys.argv[1] if len(sys.argv) > 1 else 'voyage.json', 'w')); print('all ten tests agree with the answers')
