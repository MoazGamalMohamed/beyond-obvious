"""flux.py OUT.json : dirt everywhere, so no momentum. The sheet is rolled into a cylinder, N cells round and W cells long, and a magnetic flux runs through its hole:
phi = flux / (h/e), from 0 to 1/2. At phi = 0 and at phi = 1/2 the film played backwards is allowed (phi and -phi differ by a whole quantum), so every level is a pair.
Printed: the levels of one end of the cylinder in the gap, and how many of them pass the chosen energy on the way (odd or even?)."""
import json, sys
import numpy as np
from model import *
import flow


def cylinder(h, N, W, phi, dirt):
    """cells (i along the axis 0..W-1, j round 0..N-1); the flux multiplies a step b round the cylinder by exp(-2 pi i phi b / N)."""
    n = next(iter(h.values())).shape[0]; H = np.zeros((W * N * n,) * 2, complex); at = lambda i, j: (i * N + j % N) * n
    for (a, b), x in h.items():
        y = x * np.exp(-2j * np.pi * phi * b / N)
        for i in range(max(0, -a), min(W, W - a)):
            for j in range(N): p, q = at(i + a, j + b), at(i, j); H[p:p + n, q:q + n] += y
    for i in range(W):
        for j in range(N): p = at(i, j); H[p:p + n, p:p + n] += dirt[i, j]
    return H


def run(h, N, W, U, seed, F, mu):
    n = next(iter(h.values())).shape[0]; rng = np.random.default_rng(seed); dirt = np.zeros((W, N, n, n), complex); V = turn(n // 2)
    for i in range(W):
        for j in range(N):
            x = rng.uniform(-1, 1, (n, n)) + 1j * rng.uniform(-1, 1, (n, n)); x = (x + x.conj().T) / 2; x = (x + V @ x.conj() @ V.conj().T) / 2; dirt[i, j] = U * (x * .5 + rng.uniform(-1, 1) * np.eye(n))
    dirt[W - 1] += 1.1 * np.eye(n); E = []; pairs = 0; Q = []
    for f in F:
        e, v = np.linalg.eigh(cylinder(h, N, W, f, dirt)); p = (abs(v) ** 2).reshape(W, N * n, -1).sum(1); u = p[:W // 2].sum(0); keep = (abs(e - mu) < 1.3) & (p[:4].sum(0) > .6); E.append(np.round(e[keep], 4).tolist()); Q.append(float(u[e < mu].sum()))
        if f in (0, .5): pairs = max(pairs, abs(e[::2] - e[1::2]).max())
    d = np.abs(np.diff(Q)); return dict(E=E, pairs=float(pairs), cross=int(np.rint(d).sum()), near=float(np.abs(d - np.rint(d)).max()))


if __name__ == '__main__':
    F = np.round(np.linspace(0, .5, 33), 6); out = dict(phi=F.tolist()); s = sandwich(-1.4, 1., 1.3, bia=.2, rashba=.35)
    for name, h, N, W, U, mu in (('one', s, 12, 12, .9, 0.), ('none', sandwich(1.4, 1., 1.3, bia=.2, rashba=.35), 12, 12, .9, 0.), ('two', flow.two(.28, .1), 10, 10, .6, 0.)):
        r = run(h, N, W, U, 5, F, mu); out[name] = r; print(name, 'levels of the end that pass the chosen energy from phi = 0 to 1/2:', r['cross'], ' distance inside the pairs at 0 and 1/2: %.0e' % r['pairs'], ' jump against a whole number: %.2f' % r['near'], flush=True)
    json.dump(out, open(sys.argv[1], 'w'))
