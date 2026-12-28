"""photon.py: photons, one at a time, through an interferometer with an unknown phase. Every photon is a random click; nothing knows the expected precision.
Three ways to spend N passes through the plate: every photon passes once; Kitaev's way, one photon for each number of passes 2^K ... 2, 1; the adaptive way of Higgins et al., Nature 450, 393 (2007), six photons for each number of passes.
After every click the probability of every phase is updated by Bayes' rule (kept as a Fourier series), and the next feedback angle is the one that makes the expected spread smallest."""
import json, sys
import numpy as np
rng = np.random.default_rng(393); grid = np.linspace(0, 2 * np.pi, 48, endpoint=False)


def run(passes, runs, vis=None, fixed=False):
    """passes: list of the numbers of passes; vis: fringe visibility for each number of passes. Returns the spread of the estimate (Holevo's standard deviation, in radians)"""
    N = sum(passes); a = np.zeros((runs, 2 * N + 1), complex); a[:, N] = 1; phi = rng.uniform(0, 2 * np.pi, runs); r = np.arange(runs); start = rng.uniform(0, 2 * np.pi, runs)
    for i, p in enumerate(passes):
        v = 1 if vis is None else vis.get(p, 1); up, dn = np.zeros_like(a), np.zeros_like(a); up[:, p:] = a[:, :-p]; dn[:, :-p] = a[:, p:]
        if fixed: al = (start + np.pi * i / len(passes)) % (2 * np.pi)
        else:                                                            # the coefficient of e^{-ip phi} measures how sharp p times the phase is known
            A, Bp, Bm = a[:, N - p, None], up[:, N - p, None], dn[:, N - p, None]; t = (np.exp(-1j * grid) * Bp + np.exp(1j * grid) * Bm) / 2
            al = grid[np.argmax(abs(A + t) + abs(A - t) + 1e-9 * rng.random((runs, len(grid))), 1)]
        click = rng.random(runs) < (1 + v * np.cos(p * phi - al)) / 2; s = np.where(click, 1, -1)[:, None]
        a = a / 2 + s * (np.exp(-1j * al)[:, None] * up + np.exp(1j * al)[:, None] * dn) / 4; a /= a[:, N, None].real
    est = np.angle(a[:, N - 1]); m = np.mean(np.cos(est - phi)); return float((1 / m ** 2 - 1) ** .5)


R = {'one': [], 'kitaev': [], 'six': []}; real = {1: .996, 2: .996, 4: .996, 8: .996, 16: .981, 32: .954}
for K in range(6):
    P = [2 ** k for k in range(K, -1, -1)]; six = [p for p in P for _ in range(6)]; N = sum(six); n = 1500 if K > 3 else 4000
    R['kitaev'].append([sum(P), run(P, 20000)]); R['six'].append([N, run(six, n), run(six, n, real)]); R['one'].append([N, run([1] * N, n, None, True)])
    print(K, R['kitaev'][-1], R['six'][-1], R['one'][-1])
json.dump(R, open(sys.argv[1], 'w'))
