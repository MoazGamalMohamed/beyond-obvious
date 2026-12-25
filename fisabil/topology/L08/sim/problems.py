"""problems.py OUT : the answers of the six problems of Lecture 8, each worked out by the computer without the formula of the solution.
  odd      1000 open rows of 21 atoms, bridges by dice: the level nearest to zero, its share on the second atoms, the ratio of neighbours, the side on which it sits
  four     bridges 5, 3, 1, 2: number from the states, smallest gap, and the first bridge at which the number changes, found by halving
  atoms    different atoms, inner bridge zero: phase of the ring of momentum from overlaps against m; one turn round the well: the phases of neighbouring points are added up
  thin     thin bridges between atoms of the same kind, on both kinds or only on the first atoms: states, energies, phase
  third    a third bridge that jumps over a house: number from the states on a net of bridges, and the counter of the walker
  plastic  polyacetylene and a spring twice as stiff: gap; and with warm electrons: the temperature at which the ring of atoms goes back to equal distances (atoms stand still, only the electrons are warm)"""
import sys, json, time, os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from pairs import T, ALPHA, K, energy, best
from number import ring, winding, loop_phase
from walker import displacement
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/problems'; quick = 'quick' in sys.argv; PI = np.pi


def two(h, m, both=0., first=0.):
    """tables of a cell of two atoms for a list of momenta; h = arrow of the bridges, m = half the difference of the atoms, both / first = energies that thin bridges give to both atoms / to the first atom"""
    H = np.zeros(np.shape(h) + (2, 2), complex); H[..., 0, 1] = -np.conj(h); H[..., 1, 0] = -h; H[..., 0, 0] = m + both + first; H[..., 1, 1] = -m + both; return H


if __name__ == '__main__':
    t0 = time.time(); R = {}; rng = np.random.default_rng(1961)
    n = 21; many = 100 if quick else 1000; z = []; second = []; ratio = []; side = 0
    for _ in range(many):
        b = rng.uniform(.3, 1.7, n - 1); H = np.zeros((n, n)); j = np.arange(n - 1); H[j, j + 1] = H[j + 1, j] = -b; E, V = np.linalg.eigh(H); i = int(abs(E).argmin()); v = V[:, i]; z.append(abs(E[i])); second.append((v[1::2] ** 2).sum()); a = v[0::2]
        ratio.append(max(abs(a[1:] * b[1::2] + a[:-1] * b[0::2]))); side += (abs(a[0]) > abs(a[-1])) == (np.prod(b[1::2]) > np.prod(b[0::2]))
    R['odd'] = dict(rows=many, level=max(z), second=max(second), ratio=max(ratio), side=side); print('odd rows: %d of %d have a level at zero (largest distance %.0e), share on second atoms at most %.0e, t1 a + t2 a\' = 0 within %.0e, stronger on the first atom exactly when the product of the outer bridges is larger: %d' % (sum(x < 1e-9 for x in z), many, max(z), max(second), max(ratio), side))
    k = 2 * PI * np.arange(20000) / 20000; f = lambda x: winding([x, 1.], [3., 2.]); w, g = f(5.); E = np.linalg.eigvalsh(ring([5., 1.], [3., 2.], k)); lo, hi = 5., 8.
    for _ in range(40): mid = (lo + hi) / 2; lo, hi = (mid, hi) if round(f(mid)[0]) == 1 else (lo, mid)
    R['four'] = dict(w=w, gap=float((E[:, 2] - E[:, 1]).min()), at=float(k[(E[:, 2] - E[:, 1]).argmin()]), change=lo); print('bridges 5, 3, 1, 2: number %.6f, smallest gap %.4f at k = %.3f; the number changes when the first bridge reaches %.4f' % (w, R['four']['gap'], R['four']['at'], lo))
    q = 2 * PI * np.arange(600) / 600; M = np.linspace(0, 3, 13); P = [loop_phase(two(np.exp(1j * q), m)) / PI for m in M]; R['atoms'] = dict(m=M.tolist(), phase=P); s = 2 * PI * np.arange(241) / 240; way = [loop_phase(two(1 + .5 * np.cos(x) + (1 - .5 * np.cos(x)) * np.exp(1j * q), .5 * np.sin(x))) for x in s]
    turn = float(np.angle(np.exp(1j * np.diff(way))).sum() / 2 / PI); gap = min(float(2 * np.sqrt(abs(1 + .5 * np.cos(x) + (1 - .5 * np.cos(x)) * np.exp(1j * q)) ** 2 + (.5 * np.sin(x)) ** 2).min()) for x in s); R['atoms'].update(turn=turn, gap=gap)
    print('different atoms, t1 = 0, t2 = 1: phase in units of pi for m = 0, 0.5, 1, 2:', ' '.join('%.3f' % P[i] for i in (0, 2, 4, 8)), '; once round the well (t1 - t2 = cos s, m = sin(s)/2): %.4f turns, smallest gap %.2f' % (turn, gap))
    h = lambda a, b: a + b * np.exp(1j * q); s = .15; A = two(h(1, .5), 0., both=-2 * s * np.cos(q)), two(h(.5, 1), 0., both=-2 * s * np.cos(q)), two(h(1, .5), 0., first=-2 * s * np.cos(q)), two(h(.5, 1), 0., first=-2 * s * np.cos(q)); ph = [abs(loop_phase(x)) / PI for x in A]; V0, V1 = np.linalg.eigh(two(h(.5, 1), 0.))[1], np.linalg.eigh(A[1])[1]; same = float(abs(abs((V0.conj() * V1).sum(-2)) - 1).max()); E = np.linalg.eigvalsh(A[1])
    R['thin'] = dict(phase=ph, same=same, mirror=float(abs(E[:, 0] + E[:, 1]).max())); print('thin bridges 0.15: on both kinds the states stay the same within %.0e, phases (pi) %.6f and %.6f, the energies are no longer mirror images (sum up to %.2f); only on the first atoms: phases %.4f and %.4f' % (same, ph[0], ph[1], R['thin']['mirror'], ph[2], ph[3]))
    turns = lambda t: float(np.angle(np.roll(u := (lambda V: V[:, 1, 0] / V[:, 0, 0])(np.linalg.eigh(two(t[0] + t[1] * np.exp(1j * k[::50]) + t[2] * np.exp(2j * k[::50]), 0.))[1]), -1) / u).sum() / 2 / PI); G = np.linspace(.05, 2.95, 13 if quick else 30); H3 = np.linspace(.03, 2.93, len(G)); rule = lambda a, b: 1 if a > 1 + b else 2 if b > 1 else 0; ok = sum(round(turns((1., a, b))) == rule(a, b) for a in G for b in H3)
    def chain3(t, half, times):                                                                                                # open row, start on a first atom in the middle; bridges inside, to the next house, over one house
        n = 2 * half + 1; H = np.zeros((2 * n, 2 * n))
        for d, x in enumerate(t): j = np.arange(n - d); H[2 * j + 1, 2 * (j + d)] = H[2 * (j + d), 2 * j + 1] = -x                  # second atom of house j with the first atom of house j + d
        E, V = np.linalg.eigh(H); x = np.arange(2 * n) // 2 - half; g = 1 - 2 * (np.arange(2 * n) % 2); return [2 * float((abs(V @ (np.exp(-1j * E * u) * V[2 * half])) ** 2 * x * g).sum()) for u in times]
    c = float(np.mean(chain3((.5, .5, 2.), 60 if quick else 150, np.linspace(6, 24, 60)))); R['third'] = dict(w=turns((.5, .5, 2.)), counter=c, net=len(G) ** 2, right=ok); print('third bridge: number for 0.5, 0.5, 2 is %.4f, the counter of the walker %.3f; net of %d rows with t1 = 1: rule of the solution right in %d' % (R['third']['w'], c, len(G) ** 2, ok))
    n = 240 if quick else 480; zig = (-1.) ** np.arange(n); d = [best(lambda d: energy(d / 2 / ALPHA * zig, kk, force=False) / n, *lim) for kk, lim in ((K, (.2, .5)), (2 * K, (.005, .1)))]; R['plastic'] = dict(gap=[4 * x for x in d])
    N = 4000; a = (np.arange(N) + .5) / N * PI - PI / 2                                                                               # one of the two sisters for every angle
    def free(x, kT): e = 2 * np.sqrt((T * np.cos(a)) ** 2 + (x * np.sin(a)) ** 2); return float(-2 * kT * np.logaddexp(e / 2 / kT, -e / 2 / kT).mean() + K * x * x / 2 / ALPHA ** 2)      # both sisters, both spins, middle of the levels = zero; per atom
    size = lambda kT: best(lambda x: free(x, kT), 1e-6, .6); lo, hi = .02, 2.
    for _ in range(40): mid = (lo + hi) / 2; lo, hi = (mid, hi) if size(mid) > 1e-3 else (lo, mid)
    kB = 8.617333e-5; R['plastic'].update(melt=lo / kB, ratio=4 * d[0] / lo); print('polyacetylene: gap %.2f eV; with a spring twice as stiff %.3f eV; the pairs melt at %.0f K (warm electrons only), gap / (k_B T) = %.2f' % (4 * d[0], 4 * d[1], lo / kB, 4 * d[0] / lo))
    json.dump(R, open(OUT + '.json', 'w'), default=float); print('%.0f s' % (time.time() - t0))
