"""find.py DATADIR OUT.json : a five hidden in noise on a large page, looked for by a neuron that walks over the page with the picture of the five as its weights: how often it finds the right place, against the theory for independent places"""
import json, sys
import numpy as np
from data import load
X = load(sys.argv[1])[4]; y = load(sys.argv[1])[5]; q = np.random.default_rng(0); N, S = 128, 28; w = X[:, np.where(y == 5)[0][2]].reshape(S, S).astype(float); w -= w.mean(); L = np.sqrt((w ** 2).sum()); T = N - S + 1; M = T * T; F = np.conj(np.fft.rfft2(w, (N, N)))
def answers(page): return np.fft.irfft2(np.fft.rfft2(page) * F, (N, N))[:T, :T]
def right(rho, n=400):
    """rho = |w| / sigma; the page is the five at a place drawn by lot plus noise of spread sigma"""
    k = 0
    for _ in range(n): i, j = q.integers(0, T, 2); p = q.normal(size=(N, N)) * L / rho; p[i:i + S, j:j + S] += w; a = answers(p); u = np.unravel_index(a.argmax(), a.shape); k += abs(u[0] - i) <= 1 and abs(u[1] - j) <= 1
    return k / n
from math import erf
def theory(rho): x = np.linspace(-8, rho + 9, 6001); P = np.array([.5 * (1 + erf(v / 2 ** .5)) for v in x]); return float((np.exp(-(x - rho) ** 2 / 2) / np.sqrt(2 * np.pi) * P ** (M - 1)).sum() * (x[1] - x[0]))
R = dict(length=float(L), places=M, wall=float(np.sqrt(2 * np.log(M))), found=[[r, right(r), theory(r)] for r in (1, 2, 3, 3.5, 4, 4.5, 5, 6, 7, 8)])
rho = 8.; i, j = 71, 30; page = q.normal(size=(N, N)) * L / rho; page[i:i + S, j:j + S] += w; a = answers(page) / (L * L / rho); R['show'] = dict(sigma=float(L / rho), at=[i, j], best=[int(v) for v in np.unravel_index(a.argmax(), a.shape)], top=float(a.max()), rest=float(np.sort(a.ravel())[-200]), page=np.round(page, 2).tolist(), answers=np.round(a, 2).tolist(), w=np.round(w, 3).tolist())
far = np.ones_like(a, bool); far[max(0, i - 28):i + 28, max(0, j - 28):j + 28] = False; R['show']['far'] = float(a[far].max()); R['show']['spread'] = float(a[far].std()); print(R['length'], M, R['wall'], R['found'], {k: v for k, v in R['show'].items() if k not in ('page', 'answers', 'w')}); json.dump(R, open(sys.argv[2], 'w'))
