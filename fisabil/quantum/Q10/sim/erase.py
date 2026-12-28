"""erase.py OUT.json : what does it cost to erase one bit? A small bead in water, held by laser light in two wells: left = 0, right = 1.
Every bead is pushed by the slope of the light, by the friction of the water and by random kicks of the water (Langevin equation, no inertia). Nothing about information is written into the program.
   erase     half of the beads start on the left and half on the right; the wall between the wells is lowered, the light is tilted to the left, the wall is raised, the tilt is removed. At the end every bead is on the left.
   mix       the same up and down of the wall without the tilt: at the end half of the beads are on each side, as at the beginning.
The work on every bead is added up step by step: change of the energy of the bead because the light changes. The heat given to the water is the work minus the change of the energy of the bead.
The order of the four steps is that of Jun, Gavrilov and Bechhoefer, Phys. Rev. Lett. 113, 190601 (2014); size of the bead and distance of the wells as in Berut et al., Nature 483, 187 (2012).
Change WALL, TILT (in units of k T), TIMES (seconds), BEADS."""
import json, sys, time
import numpy as np
K, T, ETA, RADIUS, X0 = 1.380649e-23, 300., 8.5e-4, 1e-6, .45                              # J/K, K, Pa s, m; half the distance of the wells in micrometres
D = K * T / (6 * np.pi * ETA * RADIUS) * 1e12                                              # diffusion constant, micrometre^2 / s
WALL, TILT, TIMES, BEADS, DT = 12., 10., (5, 10, 20, 40, 80, 160), 4000, 1e-3




def light(t, erase):
    """share of the wall and of the tilt at the time t (0 ... 1): wall down, tilt on, wall up, tilt off"""
    s = lambda a: np.sin(np.pi / 2 * np.clip(a, 0, 1)) ** 2
    return 1 - s(4 * t) + s(4 * t - 2), erase * (s(4 * t - 1) - s(4 * t - 3))


def U(x, g, f): u = (x / X0) ** 2; return WALL * (u * u - 2 * g * u) + TILT * f * x / X0
def slope(x, g, f): return (WALL * (4 * (x / X0) ** 3 - 4 * g * x / X0) + TILT * f) / X0


def run(tau, erase, rng, keep=0):
    n = int(tau / DT); x = X0 * np.where(np.arange(BEADS) % 2 == 0, -1., 1.); start = x.copy()
    for _ in range(1000): x += -D * slope(x, 1, 0) * DT + (2 * D * DT) ** .5 * rng.standard_normal(BEADS)      # one second of rest in the wells
    W, e0, path = np.zeros(BEADS), U(x, 1, 0), []; g, f = light(0, erase)
    for i in range(1, n + 1):
        g1, f1 = light(i / n, erase); W += U(x, g1, f1) - U(x, g, f); g, f = g1, f1; x += -D * slope(x, g, f) * DT + (2 * D * DT) ** .5 * rng.standard_normal(BEADS)
        if keep and i % max(1, n // 600) == 0: path.append(np.round(x[:keep], 3).tolist())
    Q = W - (U(x, 1, 0) - e0); return {'tau': tau, 'work': float(W.mean()), 'heat': float(Q.mean()), 'error': float(Q.std() / BEADS ** .5), 'left': float((x < 0).mean()), 'below': float((Q < np.log(2)).mean())}, path, Q


if __name__ == '__main__':
    t0, rng, R = time.time(), np.random.default_rng(1), {'D': D, 'erase': [], 'mix': []}
    for tau in TIMES:
        for e, k in ((1, 'erase'), (0, 'mix')):
            r, p, q = run(tau, e, rng, 6 if tau == 20 else 0); R[k].append(r); print(k, r, flush=True)
            if p: R[k + '_paths'] = p; R[k + '_hist'] = np.histogram(q, 60, (-6, 9))[0].tolist()
    json.dump(R, open(sys.argv[1], 'w')); print('ln 2 = %.4f' % np.log(2), '%.0f s' % (time.time() - t0))
