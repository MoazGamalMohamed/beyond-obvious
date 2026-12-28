"""plasma.py OUT.json : throws of N electrons with the probability |product (z_i - z_j)^m|^2 exp(-sum |z|^2 / 2), and the same with a hole at the origin (one more factor product z_i).
Metropolis walk, many sheets side by side. Lengths in magnetic lengths. Measured by counting electrons: density, distance of pairs, and the number of electrons that the hole pushes out of a circle."""
import json
import sys
import numpy as np


def walk(N, m, hole, sheets=160, sweeps=2400, warm=500, seed=29, every=4):
    rng = np.random.default_rng(seed + 10 * m + hole); R = np.sqrt(2 * m * N); r, a = R * np.sqrt(rng.random((sheets, N))), 2 * np.pi * rng.random((sheets, N)); z = r * np.exp(1j * a); step = 1.3 * np.sqrt(m) if m > 1 else 1.4; keep = []; moved = 0; row = np.arange(sheets)
    for s in range(sweeps):
        for i in range(N):
            new = z[:, i] + step * (rng.random(sheets) - .5 + 1j * (rng.random(sheets) - .5)) * 1.6; d0, d1 = np.abs(z - z[:, [i]]), np.abs(z - new[:, None]); d0[:, i] = d1[:, i] = 1
            w = 2 * m * (np.log(d1) - np.log(d0)).sum(1) - (np.abs(new) ** 2 - np.abs(z[:, i]) ** 2) / 2 + 2 * hole * (np.log(np.abs(new)) - np.log(np.abs(z[:, i]))); go = np.log(rng.random(sheets)) < w; z[go, i] = new[go]; moved += go.mean()
        if s >= warm and s % every == 0: keep.append(z.copy())
    return np.array(keep), moved / sweeps / N


if __name__ == '__main__':
    R = {}; job = sys.argv[2] if len(sys.argv) > 2 else 'all'
    for m, hole in ((1, 0), (1, 1), (3, 0), (3, 1), (3, 2)):
        if job != 'all' and job != f'{m}{hole}': continue
        N = 50; k, acc = walk(N, m, hole); r = np.abs(k); e = np.arange(0, np.sqrt(2 * m * N) + 4, .2); inside = np.array([(r < x).sum(2).mean(0) for x in e]); c = inside.mean(1); err = inside.std(1) / np.sqrt(inside.shape[1]); rho = np.diff(c) / np.pi / np.diff(e ** 2) * 2 * np.pi
        out = dict(N=N, m=m, hole=hole, accepted=acc, edge=e.tolist(), inside=c.round(5).tolist(), err=err.round(5).tolist(), rho=rho.round(5).tolist(), picture=[[round(float(x.real), 3), round(float(x.imag), 3)] for x in k[-1][0]])
        if not hole:                                                          # pairs: one of the two within the middle of the sheet
            mid = np.sqrt(2 * m * N) - 7; b = np.arange(0, 6.6, .15); h = np.zeros(len(b) - 1); n0 = 0
            for z in k[::4]:
                for i in range(N): f = np.abs(z[:, i]) < max(mid, 2.5); d = np.abs(z[f] - z[f, i][:, None]); d[:, i] = 99; h += np.histogram(d, b)[0]; n0 += f.sum()
            out.update(gr=(h / n0 / (np.pi * np.diff(b ** 2)) * 2 * np.pi * m).round(4).tolist(), gx=((b[1:] + b[:-1]) / 2).round(3).tolist())
        R[f'{m}{hole}'] = out; print(m, hole, 'accepted', round(acc, 2), 'electrons per flux quantum near the middle', out['rho'][3:20:4])
    json.dump(R, open(sys.argv[1], 'w'))
