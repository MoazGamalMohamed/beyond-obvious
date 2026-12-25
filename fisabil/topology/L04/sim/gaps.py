"""gaps.py OUT : how easily can two levels touch? (Lecture 4)
  chance   thousands of random energy tables (Hermitian matrices) of size n; the chance that two neighbouring levels in the middle lie closer than e. Three kinds of tables:
           complex (three knobs count), real (two), with a conserved quantity that the two levels do not share (one). Slopes on double logarithmic axes against 3, 2, 1
  knobs    a smooth random family of tables of size n: with one knob the smallest gap on the way never reaches zero; with three knobs the program looks for the places where it does,
           and counts how often the arrow of the two levels covers the ball on a small closed surface round every such place
  cross    one family with one knob, all levels, for the picture; the same family with the conserved quantity
Nothing in the program knows the number of knobs: it diagonalizes the tables and measures."""
import sys, json, time, numpy as np
from scipy.optimize import minimize
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/gaps'; quick = 'quick' in sys.argv


def table(g, n, kind, size=()):                                                        # random Hermitian tables; kind 3 complex, 2 real, 1 two blocks that do not talk to each other
    a = g.normal(size=(*size, n, n)) + (1j * g.normal(size=(*size, n, n)) if kind == 3 else 0); h = (a + np.conj(np.swapaxes(a, -1, -2))) / 2
    if kind == 1: s = np.arange(n) % 2; h = h * (s[:, None] == s[None, :])
    return h


def chance(g, n, kind, M):                                                             # gaps in the middle of the spectrum in units of their mean
    G = []
    for _ in range(M // 4000): e = np.linalg.eigvalsh(table(g, n, kind, (4000,))); G.append(e[:, n // 2] - e[:, n // 2 - 1])
    G = np.concatenate(G); return G / G.mean()


def family(g, n, knobs, kind=3): return [table(g, n, kind) for _ in range(2 * knobs)]  # H(x) = sum_i cos(x_i) A_i + sin(x_i) B_i: smooth and closed in every knob
def at(F, x): return sum(np.cos(a) * F[2 * i] + np.sin(a) * F[2 * i + 1] for i, a in enumerate(x))
def gap(F, x, j): e = np.linalg.eigvalsh(at(F, x)); return e[j + 1] - e[j]


def cover(F, x0, j, r, N=24):                                                          # on a small sphere round x0: the two levels j, j+1 span a plane; the lower one is written in the basis found at x0 -> an arrow; signed area of its triangles / 4 pi
    V = np.linalg.eigh(at(F, x0))[1][:, [j, j + 1]]; b, f = np.meshgrid(np.linspace(0, np.pi, N + 1), np.linspace(0, 2 * np.pi, 2 * N + 1), indexing='ij'); m = np.zeros((N + 1, 2 * N + 1, 3))
    for i in np.ndindex(b.shape):
        u = np.array([np.sin(b[i]) * np.cos(f[i]), np.sin(b[i]) * np.sin(f[i]), np.cos(b[i])]); w = np.linalg.eigh(at(F, x0 + r * u))[1][:, j]; c = V.conj().T @ w; c /= np.linalg.norm(c); z = np.conj(c[0]) * c[1]; m[i] = 2 * z.real, 2 * z.imag, abs(c[0]) ** 2 - abs(c[1]) ** 2
    def area(a, b, c): return 2 * np.arctan2((a * np.cross(b, c)).sum(-1), 1 + (a * b).sum(-1) + (b * c).sum(-1) + (c * a).sum(-1))
    A, B, C, D = m[:-1, :-1], m[1:, :-1], m[1:, 1:], m[:-1, 1:]; return float((area(A, B, C) + area(A, C, D)).sum() / 4 / np.pi)


if __name__ == '__main__':
    t0 = time.time(); g = np.random.default_rng(11); out = dict(chance={}); n = 8; M = 80000 if quick else 1200000
    for kind in (3, 2, 1):
        G = chance(g, n, kind, M); e = np.geomspace(.02 if kind == 1 else .04 if kind == 2 else .08, 3, 36); P = np.array([(G < x).mean() for x in e]); k = (e < .32) & (P * M > 60); s = np.polyfit(np.log(e[k]), np.log(P[k]), 1)[0]
        out['chance'][kind] = dict(e=e.tolist(), P=P.tolist(), slope=float(s)); print('%d x %d tables, kind %d: the chance of a gap below e falls like e to the power %.2f (number of knobs: %d)' % (n, n, kind, s, kind), flush=True)
    n = 6; j = 2; best = []
    for _ in range(20 if quick else 200): F = family(g, n, 1); x = np.linspace(0, 2 * np.pi, 400, endpoint=False); G = [gap(F, [a], j) for a in x]; a = x[int(np.argmin(G))]; best.append(float(minimize(lambda q: gap(F, q, j), [a], method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-12)).fun / np.mean(G)))
    out['one'] = best; print('one knob, %d families: smallest gap on the whole way, in units of the mean gap: least %.4f, median %.3f; none is zero' % (len(best), min(best), np.median(best)), flush=True)
    F = family(np.random.default_rng(3), n, 3); Z = []                                  # three knobs
    for _ in range(60 if quick else 500):
        r = minimize(lambda q: gap(F, q, j) ** 2, g.uniform(0, 2 * np.pi, 3), method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-22, maxiter=900)); q = np.mod(r.x, 2 * np.pi)
        if r.fun < 1e-14 and all(np.linalg.norm(np.angle(np.exp(1j * (q - z)))) > 1e-4 for z in Z): Z.append(q)
    Q = [cover(F, z, j, .01) for z in Z]; out['three'] = dict(x=[z.tolist() for z in Z], Q=Q); print('three knobs: %d places where the two levels touch; the arrow covers the ball there %s times; sum %.3f (closed knobs: 0)' % (len(Z), ' '.join('%+.3f' % v for v in Q), sum(Q)))
    F = family(np.random.default_rng(8), 7, 1); x = np.linspace(0, 2 * np.pi, 361); out['cross'] = dict(x=x.tolist(), E=[np.linalg.eigvalsh(at(F, [a])).tolist() for a in x]); s = np.arange(7) % 2; F1 = [f * (s[:, None] == s[None, :]) for f in F]; out['cross']['E1'] = [np.linalg.eigvalsh(at(F1, [a])).tolist() for a in x]
    out['cross']['block'] = [[np.linalg.eigvalsh(at(F1, [a])[np.ix_(s == q, s == q)]).tolist() for a in x] for q in (0, 1)]; json.dump(out, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
