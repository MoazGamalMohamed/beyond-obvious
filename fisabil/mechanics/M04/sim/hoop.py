"""hoop.py OUT.json : a bead on a wire hoop that turns about its vertical diameter, in two independent ways.
A. Newton's second law in space (x, y, z). The wire is a very stiff spring that pulls the bead back to the nearest point of the circle; the circle turns. The program knows no angle, no Lagrangian, no centrifugal term.
   It gives the force of the wire N, and the work that it does on the bead.
B. The Euler-Lagrange equation for the angle theta from the bottom: theta'' = (Omega^2 cos(theta) - g/R) sin(theta). No force of the wire is written anywhere.
Then: the places of rest for many speeds Omega (with a little friction along the wire), and the time of one small oscillation, both from A alone. The comparison with the formulas comes last."""
import json, sys
import numpy as np

G, R, m = 10., .1, .01                                         # m/s^2, radius of the hoop (m), mass of the bead (kg)
K = 4e4                                                        # stiffness of the wire (N/m)
WC = (G / R) ** .5                                             # the critical speed of the formula, only used to choose the speeds that we try


def newton(W, th0, T, dt=2e-6, c=0., every=500, n=None):
    """many hoops at once: W = array of speeds (rad/s), th0 = angles at the start (at rest on the wire), c = friction along the wire (1/s). Velocity Verlet; phi = W t is the plane of the hoop. The wire is stretched at the start as much as the load needs, otherwise it rings like a bell"""
    W = np.atleast_1d(np.asarray(W, float)); th0 = np.broadcast_to(np.asarray(th0, float), W.shape); r0 = R + m * (W * W * R * np.sin(th0) ** 2 + G * np.cos(th0)) / K; x = np.stack([r0 * np.sin(th0), 0 * W, -r0 * np.cos(th0)]); v = np.stack([0 * W, W * r0 * np.sin(th0), 0 * W]); out = []; work = 0 * W; N = None

    def force(t, x, v):
        cp, sp = np.cos(W * t), np.sin(W * t); a = x[0] * cp + x[1] * sp; b = -x[0] * sp + x[1] * cp; r = np.hypot(a, x[2]); s = K * (1 - R / r)                                       # a: in the plane of the hoop, b: out of it
        fa, fz, fb = -s * a, -s * x[2], -K * b; N = np.stack([fa * cp - fb * sp, fa * sp + fb * cp, fz])
        if c: ta, tz = -x[2] / r, a / r; va = v[0] * cp + v[1] * sp; u = va * ta + v[2] * tz; fa, fz = -m * c * u * ta, -m * c * u * tz; F = N + np.stack([fa * cp, fa * sp, fz])
        else: F = N
        return F / m - np.array([0, 0, G])[:, None], N, a, b

    acc, N, a, b = force(0, x, v)
    for i in range(round(T / dt)):
        if i % every == 0: out.append(np.stack([np.arctan2(a, -x[2]), work.copy(), np.sqrt((N ** 2).sum(0)) / (m * G), .5 * m * (v ** 2).sum(0) + m * G * x[2], b]))
        v = v + acc * dt / 2; x = x + v * dt; p = (N * v).sum(0); acc, N, a, b = force((i + 1) * dt, x, v); v = v + acc * dt / 2; work = work + .5 * dt * (p + (N * v).sum(0))
    return np.array(out)                                        # [time, (theta, work of the wire, N/mg, energy, distance from the plane), hoop]


def lagrange(W, th0, T, dt, c=0.):
    f = lambda s: np.array([s[1], (W * W * np.cos(s[0]) - G / R) * np.sin(s[0]) - c * s[1]]); s = np.array([th0, 0.]); A = [s]
    for _ in range(round(T / dt)): k1 = f(s); k2 = f(s + dt / 2 * k1); k3 = f(s + dt / 2 * k2); k4 = f(s + dt * k3); s = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4); A.append(s)
    return np.array(A)


if __name__ == '__main__':
    J = {}; dt = 1e-3
    # 1. the same motion in two ways, hoop faster than critical, no friction
    W = 1.5 * WC; N = newton(W, .1, 3.)[:, :, 0]; L = lagrange(W, .1, 3., dt)[:len(N)]; gap = np.abs(N[:, 0] - L[:, 0]).max(); dE = N[:, 3] - N[0, 3]
    print('two calculations, 3 s: largest difference %.1e rad; energy of the bead changes by up to %.2e J, work of the wire %.2e J, they differ by %.0e J; wire force up to %.1f weights' % (gap, np.ptp(dE), np.ptp(N[:, 1]), np.abs(dE - N[:, 1]).max(), N[:, 2].max())); assert gap < 5e-3
    J['motion'] = dict(t=dt, W=W, newton=np.round(N[:, 0], 5).tolist(), eq=np.round(L[:, 0], 5).tolist(), work=(N[:, 1] * 1e3).round(6).tolist(), dE=(dE * 1e3).round(6).tolist(), N=np.round(N[:, 2], 4).tolist())
    # 2. the places of rest: many hoops, friction, start from a small angle
    u = np.r_[np.linspace(.2, .9, 6), .95, 1.05, 1.1, np.linspace(1.2, 3, 10)]; P = newton(u * WC, .05, 8., dt=4e-6, c=4.); rest = P[-1, 0]; law = np.where(u > 1, np.arccos(np.minimum(1, 1 / u ** 2)), 0)
    for a, b, l in zip(u, rest, law): print('speed %.2f of critical: rest at %6.2f deg, formula %6.2f' % (a, np.degrees(b), np.degrees(l)))
    J['rest'] = dict(u=u.round(4).tolist(), th=np.round(rest, 5).tolist(), law=np.round(law, 5).tolist())
    # 3. the time of a small oscillation about the place of rest
    q = np.r_[np.linspace(.1, .9, 9), np.linspace(1.1, 2., 10)]; eqm = np.where(q > 1, np.arccos(np.minimum(1, 1 / q ** 2)), 0); O = newton(q * WC, eqm + .01, 6.)[:, 0]; f = []
    for k in range(len(q)):
        y = O[:, k] - O[:, k].mean(); z = np.where((y[:-1] < 0) & (y[1:] >= 0))[0]; z = z + y[z] / (y[z] - y[z + 1]); f.append(2 * np.pi / (np.diff(z).mean() * dt))
    lawf = np.where(q < 1, WC * np.sqrt(np.abs(1 - q ** 2)), q * WC * np.sqrt(np.abs(1 - 1 / q ** 4))); print('small oscillations: speed, simulation, formula (rad/s)'); print(np.c_[q, f, lawf].round(3)); J['osc'] = dict(u=q.round(4).tolist(), om=np.round(f, 4).tolist())
    # 4. for the film: the hoop speeds up slowly, little friction; angle and speed
    h = 1e-3; T = 60.; s = np.array([.004, 0.]); F = []; rate = lambda t: WC * np.interp(t, [0, 6, 50, 60], [.3, .6, 1.8, 1.8])
    for i in range(round(T / h)):
        w = rate(i * h); g = lambda s: np.array([s[1], (w * w * np.cos(s[0]) - G / R) * np.sin(s[0]) - 3. * s[1] + .02]); k = g(s + h / 2 * g(s)); s = s + h * k
        if i % 40 == 0: F.append([round(w / WC, 4), round(float(s[0]), 4)])
    J['film'] = dict(dt=.04, d=F); J.update(g=G, R=R, m=m, WC=WC); json.dump(J, open(sys.argv[1], 'w'), separators=(',', ':'))
