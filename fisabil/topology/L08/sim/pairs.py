"""pairs.py OUT : who closes the road? A ring of carbon atoms on springs with one free electron each (Lecture 8; Peierls 1955; Su, Schrieffer, Heeger 1979).
Nothing about pairs is written in the program. The bridge between two neighbours grows when they come closer: t - alpha (u[j+1] - u[j]); a spring K wants all distances equal; the electrons fill the lowest seats, two in each.
  relax    atoms start with tiny displacements by dice and slide downhill, force = - slope of the whole energy (springs + electrons, all seats solved again at every step): do they pair, and which way?
  valleys  whole energy per atom against a shift of every second atom, from the seats of a ring of 400 atoms, against the closed formula with the elliptic integral
  log      what the electrons gain, divided by the square of the change of the bridges: grows without end while the change goes to zero; the simple lower bound of the lecture
  stiff    the best shift against the stiffness of the spring: found by search on the ring and from the formula; polyacetylene: gap, bond lengths
  full     the same with two electrons per atom: no pairs
Units: eV and angstrom."""
import sys, json, time, os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/pairs'; quick = 'quick' in sys.argv; PI = np.pi
T, ALPHA, K = 2.5, 4.1, 21.                                                    # bridge, change of the bridge per angstrom, spring: polyacetylene (Su, Schrieffer, Heeger 1980)


def energy(u, k=K, filled=.5, force=True):
    """whole energy of the ring and the force on every atom; u in angstrom along the chain; the last bridge closes the ring. filled = share of the seats that are taken"""
    n = len(u); s = np.roll(u, -1) - u; t = T - ALPHA * s; H = np.zeros((n, n)); j = np.arange(n); H[j, (j + 1) % n] = H[(j + 1) % n, j] = -t
    E, V = np.linalg.eigh(H); m = int(round(n * filled)); e = 2 * E[:m].sum() + k / 2 * (s ** 2).sum()
    if not force: return e
    bond = 2 * (V[:, :m] * np.roll(V, -1, 0)[:, :m]).sum(1); g = 2 * ALPHA * bond + k * s                                         # slope of the energy with every distance s[j]
    return e, g - np.roll(g, 1), E                                                                                       # force on atom j = + g[j] - g[j-1]


def ellipe(m):
    """complete elliptic integral E(m) by the arithmetic-geometric mean"""
    a, b, c, s, p = 1., np.sqrt(1 - m), np.sqrt(m), 0., .5
    while abs(c) > 1e-15: s += p * c * c; a, b, c = (a + b) / 2, np.sqrt(a * b), (a - b) / 2; p *= 2
    return PI / 2 / a * (1 - s)


def formula(d, k=K): z = min(abs(d) / T, 1.); return -4 * T / PI * (ellipe(1 - z * z) if z > 0 else 1.) + k * d * d / 2 / ALPHA ** 2            # energy per atom, bridges T + d and T - d


def best(f, a, b):
    """lowest point of f between a and b, golden section"""
    g = (5 ** .5 - 1) / 2; c, d = b - g * (b - a), a + g * (b - a); fc, fd = f(c), f(d)
    while b - a > 1e-7:
        if fc < fd: b, d, fd = d, c, fc; c = b - g * (b - a); fc = f(c)
        else: a, c, fc = c, d, fd; d = a + g * (b - a); fd = f(d)
    return (a + b) / 2


if __name__ == '__main__':
    t0 = time.time(); R = {}; rng = np.random.default_rng(1967); n = 40; zig = (-1.) ** np.arange(n); runs = 40 if quick else 200; steps = 260 if quick else 500; way = []; film = None
    for r in range(runs):
        u = rng.normal(size=n) * 1e-3; u -= u.mean(); P = [u.copy()]; G = []
        for _ in range(steps): e, f, E = energy(u); G.append([e / n, E[n // 2] - E[n // 2 - 1]]); u = u + .012 * f; u -= u.mean(); P.append(u.copy())
        q = u * zig; way.append([float(q.mean()), float(q.min()), float(q.max())])
        if r == 0: film = np.array(P); gap = E[n // 2] - E[n // 2 - 1]; G.append(G[-1]); along = np.array(G)                            # energy per atom and gap at every picture; the first 60 steps are the film (afterwards nothing moves)
    way = np.array(way); same = way[:, 1] * way[:, 2] > 0; up, down, wall = int((same & (way[:, 0] > 0)).sum()), int((same & (way[:, 0] < 0)).sum()), int((~same).sum()); size = abs(way[same, 0]).mean()
    R['relax'] = dict(up=up, down=down, wall=wall, size=size, gap=gap, film=np.round(film[:61], 5).tolist(), energy=np.round(along[:61, 0] - along[0, 0], 5).tolist(), gaps=np.round(along[:61, 1], 4).tolist(), kinds=[int(np.sign(w[0])) for w in way]); print('%d rings of %d atoms from dice: all pairs one way %d, the other way %d, still with walls %d; shift %.4f A, gap %.2f eV' % (runs, n, up, down, wall, size, gap))
    N = 100 if quick else 400; Z = (-1.) ** np.arange(N); U = np.linspace(-.08, .08, 33); ring = [energy(v * Z, force=False) / N for v in U]; line = [formula(2 * ALPHA * v) for v in U]
    R['valleys'] = dict(u=U.tolist(), ring=ring, formula=line); print('whole energy per atom against the shift: ring and formula differ by at most %.0e eV; depth of the valleys %.4f eV per atom' % (max(abs(np.array(ring) - line)), formula(0) - min(line)))
    D = T * 10. ** np.linspace(-6, -.3, 20 if quick else 58); q = lambda d: np.array([formula(x, 0.) for x in d]); gain = (formula(0, 0.) - q(D)) / D ** 2; low = np.log(1 + PI * T / 2 ** .5 / D) / PI / T; Nbig = 200000 if quick else 2000000; k = (np.arange(Nbig) + .5) / Nbig * PI - PI / 2; c, s = np.cos(k), np.sin(k)
    P = [d for d in T * 10. ** np.linspace(-4.5, -.5, 5 if quick else 9)]; pts = [float((2 * np.sqrt((T * c) ** 2 + (d * s) ** 2) - 2 * T * c).mean()) / d ** 2 for d in P]                         # the seats of a ring of 2 Nbig atoms, no integral
    R['log'] = dict(d=(D / T).tolist(), gain=(gain * T).tolist(), low=(low * T).tolist(), pd=[d / T for d in P], points=[p * T for p in pts]); print('gain / d^2 (unit 1/t): from %.2f at d = %.1f t to %.2f at d = %.0e t; the lower bound of the lecture holds: %s; seats of a ring agree within %.0e' % (gain[-1] * T, D[-1] / T, gain[0] * T, D[0] / T, bool((gain >= low).all()), max(abs(p - (formula(0, 0.) - formula(d, 0.)) / d ** 2) * T for p, d in zip(pts, P))))
    ks = K * np.array([.5, .7, 1., 1.4, 2.]); M = 200 if quick else 800; R['stiff'] = []; ZM = (-1.) ** np.arange(M)
    for kk in ks:
        f = best(lambda d: formula(d, kk), 1e-4, 1.5 * T); g = lambda d: energy(d / 2 / ALPHA * ZM, kk, force=False)
        j = np.arange(M // 2) * 2 * PI / M; h = lambda d: (-2 * np.sqrt((2 * T * np.cos(j - PI / 2 + PI / M)) ** 2 + (2 * d * np.sin(j - PI / 2 + PI / M)) ** 2).sum()) / M + kk * d * d / 2 / ALPHA ** 2
        a = best(lambda d: g(d) / M, f * .8, f * 1.25) if kk == K or not quick else best(h, f * .8, f * 1.25); R['stiff'].append([float(kk), f, a, float(4 * T * np.exp(-1 - PI * kk * T / 4 / ALPHA ** 2))])
    d = [q for q in R['stiff'] if q[0] == K][0]; u = d[1] / 2 / ALPHA; bond = lambda s: float(np.hypot(1.40 * np.cos(PI / 6) + s, 1.40 * np.sin(PI / 6))); R['plastic'] = dict(d=d[1], u=u, gap=4 * d[1], short=bond(-2 * u), long=bond(2 * u))                       # zigzag chain, mean bond 1.40 A, 30 degrees from the axis; two neighbours move 2 u along the axis
    print('stiffness (eV/A^2), change of the bridges (eV) from the formula, from the ring, small-change formula:', '; '.join('%.1f %.4f %.4f %.4f' % tuple(q) for q in R['stiff'])); print('polyacetylene: shift %.3f A, gap %.2f eV, bonds %.2f and %.2f A' % (u, 4 * d[1], bond(-2 * u), bond(2 * u)))
    v = np.linspace(0, .08, 9); fl = [energy(x * zig, filled=1., force=False) / n for x in v]; R['full'] = dict(u=v.tolist(), energy=fl); print('two electrons per atom: energy per atom rises from %.4f to %.4f eV, always by the energy of the springs (%.0e)' % (fl[0], fl[-1], max(abs(np.array(fl) - 2 * K * v ** 2))))
    json.dump(R, open(OUT + '.json', 'w'), default=float); print('%.0f s' % (time.time() - t0))
