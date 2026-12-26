"""lakes.py OUT.json [SHEETS] : water in a random landscape: at which level does it cross a square sheet, and how sharp is this level?

Landscapes by dice (Gaussian, mean 0, rms 1, reach D places; hills and valleys equally likely). Two places touch if they are neighbours in the row, in the column or on one of the
two diagonals: every point where places meet belongs to three of them, as on the board of the game Hex. Tests:
  never a draw    at every level either the water crosses from left to right or the land crosses from top to bottom, never both, never neither
  half            at the middle level the water crosses half of all sheets, for every size
  sharp           the level at which the water crosses, sheet by sheet: its mean, and its spread against the size of the sheet; theory of percolation: size^(-3/4)
  walker          a walker with land on the left and water on the right goes through a Hex board and tells who has won
"""
import json, os, sys
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
import numpy as np
from multiprocessing import Pool
from scipy.ndimage import label

D, SIZES, THREE = 6, (8, 16, 32, 64, 128), np.array([[0, 1, 1], [1, 1, 1], [1, 1, 0]])                                       # reach in places, sizes of the sheets in units of the reach, who touches whom


def land(S, rng, d=D):
    """A random landscape of S x S places cut out of a larger closed one, so that its edges know nothing of each other."""
    n = S + 8 * d; k = np.fft.fftfreq(n) * 2 * np.pi; g = np.exp(-(k[:, None] ** 2 + k[None] ** 2) * d ** 2 / 4); v = np.fft.ifft2(np.fft.fft2(rng.normal(size=(n, n))) * g).real[:S, :S]; return v / np.sqrt((g ** 2).mean())


def water(v, a): m = label(v < a, THREE)[0]; return bool(np.intersect1d(m[0][m[0] > 0], m[-1][m[-1] > 0]).size)       # from the side x = 0 to the side x = S - 1
def ground(v, a): m = label(v >= a, THREE)[0]; return bool(np.intersect1d(m[:, 0][m[:, 0] > 0], m[:, -1][m[:, -1] > 0]).size)


def level(v, steps=13):
    a, b = -3., 3.
    for _ in range(steps):
        c = (a + b) / 2
        if water(v, c): b = c
        else: a = c
    return (a + b) / 2


def work(job):
    s, seed = job; v = land(s * D, np.random.default_rng((s, seed))); c = level(v); draws = [water(v, a) + ground(v, a) for a in (-.4, -.1, 0., .1, .4)]; return s, c, all(d == 1 for d in draws)


def game(n, rng):
    """A full Hex board n x n: 1 = water, 0 = land; frame: water left and right, land above and below. Returns the board, the winner by labels, the corner where the walker leaves, its path."""
    b = (rng.random((n, n)) < .5).astype(int); f = np.zeros((n + 2, n + 2), int); f[1:-1, 1:-1] = b; f[0, :] = 1; f[-1, :] = 1; f[1:-1, 0] = 0; f[1:-1, -1] = 0; f[0, -1] = 1; f[-1, 0] = 1
    # cells (i, j) with neighbours (+-1, 0), (0, +-1), (1, -1), (-1, 1); the walker stands on the border between a land cell on its left and a water cell on its right and looks at the cell ahead
    ring = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]                                                            # the six neighbours, counter-clockwise
    f[:, -1] = 0; f[0, 1:-1] = 1; f[-1, 1:-1] = 1; f[:, 0] = 0; f[0, 0] = 1; left, right, path = (0, n + 1), (0, n), [((0, n + 1), (0, n))]
    while True:
        d = (left[0] - right[0], left[1] - right[1]); k = ring.index(d); s = ring[(k - 1) % 6]; ahead = (right[0] + s[0], right[1] + s[1])
        if not (0 <= ahead[0] < n + 2 and 0 <= ahead[1] < n + 2): break
        if f[ahead]: right = ahead
        else: left = ahead
        path.append((left, right))
        if len(path) > 8 * n * n: raise RuntimeError('the walker goes round in a circle')
    m = label(b, THREE)[0]; w = bool(np.intersect1d(m[0][m[0] > 0], m[-1][m[-1] > 0]).size); return b, w, bool(right[0] == n + 1), path


if __name__ == '__main__':
    import time; t0 = time.time(); N = int(sys.argv[2]) if len(sys.argv) > 2 else 3200; jobs = [(s, k) for s in SIZES[::-1] for k in range(max(N * 16 // max(s, 16), 200))]
    with Pool(min(4, os.cpu_count())) as p: got = p.map(work, jobs, chunksize=4)
    C = {s: np.sort([g[1] for g in got if g[0] == s]) for s in SIZES}; bad = sum(not g[2] for g in got); print('%d sheets, 5 levels each: draws %d (%.0f s)' % (len(got), bad, time.time() - t0)); sd = []
    for s in SIZES: c = C[s]; sd.append(c.std(ddof=1)); print('size %3d: crossing level %+.3f +- %.3f, spread %.3f, share of sheets that the water crosses at the middle level %.3f +- %.3f' % (s, c.mean(), c.std() / len(c) ** .5, sd[-1], (c < 0).mean(), .5 / len(c) ** .5))
    a = np.polyfit(np.log(SIZES), np.log(sd), 1); print('spread ~ size^(%.3f), theory -0.75' % a[0]); rng = np.random.default_rng(12); won = [game(11, rng) for _ in range(2000)]; print('Hex, 2000 full boards: the walker names the winner on %d, water wins %d' % (sum(g[1] == g[2] for g in won), sum(g[1] for g in won)))
    json.dump(dict(D=D, sizes=SIZES, levels={str(s): C[s].round(4).tolist() for s in SIZES}, spread=[float(x) for x in sd], power=float(a[0]), draws=bad, sheets=len(got)), open(sys.argv[1], 'w'))
