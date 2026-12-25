"""cat.py OUT : a cat that nobody turns, and it turns (Lecture 6; Marey 1894, Kane and Scher 1969).
The cat is two rings of six equal masses, the front half and the back half, one behind the other on the x axis. Its muscles are springs between all pairs of masses; their rest lengths change with time so that
   the two halves twist against each other by the angle psi,   the ring of the front has the radius R_F and the ring of the back the radius R_B (legs drawn in: 1, stretched out: sqrt 3).
Every force acts along the line between two masses and has its opposite: Newton's equation then keeps the angular momentum at zero, and the program knows nothing else about turning.
  righting  legs of the front in, legs of the back out; twist by pi; change the legs; twist back; change the legs again: two such loops. Measured: the angles alpha_F, alpha_B of the two halves
  speed     the same loop three times as slowly, and once along the same way back (legs do not change)
  random    loops of any shape: the angle after the loop against the area it encloses in the plane (psi, f), f = I_B/(I_F + I_B) taken from the positions of the masses"""
import sys, json, time, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/cat'; quick = 'quick' in sys.argv
N, H = 6, 1.6; PHI = 2 * np.pi * np.arange(N) / N; IN, EX = 1., 3 ** .5; K, C, DT = 4000., 12., 1 / 2500
S = lambda u: np.clip(u, 0, 1) ** 3 * (10 - 15 * np.clip(u, 0, 1) + 6 * np.clip(u, 0, 1) ** 2)


def body(psi, a, b, alpha=0.): P = lambda R, x, g: np.c_[np.full(N, x), R * np.cos(PHI + g), R * np.sin(PHI + g)]; return np.r_[P(a, H / 2, alpha + psi), P(b, -H / 2, alpha)]


def righting(u, top=np.pi): u = u % 1. if u < 1 else u - np.floor(u); q = 4 * u; tw = top * (S(q) - S(q - 2)); g = S(q - 1) - S(q - 3); return tw, IN + (EX - IN) * g, EX - (EX - IN) * g


def run(shape, T, loops=1, frames=0):
    r = body(*shape(0.)); v = np.zeros_like(r); n = int(round(T * loops / DT)); every = max(1, n // frames) if frames else 0; ref = np.exp(1j * np.r_[PHI, PHI]); rec, film = [], []; iu = np.triu_indices(2 * N, 1)

    def force(r, v, t):
        a, b, c = shape(t / T); q = body(a, b, c); L = np.sqrt(((q[iu[0]] - q[iu[1]]) ** 2).sum(1)); d = r[iu[0]] - r[iu[1]]; l = np.sqrt((d * d).sum(1)); w = ((v[iu[0]] - v[iu[1]]) * d).sum(1) / l; f = (-(K * (l - L) + C * w) / l)[:, None] * d; F = np.zeros_like(r)
        for k in range(3): F[:, k] = np.bincount(iu[0], f[:, k], 2 * N) - np.bincount(iu[1], f[:, k], 2 * N)
        return F
    F = force(r, v, 0.); spin = 0.
    for i in range(n + 1):
        if i % 10 == 0 or i == n: z = r[:, 1] + 1j * r[:, 2]; rec.append((np.angle((z[:N] / ref[:N]).sum()), np.angle((z[N:] / ref[N:]).sum()), (abs(z[:N]) ** 2).sum(), (abs(z[N:]) ** 2).sum())); spin = max(spin, abs((r[:, 1] * v[:, 2] - r[:, 2] * v[:, 1]).sum()))
        if frames and i % every == 0: film.append(np.round(r, 4).ravel().tolist())
        if i == n: break
        v += DT / 2 * F; r += DT * v; F = force(r, v + DT / 2 * F, (i + 1) * DT); v += DT / 2 * F
    A = np.array(rec); aF, aB = np.unwrap(A[:, 0]), np.unwrap(A[:, 1]); aF -= aB[0]; aB = aB - aB[0]; return dict(aF=aF, aB=aB, psi=aF - aB, f=A[:, 3] / (A[:, 2] + A[:, 3]), IF=A[:, 2], IB=A[:, 3], spin=spin, film=film)


area = lambda q: float((np.diff(q['psi']) * (q['f'][1:] + q['f'][:-1]) / 2).sum())


def random_loop(rng):
    a, b = rng.normal(size=(3, 3)), rng.normal(size=(3, 3)); k = np.arange(1, 4)

    def w(j, u): return float(((a[j] * np.sin(2 * np.pi * k * u) + b[j] * (1 - np.cos(2 * np.pi * k * u))) / k ** 1.5).sum())
    m = [max(abs(w(j, u)) for u in np.linspace(0, 1, 101)) for j in range(3)]; s = lambda u: 10 * u ** 3 - 15 * u ** 4 + 6 * u ** 5                       # the loop begins and ends gently
    return lambda u: (1.9 * w(0, s(u)) / m[0], (IN + EX) / 2 + (EX - IN) / 2 * w(1, s(u)) / m[1], (IN + EX) / 2 + (EX - IN) / 2 * w(2, s(u)) / m[2])


if __name__ == '__main__':
    t0 = time.time(); R = {}; d = 180 / np.pi
    q = run(righting, 2., 2, 240); R['right'] = dict(t=np.linspace(0, 2, len(q['aF']))[::4].tolist(), **{k: np.round(q[k][::4], 5).tolist() for k in ('aF', 'aB', 'psi', 'f')}, film=q['film'], end=q['aB'][-1], area=area(q), spin=q['spin'])
    print('two loops of the legs and the twist: both halves turned by %.2f and %.2f degrees; area in the plane (psi, f): %.2f degrees; largest angular momentum on the way %.0e' % (q['aF'][-1] * d, q['aB'][-1] * d, area(q) * d, q['spin']))
    one = run(righting, 2.); slow = run(righting, 6.); back = run(lambda u: (righting(u)[0], IN, EX), 2.); R['speed'] = [one['aB'][-1], slow['aB'][-1], back['aB'][-1]]
    print('one loop %.2f degrees, three times as slow %.2f degrees, the same way back %.3f degrees' % tuple(x * d for x in R['speed'])); rng = np.random.default_rng(6); R['random'] = []
    for i in range(6 if quick else 30): q = run(random_loop(rng), 3.); R['random'].append([q['aB'][-1], area(q)]); (i == 0) and R.update(shape=[np.round(q['psi'][::8], 4).tolist(), np.round(q['f'][::8], 4).tolist()])
    A = np.array(R['random']) * d; print('%d random loops: angle against area, largest difference %.3f degrees (angles from %.0f to %.0f degrees)' % (len(A), np.abs(A[:, 0] - A[:, 1]).max(), A[:, 0].min(), A[:, 0].max())); json.dump(R, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
