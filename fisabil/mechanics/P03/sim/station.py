"""station.py OUT.json : tests of the ten answers of problem session 3 (a day on a space station). No test uses the formula that it tests:
motions come from Newton's law, with stiff springs inside bodies, with gravity, with the Lorentz force; nobody tells the programs what stays constant.
The comparison with the answers of the session comes at the end of every test (`near(...)` stops the program if they disagree)."""
import json, sys, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
J = {}; T0 = time.time()
def say(n, *a): print(f'{n:2d} [{time.time() - T0:4.1f} s]', *a, flush=True)
def near(a, b, e): assert abs(a - b) <= e * max(abs(b), 1e-300), (a, b)
def ode(f, y, T, n=400, tol=1e-9, **k): return solve_ivp(f, (0, T), y, method='DOP853', t_eval=np.linspace(0, T, n), rtol=tol, atol=k.pop('atol', tol), **k)
R_ = lambda a, n=4: np.round(np.asarray(a, float), n).tolist()
GM, RE = 3.986e14, 6.371e6; r0 = RE + 4e5          # the Earth, and a station 400 km above it
e, me, mp, h = 1.602e-19, 9.109e-31, 1.673e-27, 6.626e-34

# ---- 1. an astronaut of 80 kg pulls himself along the inside of a free capsule of 320 kg, 4 m. Only the force between the two is put in
m, M, s = 80., 320., 4.; goal = lambda t, T=8.: s * (lambda u: u ** 3 * (10 - 15 * u + 6 * u * u))(np.clip(t / T, 0, 1))
def walk(t, y): F = 4000. * (goal(t) - (y[0] - y[1])) - 1500. * (y[2] - y[3]); return [y[2], y[3], F / m, -F / M]
q = ode(walk, [0, 0, 0, 0], 11.); J['walk'] = {'t': R_(q.t[::4], 3), 'x': R_(q.y[0][::4]), 'X': R_(q.y[1][::4]), 'shift': float(-q.y[1][-1])}; near(-q.y[1][-1], m * s / (m + M), 2e-3); say(1, 'capsule moves back %.3f m' % -q.y[1][-1])

# ---- 2. the turn without a push from outside: two halves of a body, eight masses each, joined by springs (force along the line between the two masses, equal and opposite).
# The springs take the lengths of a shape that the "muscles" want: twist, arms out and legs in, twist back, arms in and legs out. The shape is given only as distances, so it contains no direction in space.
def wish(t):
    u = lambda a, b: (lambda v: v * v * (3 - 2 * v))(np.clip((t - a) / (b - a), 0, 1)); tw = np.pi / 2 * (u(0, 2) - u(3, 5)); x = u(2, 3) - u(5, 6); return tw, 1 + (2 - 1) * x, 2 - (2 - 1) * x   # twist, radius of the upper half, radius of the lower half (I goes as r^2: 1 and 4)
def shape(t):
    tw, a, b = wish(t); P = []
    for k in range(4): c = np.pi / 2 * k + tw; P += [[a * np.cos(c), a * np.sin(c), .5]]
    for k in range(4): c = np.pi / 2 * k; P += [[b * np.cos(c), b * np.sin(c), -.5]]
    return np.array(P)
I, K = np.triu_indices(8, 1)
def turn(t, y):
    P, V = y[:24].reshape(8, 3), y[24:].reshape(8, 3); W = shape(t); L0 = np.linalg.norm(W[I] - W[K], axis=1); d = P[I] - P[K]; L = np.linalg.norm(d, axis=1); n = d / L[:, None]; W2 = shape(t + 1e-4); Ld = (np.linalg.norm(W2[I] - W2[K], axis=1) - L0) / 1e-4
    f = (-3000 * (L - L0) - 60 * (((V[I] - V[K]) * n).sum(1) - Ld))[:, None] * n; F = np.zeros((8, 3)); np.add.at(F, I, f); np.add.at(F, K, -f); return np.r_[V.ravel(), F.ravel()]
q = solve_ivp(turn, (0, 7), np.r_[shape(0).ravel(), np.zeros(24)], t_eval=np.linspace(0, 7, 141), rtol=1e-7, atol=1e-9, method='DOP853'); P = q.y[:24].reshape(8, 3, -1)
up, lo = (np.degrees(np.unwrap(np.arctan2(P[i, 1], P[i, 0]))) for i in (0, 4)); J['turn'] = {'t': R_(q.t, 3), 'up': R_(up, 2), 'lo': R_(lo, 2), 'net': float(lo[-1])}
near(up[-1], 54, .01); near(lo[-1], 54, .01); say(2, 'one cycle turns the body by %.2f and %.2f degrees' % (up[-1], lo[-1]))

# ---- 3. a turning station of radius 100 m whose rim feels like g = 10. A man of 80 kg climbs a spoke from the rim to the hub at 1 m/s. Newton's law seen from outside; the spoke is a rail (a stiff spring to the sides)
Rs, g = 100., 10.; Om = np.sqrt(g / Rs); M1 = 80.
def spoke(t, y):
    c, s_ = np.cos(Om * t), np.sin(Om * t); n, p = np.array([c, s_]), np.array([-s_, c]); r = y[:2]; v = y[2:4]; w = Rs - 1. * t; a = r @ n; b = r @ p; va = v @ n + Om * b; vb = v @ p - Om * a      # along the spoke, across it, and their rates
    Fa = -4e4 * (a - w) - 6e3 * (va + 1.); Fb = -4e4 * b - 6e3 * vb; F = Fa * n + Fb * p; return np.r_[v, F / M1, -Fa * 1., Fb * Om * a]                # work of the climber (force along the spoke times his speed inwards), work of the turning rail
q = solve_ivp(spoke, (0, 99.), [Rs, 0, -1., Om * Rs, 0, 0], t_eval=np.linspace(0, 99, 100), rtol=1e-8, atol=1e-8, method='BDF')
Fa = np.gradient(q.y[4], q.t); Wc, Wr = float(-q.y[4][-1]), float(q.y[5][-1]); J['climb'] = {'r': R_(Rs - q.t, 2), 'weight': R_(np.abs(Fa) / (M1 * g), 4), 'W': abs(Wc), 'rail': Wr}; near(abs(Wc), .5 * M1 * Om ** 2 * Rs ** 2, 5e-3); near(Wr, -M1 * Om ** 2 * Rs ** 2, 5e-3)
say(3, 'climber gives %.0f J, the turning station gets back %.0f J' % (abs(Wc), -Wr)); J['climb']['run'] = {k: float((Om * Rs + v) ** 2 / Rs / g) for k, v in (('against', -10.), ('with', 10.))}

# ---- 4. a ball thrown from the station straight towards the Earth at 1 m/s. Newton's law of gravity for both; the ball is then seen from the station
def grav(t, y): r = y[:2]; a = -GM * r / np.hypot(*r) ** 3; return np.r_[y[2:], a]
def toss(dv, T, n=600):                                                                          # dv = (up, forward) in m/s
    v = np.sqrt(GM / r0); w = v / r0; q = ode(grav, [r0, 0, dv[0], v + dv[1]], T, n, 1e-12, atol=1e-7); a = np.unwrap(np.arctan2(q.y[1], q.y[0])); r = np.hypot(q.y[0], q.y[1]); return q.t, r - r0, r0 * (a - w * q.t)
TT = 2 * np.pi * np.sqrt(r0 ** 3 / GM); t, z, x = toss((-1., 0), TT); J['toss'] = {'T': TT, 't': R_(t[::6], 1), 'x': R_(x[::6], 1), 'z': R_(z[::6], 1), 'miss': float(np.hypot(x[-1], z[-1])), 'deep': float(z.min()), 'ahead': float(x.max())}; n_ = 2 * np.pi / TT
near(z.min(), -1 / n_, 5e-3); near(x.max(), 4 / n_, 5e-3); assert np.hypot(x[-1], z[-1]) < 3; say(4, 'turn %.1f min, deepest %.0f m, ahead %.0f m, back within %.1f m' % (TT / 60, z.min(), x.max(), np.hypot(x[-1], z[-1])))
low = lambda dv: toss((0, -dv), TT * .6, 1500)[1].min() + 4e5; J['toss']['fall'] = brentq(lambda d: low(d) - 1e5, 20, 200, xtol=.05); say(4, 'backwards %.0f m/s brings it down to 100 km' % J['toss']['fall'])

# ---- 5. a capsule of 10^4 kg meets the port at 0.1 m/s: a spring of 10^4 N/m and a damper. Which is the smallest damping without a bounce?
m5, k5, v5 = 1e4, 1e4, .1
def dock(ga, T=40.): q = ode(lambda t, y: [y[1], (-k5 * y[0] - ga * y[1]) / m5], [0, v5], T, 1601, 1e-11, atol=1e-14); return q.t, q.y[0], q.y[1]
back = lambda ga: dock(ga)[1].min() < -2e-9; lo_, hi = 2e3, 1e5
for _ in range(26):
    c = np.sqrt(lo_ * hi); lo_, hi = (c, hi) if back(c) else (lo_, c)
D = {k: dock(f * 2e4) for k, f in (('low', .1), ('crit', 1.), ('high', 5.))}; J['dock'] = {'gamma': hi, 't': R_(D['low'][0][::8], 3), **{k: R_(1e3 * v[1][::8], 3) for k, v in D.items()}, 'push': float(D['crit'][1].max())}; t_, x_, v_ = D['crit']
J['dock']['heat'] = float(np.sum(2e4 * (v_[1:] ** 2 + v_[:-1] ** 2) / 2 * np.diff(t_))); near(hi, 2e4, .04); near(D['crit'][1].max(), v5 / np.e, 2e-3); near(J['dock']['heat'], .5 * m5 * v5 ** 2, 5e-3); say(5, 'smallest damping %.3g kg/s, pushes in %.1f mm, heat %.1f J' % (hi, 1e3 * D['crit'][1].max(), J['dock']['heat']))

# ---- 6. a ball of 300 stars that attract each other. We take a little energy away, slowly, as light does: every speed loses a small part at every step. What happens to the speeds?
def cluster(N=300, cool=.03, T=60., dt=.01, soft=.06, seed=4):
    g_ = np.random.default_rng(seed); u = g_.random(N) * .92; r = 1 / np.sqrt(u ** (-2 / 3.) - 1 + 1e-12) * .6; d = g_.normal(size=(N, 3)); X = d / np.linalg.norm(d, axis=1)[:, None] * r[:, None]; X -= X.mean(0); V = g_.normal(size=(N, 3)); V -= V.mean(0); mu = 1 / N
    def acc(X): D_ = X[:, None] - X[None]; q2 = (D_ ** 2).sum(2) + soft ** 2; i = q2 ** -1.5; return -mu * np.einsum('ijk,ij->ik', D_, i), q2
    def en(X, V): a, q2 = acc(X); U = -.5 * mu * mu * ((1 / np.sqrt(q2)).sum() - N / soft); W = mu * (X * a).sum(); return .5 * mu * (V ** 2).sum(), U, W
    K0, U0, W0 = en(X, V); V *= np.sqrt(-W0 / 2 / K0); out = []; A = acc(X)[0]
    for i in range(int(T / dt)):
        c = 0 if i * dt < 15 else cool; V += .5 * dt * A; X += dt * V; A = acc(X)[0]; V += .5 * dt * A; V *= 1 - c * dt
        if i % 50 == 0: out.append([i * dt, *en(X, V)])
    return np.array(out)
o = cluster(); K_, U_, W_ = o[:, 1], o[:, 2], o[:, 3]; E_ = K_ + U_; J['star'] = {'t': R_(o[:, 0], 2), 'T': R_(K_), 'E': R_(E_), 'virial': R_(-2 * K_ / W_, 3)}; i0, i1 = o[:, 0] < 15, o[:, 0] > 50; dK, dE = K_[i1].mean() - K_[i0].mean(), E_[i1].mean() - E_[i0].mean()
assert dK > 0 > dE; near(np.mean(-2 * K_ / W_), 1, .06); J['star'].update(dT=float(dK), dE=float(dE), mean=float(np.mean(-2 * K_ / W_))); say(6, 'energy changes by %.3f, kinetic energy by %+.3f, 2T/|U| = %.2f' % (dE, dK, np.mean(-2 * K_ / W_)))
G, Ms, Rsun, Ls = 6.674e-11, 1.989e30, 6.957e8, 3.828e26; J['star']['years'] = .5 * .6 * G * Ms ** 2 / Rsun / Ls / 3.156e7; J['star']['yearsreal'] = None; say(6, 'the Sun could shine from its shrinking for %.1e years' % J['star']['years'])

# ---- 7. a wall of magnetic field of thickness d. Protons of momentum p arrive from every direction; how thick must it be to let none through? Lorentz force only
p = 1e9 * e / 3e8; B7 = 1.                                                                     # 1 GeV/c, 1 tesla
def through(d, al):                                                                            # does it reach x = d? al = direction at the entrance, from the normal
    f = lambda t, y: [y[2], y[3], y[3], -y[2]]                                                 # unit of length p/(eB), speed 1: turns with unit rate
    L = p / (e * B7); end = lambda t, y: y[0] - d / L; out = lambda t, y: y[0] + 1e-9; end.terminal = out.terminal = True; out.direction = -1; q = solve_ivp(f, (0, 7), [0, 0, np.cos(al), np.sin(al)], events=(end, out), rtol=1e-9, atol=1e-11, max_step=.05); return len(q.t_events[0]) > 0
A_ = np.radians(np.linspace(-89.9, 89.9, 91)); worst = lambda d: any(through(d, a) for a in A_[np.r_[0:6, 85:91, 45]]); lo_, hi = 1., 12.
for _ in range(12): c = (lo_ + hi) / 2; lo_, hi = (c, hi) if worst(c) else (lo_, c)
J['wall'] = {'d': hi, 'L': p / (e * B7), 'share': [[float(d), float(np.mean([through(d, a) for a in A_[::3]]))] for d in (1, 2, 3, 4, 5, 6, 7)]}; near(hi, 2 * p / (e * B7), .01); say(7, 'wall of %.2f m at 1 T' % hi)

# ---- 8. the electron between two plates, 300 V over 2 cm, in a magnetic field along the plates. From which field on does it no longer reach the other plate?
V8, d8 = 300., .02
def reach(B, m_=me):
    w = e * B / m_; a = e * V8 / d8 / m_; T = 2 * np.pi / w; f = lambda t, y: [y[2], y[3], a - w * y[3], w * y[2]]; q = solve_ivp(f, (0, T), [0, 0, 0, 0], rtol=1e-10, atol=1e-12, max_step=T / 200); return q.y[0].max(), q
cut = lambda m_, a, b: brentq(lambda B: reach(B, m_)[0] - d8, a, b, rtol=1e-6); Be = cut(me, 1e-3, 1e-2); mx = 131.3 * 1.6605e-27; Bx = cut(mx, .5, 5); J['hall'] = {'B': Be, 'Bxe': Bx, 'path': {k: R_(1e3 * reach(f * Be)[1].y[:2].T[::4], 3) for k, f in (('low', .8), ('high', 1.4))}}
near(Be, np.sqrt(2 * me * V8 / e) / d8, 1e-4); near(Bx / Be, np.sqrt(mx / me), 1e-3); say(8, 'electron stops at %.2f mT, xenon ion at %.2f T' % (1e3 * Be, Bx))

# ---- 9. the wire of 20 km under a satellite: B = 2.3e-5 T across it, speed 7.7 km/s. Voltage from the work of the Lorentz force on a charge, and the energy balance of the orbit when a current flows
L9, B9, I9, M9 = 1.97e4, 2.3e-5, .5, 1e5; r9 = RE + 3e5; v9 = np.sqrt(GM / r9); qe = np.cross([v9, 0, 0], [0, B9, 0]); volt = float(np.abs(qe @ np.array([0, 0, L9])))
def drag(t, y): r = y[:2]; v = y[2:4]; F = -I9 * L9 * B9 * v / np.hypot(*v); a = -GM * r / np.hypot(*r) ** 3 + F / M9; return np.r_[v, a]
Tn = 10 * 2 * np.pi * np.sqrt(r9 ** 3 / GM); q = ode(drag, [r9, 0, 0, v9], Tn, 200, 1e-12, atol=1e-6); en = .5 * M9 * (q.y[2] ** 2 + q.y[3] ** 2) - GM * M9 / np.hypot(q.y[0], q.y[1]); lost = float(-(en[-1] - en[0]) / Tn); dr = float((np.hypot(q.y[0][-1], q.y[1][-1]) - r9) / Tn * 3600)
J['wire'] = {'V': volt, 'P': volt * I9, 'lost': lost, 'down': dr, 'force': I9 * L9 * B9}; near(lost, volt * I9, 2e-3); say(9, '%.0f V, %.0f W electric, %.0f W taken from the orbit, %.0f m per hour' % (volt, volt * I9, lost, dr))

# ---- 10. a small ring in a magnetic field: electron waves cross a ring of 60 sites with two leads (nearest-neighbour hopping). The phase of every hop is the charge times the sum of the vector potential along it, over hbar
def ring(phi, N=60, E=.35, g_=.7):
    H = np.zeros((N, N), complex); a = 2 * np.pi * phi / N; i = np.arange(N); H[i, (i + 1) % N] = -np.exp(1j * a); H[(i + 1) % N, i] = -np.exp(-1j * a); k = np.arccos(-E / 2); S = -g_ ** 2 * np.exp(1j * k); A, B_ = 0, N // 2; M_ = E * np.eye(N) - H; M_[A, A] -= S; M_[B_, B_] -= S; Gr = np.linalg.inv(M_); Ga = -2 * S.imag; return float((Ga * Ga * abs(Gr[A, B_]) ** 2).real)
f = np.linspace(0, 4, 801); Tr = np.array([ring(x) for x in f]); ac = np.array([np.mean((Tr[:400] - Tr[:400].mean()) * (Tr[k:k + 400] - Tr[k:k + 400].mean())) for k in range(0, 401)]); per = f[50 + np.argmax(ac[50:300])]; D = 825e-9; area = np.pi * D * D / 4; J['ring'] = {'phi': R_(f[:601:3], 4), 'T': R_(Tr[:601:3]), 'period': float(per), 'B': h / e / area}
near(per, 1, .01); say(10, 'transmission repeats after %.3f h/e; ring of 825 nm: %.2f mT (measured 7.59 mT)' % (per, 1e3 * h / e / area))
json.dump(J, open(sys.argv[1], 'w')); say(0, 'written')
