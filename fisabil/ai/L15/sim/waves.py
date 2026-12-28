"""waves.py OUT.json : what a layer that respects translation does to each wave, measured on a ring of 24 points
   diff, mean : put the wave cos(k j) in, walk with the weights (-1, 1) or (1/2, 1/2), and divide the amplitude that comes out by the amplitude that goes in
   chain      : 24 atoms on the ring, a spring between neighbours (stiffness K = 1, mass m = 1). Newton's equation is integrated from the wave cos(k j) at rest, and the frequency is read from the times of its zeros"""
import json, sys
import numpy as np
n = 24; j = np.arange(n); K = 2 * np.pi * np.arange(n // 2 + 1) / n
walk = lambda w, x: sum(w[d] * np.roll(x, -d) for d in range(len(w)))                       # s_i = sum of w_d x_(i + d) on the ring
def height(x, k): return float(np.hypot(*[(x @ f(k * j)) for f in (np.cos, np.sin)]) * (1 if min(abs(k), abs(k - np.pi)) < 1e-9 else 2) / n)   # height of the wave k inside x
def frequency(k, dt=.002, turns=6):
    if k < 1e-9: return 0.                                                                   # the ring moved as a whole: no spring is stretched
    u, v = np.cos(k * j), np.zeros(n); f = lambda u: np.roll(u, 1) + np.roll(u, -1) - 2 * u; a = f(u); t, last, Z = 0., u[0], []
    while len(Z) < 2 * turns + 1:
        v += dt / 2 * a; u = u + dt * v; a = f(u); v += dt / 2 * a; t += dt
        if last * u[0] < 0: Z.append(t - dt * u[0] / (u[0] - last))
        last = u[0]
    return float(2 * np.pi * turns / (Z[-1] - Z[0]))
R = dict(n=n, k=K.tolist(), diff=[height(walk([-1, 1], np.cos(k * j)), k) for k in K], mean=[height(walk([.5, .5], np.cos(k * j)), k) for k in K], chain=[frequency(k) for k in K])
R['worst'] = [float(np.abs(np.array(R[a]) - b).max()) for a, b in (('diff', 2 * np.sin(K / 2)), ('mean', np.cos(K / 2)), ('chain', 2 * np.sin(K / 2)))]
print('largest distance from the formulas: difference %.1e, mean %.1e, chain %.1e' % tuple(R['worst'])); json.dump(R, open(sys.argv[1], 'w'))
