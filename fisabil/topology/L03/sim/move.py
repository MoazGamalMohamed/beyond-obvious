"""move.py OUT : how a skyrmion moves when it is pushed (Lecture 3). Landau, Lifshitz and Gilbert equation on a square lattice, one layer and two layers.
   dm/dt = -m x H + alpha m x dm/dt - m x (s m x p)        H = field of the neighbours: exchange J, screw D, easy axis K (it takes the place of the outer field, which the two layers could not share)
The last term is the push of a current that flows in a heavy metal below the magnet (spin-orbit torque), p = direction of the spins it brings, s = its strength.
Checked against the equation of Thiele for a rigid knot:  4 pi Q (z x V) + alpha G V = F,  G = int (d_x m)^2,  F = s int p.(m x d_x m) along x; all three numbers are taken from the resting knot, nothing is fitted.
   one layer:   V_y/V_x = -4 pi Q/(alpha G)          two opposite layers glued together: the sum of Q is 0, V_y = 0 and V_x = F/(alpha G)
Last part, mesh: two opposite knots glued together, one stretched along x, the other along y, pushed by electrons that flow along x. The sideways push is -int d_y m.(m x d_x m) summed over
both knots = 4 pi (Q_1 + Q_2) = 0 for every shape. A program replaces d_x by a difference over the mesh a; then a rest remains that falls like a^2. (This is the point of the comment
arXiv:2610.22486 on Phys. Rev. Lett. 133, 196701.)
Units: J = 1, lattice spacing 1, time in hbar S/J."""
import sys, json, time, numpy as np
from numba import njit
import os; OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/move'; _a, sys.argv = sys.argv, sys.argv[:1]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from magnet import field, charge, one, grid; sys.argv = _a


@njit(cache=True, fastmath=True)
def run(m, D, K, Jc, al, s, p, dt, steps):                               # m[layer, y, x, 3]; Heun steps
    L, N, M = m.shape[:3]; k1 = np.empty_like(m); k2 = np.empty_like(m); w = np.empty_like(m); f = 1 / (1 + al * al)
    for _ in range(steps):
        for st in range(2):
            a = m if st == 0 else w; k = k1 if st == 0 else k2
            for l in range(L):
                for y in range(N):
                    for x in range(M):
                        h0, h1, h2 = field(a[l], y, x, 1., D, 0., K); u, v, z = a[l, y, x]
                        if L == 2: o = a[1 - l, y, x]; h0 -= Jc * o[0]; h1 -= Jc * o[1]; h2 -= Jc * o[2]
                        h0 += s * (v * p[2] - z * p[1]); h1 += s * (z * p[0] - u * p[2]); h2 += s * (u * p[1] - v * p[0])
                        q0, q1, q2 = v * h2 - z * h1, z * h0 - u * h2, u * h1 - v * h0
                        k[l, y, x, 0] = -f * (q0 + al * (v * q2 - z * q1)); k[l, y, x, 1] = -f * (q1 + al * (z * q0 - u * q2)); k[l, y, x, 2] = -f * (q2 + al * (u * q1 - v * q0))
            for l in range(L):
                for y in range(N):
                    for x in range(M):
                        c = dt if st == 0 else .5 * dt; r = 0.
                        for j in range(3): t = m[l, y, x, j] + c * (k1[l, y, x, j] + (0. if st == 0 else k2[l, y, x, j])); w[l, y, x, j] = t; r += t * t
                        r = r ** -.5
                        for j in range(3): w[l, y, x, j] *= r
            if st == 1: m[:] = w


def where(m):                                                            # centre of the turned-over region on the closed sheet (angle of the first Fourier wave of 1 - m_z)
    q = 1 - m[..., 2] * np.sign(np.median(m[..., 2])); N, M = q.shape; X = np.angle((q * np.exp(2j * np.pi * np.arange(M) / M)).sum()) * M / 2 / np.pi; Y = np.angle((q * np.exp(2j * np.pi * np.arange(N) / N)[:, None]).sum()) * N / 2 / np.pi; return X, Y


def numbers(m, p):                                                       # Q, G and the push per unit strength, from the arrows themselves
    dx = (np.roll(m, -1, 1) - np.roll(m, 1, 1)) / 2; dy = (np.roll(m, -1, 0) - np.roll(m, 1, 0)) / 2; mp = np.cross(m, p); return float(charge(m).sum()), float((dx ** 2).sum() + (dy ** 2).sum()) / 2, -float((mp * dx).sum()), -float((mp * dy).sum())


def trip(m, D, K, Jc, al, s, p, T, frames, dt=.1):
    m = m.copy(); n = int(T / dt / frames); tr = []; F = []; old = where(m[0]); X = np.array([0., 0.]); L = np.array([m.shape[2], m.shape[1]], float)
    for f in range(frames + 1):
        new = where(m[0]); X = X + (np.array(new) - old + L / 2) % L - L / 2; old = new; tr.append([f * n * dt, *X]); F.append(m.astype(np.float32).copy())
        if f < frames: run(m, D, K, Jc, al, s, p, dt, n)
    return np.array(tr), np.array(F)


if __name__ == '__main__':
    t0 = time.time(); quick = 'quick' in sys.argv; pit, N, al = (20, 48, .3) if quick else (32, 80, .3); D = np.tan(2 * np.pi / pit); ka = .82; K = 2 * (np.pi * D / 4 / ka) ** 2; Jc = .2; p = np.array([1., 0., 0.]); out = {}; films = {}
    a = one(N, .16 * pit)[None]; run(a, D, K, 0., 1., 0., p, .1, 6000 if quick else 20000); b = np.concatenate([a, -a]); run(b, D, K, Jc, 1., 0., p, .1, 3000 if quick else 10000)
    Q, G, Fx, Fy = numbers(a[0], p); print('knot at rest: Q = %.4f, G = %.2f (at least 4 pi = %.2f), push per strength: along x %.3f, along y %.3f' % (Q, G, 4 * np.pi, Fx, Fy)); s = .0012 if quick else .0008; T = 1500 if quick else 6000; fr = 30 if quick else 120
    g = 4 * np.pi * Q; A = np.array([[al * G, -g], [g, al * G]]); V1 = np.linalg.solve(A, s * np.array([Fx, Fy])); Q2 = [numbers(q, p) for q in b]; V2 = s * sum(q[2] for q in Q2) / (al * sum(q[1] for q in Q2))
    for name, m, V in (('one', a, V1), ('two', b, np.array([V2, 0.]))):
        t, F = trip(m, D, K, Jc if len(m) == 2 else 0., al, s, p, T, fr); k = len(t) // 3; v = np.polyfit(t[k:, 0], t[k:, 1:], 1)[0]; films[name] = F; out[name] = dict(track=t.tolist(), v=v.tolist(), thiele=[float(x) for x in V], Q=[float(charge(q).sum()) for q in F[-1]]); print('%-4s layer(s): V = (%.5f, %.5f)   Thiele (%.5f, %.5f)   angle %.1f degrees (%.1f)   Q at the end %s' % (name, *v, *V, np.degrees(np.arctan2(v[1], v[0])), np.degrees(np.arctan2(V[1], V[0])), [round(float(x), 6) for x in out[name]['Q']]), flush=True)
    def knot(x, y, st, q):                                               # stretched by st along x and 1/st along y; q = +1: core down, turns once; the partner is its opposite -m
        x, y = x / st, y * st; r = np.hypot(x, y) + 1e-9; be = 2 * np.arctan2(np.sinh(2.5), np.sinh(r / 2)); t = np.arctan2(y, x) + np.pi / 2; return q * np.stack([np.sin(be) * np.cos(t), np.sin(be) * np.sin(t), np.cos(be)])
    rest = []
    for a_ in (1., .5, .25, .125):
        n = int(round(48 / a_)); y, x = (np.mgrid[0:n, 0:n] - n / 2 + .5) * a_; S = []
        for st, q in ((1.25, 1), (.8, -1)): f = lambda X, Y: knot(X, Y, st, q); m = f(x, y); e = 1e-4; dy = (f(x, y + e) - f(x, y - e)) / 2 / e; dx = (f(x + a_, y) - f(x - a_, y)) / 2 / a_; S.append(-float((dy * np.cross(m, dx, axis=0)).sum()) * a_ * a_ / 4 / np.pi)
        rest.append([a_, *S])
    print('mesh: sideways push of the two knots in units of 4 pi, and their sum'); [print('   a = %.3f: %+.5f %+.5f   sum %+.5f' % (r[0], r[1], r[2], r[1] + r[2])) for r in rest]; print('   power of a: %.2f (formula 2)' % (np.log((rest[1][1] + rest[1][2]) / (rest[3][1] + rest[3][2])) / np.log(4))); out['mesh'] = rest
    json.dump(out, open(OUT + '.json', 'w')); np.savez_compressed(OUT + '.npz', **films); print('%.0f s' % (time.time() - t0))
