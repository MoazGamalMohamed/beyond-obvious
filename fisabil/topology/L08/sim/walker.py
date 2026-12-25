"""walker.py OUT : an electron let go in the middle of a chain counts the number (Lecture 8; Cardano et al. 2017, Meier et al. 2018, Xie et al. 2019).
Schroedinger's equation (hbar = 1) on an open chain; the electron starts on one a atom, cell 0. Every atom knows the number x of its cell and its sort, a or b. The program measures C = 2 ( <x>_a - <x>_b ), it knows no number and no triangle.
  clean    C against time for three chains; its mean over a long time against t2 / t1
  article  the chain of Xie et al. (2019): four bridges in a cell, ta = tc = td = 1 kHz x 2 pi, tb changed, 24 bridges, 1 ms, start in the middle, once on each a atom of a cell; the same with a long chain and a long time
  dice     inner bridges t1 = m + W r, r by dice between -1/2 and 1/2, m = 1.1, outer bridges 1: mean over many chains, starts and times, against the product rule: mean of ln|t1| below or above zero
  film     probability on every atom against time for two chains, for the board"""
import sys, json, time, os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/walker'; quick = 'quick' in sys.argv; PI = np.pi


def walk(b, starts, times):
    """|psi|^2 [time, atom, start] on an open chain with the bridges b[0], b[1], ..."""
    n = len(b) + 1; H = np.zeros((n, n)); j = np.arange(n - 1); H[j, j + 1] = H[j + 1, j] = b; E, V = np.linalg.eigh(H); S = V[starts].T; return np.array([abs(V @ (np.exp(-1j * E * t)[:, None] * S)) ** 2 for t in times])


def displacement(cell, half, times):
    """C(time) in a chain that repeats the bridges of `cell`, with `half` bridges on either side of the start; the starts on all a atoms of a cell are added"""
    c = len(cell); n = np.arange(-half, half + 1); return sum(2 * walk(np.array(cell)[(n[:-1] + s) % c], [half], times)[..., 0] @ ((1 - 2 * ((n + s) % 2)) * ((n + s) // c)) for s in range(0, c, 2))


def meanlog(m, W):
    """mean of ln|m + W r|, r evenly between -1/2 and 1/2"""
    if W == 0: return np.log(abs(m))
    f = lambda y: y * np.log(abs(y)) - y if y else 0.; return (f(m + W / 2) - f(m - W / 2)) / W


if __name__ == '__main__':
    t0 = time.time(); R = {}; T = np.linspace(0, 40, 401); half = 120; R['clean'] = dict(time=T[::2].tolist())
    for a, b in ((1., .5), (.8, 1.), (.5, 1.)): R['clean']['%g %g' % (a, b)] = np.round(displacement((a, b), half, T)[::2], 4).tolist()
    late = np.linspace(20, 100, 100 if quick else 400); r = np.r_[np.linspace(.2, .9, 8), .95, 1.05, 1.1, np.linspace(1.2, 2.2, 6)]; big = 260; P = [[float(q), float(displacement((1 / max(1, q), q / max(1, q)), big, late).mean())] for q in (r[::4] if quick else r)]; R['mean'] = P
    print('mean displacement against t2 / t1:', ' '.join('%.2f:%.3f' % tuple(p) for p in P))
    S = np.linspace(0, 1, 201); four = lambda g: 2 * PI * np.array([1, g, 1, 1.]); G = np.linspace(0, 2, 11 if quick else 41)                # time in ms
    R['article'] = dict(time=S[::4].tolist(), short=[[float(g), float(displacement(four(g), 12, S).mean())] for g in G], curves={str(g): np.round(displacement(four(g), 12, S)[::4], 4).tolist() for g in (.45, 1.65)})
    R['article']['long'] = [[float(g), float(displacement(four(g), 260, np.linspace(3, 18, 60 if quick else 200)).mean())] for g in ((.5, 1.7) if quick else (.1, .3, .5, .7, .85, 1.15, 1.3, 1.5, 1.7, 1.9))]
    print('the chain of the article, 24 bridges, 1 ms:', ' '.join('%.2f:%.2f' % tuple(p) for p in R['article']['short'][::1 if quick else 4])); print('520 bridges, 18 ms:', ' '.join('%.2f:%.3f' % tuple(p) for p in R['article']['long']))
    rng = np.random.default_rng(2018); L = 100 if quick else 200; many = 12 if quick else 60; starts = L // 2 + 4 * np.arange(-6, 6); late = np.linspace(15, .8 * (L / 2 - 24), 10 if quick else 24); x = np.arange(2 * L) // 2; g = 1 - 2 * (np.arange(2 * L) % 2); w = 2 * g[:, None] * (x[:, None] - starts); D = []
    for W in ((0, 1, 3, 4, 6) if quick else np.r_[0, .5, 1, 1.3, np.arange(1.6, 5.7, .4), 6, 7, 8]):
        c = [float((walk(np.stack([1.1 + W * rng.uniform(-.5, .5, L), np.ones(L)], 1).ravel()[:-1], 2 * starts, late) * w).sum(1).mean()) for _ in range(many if W else 1)]; D.append([float(W), float(np.mean(c)), float(np.std(c) / len(c) ** .5), float(meanlog(1.1, W))])
    ws = np.linspace(.01, 8, 800); s = np.array([meanlog(1.1, v) for v in ws]); cross = ws[1:][np.diff(np.sign(s)) != 0]; R['dice'] = dict(points=D, cross=cross.tolist(), line=[[float(a), float(b)] for a, b in zip(ws[::8], s[::8])])
    print('dice, W: displacement +- error, mean ln|t1|:', '; '.join('%.1f %.2f+-%.2f %+.3f' % tuple(d) for d in D)); print('the two products are equal at W =', np.round(cross, 2))
    F = np.linspace(0, 12, 61); R['film'] = {'%g %g' % (a, b): np.round(walk(np.array([a, b] * 61)[:-1], [60], F)[:, 32:90, 0], 3).tolist() for a, b in ((1., .5), (.5, 1.))}                       # atoms 32 to 89, start on 60
    json.dump(R, open(OUT + '.json', 'w'), default=float); print('%.0f s' % (time.time() - t0))
