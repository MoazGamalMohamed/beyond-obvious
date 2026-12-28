"""telegraph.py OUT.json : a loop with two paths, and quasiholes that enter and leave the island inside it at random moments. Every quasihole inside shifts the phase by one third of a turn.
First: the current at a fixed gate, against time. Then the gate is moved slowly, and the phase shifts are found again from the record alone: three waves with free phases are fitted, as in the experiment of 2025.
The same is done with one fifth of a turn (the state at one fifth)."""
import json
import sys
import numpy as np


def record(shift, steps, rng, gate, rate=.012, mean=5):
    """n(t): one enters or leaves with probability rate per step; more of them leave when there are many"""
    n = mean; N = np.empty(steps, int)
    for k in range(steps):
        r = rng.random(); up = rate * mean / (mean + n); n += (r < up) - (up <= r < rate and n > 0); N[k] = n
    return N, .5 + .4 * np.cos(2 * np.pi * (gate + shift * N)) + .02 * rng.normal(size=steps)


def levels(g):
    """how many separate heaps the record falls into"""
    h, e = np.histogram(g, 100, (0, 1)); on = h > .004 * len(g); s = np.where(on & ~np.concatenate([[False], on[:-1]]))[0]; return len(s), h.tolist()


def waves(gate, g, m, rng):
    """m waves of the same size with free phases: every moment belongs to the nearest wave; phases are improved until they rest; best of many random starts"""
    best = (np.inf, None)
    for _ in range(80):
        p = rng.random(m)
        for _ in range(60):
            d = np.abs(g[:, None] - .5 - .4 * np.cos(2 * np.pi * (gate[:, None] + p))); w = d.argmin(1)
            for a in range(m):
                s = w == a
                if s.sum() > 5: t = np.linspace(-.02, .02, 21); p[a] += t[np.argmin([((g[s] - .5 - .4 * np.cos(2 * np.pi * (gate[s] + p[a] + x))) ** 2).sum() for x in t])]
        c = float((d.min(1) ** 2).mean())
        if c < best[0]: best = c, np.sort((p - p[0]) % 1)
    return best[1].tolist(), best[0]


if __name__ == '__main__':
    R = {}
    for name, m in (('third', 3), ('fifth', 5)):
        rng = np.random.default_rng(8); shift = 1 / m; n, g = record(shift, 6000, rng, .05); k, h = levels(g); gate = np.linspace(0, 2, 3000); n2, g2 = record(shift, 3000, rng, gate, .05); p, c = waves(gate, g2, m, rng)
        R[name] = dict(n=n[::5].tolist(), g=g[::5].round(4).tolist(), levels=k, hist=h, gate=gate[::3].round(4).tolist(), g2=g2[::3].round(4).tolist(), n2=n2[::3].tolist(), phases=p, miss=c ** .5); print(name, 'quasiholes inside from', n.min(), 'to', n.max(), ' levels of the current', k, ' phases found (turns)', np.round(p, 3), 'left over', round(c ** .5, 3))
    json.dump(R, open(sys.argv[1], 'w'))
