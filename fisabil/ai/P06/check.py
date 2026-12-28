"""check.py [OUT.json] : every number of problem video 6, computed by the computer in another way than on the board."""
import json, sys
import numpy as np
R = {}; r = lambda s: np.maximum(s, 0); sig = lambda s: 1 / (1 + np.exp(-s)); cross_entropy = lambda s, y: np.logaddexp(0, s) - y * s
# 1: the refrigerator of vaccines, 2 to 8 degrees: two rectifiers; then the best single neuron (a million random ones) on -1, 5, 11
f = lambda x: 3 * r(2 - x) + r(x - 8); R['alarm'] = {str(x): float(f(x)) for x in (0, 2, 5, 8, 10)}; q = np.random.default_rng(6); w, b = q.normal(size=(2, 1000000)); b *= 10; ok = (w * 0 + b > 0) & (w * 5 + b < 0) & (w * 10 + b > 0); R['one neuron'] = int(ok.sum())
# 2: identical hidden neurons. X = switches, y = lamp of the staircase (exclusive or), theta = (W, b, v, c), two hidden rectifiers, all derivatives by the backward pass
X = np.array([[0., 0], [0, 1], [1, 0], [1, 1]]); y = np.array([0., 1, 1, 0])
def back(W, b, v, c, X, y, up=lambda s: r(s), g=lambda s: (s > 0) * 1.):
    s = X @ W.T + b; h = up(s); o = h @ v + c; d = (sig(o) - y) / len(y); D = d[:, None] * v * g(s); return float(cross_entropy(o, y).mean()), [D.T @ X, D.sum(0), h.T @ d, d.sum()], sig(o)
def descend(P, X, y, eta, n, **k):
    P = [np.array(p, float) for p in P]; H = []
    for _ in range(n): L, G, o = back(*P, X, y, **k); H.append(L); P = [p - eta * g for p, g in zip(P, G)]
    L, G, o = back(*P, X, y, **k); return P, H + [L], o
zero = [np.zeros((2, 2)), np.zeros(2), np.zeros(2), 0.]; same = [np.full((2, 2), .5), np.zeros(2), np.full(2, .5), 0.]; near = [np.array([[.5, .5], [.5, .5]]) + np.array([[0, 0], [-.01, .01]]), np.array([0, -.01]), np.array([.5, .49]), 0.]
for n, P0 in (('zero', zero), ('identical', same), ('nearly identical', near)):
    L, G, o = back(*[np.array(p, float) for p in P0], X, y); P, H, o1 = descend(P0, X, y, .5, 20000); R[n] = dict(derivatives=[np.round(g, 4).tolist() for g in G], start=L, end=H[-1], says=np.round(o1, 3).tolist(), W=np.round(P[0], 3).tolist(), v=np.round(P[2], 3).tolist())
# 3: two sigma neurons by hand: x = (2, 1), W = ((1, -2), (-1, 2)), b = 0, v = (2, -2), c = 0, the right answer is 1
S = dict(up=sig, g=lambda s: sig(s) * (1 - sig(s))); P0 = [np.array([[1., -2], [-1, 2]]), np.zeros(2), np.array([2., -2]), 0.]; x, t = np.array([[2., 1]]), np.array([1.]); L, G, o = back(*[np.array(p, float) for p in P0], x, t, **S); P1 = [np.array(p) - 1. * g for p, g in zip(P0, G)]; L1, _, o1 = back(*P1, x, t, **S)
def small(P, k, e=1e-6):
    A = np.array(P[k], float); D = np.zeros(A.shape)
    for i in np.ndindex(A.shape): V = [np.array(p, float) for p in P]; V[k][i] += e; u = back(*V, x, t, **S)[0]; V[k][i] -= 2 * e; D[i] = (u - back(*V, x, t, **S)[0]) / 2 / e
    return D
R['hand'] = dict(L=L, p=float(o[0]), derivatives=[np.round(g, 6).tolist() for g in G], definition=float(max(np.abs(small(P0, k) - G[k]).max() for k in range(4))), after=[np.round(p, 4).tolist() for p in P1], sums=(x @ P1[0].T + P1[1]).round(4).tolist(), h=sig(x @ P1[0].T + P1[1]).round(4).tolist(), s=float((sig(x @ P1[0].T + P1[1]) @ P1[2] + P1[3])[0]), p1=float(o1[0]), L1=L1)
# 4: learning the lamp from a thousand random starts, and what the failures say; then the same with a leaky ReLU (derivative .1 below zero)
def many(n, N, leak, steps=1500, eta=.5):
    th = np.random.default_rng(n).normal(size=(N, 4 * n + 1)); W, b, v, c = th[:, :2 * n].reshape(N, n, 2).copy(), th[:, 2 * n:3 * n].copy(), th[:, 3 * n:4 * n].copy(), th[:, 4 * n].copy()          # the starts of Lecture 11
    dead_start = ((np.einsum('nij,kj->nki', W, X) + b[:, None]) <= 0).all(1)  # dead ReLUs at the start: sum not positive for all four examples
    for k in range(steps + 1):
        s = np.einsum('nij,kj->nki', W, X) + b[:, None]; g = np.where(s > 0, 1., leak); h = s * g; o = np.einsum('nki,ni->nk', h, v) + c[:, None]
        if k == steps: break
        d = (sig(o) - y) / 4; D = d[:, :, None] * v[:, None] * g; W -= eta * np.einsum('nki,kj->nij', D, X); b -= eta * D.sum(1); v -= eta * np.einsum('nki,nk->ni', h, d); c -= eta * d.sum(1)
    right = (o > 0) == (y > 0); return right, sig(o), cross_entropy(o, y).mean(1), dead_start, s
R['many'] = {}; keep = None
for n in (2, 3, 4, 8, 16):
    for leak in (0., .1):
        right, p, L, dead_start, s = many(n, 1000, leak); good = right.all(1); dead = (s <= 0).all(1); R['many'][f'{n},{leak}'] = [float(good.mean()), np.bincount(right.sum(1), minlength=5).tolist()]
        if n == 2 and leak == 0: keep = (right, p, L, dead_start, good, dead)
right, p, L, dead_start, good, dead = keep; a0, a1 = dead_start.any(1), dead.any(1); R['two'] = dict(learned=int(good.sum()), dead_from_the_start=int(a0.sum()), of_these_learned=int(good[a0].sum()), died_later=int((~good & ~a0 & a1).sum()), awake_and_stuck=int((~good & ~a0 & ~a1).sum()), only_half=int((np.abs(p - .5) < .02).all(1).sum())); R['longer'] = [float(many(2, 1000, a, 10000)[0].all(1).mean()) for a in (0., .1)]
kind = np.where(good, 0, np.where(a0, 1, np.where(a1, 2, 3))); fixed = many(2, 1000, .1)[0].all(1); R['leak helps'] = [int(fixed[kind == k].sum()) for k in range(4)]
# 5: squares by folding: x - sum tau_j / 4^j, and a product from three squares
tau = lambda x: 2 * r(x) - 4 * r(x - .5)
def square(x, m):
    g, z = x.copy(), x
    for j in range(1, m + 1): z = tau(z); g = g - z / 4 ** j
    return g
u = np.linspace(0, 1, 2 ** 14 + 1); R['square'] = [float(np.abs(square(u, m) - u * u).max() * 4 ** (m + 1)) for m in (1, 2, 3, 5)]; mul = lambda a, b, m: 2 * square((a + b) / 2, m) - square(a, m) / 2 - square(b, m) / 2; A, B = np.meshgrid(u[::64], u[::64]); R['product'] = {m: float(np.abs(mul(A, B, m) - A * B).max()) for m in (2, 3, 5, 9)}; R['.6 x .7'] = [float(mul(np.array([.6]), np.array([.7]), m)[0]) for m in (1, 2, 3, 5, 9)]
# 6: a throw with the drag of the air. Two parameters (the components of the initial velocity), N steps, one backward pass through the flight
N, T, k, G0 = 200, 2., .02, 9.8; dt = T / N; goal = np.array([24., 1.]); grav = np.array([0, -G0])
def fly(v0, k=k, keep=False):
    p, v, H = np.array([0., 2.]), np.array(v0, float), []
    for _ in range(N): H.append((p, v)); p, v = p + dt * v, v + dt * (grav - k * np.hypot(*v) * v)
    return (p, H + [(p, v)]) if keep else p
def pull(v0, k=k):
    p, H = fly(v0, k, True); dp = p - goal; dv = np.zeros(2); D = [(dp, dv)]
    for (_, v) in H[-2::-1]: s = np.hypot(*v); dv = dt * dp + dv - dt * k * (s * dv + v * (v @ dv) / s); D.insert(0, (dp, dv))
    return .5 * float(dp @ dp), dv, D, H
v = np.array([12., 10.]); J = lambda v, k=k: .5 * float(((fly(v, k) - goal) ** 2).sum()); L, g, D1, H = pull(v); e = 1e-5; R['throw'] = dict(L=L, miss=(fly(v) - goal).tolist(), derivative=g.tolist(), definition=[(J(v + e * d) - J(v - e * d)) / 2 / e for d in np.eye(2)]); _, g0, D0, _ = pull(v, 0.); R['no air'] = dict(derivative=g0.tolist(), T_times_miss=(T * (fly(v, 0.) - goal)).tolist(), gate=[[round(i * dt, 2), float(D0[i][1][0] / D0[-1][0][0])] for i in (0, 50, 100, 150, 200)])
path, tr = [], []; V = v.copy()
for i in range(41): L, g, D, H = pull(V); path.append([i, *V.tolist(), L, float(np.hypot(*(H[-1][0] - goal)))]); tr.append([h[0].round(3).tolist() for h in H[::4]]); V = V - .25 * g
R['descent'] = [path[i] for i in (0, 1, 2, 3, 5, 10, 20, 40)]
fine = lambda s: np.r_[s[2:], grav - k * np.hypot(*s[2:]) * s[2:]]; s = np.r_[0., 2., path[-1][1:3]]
for _ in range(2000): a = fine(s); b_ = fine(s + .0005 * a); c_ = fine(s + .0005 * b_); d_ = fine(s + .001 * c_); s = s + .001 / 6 * (a + 2 * b_ + 2 * c_ + d_)
R['same throw, exact steps'] = s[:2].tolist()
print(json.dumps(R, indent=1, default=str))
if len(sys.argv) > 1:
    many_p = {str(n): [R['many'][f'{n},0.0'][0], R['many'][f'{n},0.1'][0]] for n in (2, 3, 4, 8, 16)}
    json.dump(dict(tracks=tr, path=path, goal=goal.tolist(), delta=[[round(i * dt, 3), *(D1[i][1] / D1[-1][0]).tolist()] for i in range(0, N + 1, 5)], many=many_p, kind=kind.tolist()), open(sys.argv[1], 'w'), separators=(',', ':'))
