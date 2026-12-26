"""cell.py OUT.json : a bacterium that feels only the change of concentration with time (three dimensions).
Measured numbers (see plan.md): speed v = 20 um/s, one turn a second on average (rate L0), a turn lasts 0.1 s and changes the direction by about 62 degrees, water shakes the direction by 0.5 sqrt(t) radians (Dr = 1/16 per s).
Rule: turning rate L = L0 (1 - q s), s = (dc/dt) / (v |grad c|) = cosine of the angle between the path and the gradient. q = 0: a cell without the sense.
flat: the same cell in water without any gradient, whose concentration rises everywhere with time (s = 1): the trick of Macnab and Koshland, 1972.
Theory for the drift up the gradient for small q (derivation in the notes): v q/3 (1-a) L0 / ((1-a) L0 + 2 Dr) times the share of time spent swimming, a = cos 62."""
import json, math, sys
import numpy as np

V, L0, TT, B, DR, dt = 20., 1., .1, math.radians(62), 1 / 16, .01


def turn(U, ang, r):
    a = r.standard_normal(U.shape); a -= (a * U).sum(1)[:, None] * U; a /= np.linalg.norm(a, axis=1)[:, None]; ang = np.asarray(ang).reshape(-1, 1)
    return np.cos(ang) * U + np.sin(ang) * a


def swim(q, N, T, seed, flat=None, keep=0):
    r = np.random.default_rng(seed); U = r.standard_normal((N, 3)); U /= np.linalg.norm(U, axis=1)[:, None]; X = np.zeros((N, 3)); wait = np.zeros(N); P, turns, swimtime = [], 0, 0.
    for k in range(int(T / dt)):
        go = wait <= 0; s = U[:, 0] if flat is None else np.full(N, flat); swimtime += go.sum() * dt
        X[go] += V * dt * U[go]; U = np.where(go[:, None], turn(U, np.sqrt(4 * DR * dt) * np.abs(r.standard_normal(N)) * 1., r), U); t = go & (r.random(N) < L0 * (1 - q * s) * dt); turns += int(t.sum())
        if t.any(): U[t] = turn(U[t], np.full(t.sum(), B), r); wait[t] = r.exponential(TT, t.sum())
        wait[~t] -= dt
        if keep and k % 10 == 0: P.append(X[:keep].copy())
    return X, np.array(P), turns / swimtime, swimtime / (N * T)


def theory(q, share): a = math.cos(B); return V * q / 3 * (1 - a) * L0 / ((1 - a) * L0 + 2 * DR) * share


if __name__ == '__main__':
    R = {'drift': []}; T, N = 60., 4000
    for q in (0, .1, .2, .3, .4, .5, .6, .8, 1.): X, _, rate, share = swim(q, N, T, int(100 * q) + 1); R['drift'].append([q, float(X[:, 0].mean() / T), float(X[:, 0].std() / T / math.sqrt(N)), theory(q, share), rate]); print([round(x, 3) for x in R['drift'][-1]], flush=True)
    for name, q, flat, seed in (('sense', .8, None, 7), ('none', 0, None, 7), ('trick', .8, 1., 9), ('trick_down', .8, -1., 9)):
        X, P, rate, share = swim(q, 400, T, seed, flat, keep=40); R[name] = dict(up=float((X[:, 0] > 0).mean()), mean=X.mean(0).round(1).tolist(), rate=rate, ends=X[:, :2].round(0).astype(int).tolist(), tracks=np.round(P, 1).transpose(1, 0, 2).tolist()); print(name, R[name]['up'], R[name]['mean'], round(rate, 2))
    json.dump(R, open(sys.argv[1], 'w'))
