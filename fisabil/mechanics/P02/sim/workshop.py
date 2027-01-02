"""workshop.py OUT.json : tests of the ten answers of problem session 2 (the workshop of the amusement park). No test uses the formula that it tests:
motions come from Newton's law with stiff springs in place of the constraints, positions of rest from motions with a little friction that settle, rolling from friction at the point of contact,
the rolling ball from many small turns. The comparison with the answers of the session comes at the end of every test."""
import json, sys, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
G = 10.; J = {}
T0 = time.time()
def say(n, *a): print(f'{n:2d} [{time.time() - T0:4.1f} s]', *a, flush=True)
def near(a, b, e): assert abs(a - b) <= e * max(abs(b), 1e-300), (a, b)

# ---- 1. the scissor lift: 3 floors of crossed bars, every bar a stiff spring; the load 1000 N stands on top. Which push at the rolling foot holds it?
# The forces come from the balance of every joint; the program does not know the word work.
l, n1, W = 2., 3, 1000.
def lift(al):
    """joints: left and right foot of every floor, and the middle pin of every cross. A bar is one rigid rod with three joints (two ends, middle): forces on it must balance, and their torque too.
    unknown: forces at the joints. Solve the linear balance of all bars and of the top plate."""
    h, c = l * np.sin(al), l * np.cos(al); P = lambda k, s: np.array([c * s, h * k]); N = []       # bars of floor k: a from (0,k) to (1,k+1), b from (1,k) to (0,k+1)
    name = {}; idx = lambda key: name.setdefault(key, len(name)); rows, rhs = [], []
    def eq(terms, r): rows.append(terms); rhs.append(r)
    for k in range(n1):
        for bar, s in (('a', 0), ('b', 1)):
            lo, hi = P(k, s), P(k + 1, 1 - s); mid = (lo + hi) / 2; f = []              # forces on this bar: lower joint, upper joint, middle pin
            sg = 1 if bar == 'a' else -1; f.append(((('pin', k), sg), mid))
            f.append((((('low', k, s)), 1), lo)); f.append((((('low', k + 1, 1 - s)), -1), hi))           # joint (k+1, 1-s) pushes the bar above with +, this bar with -
            for d in (0, 1): eq([(idx((key, d)), q) for (key, q), _ in f], 0.)
            eq([t for (key, q), at in f for t in ((idx((key, 1)), q * at[0]), (idx((key, 0)), -q * at[1]))], 0.)
    eq([(idx((('low', n1, s), 1)), 1.) for s in (0, 1)], -W); eq([(idx((('low', n1, 1), 0)), 1.)], 0.)    # plate: pushes down with W in total; one of its joints rolls, so no sideways force there
    eq([(idx((('low', n1, 0), 0)), 1.)], 0.)
    eq([(idx((('low', n1, s), 1)), (1. if s else 0.)) for s in (0, 1)], -W / 2)                            # the load stands in the middle
    M = np.zeros((len(rows), len(name)))
    for i, r in enumerate(rows):
        for j, q in r: M[i, j] += q
    z, res, rk, _ = np.linalg.lstsq(M, np.array(rhs), rcond=None); assert np.abs(M @ z - rhs).max() < 1e-6 * W
    assert rk == len(name), (rk, len(name)); return abs(z[name[(('low', 0, 1), 0)]])
A1 = np.radians([10, 15, 20, 30, 45, 60]); F1 = [lift(a) for a in A1]
say(1, 'push / load:', ', '.join('%.0f deg %.2f' % (np.degrees(a), f / W) for a, f in zip(A1, F1)))
for a, f in zip(A1, F1): near(f, n1 * W / np.tan(a), 1e-6)
ag = np.radians(np.linspace(8, 75, 60)); J['lift'] = dict(al=np.degrees(ag).round(3).tolist(), F=[lift(a) / W for a in ag], pts=[[float(np.degrees(a)), f / W] for a, f in zip(A1, F1)])

# ---- 2. the turning bucket: a bead on a smooth wire z = x^2 / (2 a), which turns. Newton's law in space, the wire is a stiff spring, seen from above it goes round with the wire
a2 = 1.; K = 4e5
def wire(Om, x0, T, c=0.):
    """bead of mass 1 in space; the wire pulls it back to itself: two springs, across the plane of the wire and across the curve"""
    def f(t, s):
        r, v = s[:3], s[3:]; e = np.array([np.cos(Om * t), np.sin(Om * t), 0]); p = np.array([-e[1], e[0], 0]); x = r @ e; nrm = np.array([-x / a2, 1.]) / np.hypot(x / a2, 1); gap = (r[2] - x * x / (2 * a2)) * nrm[1]
        Fo = -K * (r @ p) * p - K * gap * (nrm[0] * e + np.array([0, 0, nrm[1]])); vw = Om * np.array([-r[1], r[0], 0]); rel = v - vw; return np.r_[v, Fo - c * rel - 300 * ((rel @ p) * p) + [0, 0, -G]]
    S = solve_ivp(f, (0, T), [x0, 0, x0 * x0 / (2 * a2), 0, Om * x0, 0], rtol=1e-8, atol=1e-10, t_eval=np.linspace(0, T, 121)); e = np.array([np.cos(Om * S.t), np.sin(Om * S.t)]); return S.t, S.y[0] * e[0] + S.y[1] * e[1]
Oc = np.sqrt(G / a2); J['bucket'] = {}
for nm, q in (('slow', .9), ('same', 1.), ('fast', 1.1)):
    R = [wire(q * Oc, x0, 2.) for x0 in (.2, .4, .6)]; J['bucket'][nm] = dict(t=R[0][0].round(4).tolist(), x=[r[1].round(4).tolist() for r in R]); say(2, '%s: speed %.2f of sqrt(g/a): beads from .2 .4 .6 m are after 2 s at' % (nm, q), [round(float(r[1][-1]), 3) for r in R])
for x, x0 in zip(J['bucket']['same']['x'], (.2, .4, .6)): assert max(abs(np.array(x) - x0)) < 2e-3
# focus of the surface: vertical rays, mirrored at the surface by the law of reflection, cross the axis
Om = np.sqrt(9.81 / 16); z = lambda x: Om ** 2 * x * x / (2 * 9.81); foc = []
for x in (.3, 1., 2.): s = (z(x + 1e-5) - z(x - 1e-5)) / 2e-5; nr = np.array([-s, 1]) / np.hypot(s, 1); d = np.array([0, -1.]); d = d - 2 * (d @ nr) * nr; foc.append(z(x) - x / d[0] * d[1])
say(2, 'mercury, one turn in %.2f s: rays meet at' % (2 * np.pi / Om), np.round(foc, 4), 'm'); near(min(foc), 8, 1e-6); near(max(foc), 8, 1e-6); J['mirror'] = dict(T=2 * np.pi / Om, f=float(np.mean(foc)))

# ---- 3. the chairs: an arm of d = 3 m, a chain of 4 m (a stiff spring). The speed is given, a little air friction, wait until the chair rests
d3, l3 = 3., 4.
def chair(Om, d, m=1., th0=.02, T=None):
    """in space, seen from the turning arm: gravity, the spring of the chain; the circle itself gives the term Om^2 r. Mass m on purpose kept in every term."""
    k = 2e4 * m
    def f(t, s):
        x, zz, u, w = s; X, Z = x - d, zz; L = np.hypot(X, Z); T_ = max(k * (L - l3) + 200 * m * (X * u + Z * w) / L, 0.) / L; return [u, w, (-T_ * X + m * Om ** 2 * x) / m - 1.5 * u, (-T_ * Z - m * G) / m - 1.5 * w]
    S = solve_ivp(f, (0, T or 40.), [d + l3 * np.sin(th0), -l3 * np.cos(th0), 0, 0], method='LSODA', rtol=1e-8, atol=1e-10); return float(np.arctan2(S.y[0, -1] - d, -S.y[1, -1]))
Os = np.linspace(.1, 2.2, 22); c3 = [chair(o, d3) for o in Os]; c0 = [chair(o, 0., T=200.) for o in Os]; o45 = np.sqrt(G / (d3 + l3 * np.sin(np.pi / 4))); a1, a5 = chair(o45, d3, 1.), chair(o45, d3, 80.)
say(3, 'at %.2f rad/s (one turn in %.1f s, %.1f m/s): %.2f deg empty, %.2f deg with a person; critical speed without the arm %.2f' % (o45, 2 * np.pi / o45, o45 * (d3 + l3 * np.sin(np.pi / 4)), np.degrees(a1), np.degrees(a5), np.sqrt(G / l3))); near(np.degrees(a1), 45, 2e-3); near(a1, a5, 1e-4)
res = lambda th, o, d: np.tan(th) - o * o * (d + l3 * np.sin(th)) / G
near(c3[10], brentq(res, 0, 1.5, args=(Os[10], d3)), 2e-3); near(c0[-1], np.arccos(G / l3 / Os[-1] ** 2), 2e-3); oo = np.linspace(0, 2.4, 121); J['chairs'] = dict(O=Os.round(3).tolist(), arm=np.degrees(c3).round(2).tolist(), bare=np.degrees(c0).round(2).tolist(), Og=oo.round(4).tolist(), line=[float(np.degrees(brentq(res, 0, 1.5707, args=(o, d3)))) for o in oo], Oc=float(np.sqrt(G / l3)))

# ---- 4. two bodies of 3 kg and 1 kg on a rope over a pulley: the rope is a stiff spring, the pulley hangs on a balance
def pulley(m1, m2, T=.6):
    k, c = 4e4, 400.; L0 = 2.
    def f(t, s): x1, x2, u1, u2 = s; F = k * (x1 + x2 - L0) + c * (u1 + u2); return [u1, u2, G - F / m1, G - F / m2]
    S = solve_ivp(f, (0, T), [1 + .5 * 15 / k, 1 + .5 * 15 / k, 0, 0], rtol=1e-9, atol=1e-11, t_eval=np.linspace(.2, T, 50)); F = k * (S.y[0] + S.y[1] - L0) + c * (S.y[2] + S.y[3]); return float(F.mean()), float((S.y[2, -1] - S.y[2, 0]) / (S.t[-1] - S.t[0]))
F4, a4 = pulley(3, 1); say(4, 'rope %.2f N, heavy body falls with %.3f m/s^2, balance shows %.3f kg' % (F4, a4, 2 * F4 / G)); near(F4, 15, 1e-3); near(a4, 5, 1e-3)
ms = np.array([.25, .5, 1, 1.5, 2, 2.5, 3]); J['pulley'] = dict(F=F4, a=a4, read=2 * F4 / G, m2=ms.tolist(), R=[2 * pulley(3, m)[0] / G for m in ms])

# ---- 5. the ladder: a rigid stick of 5 m, wall and floor push but do not pull (stiff springs on one side only)
def ladder(th0, g=G, l=5., m=10.):
    k = 4e6 * g / G; I = m * l * l / 12
    c5 = 2e-2 * k * np.sqrt(l / g) / 10             # a little damping inside the springs, so that they do not ring
    def force(s): x, y, th, u, v, w = s; top = x - l / 2 * np.sin(th); bot = y - l / 2 * np.cos(th); return max(-k * top - c5 * (u - l / 2 * np.cos(th) * w), 0.) if top < 0 else 0., max(-k * bot - c5 * (v + l / 2 * np.sin(th) * w), 0.) if bot < 0 else 0.
    def f(t, s): x, y, th, u, v, w = s; Nw, Nf = force(s); return [u, v, w, Nw / m, Nf / m - g, (Nf * l / 2 * np.sin(th) - Nw * l / 2 * np.cos(th)) / I]
    s0 = [l / 2 * np.sin(th0) - 1e-7, l / 2 * np.cos(th0) - m * g / k, th0, 0, 0, 0]; S = solve_ivp(f, (0, 4 * np.sqrt(l / g)), s0, method='LSODA', rtol=1e-9, atol=1e-12, max_step=2e-3 * np.sqrt(l / g), events=None)
    N = np.array([force(s) for s in S.y.T]); return S.t, S.y, N
TH0 = np.radians(20); t5, y5, N5 = ladder(TH0); nw = N5[:, 0]; on = y5[2] < np.radians(85); last = np.where((nw > 0) & on)[0][-1]; top0 = 5 * np.cos(TH0); tl = 5 * np.cos(y5[2, last]); say(5, 'starts at %.2f m, leaves the wall at %.3f m: %.4f of it, at %.1f deg' % (top0, tl, tl / top0, np.degrees(y5[2, last]))); near(tl / top0, 2 / 3, 4e-3)
for g, l, m in ((1.6, 5., 10.), (10., 2., 80.)): t_, y_, N_ = ladder(TH0, g, l, m); i = np.where((N_[:, 0] > 0) & (y_[2] < np.radians(85)))[0][-1]; say(5, 'g = %.1f, length %.0f m, %.0f kg: %.4f' % (g, l, m, np.cos(y_[2, i]) / np.cos(TH0))); near(np.cos(y_[2, i]) / np.cos(TH0), 2 / 3, 5e-3)
e5 = np.where(y5[2] < np.pi / 2)[0][-1]; ii = np.unique(np.searchsorted(t5[:e5], np.linspace(0, t5[e5], 160))); ii = ii[ii <= e5]; bins = np.linspace(20, 75, 23); th5 = np.degrees(y5[2]); nb = [float(np.mean(nw[(th5 > a - .6) & (th5 < a + .6)])) / 100 for a in bins]
J['ladder'] = dict(t=t5[ii].round(4).tolist(), x=y5[0, ii].round(4).tolist(), y=y5[1, ii].round(4).tolist(), th=y5[2, ii].round(4).tolist(), deg=bins.tolist(), N=nb, off=float(np.degrees(y5[2, last])), tl=float(t5[last]), ratio=tl / top0)

# ---- 6. the loop: a small ball rolls (friction at the contact) or slides; the track pushes but does not pull. Smallest height that carries it past the top
def loop(h, mu, R=.2, b=.004):
    """the centre of the ball moves on a circle of radius q = R - b; start at the bottom with the speed from a ramp, where a ball that rolls has 5/7 of the energy in its way: here the ramp is computed too"""
    q = R - b; I = .4 * b * b; al = np.radians(30); kn, cn = 2e5, 20.
    sl = h / np.sin(al); u = 0.; N = G * np.cos(al); gt = G * np.sin(al); fr = min(mu * N, gt * I / (I + b * b)); ac = gt - fr; v = np.sqrt(2 * ac * sl); w = fr * b / I * v / ac         # the ramp: constant forces
    def f(t, s):
        x, y, vx, vy, w = s; r = np.hypot(x, y); nx, ny = x / r, y / r; d = r - q; vr = vx * nx + vy * ny; N = max(kn * d + cn * vr, 0.) if d > 0 else 0.; tx, ty = -ny, nx; slip = vx * tx + vy * ty - w * b; F = -mu * N * np.tanh(slip / 1e-3); return [vx, vy, -N * nx + F * tx, -N * ny + F * ty - G, -F * b / I]
    lost = lambda t, s: np.hypot(s[0], s[1]) - q; past = lambda t, s: s[0] + .05 * q if s[1] > 0 else 1.; lost.terminal = past.terminal = True
    s = solve_ivp(f, (0, 3), [0, -q - (G + v * v / q) / kn, v, 0, w], method='LSODA', rtol=1e-9, atol=1e-12, events=(lost, past)); return len(s.t_events[0]) == 0        # the ball never left the track up to the top
def least(mu):
    lo, hi = 1.5, 3.5; q = .196
    for _ in range(14): mid = (lo + hi) / 2; lo, hi = (lo, mid) if loop(mid * q, mu) else (mid, hi)
    return hi
h0, hr = least(0.), least(1.); say(6, 'smallest height in radii: sliding %.3f, rolling %.3f' % (h0, hr)); near(h0, 2.5, 5e-3); near(hr, 2.7, 1e-2); J['loop'] = dict(slide=h0, roll=hr)

# ---- 7. the spool: outer radius 1, axle 1/2, thread pulled at an angle. Friction at the floor, no rolling put in
def spool(al, F=1., r=.5, m=1., I=.5, mu=2.):
    f = lambda t, s: (lambda slip: [s[1], (F * np.cos(al) - mu * (m * G - F * np.sin(al)) * np.tanh(slip / 1e-3)) / m, (-r * F + mu * (m * G - F * np.sin(al)) * np.tanh(slip / 1e-3)) / I])(s[1] - s[2])      # s = place, speed, spin; spin > 0 rolls to the hand
    S = solve_ivp(f, (0, 1.), [0, 0, 0], method='LSODA', rtol=1e-8, atol=1e-10); return float(S.y[1, -1])
a7 = np.arange(0, 91, 10); v7 = [spool(np.radians(a)) for a in a7]; lo, hi = 20., 90.
for _ in range(40): mid = (lo + hi) / 2; lo, hi = (mid, hi) if spool(np.radians(mid)) > 0 else (lo, mid)
say(7, 'speed after 1 s:', dict(zip(a7.tolist(), np.round(v7, 3).tolist())), 'turns round at %.2f deg' % lo); near(lo, 60, 1e-3); near(v7[0], (1 - .5) / 1.5, 1e-3); J['spool'] = dict(al=a7.tolist(), a=v7, crit=lo)

# ---- 8. two balls, one is hollow. Moment of inertia from random points, the race from friction
rng = np.random.default_rng(2); p = rng.normal(size=(2000000, 3)); p /= np.linalg.norm(p, axis=1)[:, None]; s2 = (p[:, 0] ** 2 + p[:, 1] ** 2); kh, ks = s2.mean(), (s2 * rng.random(len(p)) ** (2 / 3)).mean(); say(8, 'I / (m b^2): hollow %.4f, solid %.4f' % (kh, ks)); near(kh, 2 / 3, 2e-3); near(ks, .4, 2e-3)
def roll(k, al=np.radians(20), mu=.6, s=2., b=.05):
    f = lambda t, q: (lambda F: [q[1], G * np.sin(al) - F, F / (k * b)])(mu * G * np.cos(al) * np.tanh((q[1] - q[2] * b) / 1e-3)); e = lambda t, q: q[0] - s; e.terminal = True; S = solve_ivp(f, (0, 5), [0, 0, 0], method='LSODA', rtol=1e-9, atol=1e-11, events=e, dense_output=True); return S
S1, S2 = roll(ks), roll(kh); T1, T2 = S1.t[-1], S2.t[-1]; gap = 2 - S2.sol(T1)[0]; say(8, '2 m at 20 deg: solid %.3f s, hollow %.3f s; hollow is %.2f m behind' % (T1, T2, gap)); near(T1, np.sqrt(4 * 1.4 / G / np.sin(np.radians(20))), 3e-3); J['balls'] = dict(solid=T1, hollow=T2, gap=float(gap))

# ---- 9. the truck: turning circle of 5 m. Back with the wheel one way, back with the wheel the other way, forward straight. Small steps of the two velocities
def park(room, n, rho=5.):
    def arcs(be): N = 2000; ds = rho * be / N; x = y = th = 0.; P = [(0, 0, 0)];
    def go(be):
        N = 2000; ds = rho * be / N; x = y = th = 0.; P = [(x, y, th)]
        for s in (1, -1):
            for i in range(N): th += s * ds / rho / 2; x -= ds * np.cos(th); y -= ds * np.sin(th); th += s * ds / rho / 2; P.append((x, y, th))
        return x, y, P
    be = brentq(lambda b: go(b)[0] + room, 1e-3, 1.2); x, y, P = go(be); return abs(y) * n, be, P
g2, b2, P2 = park(2., 1); g1, b1, P1 = park(1., 1); say(9, 'room 2 m: %.3f m sideways each time; room 1 m: %.3f m; 0.4 m needs %.1f and %.1f times' % (g2, g1, .4 / g2, .4 / g1)); near(g2, 2 ** 2 / 20, 1.5e-2); near(g1, 1 / 20, 1e-2)
rr = np.linspace(.4, 4, 19); J['park'] = dict(room=rr.round(3).tolist(), gain=[park(r, 1)[0] for r in rr], P2=[[round(float(c), 4) for c in q] for q in P2[::50]], P1=[[round(float(c), 4) for c in q] for q in P1[::50]], g2=g2, g1=g1)

# ---- 10. the ball with a red point on top rolls round a square; a side is a quarter of its girth. Many small turns about the point of contact
def rollball(path, b=1., n=4000):
    p = np.array([0, 0, 1.]); R = np.eye(3); out = []
    for d in path:
        for _ in range(n): e = np.pi / 2 * b / n; v = np.array([*d, 0.]); ax = np.cross([0, 0, 1.], v); c, s = np.cos(e / b), np.sin(e / b); R = np.array([c * u + s * np.cross(ax, u) + (1 - c) * (ax @ u) * ax for u in R.T]).T
        out.append((R @ p).round(4).tolist())
    return out, R
sq = [(1, 0), (0, 1), (-1, 0), (0, -1)]; o10, R10 = rollball(sq); an = np.degrees(np.arccos((np.trace(R10) - 1) / 2)); R3 = R10 @ R10 @ R10; say(10, 'red point after every side:', o10, 'one turn of %.2f deg in total; three rounds give back the ball to %.1e' % (an, np.abs(R3 - np.eye(3)).max())); near(an, 120, 1e-4); assert np.abs(R3 - np.eye(3)).max() < 1e-3
J['ball'] = dict(red=o10, angle=float(an))
json.dump(J, open(sys.argv[1], 'w')); print('wrote', sys.argv[1])
