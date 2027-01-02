"""double.py OUT.json : the double pendulum in two independent ways.
A. The two Euler-Lagrange equations for the angles theta_1, theta_2 (rigid rods, no tension written anywhere).
B. Newton's second law for two balls in x and y. The rods are steel springs, very stiff; the program knows no angle and no Lagrangian. It gives the tension of each rod.
C. The same as A with other coordinates: theta_1 and the angle between the rods, phi = theta_2 - theta_1, with equations made by numerical derivatives of T - U.
The comparison comes last."""
import json, sys
import numpy as np

G, l, m = 10., 1., 1.                                          # m/s^2, length of each rod (m), mass of each ball (kg)
K = 4e6                                                        # stiffness of a rod (N/m): about a steel wire of 5 mm
PAIR = (2.5, 2.0)                                              # another start, for two copies that differ by one thousandth of a radian
START, TEND = (2.0, 1.2), 8.                                   # theta_1, theta_2 at the start (rad), at rest; duration (s)


def lagrange(s):
    """accelerations of the two angles from the two Euler-Lagrange equations (board of step 4)"""
    a, b, p, q = s; c, z = np.cos(a - b), np.sin(a - b); M = np.array([[2, c], [c, 1]]); f = np.array([-z * q * q - 2 * G / l * np.sin(a), z * p * p - G / l * np.sin(b)]); return np.array([p, q, *np.linalg.solve(M, f)])


def rk4(f, s, dt): k1 = f(s); k2 = f(s + dt / 2 * k1); k3 = f(s + dt / 2 * k2); k4 = f(s + dt * k3); return s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def places(a, b): return np.array([l * np.sin(a), -l * np.cos(a), l * np.sin(a) + l * np.sin(b), -l * np.cos(a) - l * np.cos(b)])


def newton(r0, T, dt=2e-5, every=250):
    """velocity Verlet for the two balls; each rod pulls or pushes along itself with the force K (length - l)"""
    x1, y1, x2, y2 = map(float, r0); u1 = w1 = u2 = w2 = 0.; out = []; ten = []; sq = np.sqrt

    def force(x1, y1, x2, y2): d1 = (x1 * x1 + y1 * y1) ** .5; dx, dy = x2 - x1, y2 - y1; d2 = (dx * dx + dy * dy) ** .5; t1, t2 = K * (d1 - l), K * (d2 - l); a, b, c, e = t1 * x1 / d1, t1 * y1 / d1, t2 * dx / d2, t2 * dy / d2; return (c - a) / m, (e - b) / m - G, -c / m, -e / m - G, t1, t2
    # start with the small stretch that carries the balls at rest, so that the rods do not ring
    c, s = np.cos, np.sin; a, b = START; cc = c(a - b)
    M = np.array([[1, -cc], [-cc, 2]]); t = np.linalg.solve(M, [m * G * c(a), 0]); d = t / K; x1, y1 = (l + d[0]) * s(a), -(l + d[0]) * c(a); x2, y2 = x1 + (l + d[1]) * s(b), y1 - (l + d[1]) * c(b)
    f = force(x1, y1, x2, y2); h = dt / 2; acc = [f[4], f[5]]; n = round(T / dt); st = [0., 0.]
    for i in range(n + 1):
        st[0] += f[4]; st[1] += f[5]
        if i % every == 0: out.append([x1, y1, x2, y2]); ten.append([st[0] / (every if i else 1), st[1] / (every if i else 1)]); st = [0., 0.]
        u1 += h * f[0]; w1 += h * f[1]; u2 += h * f[2]; w2 += h * f[3]; x1 += dt * u1; y1 += dt * w1; x2 += dt * u2; y2 += dt * w2; f = force(x1, y1, x2, y2); u1 += h * f[0]; w1 += h * f[1]; u2 += h * f[2]; w2 += h * f[3]
    return np.array(out), np.array(ten)


def energies(q, v):
    """T - U of the pendulum from places and velocities, coordinates theta_1 and phi = theta_2 - theta_1"""
    a, b = q[0], q[0] + q[1]; p, r = v[0], v[0] + v[1]; return .5 * m * l * l * (2 * p * p + r * r + 2 * p * r * np.cos(a - b)) + m * G * l * (2 * np.cos(a) + np.cos(b))


def blind(L, s, e=1e-4):
    """accelerations for any function L(q, v) of two coordinates: the Euler-Lagrange equation with numerical derivatives"""
    q, v = s[:2], s[2:]; I = np.eye(2) * e; d = lambda F, k: (F(I[k]) - F(-I[k])) / (2 * e); M = np.array([[(L(q, v + I[i] + I[j]) - L(q, v + I[i] - I[j]) - L(q, v - I[i] + I[j]) + L(q, v - I[i] - I[j])) / (4 * e * e) for j in (0, 1)] for i in (0, 1)])
    C = np.array([sum((L(q + I[j], v + I[i]) - L(q - I[j], v + I[i]) - L(q + I[j], v - I[i]) + L(q - I[j], v - I[i])) / (4 * e * e) * v[j] for j in (0, 1)) for i in (0, 1)]); g = np.array([d(lambda x: L(q + x, v), k) for k in (0, 1)]); return np.array([*v, *np.linalg.solve(M, g - C)])


if __name__ == '__main__':
    dt = .005; n = round(TEND / dt); s = np.array([*START, 0., 0.]); A = [s]; sub = 5
    for i in range(n):
        for _ in range(sub): s = rk4(lagrange, s, dt / sub)
        A.append(s)
    A = np.array(A); P = np.array([places(a, b) for a, b in A[:, :2]]); N, ten = newton(places(*START), TEND); D = np.maximum(np.hypot(*(P - N)[:, :2].T), np.hypot(*(P - N)[:, 2:].T))
    s = np.array([START[0], START[1] - START[0], 0., 0.]); B = [s]
    for i in range(round(3 / dt)): s = rk4(lambda q: blind(energies, q), s, dt); B.append(s)
    B = np.array(B); gap = np.abs(B[:, 0] + B[:, 1] - A[:len(B), 1]).max(); E = m * l * l * (A[:, 2] ** 2 + A[:, 3] ** 2 / 2 + A[:, 2] * A[:, 3] * np.cos(A[:, 0] - A[:, 1])) - m * G * l * (2 * np.cos(A[:, 0]) + np.cos(A[:, 1]))
    for t in (1, 2, 3, 4, 5, 6, 8): print('first %d s: largest distance between the two calculations %.1e m' % (t, D[:round(t / dt) + 1].max()))
    w = m * G; print('energy drift of A: %.1e J; tension of rod 1 from %.1f to %.1f weights, rod 2 from %.1f to %.1f; other coordinates: %.1e rad; angles between %.1f %.1f and %.1f %.1f' % (np.ptp(E), ten[:, 0].min() / w, ten[:, 0].max() / w, ten[:, 1].min() / w, ten[:, 1].max() / w, gap, A[:, 0].min(), A[:, 1].min(), A[:, 0].max(), A[:, 1].max()))
    assert D[:round(5 / dt)].max() < .01 and gap < 1e-4
    C = []                                                                                 # two copies, started one thousandth of a radian apart
    for e in (0, 1e-3):
        s = np.array([PAIR[0] + e, PAIR[1], 0., 0.]); Z = [s]
        for i in range(n):
            for _ in range(sub): s = rk4(lagrange, s, dt / sub)
            Z.append(s)
        C.append(np.array(Z))
    PZ = [np.array([places(a, b) for a, b in c[:, :2]]) for c in C]; apart = np.hypot(*(PZ[0] - PZ[1])[:, 2:].T); print('copies: the lower balls are 1 cm, 10 cm, 1 m apart after', [round(float(np.argmax(apart > q) * dt), 2) for q in (.01, .1, 1.)], 's'); k = round(5 / dt); print('first 5 s: tension of rod 1 up to %.1f weights' % (ten[:k, 0].max() / w))
    r = lambda z: np.round(z, 5).tolist(); json.dump(dict(g=G, l=l, dt=dt, start=START, ang=r(A[:, :2]), copies=[r(c[:, :2]) for c in C], newton=r(N), ten=r(ten / w), dist=[float('%.3g' % q) for q in D]), open(sys.argv[1], 'w'), separators=(',', ':'))
