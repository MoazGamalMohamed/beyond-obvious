"""dust.py OUT.json [CHIPS] : how much dirt? The Hall conductance against the number of electrons for sheets with less and with more dirt, at the same temperature.

Square sheets of S x S places closed into a torus, NF flux quanta through each, dirt on every place (by dice, smoothed over neighbours, strength W = rms in units of hbar w).
For the N lowest states the Hall conductance in units of e^2 / h is the Chern number over the two twists of the boundary (link method of Fukui, Hatsugai and Suzuki, 2005).
At the temperature KT (in units of hbar w) every state is filled with the chance of Fermi and Dirac. Without dirt all states of a step have one energy and the conductance is the
straight line of Hall. Output for every W: nu = electrons per seat, s = conductance (mean over the sheets), idle = share of states of the first step that carry nothing,
spread = how far the energies of the first step lie apart (rms, in units of hbar w).
"""
import json, os, sys
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
import numpy as np
from multiprocessing import Pool
from scipy.linalg import eigh

S, NF, G, NB, KT, DIRT = 20, 10, 8, 34, .02, (.01, .03, .1, .3, .6, 1.2, 2.)
X, Y = [a.ravel() for a in np.meshgrid(np.arange(S), np.arange(S), indexing='ij')]; F = 2 * np.pi * NF / S ** 2; HW = 2 * F


def sheet(U, tx, ty):
    n = S * S; H = np.zeros((n, n), complex); i = X * S + Y; H[X * S + (Y + 1) % S, i] -= np.exp(-1j * F * X) * np.where(Y == S - 1, np.exp(1j * ty), 1); H[((X + 1) % S) * S + Y, i] -= np.where(X == S - 1, np.exp(1j * F * S * Y + 1j * tx), 1); H += H.conj().T; H[i, i] = U.ravel() + 4; return H


def chip(job):
    W, seed = job; r = np.random.default_rng(seed); u = r.normal(size=(S, S)); u = u + .6 * sum(np.roll(u, s, a) for s in (1, -1) for a in (0, 1)); u -= u.mean(); u *= W * HW / u.std(); T = 2 * np.pi * np.arange(G) / G; V = {}; E = []
    for a in range(G):
        for b in range(G): e, V[a, b] = eigh(sheet(u, T[a], T[b]), subset_by_index=[0, NB - 1], driver='evr'); E.append(e / HW)
    def link(p, q):
        m = V[p].conj().T @ V[q]; d = np.array([np.linalg.det(m[:k, :k]) for k in range(1, NB + 1)]); return d / abs(d)
    ux = {(a, b): link((a, b), ((a + 1) % G, b)) for a in range(G) for b in range(G)}; uy = {(a, b): link((a, b), (a, (b + 1) % G)) for a in range(G) for b in range(G)}
    c = -sum(np.angle(ux[a, b] * uy[(a + 1) % G, b] / ux[a, (b + 1) % G] / uy[a, b]) for a in range(G) for b in range(G)) / (2 * np.pi); return c, np.array(E).mean(0)


def warm(C, E, nu):
    """Conductance and number of electrons at the temperature KT, for one sheet."""
    c = np.diff(np.concatenate([[0], C])); mu = np.linspace(E[0] - .3, E[-1] - 6 * KT, 1500); f = 1 / (1 + np.exp(np.clip((E[None] - mu[:, None]) / KT, -60, 60))); return np.interp(nu, f.sum(1) / NF, f @ c)


if __name__ == '__main__':
    import time; t0 = time.time(); n = int(sys.argv[2]) if len(sys.argv) > 2 else 64; nu = np.linspace(.05, 2.6, 103); out = dict(S=S, NF=NF, KT=KT, chips=n, dirt=DIRT, nu=nu.round(4).tolist(), s=[], err=[], idle=[], width=[], spread=[])
    with Pool(min(4, os.cpu_count())) as p: R = p.map(chip, [(W, k) for W in DIRT for k in range(n)], chunksize=2)
    for q, W in enumerate(DIRT):
        A = R[q * n:(q + 1) * n]; C = np.array([a[0] for a in A]); assert abs(C - C.round()).max() < 1e-6; C = C.round(); s = np.array([warm(c, a[1], nu) for c, a in zip(C, A)]); m = s.mean(0); idle = float((np.diff(np.concatenate([np.zeros((n, 1)), C], 1), axis=1)[:, :NF] == 0).mean())
        flat = abs(m - 1) < .1; out['s'].append(m.round(4).tolist()); out['spread'].append(float(np.array([a[1] for a in A])[:, :NF].std())); out['err'].append((s.std(0) / n ** .5).round(4).tolist()); out['idle'].append(idle); out['width'].append(float(flat.mean() * (nu[-1] - nu[0])))
        print('dirt %.2f, first step %.3f wide: conductance at nu = .5, .75, 1, 1.25, 1.5, 2: %s; idle states %.2f; first step within a tenth over %.2f in nu' % (W, out['spread'][-1], ' '.join('%.2f' % np.interp(x, nu, m) for x in (.5, .75, 1, 1.25, 1.5, 2)), idle, out['width'][-1]))
    print('%.0f s' % (time.time() - t0)); json.dump(out, open(sys.argv[1], 'w'))
