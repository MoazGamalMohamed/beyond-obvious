"""foucault.py OUT.json : tests of Lecture 16 (Foucault's pendulum, the rotating floor). The programs follow bodies in axes that do not turn, with Newton's law only.
Nobody tells them the forces of the rotating floor (Coriolis, centrifugal), the factor sin(latitude), the cone or the area of a cap. The comparison comes at the end of every test (`near(...)` stops the program)."""
import json, sys, time
import numpy as np
J = {}; T0 = time.time(); PI = np.pi; Om = 2 * PI / 86164.1; RE = 6.371e6; G0 = 9.81; hb, mn = 1.054571817e-34, 1.67492750e-27
def say(n, *a): print(f'{n} [{time.time() - T0:4.1f} s]', *a, flush=True)
def near(a, b, e): assert abs(a - b) <= e * max(abs(b), 1e-300), (a, b)
R_ = lambda a, n=4: np.round(np.asarray(a, float), n).tolist()
def rk4(f, y, dt, n, every=1):
    out = [y.copy()]; t = 0.
    for i in range(n):
        a = f(t, y); b = f(t + dt / 2, y + dt / 2 * a); c = f(t + dt / 2, y + dt / 2 * b); d = f(t + dt, y + dt * c); y = y + dt / 6 * (a + 2 * b + 2 * c + d); t += dt
        if (i + 1) % every == 0: out.append(y.copy())
    return np.array(out)

# ---- 1. a puck on a smooth disk that turns once in 4 s. Seen from outside: a straight line. The points are then read off in the axes painted on the disk
W = 2 * PI / 4; t = np.linspace(0, 2., 201); p = np.array([1.2 * t - 1.2, 0 * t]); c, s = np.cos(W * t), np.sin(W * t); q = np.array([c * p[0] + s * p[1], -s * p[0] + c * p[1]])
# the two forces of the lecture, only for the comparison: a'' = 2 W (y', -x') + W^2 (x, y)
rot = rk4(lambda _, y: np.array([y[2], y[3], 2 * W * y[3] + W * W * y[0], -2 * W * y[2] + W * W * y[1]]), np.array([-1.2, 0, 1.2, 1.2 * W]), .0025, 800, 4)
J['disk'] = {'t': R_(t, 3), 'out': R_(p, 4), 'on': R_(q, 4)}; e = np.abs(rot[:, :2] - q.T).max(); assert e < 1e-6; say(1, 'straight outside, curved on the disk; the two forces give the same curve to %.0e m' % e)

# ---- 2. a pendulum of 67 m on a turning ball (the Earth). Axes that do not turn, gravity to the centre, a wire of fixed length, a hook that goes round. One hour at 13 latitudes at once
l = 67.; lat = np.radians(np.r_[np.arange(-90, 91, 15), 48.85]); n = len(lat); Ov = np.array([0, 0, Om])
def frame(t): a = Om * t; C, S = np.cos(lat), np.sin(lat); up = np.array([C * np.cos(a), C * np.sin(a), S]).T; ea = np.array([-np.sin(a) * np.ones(n), np.cos(a) * np.ones(n), np.zeros(n)]).T; return ea, np.cross(up, ea), up      # east, north, up of every town at the time t
def hook(t): up = frame(t)[2]; r = RE * up; ax = -Om ** 2 * np.c_[r[:, 0], r[:, 1], 0 * r[:, 0]]; return r, ax                                                           # place of the hook, and its acceleration on its circle
def grav(r): return -G0 * RE ** 2 * r / (r ** 2).sum(1)[:, None] ** 1.5
def f(t, y): s, v = y; r, ax = hook(t); a = grav(r + s) - ax; lam = ((a * s).sum(1) + (v ** 2).sum(1)) / (s ** 2).sum(1); return np.array([v, a - lam[:, None] * s])      # s = from the hook to the ball; the wire takes away whatever would change its length
ea, no, up = frame(0.); r, ax = hook(0.); d = grav(r) - ax; d /= np.linalg.norm(d, axis=1)[:, None]; e1 = ea - (ea * d).sum(1)[:, None] * d; e1 /= np.linalg.norm(e1, axis=1)[:, None]                     # the plumb line, and a start 3 m to the east of it, at rest on the floor
s0 = l * (np.sqrt(1 - (3 / l) ** 2) * d + 3 / l * e1); y0 = np.array([s0, np.cross(Ov, s0)]); dt = .05; Tp = 2 * PI * np.sqrt(l / G0); N = int(3600 / dt); Y = rk4(f, y0, dt, N, 4); tt = np.arange(len(Y)) * .2
def track(j0, j1):
    P = []
    for j in range(j0, j1): ea, no, _ = frame(tt[j]); s = Y[j, 0]; P.append([(s * ea).sum(1), (s * no).sum(1)])
    return np.array(P)                                                                             # (time, east/north, town)
def line(P): P = P - P.mean(0); return np.array([.5 * np.arctan2(2 * (P[:, 0, i] * P[:, 1, i]).mean(), (P[:, 0, i] ** 2 - P[:, 1, i] ** 2).mean()) for i in range(n)])
k = int(round(Tp / .2)); a0, a1 = line(track(0, k + 1)), line(track(len(Y) - k - 1, len(Y))); h = (tt[len(Y) - k - 1]) / 3600; rate = -np.degrees(a1 - a0) / h; day = rate * 86164.1 / 3600; rule = 360 * np.sin(lat)
Pp = track(0, len(Y))[:, :, -1]; J['pend'] = {'lat': R_(np.degrees(lat), 2), 'day': R_(day, 2), 'rule': R_(rule, 2), 'T': Tp, 'paris_hour': float(rate[-1]), 'x': R_(Pp[:420, 0], 3), 'y': R_(Pp[:420, 1], 4)}
for a, b in zip(day, rule): assert abs(a - b) < 1.0, (a, b)
say(2, 'swing %.1f s; Paris %.2f degrees in an hour; in one turn of the Earth:' % (Tp, rate[-1]), R_(day, 1), 'rule', R_(rule, 1))

# ---- 3. the same at the pole with an Earth that turns 1/16 as fast as the swing, to see the star that is drawn on the floor (flat, small swings)
w0 = 1.; wf = 1 / 16; t = np.linspace(0, 2 * PI * 16, 3001); S = rk4(lambda _, y: np.array([y[2], y[3], -w0 ** 2 * y[0], -w0 ** 2 * y[1]]), np.array([1., 0, 0, wf]), t[1], 3000); c, s = np.cos(wf * t), np.sin(wf * t)
J['star'] = {'x': R_(c * S[:, 0] + s * S[:, 1], 3), 'y': R_(-s * S[:, 0] + c * S[:, 1], 3)}

# ---- 4. an arrow carried over a ball, never turned by hand: after every small step only the part that sticks out of the ground is taken away
def carry(P):
    P = P / np.linalg.norm(P, axis=1)[:, None]; a = np.cross([0, 0, 1.], P[0]) if abs(P[0, 2]) < .99 else np.array([1., 0, 0]); a -= a @ P[0] * P[0]; a /= np.linalg.norm(a); v = a.copy(); A = [v.copy()]
    for p in P[1:]: v = v - (v @ p) * p; v /= np.linalg.norm(v); A.append(v.copy())
    b = np.cross(P[0], a); return np.arctan2(v @ b, v @ a), np.array(A)
ph = np.linspace(0, 2 * PI, 20001); hol = []
for L in np.radians([15, 30, 48.85, 60, 75]): an, _ = carry(np.c_[np.cos(L) * np.cos(ph), np.cos(L) * np.sin(ph), np.full(len(ph), np.sin(L))]); hol.append(np.degrees(an) % 360)
want = 360 * (1 - np.sin(np.radians([15, 30, 48.85, 60, 75])))
for a, b in zip(hol, want): near(a, b, 2e-3)
tri = np.r_[[[np.sin(x), 0, np.cos(x)] for x in np.linspace(0, PI / 2, 4001)], [[np.cos(x), np.sin(x), 0] for x in np.linspace(0, PI / 2, 4001)], [[0, np.cos(x), np.sin(x)] for x in np.linspace(0, PI / 2, 4001)]]; an, _ = carry(tri); near(np.degrees(an), 90, 1e-3)
rng = np.random.default_rng(16); X = rng.normal(size=(400000, 3)); X /= np.linalg.norm(X, axis=1)[:, None]; loops = []
for _ in range(8):                                                                                # crooked loops: the turn of the arrow against the area inside, counted with points thrown at random on the ball
    am = rng.uniform(.05, .3, 4); fa = rng.uniform(0, 2 * PI, 4); b = rng.uniform(.3, 1.1); rim = lambda a: b * (1 + .5 * sum(am[i] * np.cos((i + 1) * a + fa[i]) for i in range(4))); q = ph; th = rim(q); an, _ = carry(np.c_[np.sin(th) * np.cos(q), np.sin(th) * np.sin(q), np.cos(th)])
    area = 4 * PI * (np.arccos(X[:, 2]) < rim(np.arctan2(X[:, 1], X[:, 0]))).mean(); loops.append([area, an % (2 * PI)]); assert abs(area - an % (2 * PI)) < .03, loops[-1]
J['arrow'] = {'lat': [15, 30, 48.85, 60, 75], 'turn': R_(hol, 2), 'rule': R_(want, 2), 'loops': R_(loops, 3)}; say(4, 'the arrow comes back turned by', R_(hol, 1), 'degrees; areas north of the circles', R_(want, 1), '; eight crooked loops (area, turn):', R_(loops, 2))

# ---- 5. air that is pulled to a low pressure. Axes that do not turn; the floor turns and rubs the air. The same program for a storm and for a kitchen sink
def winds(size, acc, rub, spin, T, m=24, n=4000, every=10):
    a = 2 * PI * np.arange(m) / m; x = size * np.array([np.cos(a), np.sin(a)]); y = np.array([x[0], x[1], -spin * x[1], spin * x[0]])
    def g(t, y): r = np.hypot(y[0], y[1]); pull = acc * (r / size) * np.exp(.5 - .5 * (r / size) ** 2 * 1.0) + spin ** 2 * r; fx = -spin * y[1]; fy = spin * y[0]; return np.array([y[2], y[3], -pull * y[0] / (r + 1e-9 * size) - rub * (y[2] - fx), -pull * y[1] / (r + 1e-9 * size) - rub * (y[3] - fy)])
    Y = rk4(g, y, T / n, n, every); t = np.arange(len(Y)) * T / n * every; c, s = np.cos(spin * t)[:, None], np.sin(spin * t)[:, None]; return c * Y[:, 0] + s * Y[:, 1], -s * Y[:, 0] + c * Y[:, 1], Y, t
spin = Om * np.sin(np.radians(45)); rows = {}
for name, sg in (('north', 1), ('south', -1)): x, y, Y, t = winds(5e5, 2e-3, 5e-5, sg * spin, 2.5 * 86400); rows[name] = [R_(x[:240, ::2] / 5e5, 3), R_(y[:240, ::2] / 5e5, 3)]; an = np.unwrap(np.arctan2(y[:, 0], x[:, 0])); rows[name + '_turn'] = float(np.degrees(an[-1] - an[0])); rows['speed'] = float(np.hypot(np.gradient(x[:, 0], t), np.gradient(y[:, 0], t)).max())
assert rows['north_turn'] > 90 and rows['south_turn'] < -90
# the ratio that decides: the turn of the floor during the trip, 2 Omega sin(lat) L/U; the side way in units of L for a body sent straight at the centre
def miss(L_, U): T = L_ / U; n = 2000; y = rk4(lambda _, y: np.array([y[2], y[3], 0 * y[0], 0 * y[1]]), np.array([-L_, 0, U, -spin * L_]), T / n, n)[-1]; a = spin * T; return abs(-np.sin(a) * y[0] + np.cos(a) * y[1]) / L_
J['storm'] = {**rows, 'miss_storm': float(miss(5e5, 10.)), 'miss_sink': float(miss(.3, .1)), 'ratio_storm': 2 * spin * 5e5 / 10, 'ratio_sink': 2 * spin * 3}; say(5, 'air turns %.0f degrees in the north, %.0f in the south, wind up to %.0f m/s; side way / distance: storm %.2f, sink %.1e' % (rows['north_turn'], rows['south_turn'], rows['speed'], J['storm']['miss_storm'], J['storm']['miss_sink']))

# ---- 6. the quiet tank of 1962: 6 feet wide, hole 3/8 inch, latitude 42. Water that turned only with the building is pulled straight to the hole (no push sideways)
Ra, rh = .9144, .0047625; sp = Om * np.sin(np.radians(42.36)); r = np.array([Ra, 0, 0, sp * Ra]); tq = 0.
while np.hypot(r[0], r[1]) > rh: d = np.hypot(r[0], r[1]); vr = -2e-3 * Ra / d; dtt = 2e-4 * d / abs(vr); e = r[:2] / d; vt = r[3] * e[0] - r[2] * e[1]; r[:2] += dtt * (vr * e + vt * np.array([-e[1], e[0]])); d2 = np.hypot(r[0], r[1]); e2 = r[:2] / d2; vt2 = vt - vr * vt / d * dtt; r[2:] = vr * e2 + vt2 * np.array([-e2[1], e2[0]])      # only the radial pull acts: the sideways speed changes by -vr vt/r
d = np.hypot(r[0], r[1]); wt = (r[0] * r[3] - r[1] * r[2]) / d ** 2; J['tank'] = {'period': 2 * PI / wt, 'gain': wt / sp, 'rule': (Ra / rh) ** 2}; near(wt / sp, (Ra / rh) ** 2, 2e-2); say(6, 'water at the hole turns once in %.1f s (seen: 3 to 4 s), %.0f times faster than the building' % (2 * PI / wt, wt / sp))

# ---- 7. a neutron that takes two ways at once in a frame that turns with the Earth (1979): action of free flight in axes that do not turn, corners that move
lam, A = 1.262e-10, 8.864e-4; v = 2 * PI * hb / mn / lam; wn = Om * np.cos(np.radians(38.95)); a = np.radians(22.1); L = np.sqrt(A / (2 * np.sin(a) * np.cos(a)) ) * 1.; P0, PB, PC, PD = [np.array(q) for q in ([0., 0], [L * np.cos(a), L * np.sin(a)], [L * np.cos(a), -L * np.sin(a)], [2 * L * np.cos(a), 0])]
near(2 * L * np.cos(a) * L * np.sin(a), A, 1e-9); tl = L / v; at = lambda p, t: np.array([np.cos(wn * t) * p[0] - np.sin(wn * t) * p[1], np.sin(wn * t) * p[0] + np.cos(wn * t) * p[1]])
act = lambda M: .5 * mn * (((at(M, tl) - at(P0, 0)) ** 2).sum() + ((at(PD, 2 * tl) - at(M, tl)) ** 2).sum()) / tl / hb; dph = act(PB) - act(PC); J['neutron'] = {'phase': float(np.degrees(dph)), 'rule': float(np.degrees(2 * mn * wn * A / hb))}; near(abs(dph), 2 * mn * wn * A / hb, 1e-3); say(7, 'neutron: phase between the two ways %.1f degrees (2 m Omega A/hbar = %.1f; measured 94.6)' % (np.degrees(dph), J['neutron']['rule']))
# ---- 8. a pendulum whose wire is free in all directions, floor at rest: a swing that is a thin ellipse turns by itself. The full motion on the ball of radius l, no small angles
def ell(l, a, b, turns=40):
    w = np.sqrt(G0 / l); y = np.array([a, 0, -np.sqrt(l * l - a * a), 0, b * w, 0.])
    def g(_, y): s, v = y[:3], y[3:]; lam = (v @ v - G0 * s[2]) / (l * l); return np.r_[v, -lam * s + np.array([0, 0, -G0])]
    n = 400 * turns; Y = rk4(g, y, 2 * PI / w / 400, n); r = np.hypot(Y[:, 0], Y[:, 1]); i = [j for j in range(1, n) if r[j] >= r[j - 1] and r[j] > r[j + 1]]; an = []; tm = []
    for j in i: q = .5 * (r[j - 1] - r[j + 1]) / (r[j - 1] - 2 * r[j] + r[j + 1]); th = np.unwrap(np.arctan2(Y[j - 1:j + 2, 1], Y[j - 1:j + 2, 0])); an.append(th[1] + q * (th[2] - th[0]) / 2); tm.append(j + q)
    an = np.array(an); k = np.arange(len(an)); an = np.unwrap(2 * an) / 2; return np.polyfit(np.array(tm) * 2 * PI / w / 400, an, 1)[0], .375 * w * a * b / l ** 2, Y
sp = Om * np.sin(np.radians(48.85)); e1, r1, Y1 = ell(1., .1, .01); e2, r2, _ = ell(67., 3., .01); near(e1, r1, .02); near(e2, r2, .02); _, _, Yb = ell(1., .45, .1, 9)
J['ellipse'] = {'short': e1 / sp, 'long': e2 / sp, 'x': R_(Yb[::12, 0] / .45, 3), 'y': R_(Yb[::12, 1] / .45, 3)}; say(8, 'an ellipse 1 cm wide turns by itself: wire of 1 m %.1f times as fast as the floor of Paris, wire of 67 m %.3f times' % (e1 / sp, e2 / sp))

# ---- 9. a ball falls from a height h (no air). Axes that do not turn: the ball takes the speed of its hook along; the floor moves on below it. How far east of the plumb line?
def fall(h, la):
    la = np.radians(la); up = np.array([np.cos(la), 0, np.sin(la)]); ge = -G0 * up + Om ** 2 * RE * np.cos(la) * np.array([1., 0, 0]); d = ge / np.linalg.norm(ge); foot = RE * up; top = foot - h * d; v = np.cross([0, 0, Om], top); r = np.r_[0., 0, 0, v]   # r = from the top
    g = lambda _, y: np.r_[y[3:], -G0 * RE ** 2 * (top + y[:3]) / np.linalg.norm(top + y[:3]) ** 3]; dt = np.sqrt(2 * h / G0) / 2000; t = 0.
    ho = lambda y, t: (lambda q: (q - foot) @ -d)(np.array([np.cos(Om * t) * (top + y[:3])[0] + np.sin(Om * t) * (top + y[:3])[1], -np.sin(Om * t) * (top + y[:3])[0] + np.cos(Om * t) * (top + y[:3])[1], (top + y[:3])[2]]))
    while True:
        q = rk4(g, r, dt, 1)[-1]
        if ho(q, t + dt) < 0: u = ho(r, t) / (ho(r, t) - ho(q, t + dt)); r = r + u * (q - r); t += u * dt; break
        r = q; t += dt
    p = top + r[:3]; return -np.sin(Om * t) * p[0] + np.cos(Om * t) * p[1], t
fe, ft = fall(67., 48.85); ff, _ = fall(158.5, 50.9); near(fe, Om * G0 * ft ** 3 / 3 * np.cos(np.radians(48.85)), .02); J['fall'] = {'paris': fe, 'freiberg': ff, 't': ft}; say(9, 'falls %.1f mm to the east from 67 m, %.1f mm in a shaft of 158.5 m (Reich 1831 found 28)' % (1e3 * fe, 1e3 * ff))

# ---- 10. a charge bound to a centre in a weak magnetic field: Newton's law with the force q v x B only. Its path turns as a whole, like the pendulum
wc = .02; Y = rk4(lambda _, y: np.array([y[2], y[3], -y[0] + wc * y[3], -y[1] - wc * y[2]]), np.array([1., 0, 0, 0]), 2 * PI / 400, 400 * 12, 1); Q = Y[-401:]; a = .5 * np.arctan2(2 * (Q[:, 0] * Q[:, 1]).mean(), (Q[:, 0] ** 2 - Q[:, 1] ** 2).mean()); rt = -a / (11.5 * 2 * PI); near(rt, wc / 2, .02); J['larmor'] = {'rate': rt, 'rule': wc / 2}
say(10, 'a charge in a weak field: its line turns at %.4f, half of eB/m = %.4f' % (rt, wc / 2))
if len(sys.argv) > 1: json.dump(J, open(sys.argv[1], 'w'))
