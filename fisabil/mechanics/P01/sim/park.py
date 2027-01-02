"""park.py OUT.json : tests of the ten answers of problem session 1 (one day in an amusement park). No test uses the formula that it tests:
actions are sums over small steps, motions come from Newton's law in metres, shortest ways from points that move until the length stops falling, light from the ray equation.
The comparison with the answers of the session comes at the end of every test."""
import json, sys
from fractions import Fraction
import numpy as np
from scipy.optimize import minimize, minimize_scalar
from scipy.integrate import solve_ivp
G = 10.; H = 6.626e-34; J = {}
def say(n, *a): print(f'{n:2d}', *a)
def near(a, b, e): assert abs(a - b) <= e * max(abs(b), 1e-300), (a, b)

# ---- 1. the trampoline: child of 40 kg, 1 s in the air. Action of a path given by heights at equal times
m, tau, n = 40., 1., 2000; t = np.linspace(0, tau, n + 1); dt = tau / n
act = lambda y: sum(.5 * m * np.diff(y) ** 2 / dt) - m * G * sum((y[1:] + y[:-1]) / 2) * dt
pa = minimize_scalar(lambda a: act(a * t * (tau - t)), bounds=(0, 20), method='bounded'); si = minimize_scalar(lambda b: act(b * np.sin(np.pi * t / tau)), bounds=(0, 5), method='bounded')
k = 40; tt = np.linspace(0, tau, k + 1); dd = tau / k; A = lambda z: sum(.5 * m * np.diff(np.r_[0, z, 0]) ** 2 / dd) - m * G * sum(z) * dd; free = minimize(A, np.random.default_rng(1).random(k - 1), method='BFGS', options=dict(gtol=1e-7))
say(1, 'parabola a = %.3f, top %.3f m, S = %.1f J s; sine top %.3f m, S = %.1f J s (%.2f %% above); 39 free points: S = %.1f, top %.3f' % (pa.x, pa.x / 4, pa.fun, si.x, si.fun, 100 * (si.fun - pa.fun) / -pa.fun, free.fun, free.x.max()))
near(pa.x, 5, 1e-3); near(pa.fun, -m * G ** 2 / 24, 1e-3); near(si.x, 4 * G / np.pi ** 3, 1e-3); near(si.fun, -4 * m * G ** 2 / np.pi ** 4, 1e-3); aa = np.linspace(0, 10, 41)
J['tramp'] = dict(a=aa.tolist(), S=[act(a * t * (tau - t)) for a in aa], sine=[si.x, si.fun], par=[pa.x, pa.fun], t=tt.tolist(), y=np.r_[0, free.x, 0].round(4).tolist())

# ---- 2. how far may a path leave the true one before its action changes by one Planck constant?
# exact fractions: a sum of ordinary computer numbers would lose such tiny changes
F = Fraction; K2 = 200; dF = F(1, K2); yF = [5 * F(i, K2) * (1 - F(i, K2)) for i in range(K2 + 1)]; tri = [1 - abs(2 * F(i, K2) - 1) for i in range(K2 + 1)]
lin = float(sum((yF[i + 1] - yF[i]) * (tri[i + 1] - tri[i]) / dF - 10 * (tri[i + 1] + tri[i]) / 2 * dF for i in range(K2))); qua = float(sum((tri[i + 1] - tri[i]) ** 2 / dF / 2 for i in range(K2)))
say(2, 'change of the action per kg: %g d + %g d^2' % (lin, qua)); out = {}
for name, M in (('child', 40.), ('neutron', 1.675e-27), ('electron', 9.109e-31)):
    S = lambda d: M * (lin * d + qua * d * d)
    lo, hi = 1e-22, 1e3
    for _ in range(200): mid = np.sqrt(lo * hi); lo, hi = (mid, hi) if S(mid) < H else (lo, mid)
    out[name] = lo; say(2, '%s: %.2e m' % (name, lo)); near(lo, np.sqrt(H * tau / 2 / M), 2e-2 if name == 'child' else 1e-2)
J['planck'] = out

# ---- 3. the slide: a cycloid with r = 2 m from the top to its lowest point. Newton's law for a bead on a polyline of many points
r = 2.; th = np.linspace(1e-4, np.pi, 200001); x, y = r * (th - np.sin(th)), r * (1 - np.cos(th)); s = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(y)))]; slope = np.gradient(y, s)
f = lambda _, z: [z[1], G * np.interp(z[0], s, slope)]; end = lambda _, z: z[0] - s[-1]; end.terminal = True; Z = solve_ivp(f, (0, 5), [0, np.sqrt(2 * G * y[0])], events=end, rtol=1e-10, atol=1e-12, dense_output=True); T = Z.t[-1] + np.sqrt(r / G) * th[0]
u = np.linspace(.15, Z.t[-1] - .003, 300); P = lambda q: np.array([np.interp(Z.sol(q)[0], s, x), np.interp(Z.sol(q)[0], s, y)]); e = 2e-3; ac = (P(u + e) - 2 * P(u) + P(u - e)) / e ** 2; fo = np.hypot(ac[0], ac[1] - G) / G       # force of the slide in weights = acceleration minus gravity
L = np.hypot(x[-1], y[-1]); line = np.sqrt(2 * L / (G * y[-1] / L)); say(3, 'end at %.2f m, %.2f m; cycloid %.3f s, straight %.3f s; force at the bottom %.3f weights, speed %.2f m/s' % (x[-1], y[-1], T, line, fo[-1], Z.y[1, -1])); near(T, np.pi * np.sqrt(r / G), 1e-3); near(fo[-1], 2, 1e-2); near(Z.y[1, -1], 2 * np.sqrt(G * r), 1e-3)
J['slide'] = dict(T=T, line=line, t=u.round(4).tolist(), N=fo.round(4).tolist())

# ---- 4. the tent: a cone with sin(half angle) = 1/2; two points 4 m from the top, on opposite sides. Points on the cone move until the rope is shortest
l, c = 4., .5; n4 = 80; place = lambda p: np.array([p[0] * c * np.cos(p[1]), p[0] * c * np.sin(p[1]), -p[0] * np.sqrt(1 - c * c)])
def rope(q): p = np.stack([np.r_[l, q[:n4 - 1], l], np.r_[0, q[n4 - 1:], np.pi]]); return np.sum(np.linalg.norm(np.diff(place(p)), axis=0) ** 2) * n4          # the sum of squares has the same shortest way, with equal steps
q0 = np.r_[np.full(n4 - 1, l), np.linspace(0, np.pi, n4 + 1)[1:-1]]; R4 = minimize(rope, q0, method='L-BFGS-B', options=dict(maxiter=20000, maxfun=10 ** 7, ftol=1e-15)); q = R4.x; p = np.stack([np.r_[l, q[:n4 - 1], l], np.r_[0, q[n4 - 1:], np.pi]]); le = np.linalg.norm(np.diff(place(p)), axis=0).sum()
say(4, 'shortest %.3f m, on the level circle %.3f m, over the top %.1f m; nearest to the top %.3f m' % (le, np.pi * l * c, 2 * l, p[0].min())); near(le, 2 * l * np.sin(np.pi / 4), 2e-3); near(p[0].min(), l * np.cos(np.pi / 4), 3e-3); J['cone'] = dict(r=p[0].round(4).tolist(), phi=p[1].round(4).tolist(), L=le)

# ---- 5. the road: air of 20 degrees C, 50 degrees at the ground. The ray equation d/ds(n dr/ds) = grad n, step by step
Tk = lambda h: 293.15 + 30 * np.exp(-h / .05); nn = lambda h: 1 + 2.72e-4 * 293.15 / Tk(h); gn = lambda h: (nn(h + 1e-6) - nn(h - 1e-6)) / 2e-6
def ray(al, h0=1.6):
    """a ray from the eye, al below the horizon: does it come back up?  state: x, h, n cos, n sin"""
    f = lambda _, z: [z[2] / nn(z[1]), z[3] / nn(z[1]), 0, gn(z[1])]; hit = lambda _, z: z[1]; hit.terminal = True; up = lambda _, z: z[1] - 1.7; up.terminal = True
    S = solve_ivp(f, (0, 5000), [0, h0, nn(h0) * np.cos(al), -nn(h0) * np.sin(al)], events=(hit, up), rtol=1e-11, atol=1e-11, max_step=.5); return S
lo, hi = 1e-4, .05
for _ in range(40): mid = (lo + hi) / 2; lo, hi = (lo, mid) if len(ray(mid).t_events[0]) else (mid, hi)
S = ray(lo * .999); xt = S.y[0][np.argmin(S.y[1])]; dn = nn(1.6) - nn(0.); say(5, 'n changes by %.2e; steepest ray that comes back: %.4f rad = %.2f deg; distance %.0f m (straight line to the ground), turning point %.0f m' % (dn, lo, np.degrees(lo), 1.6 / lo, xt)); near(lo, np.sqrt(2 * dn), 5e-3)
J['road'] = dict(dn=dn, al=lo, x=S.y[0][::20].round(2).tolist(), h=S.y[1][::20].round(4).tolist())

# ---- 6. how many numbers? the rank of the constraints, calculated from numerical derivatives at a random position
def dof(nq, cons, q): e = 1e-6; C = np.array([(cons(q + e * np.eye(nq)[i]) - cons(q - e * np.eye(nq)[i])) / (2 * e) for i in range(nq)]).T; return nq - np.linalg.matrix_rank(C, tol=1e-5)
rng = np.random.default_rng(3); d = lambda a, b: np.sum((a - b) ** 2)
car = dof(6, lambda q: np.array([d(q[:2], q[2:4]), d(q[2:4], q[4:]), d(q[:2], q[4:])]), rng.random(6))           # a rigid body in the plane = three points at fixed distances
def wheel(q): h, c = q[:16].reshape(8, 2), q[16:].reshape(8, 2); return np.r_[[d(h[i], 0 * h[i]) for i in range(8)], [d(h[i], h[i + 1]) for i in range(7)], [d(h[i], c[i]) for i in range(8)]]       # 8 hinges on a rigid wheel, 8 cabins that hang
a = np.arange(8) * np.pi / 4 + .2; hg = np.c_[np.cos(a), np.sin(a)]; W = dof(32, wheel, np.r_[hg.ravel(), (hg + .3 * rng.random((8, 2)) - [0, .5]).ravel()]); say(6, 'bumper car %d, wheel with 8 cabins %d' % (car, W)); assert (car, W) == (3, 9); J['dof'] = dict(car=int(car), wheel=int(W))

# ---- 7. a pendant in a train that starts with a = 10 m/s^2: Newton's law over the ground, the chain is a stiff spring, the hook moves with the train
ll, aT, Ks = .5, 10., 1e5
def pend(T, a0, c=0., dt=2e-5):
    x = np.array([ll * np.sin(a0), -ll * np.cos(a0)]); v = np.zeros(2); O = []
    for i in range(round(T / dt)):
        hk = np.array([.5 * aT * (i * dt) ** 2, 0.]); vh = np.array([aT * i * dt, 0.]); w = x - hk; R = np.hypot(*w); acc = -Ks * (1 - ll / R) * w - np.array([0, G]) - c * (v - vh); v = v + dt * acc; x = x + dt * v
        if i % 50 == 0: O.append(np.arctan2(w[0], -w[1]))
    return np.array(O)
O = pend(8., 0., c=3.); rest = O[-1]; O2 = pend(6., rest + .03); z = O2 - rest; ix = np.where((z[:-1] < 0) & (z[1:] >= 0))[0]; tz = ix + z[ix] / (z[ix] - z[ix + 1]); per = np.diff(tz).mean() * 1e-3
say(7, 'rest at %.2f deg, period %.3f s (standing train: %.3f s)' % (np.degrees(rest), per, 2 * np.pi * np.sqrt(ll / G))); near(np.degrees(rest), -45, 2e-3); near(per, 2 * np.pi * np.sqrt(ll / np.hypot(G, aT)), 2e-3); J['train'] = dict(ang=pend(3., 0., c=1.5)[::10].round(4).tolist(), dt=.01, rest=rest, per=per)

# ---- 8. a floor that turns once in 2 pi s; a ball from the centre with 4 m/s. Over the ground: a straight line
Om, v = 1., 4.; q = lambda t: np.stack([v * t * np.cos(Om * t), -v * t * np.sin(Om * t)]); e = 1e-3; X = q(0 * 1. + .0); ac = (q(e) - 2 * q(0.) + q(-e)) / e ** 2; te = 1.; E = q(te); miss = np.arctan2(-E[1], E[0]); a1 = (q(te + e) - 2 * q(te) + q(te - e)) / e ** 2; v1 = (q(te + e) - q(te - e)) / (2 * e)
cor = np.array([2 * Om * v1[1], -2 * Om * v1[0]]) + Om ** 2 * E; say(8, 'seen from the floor: starts with acceleration %.2f m/s^2 to the side; after 1 s it is %.2f rad = %.2f m along the edge beside the friend; equation with two terms: %s, differences: %s' % (np.hypot(*ac), miss, miss * v * te, cor.round(3), a1.round(3))); near(np.hypot(*ac), 2 * Om * v, 1e-3); assert np.allclose(cor, a1, atol=1e-3); J['floor'] = dict(miss=miss)

# ---- 9. is the action of a swing the smallest one? true motion for tau = 1 s and 3 s, and paths beside it with the same ends
r1 = 2.5; w0 = np.sqrt(G / r1); res = {}
for T in (1., 3.):
    k = 4000; t = np.linspace(0, T, k + 1); h = T / k; Lg = lambda y: sum(.5 * r1 ** 2 * np.diff(y) ** 2 / h + G * r1 * np.cos((y[1:] + y[:-1]) / 2) * h); D = solve_ivp(lambda _, z: [z[1], -G / r1 * np.sin(z[0])], (0, T), [.1, 0], t_eval=t, rtol=1e-11, atol=1e-12).y[0]; ep = np.linspace(-.1, .1, 21); ch = [Lg(D + e * np.sin(np.pi * t / T)) - Lg(D) for e in ep]; res[str(int(T))] = ch
    say(9, 'tau = %g s: change of S/m at eps = 0.1: %.4f, formula %.4f' % (T, ch[-1], .25 * .01 * r1 ** 2 * T * ((np.pi / T) ** 2 - G / r1))); near((ch[-1] + ch[0]) / 2, .25 * .01 * r1 ** 2 * T * ((np.pi / T) ** 2 - G / r1), 3e-2)
J['least'] = dict(eps=ep.round(3).tolist(), **{'t' + k: np.round(v, 5).tolist() for k, v in res.items()}); say(9, 'half a period: %.2f s' % (np.pi / w0))
# ---- 10. the swing: the child stands up at the bottom and squats at the turning points. Newton's law in metres; the rope is a stiff spring whose free length is changed
r1, r2 = 2.5, 2.25
def swing(a0, half, dt=2e-5, K=4e5, ts=.06):
    le, goal = r1, r1; x = np.array([le * np.sin(a0), -le * np.cos(a0)]); v = np.zeros(2); A = [abs(a0)]; O = []; i = 0; pa, pw = a0, 0.; c = 300.; start = le
    while len(A) <= half:
        R = np.hypot(*x); e = x / R; le += np.clip(goal - le, -(r1 - r2) / ts * dt, (r1 - r2) / ts * dt); vr = v @ e; acc = (-K * (R - le) - c * vr * (abs(goal - le) < 1e-9)) * e - np.array([0, G]); v = v + dt * acc; x = x + dt * v; a = np.arctan2(x[0], -x[1]); w = (x[0] * v[1] - x[1] * v[0]) / R ** 2
        if (pa < 0) != (a < 0): goal = r2                      # bottom: stand up
        if i > 10 and (pw < 0) != (w < 0): goal = r1; A.append(abs(a))       # turning point: squat
        if i % 1000 == 0: O.append([round(a, 4), round(le, 4)])
        pa, pw = a, w; i += 1
    return np.array(A), O
A, O = swing(np.radians(10), 12); q10 = (1 - np.cos(A[1:])) / (1 - np.cos(A[:-1])); say(10, 'turning angles', np.degrees(A).round(1), '; 1 - cos grows each time by', q10.round(3), '; law', round((r1 / r2) ** 3, 3)); near(q10[1:9].mean(), (r1 / r2) ** 3, 2.5e-2)
J['swing'] = dict(A=np.degrees(A).round(2).tolist(), path=O, dt=.02)

if len(sys.argv) > 1: json.dump(J, open(sys.argv[1], 'w'), separators=(',', ':'), default=float); print('ok')
