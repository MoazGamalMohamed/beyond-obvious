"""angle.py OUT.json CASE : the phase that a quasihole collects on its way, multiplied together from overlaps of neighbouring states. No fraction is put in.
CASE  alone     one quasihole goes once round a circle
      around    the same path, and a second quasihole rests inside it
      outside   the same path, and the second quasihole rests outside it
      cluster   the same path, and three quasiholes rest together inside it
      half      one quasihole goes half way round the circle
      exchange  two quasiholes at opposite points of the circle, each goes half way round: they change places
The state with quasiholes at w_1, w_2, ... is prod_a prod_i (z_i - w_a) times the Laughlin function of N = 40 electrons at one third. Its square is a probability, so the electrons are moved by random numbers (Metropolis),
and the overlap of two neighbouring states is the average of their ratio. Lengths are in units of the magnetic length."""
import json
import sys
import numpy as np

N, M, R, STEPS, CHAINS = 40, 3, 5.5, 60, 1000


def sweep(z, w, rng, size):
    """every electron is offered one new place; w holds the places of the quasiholes"""
    for i in range(N):
        new = z[:, i] + size * (rng.normal(size=len(z)) + 1j * rng.normal(size=len(z))); d0, d1 = np.abs(z - z[:, i:i + 1]), np.abs(z - new[:, None]); d0[:, i] = d1[:, i] = 1
        g = 2 * M * np.log(d1 / d0).sum(1) - (np.abs(new) ** 2 - np.abs(z[:, i]) ** 2) / 2
        for a in w: g += 2 * np.log(np.abs(new - a) / np.abs(z[:, i] - a))
        ok = np.log(rng.random(len(z))) < g; z[ok, i] = new[ok]
    return z


def walk(paths, rest, seed):
    """paths: one row of places for every moving quasihole; returns the phase of every step in turns, with its error"""
    rng = np.random.default_rng(seed); z = np.sqrt(2 * M * N * rng.random((CHAINS, N))) * np.exp(2j * np.pi * rng.random((CHAINS, N))); out = []
    for _ in range(150): sweep(z, list(paths[:, 0]) + rest, rng, 1.6)
    for k in range(paths.shape[1] - 1):
        here, there = paths[:, k], paths[:, k + 1]; r = []
        for _ in range(8): sweep(z, list(here) + rest, rng, 1.6)
        for _ in range(16):
            for _ in range(2): sweep(z, list(here) + rest, rng, 1.6)
            q = np.ones(CHAINS, complex)
            for a, b in zip(here, there): q *= ((z - b) / (z - a)).prod(1)
            r.append(q)
        r = np.array(r); m = r.mean(); each = np.angle(r.mean(0) / m); out.append((np.angle(m) / (2 * np.pi), each.std() / np.sqrt(CHAINS) / (2 * np.pi)))
    return np.array(out)


if __name__ == '__main__':
    case = sys.argv[2]; t = np.linspace(0, .5 if case in ('half', 'exchange') else 1, (STEPS // 2 if case in ('half', 'exchange') else STEPS) + 1); p = R * np.exp(2j * np.pi * t)
    paths = np.array([p, -p]) if case == 'exchange' else p[None]; rest = {'around': [1.2 + .4j], 'outside': [9.5 + 0j], 'cluster': [.3j, .26 - .15j, -.26 - .15j]}.get(case, [])
    s = walk(paths, rest, 11 + len(case)); total, err = float(s[:, 0].sum()), float(np.sqrt((s[:, 1] ** 2).sum()))
    json.dump(dict(case=case, turns=total, error=err, steps=s[:, 0].round(6).tolist(), t=t.tolist(), R=R, N=N, free=R * R / (2 * M)), open(sys.argv[1], 'w')); print(case, 'turns', round(total, 4), '+-', round(err, 4), ' area / area of one electron', round(R * R / (2 * M), 4))
