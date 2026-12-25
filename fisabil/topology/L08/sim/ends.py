"""ends.py OUT : the one without a partner (Lecture 8, seen here, proved in Lecture 9).
  open     all energies of an open chain of 30 cells while t1 / t2 changes; how many levels lie inside the gap, and how far are they from its middle?
  place    the two states in the middle of the gap: probability on every atom, sum of both
  dice     500 open chains with bridges by dice: two levels at zero when the product of the outer bridges is larger, none when it is smaller
  odd      a ring with an odd number of carbon atoms on springs (program pairs.py): somebody finds no partner; shape of the ring and the level it leaves in the gap"""
import sys, json, time, os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pairs import T, ALPHA, K
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ends'; quick = 'quick' in sys.argv


def chain(b): n = len(b) + 1; H = np.zeros((n, n)); j = np.arange(n - 1); H[j, j + 1] = H[j + 1, j] = b; return H


def ring_energy(u):
    """an odd ring: every electron on its own seat; the last electron sits alone on the middle level"""
    n = len(u); s = np.roll(u, -1) - u; t = T - ALPHA * s; H = np.zeros((n, n)); j = np.arange(n); H[j, (j + 1) % n] = H[(j + 1) % n, j] = -t; E, V = np.linalg.eigh(H); f = np.zeros(n); f[:n // 2] = 2; f[n // 2] = 1
    g = 2 * ALPHA * ((V * np.roll(V, -1, 0)) * f).sum(1) + K * s; return (E * f).sum() + K / 2 * (s ** 2).sum(), g - np.roll(g, 1), E, V


if __name__ == '__main__':
    t0 = time.time(); R = {}; N = 30; r = np.linspace(0, 2, 41); E = [np.linalg.eigvalsh(chain(np.array([a, 1.] * N)[:-1])) for a in r]; R['open'] = dict(ratio=r.tolist(), energies=np.round(E, 4).tolist())
    inside = [int((abs(e) < .5 * abs(1 - a)).sum()) for e, a in zip(E, r)]; print('open chain of %d cells, levels deep inside the gap against t1/t2:' % N, ' '.join('%.2f:%d' % q for q in list(zip(r, inside))[::4])); print('their distance from the middle at t1/t2 = 0.50: %.0e t2' % abs(E[10]).min())
    V = np.linalg.eigh(chain(np.array([.5, 1.] * N)[:-1]))[1]; p = (V[:, N - 1:N + 1] ** 2).sum(1); R['place'] = p.tolist(); print('t1/t2 = 0.5: the two states sit on the atoms 1, 3, 5: %.3f %.3f %.3f, on 2 and 4: %.0e %.0e' % (p[0], p[2], p[4], p[1], p[3]))
    rng = np.random.default_rng(1980); many = 100 if quick else 500; M = 60; right = undecided = 0; D = []
    while len(D) < many:
        m = rng.uniform(.4, 1.6); a, b = m * rng.uniform(.4, 1.6, M), rng.uniform(.4, 1.6, M); q = float(np.log(b[:-1]).sum() - np.log(a).sum()) / M
        if abs(q) < .15: undecided += 1; continue                                                                             # the two products are too close for a chain of 60 cells
        e = np.sort(abs(np.linalg.eigvalsh(chain(np.stack([a, b], 1).ravel()[:-1])))); D.append([q, float(e[1]), float(e[2])]); right += (e[1] < 1e-3) == (q > 0)
    R['dice'] = D; print('%d open chains by dice: two levels at zero exactly when the outer product is larger: %d right; %d chains thrown again' % (many, right, undecided))
    n = 61; u = rng.normal(size=n) * 1e-3                                                                                        # equal distances, pushed by dice
    for _ in range(1500 if quick else 6000): e, f, E, V = ring_energy(u); u = u + .012 * f; u -= u.mean()
    s = np.roll(u, -1) - u; j = int(np.argmin(abs(s) + abs(np.roll(s, 1)))); order = np.roll(s, n // 2 - j) * (-1.) ** np.arange(n) / 2; mid = V[:, n // 2] ** 2
    R['odd'] = dict(shift=np.round(order, 5).tolist(), level=float(E[n // 2]), below=float(E[n // 2 - 1]), above=float(E[n // 2 + 1]), place=np.round(np.roll(mid, n // 2 - j), 5).tolist(), bonds=np.round(np.roll(s, n // 2 - j), 5).tolist())
    print('odd ring of %d atoms: greatest force left %.0e eV/A; the lonely level at %.4f eV between %.2f and %.2f eV; pairs far from the wall: shift %.4f A; its probability spreads over about %.0f atoms' % (n, abs(f).max(), E[n // 2], E[n // 2 - 1], E[n // 2 + 1], abs(order).max(), 1 / (mid ** 2).sum()))
    json.dump(R, open(OUT + '.json', 'w'), default=float); print('%.0f s' % (time.time() - t0))
