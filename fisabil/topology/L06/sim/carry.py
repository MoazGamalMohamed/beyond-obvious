"""carry.py OUT : an arrow that nobody turns comes back turned (Lecture 6).
  roads     an arrow lies on a ball of radius 1 and is carried along a closed road in small steps. At every step the part that would stick out of the ball is taken away, nothing else is done to it.
            After the road: the angle between the arrow and its first direction, against the area inside the road. The area is measured without any formula: points are thrown on the ball, the share inside is counted
  triangle  the road of Lecture 3 (pole, equator, a quarter turn, pole) and the figures for the film
  pendulum  Foucault: Newton's equation of a pendulum of 67 m in the frame of the stars, where only the direction of the plumb line turns (once in 86164 s, at the latitude lambda). Measured: the direction of the swing
            against north and east of the turning floor after one day. No Coriolis force is written anywhere"""
import sys, json, time, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/carry'; quick = 'quick' in sys.argv; d = 180 / np.pi
unit = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True)


def carry(P, v):
    """P: the road (points on the ball, last = first); v: the arrow at its start. Returns the arrow at every point."""
    v = unit(v - v @ P[0] * P[0]); V = [v]
    for p in P[1:]: v = unit(v - v @ p * p); V.append(v)
    return np.array(V)


def turned(P, V): n, a, b = P[0], V[0], V[-1]; return float(np.arctan2(np.cross(a, b) @ n, a @ b))                                           # counted against the clock, seen from outside


def road(rng, M):
    """a random closed road round the pole: colatitude th(ph)"""
    ph = np.linspace(0, 2 * np.pi, M + 1); k = np.arange(1, 6); a, b = rng.normal(size=5) / k, rng.normal(size=5) / k; w = (a[:, None] * np.cos(np.outer(k, ph)) + b[:, None] * np.sin(np.outer(k, ph))).sum(0)
    th = rng.uniform(.5, 1.9) + rng.uniform(.15, .4) * w / np.abs(w).max(); th[-1] = th[0]; ph = ph + .5 * np.sin(ph + rng.uniform(0, 6)) - 0; ph[-1] = ph[0] + 2 * np.pi
    return np.c_[np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], th, ph


def inside(th, ph, rng, m):
    """share of random points of the ball that lie between the pole and the road"""
    n = 0; o = np.argsort(ph % (2 * np.pi)); X, Y = (ph % (2 * np.pi))[o], th[o]
    for _ in range(m): z, p = rng.uniform(-1, 1, 200000), rng.uniform(0, 2 * np.pi, 200000); n += (np.arccos(z) < np.interp(p, X, Y, period=2 * np.pi)).sum()
    return 4 * np.pi * n / (200000 * m)


def swing(lam, days=1., n=48, L=67., A0=3., marks=48):
    """all latitudes of the list lam at once; returns the direction of the long axis of the swing at the marks of the day"""
    lam = np.atleast_1d(lam); W = 2 * np.pi / 86164.; w0 = (9.81 / L) ** .5; N = int(round(days * 86164. * w0 / 2 / np.pi * n)); dt = days * 86164. / N; c, s = np.cos(lam), np.sin(lam); z = np.array([0, 0, 1.])
    dot = lambda a, b: (a * b).sum(1)[:, None]; up = lambda t: np.c_[c * np.cos(W * t), c * np.sin(W * t), s]; east = lambda t: np.tile([-np.sin(W * t), np.cos(W * t), 0], (len(lam), 1))

    def acc(u, v, G): return G - dot(G, u) * u - dot(v, v) * u                                                                            # u: from the ceiling to the ball, length 1; G: weight along the plumb line of this moment
    u = unit(-up(0.) + A0 / L * np.cross(up(0.), east(0.))); v = W * np.cross(z, u); every, buf, out = N // marks, [], []; g = lambda t: -w0 * w0 * up(t); G0 = g(0.)      # the ball is let go at rest on the floor of the hall
    for i in range(N + 1):
        t = i * dt; r = i % every
        if r < n // 2 or r >= every - n // 2: e = east(t); buf.append((dot(u, e)[:, 0], dot(u, np.cross(up(t), e))[:, 0]))                 # one full swing around every mark
        if r == n // 2 - 1: out.append(buf); buf = []
        if i == N: break
        G1, G2 = g(t + dt / 2), g(t + dt); k1, l1 = v, acc(u, v, G0); k2, l2 = v + dt / 2 * l1, acc(u + dt / 2 * k1, v + dt / 2 * l1, G1); k3, l3 = v + dt / 2 * l2, acc(u + dt / 2 * k2, v + dt / 2 * l2, G1); k4, l4 = v + dt * l3, acc(u + dt * k3, v + dt * l3, G2)
        u = u + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4); v = v + dt / 6 * (l1 + 2 * l2 + 2 * l3 + l4); G0 = G2
        if i % 50 == 0: u = unit(u)
    out.append(buf); a = []
    for b in out:
        b = np.array(b); x, y = b[:, 0], b[:, 1]; x, y = x - x.mean(0), y - y.mean(0); a.append(.5 * np.arctan2(2 * (x * y).sum(0), (x * x).sum(0) - (y * y).sum(0)))      # long axis of the swing, from the east, against the clock
    a = np.unwrap(2 * np.array(a), axis=0) / 2; return a - a[0]


if __name__ == '__main__':
    t0 = time.time(); R = {}; rng = np.random.default_rng(1851)
    arc = lambda a, b, m=400: unit(np.array([np.sin((1 - s) * np.pi / 2) * a + np.sin(s * np.pi / 2) * b for s in np.linspace(0, 1, m + 1)])); X, Y, Z = np.eye(3); T = np.r_[arc(Z, X), arc(X, Y)[1:], arc(Y, Z)[1:]]; V = carry(T, X)
    print('pole, equator, a quarter turn, pole: the arrow has turned by %.3f degrees; area %.3f degrees' % (turned(T, V) * d, 90.)); R['roads'] = []
    for i in range(8 if quick else 24):
        P, th, ph = road(rng, 6000); V = carry(P, np.array([1., 0, 0])); a = inside(th, ph, rng, 4 if quick else 10); R['roads'].append([turned(P, V), a]); (i == 3) and R.update(road=[np.round(P[::60], 4).tolist(), np.round(V[::60], 4).tolist()])
    A = np.array(R['roads']); D = (A[:, 0] - A[:, 1] + np.pi) % (2 * np.pi) - np.pi; print('%d random roads: turn of the arrow against the counted area, largest difference %.4f (areas from %.2f to %.2f)' % (len(A), np.abs(D).max(), A[:, 1].min(), A[:, 1].max())); R['foucault'] = []
    lam = np.array([15., 30., 48.85, 65., 90.]); f = 1 / 12 if quick else 1.; a = swing(lam / d, f, marks=4 if quick else 48) * d
    for l, x in zip(lam, a.T): R['foucault'].append([l, x[-1], np.round(x, 2).tolist()]); print('latitude %5.2f: after %s the line of swing has turned by %7.2f degrees; the cap over the circle of latitude, less a full turn: %7.2f' % (l, '1/12 day (the numbers stand for a whole day)' if quick else 'one day', x[-1] / f, -360 * np.sin(l / d)))
    json.dump(R, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
