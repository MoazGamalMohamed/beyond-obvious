"""push.py OUT.json : a crystal with one full band is pushed to the right; where do its electrons go? Schroedinger's equation in time, and nothing else.

The crystal is the one of Lecture 7 (Yi et al. 2023, simplest form), square houses of side 1, two levels in every house:
  H(kx, ky) = d . sigma,   d = (-2 s sin kx, 2 s sin ky, delta / 2 + 2 t (cos kx + cos ky)),   t = bridge that keeps the level, s = bridge that changes it, delta = the knob.
At the start every seat of the lower band is taken. A force F to the right is switched on gently; it moves every electron along the ring of momenta, hbar dkx/dt = F. For every one of
the N x N seats the state follows Schroedinger's equation; its speed upwards is the mean of (1 / hbar) dH/dky. Nothing about curvature, Chern numbers or pumps is put in. Output:
  climb    mean height that the electrons have gained, against the number of turns of the wheel (F x time / (2 pi hbar)), for three knobs and three forces
  rows     where the packet of every row stands while the wheel turns (its place from the states of the row, phase of the product of overlaps): the staircase of the film
  runners  speed upwards of every single electron in one instant over F / hbar, against the Berry curvature of its place in the crystal at rest
  haste    houses for each turn against the strength of the push (over the gap)
Units: energy t, length one house, time hbar / t.
"""
import json, sys
import numpy as np

S0 = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]); TAU = 2 * np.pi
T, SO, N, FORCE, KNOBS = 1., 1., 32, .2, (4., -4., 12.)                                     # bridges, seats on a side, force (times one house, over t), three settings of the knob


def dvec(x, y, D, s=SO): return np.stack([-2 * s * np.sin(x), 2 * s * np.sin(y), D / 2 + 2 * T * (np.cos(x) + np.cos(y))], -1)
def dup(x, y, s=SO): return np.stack([0 * y, 2 * s * np.cos(y), -2 * T * np.sin(y)], -1)                 # dH / dky as an arrow
def lower(d):
    """state of the lower level: arrow opposite to d"""
    e = np.linalg.norm(d, axis=-1); a = np.stack([d[..., 2] - e, d[..., 0] + 1j * d[..., 1]], -1); b = np.stack([-(d[..., 0] - 1j * d[..., 1]), d[..., 2] + e], -1)
    u = np.where(np.abs(d[..., 2:] - e[..., None]) > e[..., None] * .3, a, b); return u / np.linalg.norm(u, axis=-1, keepdims=True)


def turn(u, d, dt):
    """one exact step exp(-i d.sigma dt)"""
    e = np.linalg.norm(d, axis=-1); c, s = np.cos(e * dt), np.sin(e * dt) / np.where(e < 1e-12, 1, e)
    a, b = u[..., 0], u[..., 1]; m = d[..., 0] - 1j * d[..., 1]; return np.stack([(c - 1j * s * d[..., 2]) * a - 1j * s * m * b, -1j * s * np.conj(m) * a + (c + 1j * s * d[..., 2]) * b], -1)


def arrow(u): a, b = u[..., 0], u[..., 1]; z = np.conj(a) * b; return np.stack([2 * z.real, 2 * z.imag, np.abs(a)**2 - np.abs(b)**2], -1)


def drive(D, F, turns, ramp=.5, n=N, keep=0, s=SO, dt=.01):
    """push the full lower band; the force grows from 0 to F during `ramp` turns; returns wheel angle, height gained, states kept
    (at `keep` + 1 equal steps of the wheel)"""
    k = (np.arange(n) + .5) * TAU / n; X, Y = np.meshgrid(k, k, indexing='ij'); u = lower(dvec(X, Y, D, s)); tr = ramp * TAU / F * 2 if ramp else 0.
    end = tr + (turns - (ramp if ramp else 0)) * TAU / F; m = int(round(end / dt)); dt = end / m; q = h = 0.; Q, H, K = [0.], [0.], []; every = max(m // 400, 1)
    if keep: K.append((0., u.copy()))
    for i in range(m):
        t = (i + .5) * dt; f = F if t >= tr else F * np.sin(np.pi * t / 2 / tr)**2; xm = q + f * dt / 2; v0 = (arrow(u) * dup(X + q, Y, s)).sum(-1).mean()
        u = turn(u, dvec(X + xm, Y, D, s), dt); q += f * dt; v1 = (arrow(u) * dup(X + q, Y, s)).sum(-1).mean(); h += (v0 + v1) / 2 * dt
        if (i + 1) % every == 0 or i == m - 1: Q.append(q / TAU); H.append(h)
        if keep and len(K) <= keep and q / TAU >= len(K) * turns / keep - 1e-9: K.append((q / TAU, u.copy()))
    return np.array(Q), np.array(H), K, (X + q, Y, u, f)


def height(u):
    """place of the packet of each row (houses, mod 1): phase of the product of overlaps round ky (Lecture 10)"""
    w = np.ones(u.shape[0], complex); n = u.shape[1]
    for j in range(n): o = (np.conj(u[:, j]) * u[:, (j + 1) % n]).sum(-1); w *= o / np.abs(o)
    return -np.angle(w) / TAU


def curvature(x, y, D, s=SO):
    d = dvec(x, y, D, s); dx = np.stack([-2 * s * np.cos(x), 0 * x, -2 * T * np.sin(x)], -1); return (d * np.cross(dx, dup(x, y, s))).sum(-1) / (2 * np.linalg.norm(d, axis=-1)**3)


def gap(D, s=SO): k = np.linspace(0, TAU, 401); X, Y = np.meshgrid(k, k); return 2 * np.linalg.norm(dvec(X, Y, D, s), axis=-1).min()


if __name__ == '__main__':
    import time; t0 = time.time(); R = dict(N=N, T=T, SO=SO, FORCE=FORCE, gap={str(D): gap(D) for D in KNOBS}, climb=[], rows={}, haste=[])
    for D in KNOBS:
        for F in ((FORCE / 2, FORCE, 2 * FORCE) if D == KNOBS[0] else (FORCE,)):
            Q, H, K, _ = drive(D, F, 2.5); a, b = np.interp([1.5, 2.5], Q, H); R['climb'].append(dict(D=D, F=F, q=Q.round(4).tolist(), h=H.round(5).tolist(), step=float(b - a))); print('knob %5.1f, force %.2f: %.5f houses in one turn of the wheel' % (D, F, b - a))
    for D in KNOBS:                                                                              # the packets of the rows while the wheel turns once
        _, H, K, _ = drive(D, FORCE, 1.25, ramp=.125, n=48, keep=125, dt=.01); P = np.array([height(u) for _, u in K]); P = np.unwrap(P, axis=0, period=1); P0 = np.unwrap(P[0], period=1); P += (P0 - P[0]).round(); R['rows'][str(D)] = dict(q=[round(float(q), 4) for q, _ in K], y=P.round(4).tolist())
        g = P[100] - P[0]; print('knob %5.1f: rows start between %.2f and %.2f; after %.3f turns every row has gained %.3f to %.3f houses' % (D, P[0].min(), P[0].max(), K[100][0], g.min(), g.max()))
    D = KNOBS[0]; Q, H, K, (X, Y, u, f) = drive(D, .04, .3, ramp=.2, n=32); v = (arrow(u) * dup(X, Y)).sum(-1) + 0.; e = -dvec(X, Y, D); band = (e / np.linalg.norm(e, axis=-1, keepdims=True) * dup(X, Y)).sum(-1); side = (v - band) / f; c = curvature(X, Y, D)
    R['runners'] = dict(side=side.round(4).ravel().tolist(), curv=c.round(4).ravel().tolist()); print('runners: speed over F / hbar against curvature, rms difference %.4f, curvature from %.3f to %.3f, mean x 2 pi: %.4f' % (np.sqrt(((side - c)**2).mean()), c.min(), c.max(), side.mean() * TAU))
    for F in (.1, .2, .4, .8, 1.2, 1.6, 2.4, 3.2, 4.8, 6.4):
        Q, H, K, _ = drive(D, F, 4.5, n=24, dt=min(.02, .02 / F)); a, b = np.interp([1.5, 4.5], Q, H); R['haste'].append([F / R['gap'][str(D)], float(b - a) / 3]); print('force / gap %.3f: %.4f houses for each turn' % tuple(R['haste'][-1]))
    json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
