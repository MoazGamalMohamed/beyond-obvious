"""force.py OUT.json : tests of Lecture 5 (forces of constraint). The programs know Newton's law and how a surface pushes; they know no Lagrangian, no multiplier and none of the formulas of the lecture.
1 skier : the ice is a very stiff spring that can only push. Where does the skier lose contact?   2 stiff : the same for softer and harder ice: depth and force
3 race  : ball, cylinder and ring on a ramp with sliding friction that depends on the slip at the point of contact; moments of inertia are summed over mass points
4 blade : a skate on a tilted sheet of ice: a strong force against sideways slipping, nothing else   5 table : a ball on a turning table, again only sliding friction
The comparison with the formulas comes at the end of every test."""
import json, sys
import numpy as np
G = 10.; J = {}
def near(a, b, e): assert abs(a - b) <= e * max(abs(b), 1e-12), (a, b)

# ---- 1 and 2. the skier: mass m, dome of radius R; height and sideways place in metres
m, R = 70., 10.
def skier(v0, K, dt=1e-5, keep=False):
    """starts at the top with speed v0; the ice pushes outwards with K times the depth, and never pulls"""
    p = np.array([0., R - m * (G - v0 * v0 / R) / K]); v = np.array([v0, 0.]); O = []; c = .5 * np.sqrt(K * m); i = 0
    while True:
        r = np.hypot(*p); n = p / r; d = R - r; F = max(0., K * d - c * (v @ n)); v = v + dt * (F / m * n - np.array([0., G])); p = p + dt * v
        if i % 200 == 0: O.append([i * dt, np.arctan2(p[0], p[1]), F / (m * G), np.hypot(*v), d])
        i += 1
        if F == 0. and i > 50: return np.arctan2(p[0], p[1]), np.array(O)
v0s = [.2, 2, 3, 4, 5, 6, 7, 8, 9]; leave = [skier(v, 3e6)[0] for v in v0s]
for v, a in zip(v0s, leave): print('1 skier: starts with %.1f m/s, leaves at %.2f deg' % (v, np.degrees(a))); near(np.cos(a), 2 / 3 + v * v / (3 * G * R), 3e-3)
a, O = skier(.2, 3e6); print('1 slow start: cos = %.4f, height lost / R = %.4f' % (np.cos(a), 1 - np.cos(a))); near(a, np.arccos(2 / 3), 4e-3)
k = np.searchsorted(O[:, 1], np.linspace(.03, a * .995, 40)); J['skier'] = dict(th=O[k, 1].round(4).tolist(), N=O[k, 2].round(4).tolist(), v0=v0s, leave=np.degrees(leave).round(2).tolist()); assert np.abs(O[k, 2] - (3 * np.cos(O[k, 1]) - 2)).max() < .02
S = []
for K in (3e4, 3e5, 3e6):
    a, O = skier(.2, K); i = np.searchsorted(O[:, 1], .5); S.append([K, O[i, 4], O[i, 2], np.degrees(a)]); print('2 stiffness %.0e N/m: at 0.5 rad depth %.2e m, force %.3f weights, leaves at %.1f deg' % tuple(S[-1]))
J['stiff'] = S

# ---- 3. the race. Bodies are clouds of mass points with radius b = 0.1 m; friction = -mu N times the direction of the slip
rng = np.random.default_rng(1); b = .1; n = 400000; q = rng.uniform(-b, b, (n, 3)); ph = rng.uniform(0, 2 * np.pi, n)
body = dict(ring=b * np.c_[np.cos(ph), np.sin(ph), 0 * ph], cylinder=q[q[:, 0] ** 2 + q[:, 1] ** 2 < b * b], ball=q[(q ** 2).sum(1) < b * b])
def roll(kI, al, mu=.3, T=.6, dt=2e-6):
    """mass 1; kI = moment of inertia; speed v and spin w; slip u = v - w b"""
    v = w = s = 0.; N = G * np.cos(al); a = []
    for i in range(round(T / dt)): u = v - w * b; F = -mu * N * np.clip(u / 1e-4, -1, 1); v += dt * (G * np.sin(al) + F); w += dt * (-F * b / kI); s += dt * v; a.append(F) if i % 100 == 0 else None
    return v / T, -np.mean(a[len(a) // 2:]), (v - w * b) / v
al = np.radians(20); J['race'] = {}
for name, P in body.items():
    I = (P[:, 0] ** 2 + P[:, 1] ** 2).mean(); acc, F, slip = roll(I, al); k = {'ring': 1, 'cylinder': .5, 'ball': .4}[name]; print('3 %-8s I/mb^2 = %.3f: acceleration %.3f g sin(a), friction %.3f m g sin(a), slip %.0e; 3 m in %.2f s' % (name, I / b ** 2, acc / G / np.sin(al), F / G / np.sin(al), slip, np.sqrt(6 / acc)))
    near(acc, G * np.sin(al) / (1 + k), 5e-3); near(F, G * np.sin(al) * k / (1 + k), 8e-3); J['race'][name] = [I / b ** 2, acc, F, np.sqrt(6 / acc)]
AL = np.arange(4, 66, 4.); IB = (body['ball'][:, :2] ** 2).sum(1).mean(); J['slip'] = dict(al=AL.tolist(), a=[], F=[])
for x in AL: acc, F, sl = roll(IB, np.radians(x), dt=6e-6, T=.3); J['slip']['a'].append(round(acc, 4)); J['slip']['F'].append(round(F, 4))
print('3 ball, friction coefficient 0.3: first angle that slips (program): %g deg; formula tan a = 3.5 mu: %.1f deg' % (next(x for x, f in zip(AL, J['slip']['F']) if f > .995 * .3 * G * np.cos(np.radians(x))), np.degrees(np.arctan(1.05))))

# ---- 4. the skate on a sheet of ice tilted by 10 degrees; x downhill, y sideways; it spins with w; the blade resists sideways slipping
al, w = np.radians(10), 2.
def blade(T, C, dt=1e-5):
    p = np.zeros(2); v = np.zeros(2); O = []
    for i in range(round(T / dt)):
        th = w * (i + .5) * dt; s = np.array([-np.sin(th), np.cos(th)]); v = v + dt * np.array([G * np.sin(al), 0]); v = v - (1 - np.exp(-C * dt)) * (v @ s) * s; p = p + dt * v
        if i % 1000 == 0: O.append(p.copy())
    return np.array(O)
O = blade(2 * np.pi, 2e4); t = np.arange(len(O)) * .01; h = G * np.sin(al) / (2 * w * w); X, Y = h * np.sin(w * t) ** 2, h * (w * t - .5 * np.sin(2 * w * t)); print('4 blade: greatest fall %.3f m (formula %.3f); after %.1f s it is %.2f m to the side and %.3f m down; largest difference from the cycloid %.1e m' % (O[:, 0].max(), h, t[-1], O[-1, 1], O[-1, 0], np.hypot(*(O - np.c_[X, Y]).T).max())); assert np.hypot(*(O - np.c_[X, Y]).T).max() < .01
free = .5 * G * np.sin(al) * t[-1] ** 2; print('4 the same skate without spinning: %.0f m down' % free); J['blade'] = dict(h=h, dt=.02, p=O[::2].round(4).tolist())

# ---- 5. a steel ball on a turning table (Lewis and Murray 1995: 45 turns a minute, radius 1.27 cm)
Om, c = 45 * 2 * np.pi / 60, .0127; I5 = (body['ball'] ** 2).sum(1).mean() * 2 / 3 * (c / b) ** 2
def table(T, dt=2e-6, mu=.3, v0=.12):
    p = np.array([.05, 0.]); v = np.array([0., v0]); w = np.array([(v[1] - Om * p[0]) * -1, v[0] + Om * p[1]]) / c; O = []           # starts rolling: slip = 0
    for i in range(round(T / dt)):
        u = np.array([v[0] - w[1] * c + Om * p[1], v[1] + w[0] * c - Om * p[0]]); U = np.hypot(*u); F = -mu * G * u / max(U, 1e-5); v = v + dt * F; w = w + dt * np.array([c * F[1], -c * F[0]]) / I5; p = p + dt * v
        if i % 5000 == 0: O.append([*p, np.arctan2(v[1], v[0])])
    return np.array(O)
O = table(6.); an = np.unwrap(O[:, 2]); T5 = 2 * np.pi / np.polyfit(np.arange(len(an)) * .01, an, 1)[0]; print('5 table: one turn %.3f s, the ball goes round in %.3f s = %.3f turns of the table; measured 4.38 s' % (2 * np.pi / Om, T5, T5 * Om / 2 / np.pi)); near(T5 * Om / 2 / np.pi, 3.5, 5e-3)
J['table'] = dict(Om=Om, T=T5, dt=.02, p=O[::2, :2].round(5).tolist())
if len(sys.argv) > 1: json.dump(J, open(sys.argv[1], 'w'), separators=(',', ':'), default=float); print('ok')
