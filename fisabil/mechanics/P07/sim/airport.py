"""airport.py: every number of problem session 7 (Lectures 16 and 17, a day in an airport). Everything is moved by Newton's law in axes that do not turn; what the rider sees is read afterwards. Our formulas are used only for the comparison.
   python airport.py OUT.json"""
import json, sys, time
import numpy as np
T0 = time.time(); J = {}; PI = np.pi; OE = 7.292e-5; RE = 6.371e6
def say(n, *a): print(f'{n} [{time.time() - T0:4.1f} s]', *a, flush=True)
def near(a, b, e): assert abs(a - b) <= e * max(abs(b), 1e-300), (a, b)
def rk4(f, y, dt, n, every=1):
    out = [y.copy()]; t = 0.
    for i in range(n):
        a = f(t, y); b = f(t + dt / 2, y + dt / 2 * a); c = f(t + dt / 2, y + dt / 2 * b); d = f(t + dt, y + dt * c); y = y + dt / 6 * (a + 2 * b + 2 * c + d); t += dt
        if (i + 1) % every == 0: out.append(y.copy())
    return np.array(out)
def acc(x, h): return (x(h) - 2 * x(0) + x(-h)) / h ** 2                        # acceleration of a motion x(t) at t = 0

# ---- 1. a turning city, R = 100 m, one g on the floor. A runner seen from outside: what must the floor push with? And a ball let go from 2 m
R = 100.; g = 10.; W = np.sqrt(g / R)
def push(v): return -acc(lambda t: R * np.array([np.cos((W + v / R) * t), np.sin((W + v / R) * t)]), 1e-3)[0]
V = np.linspace(-32, 10, 43); N = [push(v) / g for v in V]; h = 2.; r = R - h; L = np.sqrt(R * R - r * r); t = L / (W * r); off = R * (W * t - np.arctan2(L, r)); ts = np.linspace(0, t, 40); p = np.c_[r + 0 * ts, W * r * ts]; c, s = np.cos(W * ts), np.sin(W * ts); q = np.c_[c * p[:, 0] + s * p[:, 1], -s * p[:, 0] + c * p[:, 1]]
J['city'] = {'period': 2 * PI / W, 'v': V.tolist(), 'N': N, 'with5': push(5) / g, 'against5': push(-5) / g, 'free': W * R, 'drop': off, 'path': q.tolist()}; near(push(5) / g, (W * R + 5) ** 2 / R / g, 1e-6); say('1 city', 'turn every %.1f s' % (2 * PI / W), 'with/against 5 m/s: %.3f %.3f' % (push(5) / g, push(-5) / g), 'floats at', W * R, 'drop misses by %.3f m' % off)

# ---- 2. a scale in an aeroplane over the equator, 250 m/s: the plane goes round with the Earth and along it
GM = 9.80 * RE ** 2 + OE ** 2 * RE ** 3                                              # so that a scale at rest on the equator reads 9.80
def scale(v): w = OE + v / RE; return GM / RE ** 2 - (-acc(lambda t: RE * np.array([np.cos(w * t), np.sin(w * t)]), 2.)[0])
g0, ge, gw = scale(0), scale(250.), scale(-250.); J['scale'] = {'rest': g0, 'east': ge, 'west': gw, 'kg': [80 * ge / g0, 80 * gw / g0], 'v': np.linspace(-300, 300, 31).tolist(), 'kgs': [80 * scale(v) / g0 for v in np.linspace(-300, 300, 31)]}; near((gw - ge) / g0, 4 * OE * 250 / 9.80, 2e-3); say('2 scale', J['scale']['kg'], 'difference %.3f kg' % (80 * (gw - ge) / g0))

# ---- 3. wind of a weather map: the air is drawn to the low pressure by a steady pull that turns with the ground; seen from outside, on a ground that turns at Omega sin(latitude). A weak friction with the ground
lam = np.radians(45); O = OE * np.sin(lam); P0 = 400. / 3e5 / 1.2; k = 1 / (1.0 * 86400)
def wind(t, y):
    x, v = y[:2], y[2:]; c, s = np.cos(O * t), np.sin(O * t); u = v - O * np.array([-x[1], x[0]]); return np.r_[v, P0 * np.array([c, s]) - O * O * x - k * u]             # the bowl of the turning Earth holds air at rest on the ground
n = 6 * 1440; Y = rk4(wind, np.array([0., 0., 0., 0.]), 60., n, 10); tt = np.arange(len(Y)) * 600.; c, s = np.cos(O * tt), np.sin(O * tt); X = np.c_[c * Y[:, 0] + s * Y[:, 1], -s * Y[:, 0] + c * Y[:, 1]]; u = np.c_[Y[:, 2] + O * Y[:, 1], Y[:, 3] - O * Y[:, 0]]; U = np.c_[c * u[:, 0] + s * u[:, 1], -s * u[:, 0] + c * u[:, 1]]
sp = np.hypot(*U[-1]); an = np.degrees(np.arctan2(U[-1, 1], U[-1, 0])); J['wind'] = {'rule': P0 / (2 * O), 'speed': sp, 'angle': an, 'x': (X / 1e3)[::4].tolist(), 'U': U[::4].tolist()}; near(sp, P0 / (2 * O), .05); assert -90 < an < -75; say('3 wind', 'rule', P0 / (2 * O), 'program', sp, 'angle to the pull', an)

# ---- 4. the fuel meter: a U of pipe flaps up and down; beads of fuel run through it. Height of a bead = x(t) phi(t). The push that it needs is found from its path alone; the U twists like a spring
L, d, K, JJ, f = .5, .4, 1e6, .1, 50.; om = 2 * PI * f; a0 = .002
def lag(q, rho_area):                                                              # q kg/s, rho_area = kg of fuel in a metre of pipe
    v = q / rho_area; nb = 60; path = 2 * L + d; s0 = (np.arange(nb) + .5) / nb * path; mb = rho_area * path / nb
    def place(s): s = s % path; x = np.where(s < L, s, np.where(s < L + d, L, path - s)); y = np.where(s < L, -d / 2, np.where(s < L + d, s - L - d / 2, d / 2)); return x, y
    hh = 1e-6
    def torque(t):
        z = [place(s0 + v * (t + j * hh)) for j in (-1, 0, 1)]; h3 = [x * a0 * np.cos(om * (t + j * hh)) for (x, y), j in zip(z, (-1, 0, 1))]; a = (h3[0] - 2 * h3[1] + h3[2]) / hh ** 2; ok = (abs((z[2][0] - 2 * z[1][0] + z[0][0])) < 1e-12) & (abs(z[2][0] - z[0][0]) < 3 * v * hh); return -(mb * a * z[1][1] * ok).sum()
    dt = 1 / f / 400; n = 400 * 12; y = np.array([0., 0.]); TQ = np.array([torque(i * dt / 2) for i in range(2 * n + 1)]); th = []
    for i in range(n):
        F = lambda y, T: np.array([y[1], (T - K * y[0] - 2 * .03 * np.sqrt(K * JJ) * y[1]) / JJ]); a = F(y, TQ[2 * i]); b = F(y + dt / 2 * a, TQ[2 * i + 1]); c = F(y + dt / 2 * b, TQ[2 * i + 1]); e = F(y + dt * c, TQ[2 * i + 2]); y = y + dt / 6 * (a + 2 * b + 2 * c + e); th.append(y[0])
    th = np.array(th[-400 * 4:]); t = (np.arange(n) + 1)[-400 * 4:] * dt; ph = lambda z: np.angle((z * np.exp(-1j * om * t)).sum()); return (ph(L * a0 * np.cos(om * t) + d / 2 * th) - ph(L * a0 * np.cos(om * t) - d / 2 * th)) / om
qs = [2, 5, 10, 15, 20]; lg = [lag(q, 4.0) for q in qs]; lg2 = [lag(q, 8.0) for q in (5, 15)]; J['fuel'] = {'q': qs, 'us': [1e6 * x for x in lg], 'heavy': [[5, 1e6 * lg2[0]], [15, 1e6 * lg2[1]]], 'rule': [1e6 * 2 * q * d * d / K for q in qs]}; say('4 fuel', np.round(J['fuel']['us'], 3), 'twice the density', np.round(1e6 * np.array(lg2), 3), 'rule', np.round(J['fuel']['rule'], 3)); [near(a, b, .05) for a, b in zip(J['fuel']['us'], J['fuel']['rule'])]

# ---- 5. the sensor in a phone: a mass on springs fixed to a phone that turns; seen from outside. It is driven along the phone's x; how wide does it swing along y?
def sensor(Om, Q=300, n=2200):
    gm = 1 / Q; x, y, u, v = 1., 0., 0., Om; dt = 2 * PI / 60; out = []; N = n * 60 // 1
    def F(t, x, y, u, v): c, s = np.cos(Om * t), np.sin(Om * t); d = -gm * np.sin(t); return -x - gm * (u + Om * y) + d * c, -y - gm * (v - Om * x) + d * s
    from math import cos, sin
    def G(t, z): x, y, u, v = z; c, s = cos(Om * t), sin(Om * t); d = -gm * sin(t); return (u, v, -x - gm * (u + Om * y) + d * c, -y - gm * (v - Om * x) + d * s)
    z = (x, y, u, v)
    for i in range(N):
        t = i * dt; a = G(t, z); b = G(t + dt / 2, tuple(p + dt / 2 * q for p, q in zip(z, a))); c = G(t + dt / 2, tuple(p + dt / 2 * q for p, q in zip(z, b))); e = G(t + dt, tuple(p + dt * q for p, q in zip(z, c))); z = tuple(p + dt / 6 * (A + 2 * B + 2 * C + D) for p, A, B, C, D in zip(z, a, b, c, e))
        if i > N - 121: T = (i + 1) * dt; C, S = cos(Om * T), sin(Om * T); out.append((C * z[0] + S * z[1], -S * z[0] + C * z[1]))
    o = np.array(out); return np.ptp(o[:, 1]) / np.ptp(o[:, 0])
Os = [2e-5, 5e-5, 1e-4, 1.5e-4]; rt = [sensor(o) for o in Os]; J['sensor'] = {'O': Os, 'ratio': rt, 'rule': [2 * o * 300 for o in Os], 'phone_nm': 2 * (2 * PI / 10) * 1000 / (2 * PI * 2e4) * 5000}; [near(a, b, .03) for a, b in zip(rt, J['sensor']['rule'])]; say('5 sensor', np.round(rt, 4), 'rule', J['sensor']['rule'], 'phone: %.0f nm' % J['sensor']['phone_nm'])

# ---- 6. an aeroplane at rest in Cairo: three sensors nailed to it, at an angle that nobody knows. Its axes at two moments give its turning; gravity gives up
def rot(t): c, s = np.cos(OE * t), np.sin(OE * t); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def ground(l): return np.array([[-0., 1, 0], [-np.sin(l), 0, np.cos(l)], [np.cos(l), 0, np.sin(l)]]).T               # columns: east, north, up
rng = np.random.default_rng(1); res = []
for city, l in (('Cairo', 30.1), ('Paris', 48.9), ('Oslo', 59.9), ('Singapore', 1.4)):
    l = np.radians(l); H = np.radians(37.); Q = ground(l) @ np.array([[np.cos(H), -np.sin(H), 0], [np.sin(H), np.cos(H), 0], [0, 0, 1]]); dt = 60.; M = (rot(0) @ Q).T @ (rot(dt) @ Q); w = np.array([M[2, 1] - M[1, 2], M[0, 2] - M[2, 0], M[1, 0] - M[0, 1]]) / 2 / dt
    res.append([city, np.degrees(l), np.degrees(np.arctan2(w[2], np.hypot(w[0], w[1]))), np.degrees(np.arctan2(w[0], w[1])), np.degrees(w[2]) * 3600, np.degrees(np.hypot(w[0], w[1])) * 3600])
J['north'] = res; [near(r[2], r[1], 1e-3) for r in res]; [near(abs(r[3]), 37, 1e-3) for r in res]; say('6 north', [[r[0]] + [round(x, 2) for x in r[1:]] for r in res])

# ---- 7. three legs of 10 000 km and two right-angle turns to the left; a gyroscope rides along
def legs(Lk, turn, R=RE, n=4000):
    p, e = np.array([0, 0, 1.]), np.array([1., 0, 0]); a = e.copy(); s0 = p.copy()
    for k in range(3):
        for i in range(n): dd = Lk / R / n; p2 = p * np.cos(dd) + e * np.sin(dd); e = e * np.cos(dd) - p * np.sin(dd); p = p2; a = a - (a @ p) * p; a /= np.linalg.norm(a)
        if k < 2: c, s = np.cos(turn), np.sin(turn); e = c * e + s * np.cross(p, e)
    return np.linalg.norm(p - s0) * R, np.degrees(np.arctan2(a @ np.array([0, 1., 0]), a @ np.array([1., 0, 0])))
m, a = legs(1e7, PI / 2); R0 = 1e7 * 2 / PI; x = 1e6 / RE; A = np.arccos(np.cos(x) / (1 + np.cos(x))); m2, a2 = legs(1e6, PI - A); J['legs'] = {'miss_km': m / 1e3, 'gyro': a, 'R': R0 / 1e3, 'small': np.degrees(A), 'gyro2': a2, 'rule2': np.degrees(3 * A - PI)}; near(abs(a2), np.degrees(3 * A - PI), 1e-2); say('7 legs', J['legs'])

# ---- 8. a wheel with two lumps of 100 g on its two faces, on opposite sides: the bearing must push; landing speed 70 m/s, tyre 0.55 m
mw, rr, wd = .1, .25, .3; w0 = 70 / .55
def bearing(w): 
    pos = lambda t, s: np.array([s * rr * np.cos(w * t), s * rr * np.sin(w * t), s * wd / 2]); F = [mw * acc(lambda t: pos(t, s), 1e-5) for s in (1, -1)]; return np.linalg.norm(F[0] + F[1]), np.linalg.norm(np.cross(pos(0, 1), F[0]) + np.cross(pos(0, -1), F[1])), np.linalg.norm(F[0])
F0, C0, F1 = bearing(w0); J['wheel'] = {'net': F0, 'couple': C0, 'each': F1, 'turns': w0 / 2 / PI, 'double': bearing(2 * w0)[1] / C0}; near(C0, mw * w0 ** 2 * rr * wd, 1e-3); assert F0 < 1e-3 * F1; say('8 wheel', J['wheel'])

# ---- 9. a telescope of 11 t and a wheel of 45 kg: an inner motor pushes the one against the other. Cylinders
It = 11110 * (3 * 2.1 ** 2 + 13.2 ** 2) / 12; Iw = .5 * 45 * .3 ** 2; up = 60.; A = (PI / 2) / (900 - up); tau = It * A / up; f = lambda t, y: np.array([y[1], (tau if t < up else -tau if 900 - up <= t < 900 else 0) / It, y[3], -(tau if t < up else -tau if 900 - up <= t < 900 else 0) / Iw]); Y = rk4(f, np.zeros(4), .5, 2000, 20)
J['tel'] = {'ratio': It / Iw, 'angle': np.degrees(Y[-1, 0]), 'end': Y[-1, 1], 'wheel_turns': abs(Y[-1, 2]) / 2 / PI, 'wheel_hz': abs(Y[50, 3]) / 2 / PI, 'th': np.degrees(Y[:, 0]).tolist(), 'wh': (abs(Y[:, 3]) / 2 / PI).tolist(), 't': (np.arange(len(Y)) * 10.).tolist()}; near(J['tel']['angle'], 90, .01); near(J['tel']['wheel_turns'], J['tel']['ratio'] / 4, .01); say('9 telescope', {k: v for k, v in J['tel'].items() if not isinstance(v, list)})

# ---- 10. a cat of two halves, each of twelve small masses; the halves twist against each other, legs in and legs out by turns. Total turning momentum is counted mass by mass
def half(leg): a = np.arange(8) * PI / 4; body = np.c_[.05 * np.cos(a), .05 * np.sin(a)] ; legs = np.array([[s * .04, -leg] for s in (-1, 1)] * 2); return np.r_[body, legs], np.r_[np.full(8, .17), np.full(4, .09)]
def I2(leg): r, m = half(leg); return (m * (r ** 2).sum(1)).sum()
a_in = .05; lo = brentq = None; x0, x1 = .05, .4
for _ in range(60): xm = (x0 + x1) / 2; x0, x1 = (xm, x1) if I2(xm) < 4 * I2(a_in) else (x0, xm)
out_leg = (x0 + x1) / 2; Iin, Iout = I2(a_in), I2(out_leg); ang = np.zeros(2); vel = np.zeros(2); rec = [[0., 0., 0.]]; Ltot = 0.; T = .10; G = np.radians(150); dt = T / 400
for ph in range(4):
    I = np.array([Iin, Iout]) if ph % 2 == 0 else np.array([Iout, Iin]); mu = I[0] * I[1] / I.sum(); rel = (1 if ph % 2 == 0 else -1)
    for i in range(400):                                                             # the muscle: one torque between the halves, first one way and then back, so that the twist stops at 150 degrees
        t = (i + .5) * dt; tq = rel * mu * G * (2 * PI / T ** 2) * np.sin(2 * PI * t / T); vel = vel + np.array([tq, -tq]) / I * dt; ang = ang + vel * dt; Ltot = max(Ltot, abs(I @ vel))
        if i % 20 == 19: rec.append([ph * T + (i + 1) * dt, *np.degrees(ang)])
J['cat'] = {'ratio': Iout / Iin, 'leg': out_leg, 'front': np.degrees(ang[0]), 'back': np.degrees(ang[1]), 'L': Ltot, 'time': 4 * T, 'rec': np.round(rec, 3).tolist(), 'fall': float(np.sqrt(2 * 1. / g))}; near(J['cat']['front'], 180, .01); near(J['cat']['back'], 180, .01); say('10 cat', {k: v for k, v in J['cat'].items() if k != 'rec'})
say('all tests passed')
if len(sys.argv) > 1: json.dump(J, open(sys.argv[1], 'w'))
