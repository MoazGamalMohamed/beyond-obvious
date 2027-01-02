"""nut.py: every number of Lecture 17 (the nut that turns over in space). Bodies are built of small masses held together by stiff springs and moved by Newton's law; Euler's equations, the three axes and the pendulum are used only for the comparison.
   python nut.py OUT.json"""
import json, sys, time
import numpy as np
T0 = time.time(); J = {}; PI = np.pi
def say(n, *a): print(f'{n} [{time.time() - T0:4.1f} s]', *a, flush=True)
def near(a, b, e): assert abs(a - b) <= e * max(abs(b), 1e-300), (a, b)


def rk4(f, y, dt, n, every=1):
    out = [y.copy()]
    for i in range(n):
        a = f(y); b = f(y + dt / 2 * a); c = f(y + dt / 2 * b); d = f(y + dt * c); y = y + dt / 6 * (a + 2 * b + 2 * c + d)
        if (i + 1) % every == 0: out.append(y.copy())
    return np.array(out)


def inertia(m, r): return (m[:, None, None] * ((r ** 2).sum(1)[:, None, None] * np.eye(3) - r[:, :, None] * r[:, None, :])).sum(0)
# free body by Euler's equations, only for the comparison
def euler(I, w, T, n, every=1): K = np.array([(I[1] - I[2]) / I[0], (I[2] - I[0]) / I[1], (I[0] - I[1]) / I[2]]); return rk4(lambda w: K * np.array([w[1] * w[2], w[2] * w[0], w[0] * w[1]]), np.array(w, float), T / n, n, every)


# ---- 1. an irregular stone of 400 grains: the spin omega and the turning momentum L = sum m r x v do not point the same way; three directions in which they do
g = np.random.default_rng(3); m = g.uniform(1, 3, 400); r = g.normal(size=(400, 3)) @ np.array([[1.6, .3, 0], [0, 1, .4], [.2, 0, .5]]); r -= (m[:, None] * r).sum(0) / m.sum(); w = np.array([0, 0, 1.]); L = (m[:, None] * np.cross(r, np.cross(w, r))).sum(0); T = .5 * (m * (np.cross(w, r) ** 2).sum(1)).sum(); I = inertia(m, r)
assert abs(L - I @ w).max() < 1e-9 * abs(L).max(); near(T, .5 * w @ I @ w, 1e-12); val, vec = np.linalg.eigh(I); ang = np.degrees(np.arccos(L @ w / np.linalg.norm(L)))
# directions tried one by one over the half ball: where is the angle between L and omega zero?
t = np.linspace(0, PI / 2, 181); p = np.linspace(0, 2 * PI, 721); tt, pp = np.meshgrid(t, p, indexing='ij'); d = np.stack([np.sin(tt) * np.cos(pp), np.sin(tt) * np.sin(pp), np.cos(tt)], -1); Ld = d @ I; c = (Ld * d).sum(-1) / np.linalg.norm(Ld, axis=-1); found = sorted({int(np.argmax(abs(d[i, j] @ vec))) for i, j in np.argwhere(c > np.cos(np.radians(.8)))}); assert found == [0, 1, 2]
J['stone'] = {'angle': ang, 'I': (val / val[0]).tolist()}; say('1 stone', 'L off omega by %.1f deg, three axes' % ang, val / val[0])

# ---- 2. the nut: a heavy rod, a light rod across it and a third small pair, all held by springs. Newton's law for six masses. Spin about each of the three axes with a tiny push
m6 = np.array([.475, .475, .975, .975, .025, .025]); r6 = np.zeros((6, 3)); r6[0, 1], r6[1, 1], r6[2, 0], r6[3, 0], r6[4, 2], r6[5, 2] = 1, -1, 1, -1, 1, -1
I6 = np.diag(inertia(m6, r6)); order = np.argsort(I6); pr = np.array([(a, b) for a in range(6) for b in range(a)]); rest = np.linalg.norm(r6[pr[:, 0]] - r6[pr[:, 1]], axis=1)
def body(w0, T, k=6e4, rub=0., dt=5e-4, every=20, tilt=1e-3, m=m6, r0=r6):
    rest = np.linalg.norm(r0[pr[:, 0]] - r0[pr[:, 1]], axis=1); w = np.array(w0, float); i = int(np.argmax(abs(w))); w[(i + 1) % 3] += tilt * w[i]; w[(i + 2) % 3] += tilt * w[i]; v0 = np.cross(w, r0)
    def f(y):
        x, v = y; d = x[pr[:, 0]] - x[pr[:, 1]]; L = np.linalg.norm(d, axis=1); u = d / L[:, None]; F = -(k * (L - rest) + rub * ((v[pr[:, 0]] - v[pr[:, 1]]) * u).sum(1))[:, None] * u; a = np.zeros((6, 3)); np.add.at(a, pr[:, 0], F); np.add.at(a, pr[:, 1], -F); return np.array([v, a / m[:, None]])
    return rk4(f, np.array([r0, v0]), dt, round(T / dt), every)
def frame(x): e = np.stack([x[:, 2] - x[:, 3], x[:, 0] - x[:, 1], x[:, 4] - x[:, 5]], 1); return e / np.linalg.norm(e, axis=2, keepdims=True)                          # three directions painted on the nut
def mom(Y): return (m6[None, :, None] * np.cross(Y[:, 0], Y[:, 1])).sum(1)
name = ['small', 'middle', 'large']; O = 2 * PI; res = {}
for q, ax in zip(name, order):
    w0 = np.zeros(3); w0[ax] = O; Y = body(w0, 12 if q == 'middle' else 8); e = frame(Y[:, 0]); c = e[:, ax, ax]; res[q] = np.degrees(np.arccos(np.clip(c, -1, 1))); L = mom(Y); assert np.linalg.norm(L - L[0], axis=1).max() < 1e-6 * np.linalg.norm(L[0])
    if q == 'middle': Ym, em, cm = Y, e, c
assert res['small'].max() < 1 and res['large'].max() < 1 and res['middle'].max() > 175
ts = np.arange(len(cm)) * .01; cross = ts[1:][(cm[1:] * cm[:-1]) < 0]; I = I6[order]; rate = O * np.sqrt((I[1] - I[0]) * (I[2] - I[1]) / (I[0] * I[2]))
E = euler(I, [1e-3 * O, O, 1e-3 * O], 20, 20000, 10); crE = (np.arange(len(E)) * .01)[1:][(E[1:, 1] * E[:-1, 1]) < 0]; near(cross[0], crE[0], .03)
J['nut'] = {'I': (I / I[0]).tolist(), 'angle': res['middle'][::4].tolist(), 'small': res['small'].max(), 'large': res['large'].max(), 'cross': cross.tolist(), 'euler': crE.tolist(), 'rate': rate, 'growth': float(np.polyfit(ts[40:130], np.log(np.hypot(em[40:130, order[1], order[0]] * 0 + np.sqrt(1 - cm[40:130] ** 2), 0)), 1)[0]), 'e': em[::4].reshape(-1, 9).round(4).tolist()}
say('2 nut', 'I', I / I[0], 'wobble small/large %.2f %.2f deg' % (res['small'].max(), res['large'].max()), 'flips at', cross.round(2), 'Euler', crE.round(2), 'rate', rate)

# ---- 3. smaller push, later flip: the time grows by the same amount for every tenth of the push
pu = [1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6]; gap = []
for p in pu: E = euler(I, [p * O, O, p * O], 40, 40000); z = (np.arange(len(E)) * .001)[1:][(E[1:, 1] * E[:-1, 1]) < 0]; gap.append(z[1] - z[0])
step = np.diff(gap); J['wait'] = {'push': pu, 'gap': gap, 'step': step.tolist(), 'rule': 2 * np.log(10) / rate}; near(step[-1], 2 * np.log(10) / rate, .01); say('3 wait', np.round(gap, 3), 'per tenth', step[-1], 'rule', 2 * np.log(10) / rate)

# ---- 4. a heavy rod and a light rod: the light rod moves like the bead on the turning hoop of Lecture 4, without weight: theta'' = Omega^2 sin(theta) cos(theta)
Il = np.array([.02, 4, 4.02]); th0 = .05; E = euler(Il, [0, O * np.cos(th0), O * np.sin(th0) * Il[1] / Il[2]], 3, 30000, 10); tb = np.arange(len(E)) * .001; Lb = E * Il; un = np.arccos(np.clip(Lb[:, 1] / np.linalg.norm(Lb, axis=1), -1, 1))
B = rk4(lambda y: np.array([y[1], O ** 2 * np.sin(y[0]) * np.cos(y[0])]), np.array([th0, 0.]), 1e-4, 30000, 10)[:, 0]; J['hoop'] = {'off': float(np.degrees(abs(un - B).max())), 'flip': float(tb[np.argmax(un > PI / 2)]), 't': tb[::10].tolist(), 'nut': un[::10].tolist(), 'bead': B[::10].tolist()}; say('4 hoop', J['hoop']['off'], J['hoop']['flip'])

# ---- 5. friction inside: the same springs, now they rub. The start is a spin about the axis of least inertia; what does the nut end with?
ms = np.array([.4, .4, .7, .7, .1, .1]); Is = np.diag(inertia(ms, r6)); Y = body([O, 0, 0], 260, k=120, rub=15, dt=3e-3, every=20, tilt=.1, m=ms, r0=r6); e = frame(Y[:, 0]); L = (ms[None, :, None] * np.cross(Y[:, 0], Y[:, 1])).sum(1); Lh = L[0] / np.linalg.norm(L[0]); al = abs(e @ Lh); EN = .5 * (ms[None, :] * (Y[:, 1] ** 2).sum(2)).sum(1); tr = np.arange(len(Y)) * .06
assert np.linalg.norm(L - L[0], axis=1).max() < 1e-4 * np.linalg.norm(L[0]); say('5 rub', 'inertia', Is, 'energy left %.3f' % (EN[-1] / EN[0]), 'rigid rule', Is[0] / Is[2], 'axes on L', al[-1].round(4))
assert al[-1, 2] > .99; near(EN[-1] / EN[0], Is[0] / Is[2], .1)
J['rub'] = {'t': tr[::10].tolist(), 'E': (EN / EN[0])[::10].tolist(), 'small': al[::10, 0].tolist(), 'large': al[::10, 2].tolist(), 'end': EN[-1] / EN[0], 'rule': Is[0] / Is[2], 'e': e[::10].reshape(-1, 9).round(3).tolist()}
J['explorer'] = {'rpm': 750, 'ratio': 100, 'period': 60 / (750 / 100)}; say('  Explorer 1: 750 per minute, inertia 1:100 ->', J['explorer']['period'], 's per turn; radio signal 1958: about 8 s')

# ---- 6. a phone of 2017 thrown up, measured inertias (1e-4 kg m^2) and start of the published throw: what does its own gyroscope read?
Ip = np.array([1.04, 4.23, 5.25]); E = euler(Ip, [4, 17, 3], .6, 6000, 10); tp = np.arange(len(E)) * .001; k = int(np.argmax(E[:, 1] < 0)); J['phone'] = {'t': tp[::10].tolist(), 'w': E[::10].round(3).tolist(), 'cross': float(tp[k]), 'end': float(E[:, 1].min()), 'box': (202e-3 / 12 * np.array([.0781 ** 2 + .0075 ** 2, .1584 ** 2 + .0075 ** 2, .1584 ** 2 + .0781 ** 2]) * 1e4).tolist()}; say('6 phone', 'turned over after %.2f s, then %.1f rad/s' % (tp[k], E[:, 1].min()), 'box of equal density', np.round(J['phone']['box'], 2))

# ---- 7. a rigid Earth: two inertias equal, the third larger by 1/305: how long does the pole wander?
H = 1 / 304.5; E = euler([1, 1, 1 + H], [1e-6, 0, 2 * PI], 320, 64000); an = np.unwrap(np.arctan2(E[:, 1], E[:, 0])); per = 2 * PI / abs((an[-1] - an[0]) / 320); J['earth'] = {'days': per, 'seen': 433}; near(per, 1 / H, .001); say('7 earth', per, 'turns; measured 433 days')

# ---- 9. a plate thrown into the air: 60 masses on a flat ring and disk. Newton for a rigid turn in space (small steps of the three painted directions); wobble of its axis per turn of a mark on it
a = np.arange(60) * 2 * PI / 20; rr = np.repeat([.45, .8, 1.], 20); rp = np.c_[rr * np.cos(a), rr * np.sin(a), 0 * a]; Ip = np.diag(inertia(np.ones(60), rp)); near(Ip[2], 2 * Ip[0], 1e-12); R = np.eye(3); w = np.array([.12, 0, 1.]) * O; Ls = Ip * w; A = []; dt = 1e-4
for i in range(40000):
    w = R.T @ Ls / Ip; h = w * dt; w = (R @ (np.eye(3) + np.array([[0, -h[2], h[1]], [h[2], 0, -h[0]], [-h[1], h[0], 0]]) / 2)).T @ Ls / Ip; h = w * dt; n = np.linalg.norm(h); k = h / n; K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]); R = R @ (np.eye(3) + np.sin(n) * K + (1 - np.cos(n)) * K @ K)
    if i % 20 == 0: A.append([*R[:, 2], *R[:, 0]])
A = np.array(A); Lh = Ls / np.linalg.norm(Ls); x = np.cross(Lh, [0, 1., 0]); x /= np.linalg.norm(x); y = np.cross(Lh, x); turn = lambda V: np.ptp(np.unwrap(np.arctan2(V @ y, V @ x))) / 2 / PI
J['plate'] = {'wobble': turn(A[:, :3]), 'spin': turn(A[:, 3:]), 'ratio': turn(A[:, :3]) / turn(A[:, 3:])}; say('9 plate', J['plate']); near(J['plate']['ratio'], 2, .03)

# ---- 10. two cylinders on a slope of 20 degrees, 2 m: rolling, Newton for the centre and for the turn
ro = {}
for q, c in (('solid', .5), ('hollow', 1.)):
    x = v = t = 0.; dt = 1e-4; r0 = .1; g0 = 9.81 * np.sin(np.radians(20)); M = np.array([[1, 1], [c * r0, -r0]])             # M (a, F) = (g0, 0): centre a + F/m = g0; turn I a/r0 = F r0
    a = np.linalg.solve(M, [g0, 0])[0]
    while x < 2: v += a * dt; x += v * dt; t += dt
    ro[q] = t
J['race'] = ro; say('10 race', ro); near(ro['hollow'] / ro['solid'], (2 / 1.5) ** .5, .001)

# ---- 8. the picture of all motions: paths of L on a ball, for the same L and different energies
P = []; 
for ax in range(3):
    for s in (1, -1):
        for d in (.12, .28, .46):
            l = np.zeros(3); l[ax] = s; l[(ax + 1) % 3] = d * (ax != 1); l[(ax + 2) % 3] = d * .6 * (ax != 1) + (ax == 1) * d * .2; l /= np.linalg.norm(l); W = l / I * I[1] * O; E = euler(I, W, 6, 6000, 30) * I; E /= np.linalg.norm(E, axis=1)[:, None]; P.append(E.round(4).tolist()); 
J['paths'] = P; say('8 paths', len(P))
assert all(np.isfinite(v) for v in J['nut']['angle']); say('all tests passed')
if len(sys.argv) > 1: json.dump(J, open(sys.argv[1], 'w'))
