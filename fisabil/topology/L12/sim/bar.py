"""bar.py OUT.json : a bar with six contacts, as in the laboratory: current from contact 1 to contact 4, voltages at the contacts 2, 3 (above) and 5, 6 (below).

A lattice of LX x LY places, hopping 1, charge -e, field out of the sheet, a landscape by dice. Every contact is a pad in which electrons leave the sheet for a wire and come back
from it without memory (Buettiker 1988); T[i, j] = chance, summed over the lanes, to go from contact j to contact i, from the Green function of the Schroedinger equation.
The currents I_i = (e^2 / h) sum_j (T[j, i] V_i - T[i, j] V_j) vanish at the four voltage contacts; that gives all voltages. Nothing about steps or lanes is put in. Output:
  stairs   Hall resistance (V2 - V6) / I and resistance along the bar (V2 - V3) / I, both in units of h / e^2, against the Fermi level: mean over BARS bars, each with its own dirt
  lane     one bar in which the dirt sends the new lane back between the contacts 2 and 3: the resistance along it against the formula 1/K - 1/N (K lanes pass out of N)
  shape    the first step in four very different sheets: clean, dirt, holes, a bite out of the wall
"""
import json, os, sys
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
import numpy as np
from multiprocessing import Pool
from scipy.sparse import csc_matrix, diags
from scipy.sparse.linalg import splu

LX, LY, PAD, WIDE, F, HILLS, REACH, SINK, BARS = 76, 32, 9, 14, .16, .12, 1.5, .9, 8                             # bar, depth and width of a voltage contact, flux through a square, hills (rms over hbar w), reach (over l), how fast a pad swallows, number of bars


def land(LX, LY, rng, l):
    kx, ky = np.fft.fftfreq(2 * LX) * 2 * np.pi, np.fft.fftfreq(2 * LY) * 2 * np.pi; v = np.fft.ifft2(np.fft.fft2(rng.normal(size=(2 * LX, 2 * LY))) * np.exp(-(kx[:, None] ** 2 + ky[None] ** 2) * (REACH * l) ** 2 / 4)).real[:LX, :LY]; v -= v.mean(); return v / v.std()


def bar(LX, LY, V, holes=()):
    """Places of the bar and of its six pads, the Hamiltonian, the sinks. Numbers of the contacts: 0 left, 1 and 2 above, 3 right, 4 and 5 below (from right to left)."""
    at = {}; pos = []; pot = []; sink = []; who = []
    def add(x, y, v, g, c):
        if (x, y) not in at: at[(x, y)] = len(pos); pos.append((x, y)); pot.append(v); sink.append(g); who.append(c)
    for x in range(LX):
        for y in range(LY):
            if not any(h(x, y) for h in holes): add(x, y, V[x, y], 0., -1)
    soft = lambda d: SINK * (d / PAD) ** 2
    for d in range(1, PAD + 1):
        for y in range(LY): add(-d, y, 0., soft(d), 0); add(LX - 1 + d, y, 0., soft(d), 3)
        for c, x0, up in ((1, LX // 4, 1), (2, LX - LX // 4, 1), (4, LX - LX // 4, 0), (5, LX // 4, 0)):
            for x in range(x0 - WIDE // 2, x0 + WIDE // 2): add(x, LY - 1 + d if up else -d, 0., soft(d), c)
    pos = np.array(pos); i, j, v = [], [], []
    for (x, y), a in at.items():
        if (x + 1, y) in at: i.append(at[(x + 1, y)]); j.append(a); v.append(-1. + 0j)
        if (x, y + 1) in at: i.append(at[(x, y + 1)]); j.append(a); v.append(-np.exp(-1j * F * x))
    n = len(pos); H = csc_matrix((v, (i, j)), shape=(n, n)); return H + H.conj().T + diags(4 + np.array(pot)), np.array(sink), np.array(who), pos


def chances(H, sink, who, E):
    p = np.nonzero(who >= 0)[0]; n = H.shape[0]; lu = splu((diags(np.full(n, E + 0j) + .5j * sink) - H).tocsc(), permc_spec='MMD_AT_PLUS_A'); B = np.zeros((n, len(p)), complex); B[p, np.arange(len(p))] = 1; G = lu.solve(B)[p]; t = sink[p][:, None] * abs(G) ** 2 * sink[p][None]
    return np.array([[t[np.ix_(who[p] == i, who[p] == j)].sum() for j in range(6)] for i in range(6)])


def meter(T):
    """Contact 1 (number 0 here) gives the current, contact 4 is earth; returns the Hall resistance and the resistance along the bar in units of h / e^2."""
    M = -T.copy(); np.fill_diagonal(M, 0); M += np.diag(T.sum(0) - np.diag(T)); k = [0, 1, 2, 4, 5]; V = np.zeros(6); V[k] = np.linalg.solve(M[np.ix_(k, k)], np.array([1., 0, 0, 0, 0])); return (V[1] - V[5]), (V[1] - V[2])


def job(a):
    LX, LY, hills, seed, kind, energies = a; l, w = F ** -.5, 2 * F; V = hills * w * land(LX, LY, np.random.default_rng(seed), l); holes = ()
    if kind == 'holes': holes = [lambda x, y, c=c: (x - c[0]) ** 2 + (y - c[1]) ** 2 < c[2] ** 2 for c in ((LX * .5, LY * .5, 5), (LX * .3, LY * .42, 3.5), (LX * .72, LY * .62, 4))]
    if kind == 'bite': holes = [lambda x, y: (x - LX * .5) ** 2 / 81 + (y - LY) ** 2 / 100 < 1, lambda x, y: abs(x - LX * .47) < 3 and y < 7]
    H, s, who, pos = bar(LX, LY, V, holes); R = [];
    for e in energies: T = chances(H, s, who, e * w); R.append((*meter(T), T.tolist()))
    return R


if __name__ == '__main__':
    import time; t0 = time.time(); E = np.linspace(.5, 3.3, 141); l, w = F ** -.5, 2 * F; out = dict(LX=LX, LY=LY, l=l, w=w, HILLS=HILLS, REACH=REACH, E=E.round(4).tolist())
    with Pool(min(4, os.cpu_count())) as p:
        A = p.map_async(job, [(LX, LY, HILLS, seed, 'dirt', [e]) for seed in range(1, BARS + 1) for e in E], chunksize=4); S = p.map_async(job, [(LX, LY, h, 2, k, [1.02]) for h, k in ((0., 'clean'), (.2, 'dirt'), (0., 'holes'), (.2, 'bite'))]); Q = p.map_async(job, [(LX, LY, .2, 2, 'dirt', [e]) for e in (1.5, 1.55, 2.5)]); A, S, Q = A.get(), S.get(), Q.get()
    M = np.array([[a[0][0], a[0][1]] for a in A], float).reshape(BARS, len(E), 2); out['BARS'] = BARS; out['RH'], out['RL'] = M.mean(0).T.tolist(); out['all'] = M.round(5).tolist(); print('%.0f s' % (time.time() - t0))
    for e, m in zip(E, M.mean(0)):
        if abs(e * 10 - round(e * 10)) < 1e-9: print('level %.2f: Hall %.5f, along %.5f (h / e^2)' % (e, *m))
    out['lane'] = [[e, float(q[0][0]), float(q[0][1]), 1 / k - 1 / (k + 1)] for e, q, k in zip((1.5, 1.55, 2.5), Q, (1, 1, 2))]; print('a lane sent back between the contacts:', ['level %.2f: Hall %.4f, along %.4f, formula %.4f' % tuple(x) for x in out['lane']])
    out['shape'] = {k: [float(s[0][0]), float(s[0][1])] for k, s in zip(('clean', 'dirt', 'holes', 'bite'), S)}; print('four sheets:', {k: '1 %+.0e, along %.0e' % (v[0] - 1, abs(v[1])) for k, v in out['shape'].items()}); print('chances from contact to contact, first step (row = to, column = from):'); [print('  ' + ' '.join('%6.3f' % v for v in q)) for q in np.array(S[1][0][2])]; json.dump(out, open(sys.argv[1], 'w'))
