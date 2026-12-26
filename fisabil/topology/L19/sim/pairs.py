"""pairs.py OUT.json [quick]: Kramers' theorem against matrices that know nothing of it.

island     one electron on an island of the sheet of sheet.py: random shape, random hills, random turning bridges.  All its levels, without a magnet and with one (strength J, any direction).
           Without a magnet every level must come twice; the second state is the first one in the film played backwards.
           For comparison the same island for an electron without an arrow (no turning, no shortcuts): the levels come once.
many       several electrons on five atoms which also repel one another: random hills, random bridges that turn the arrow, random repulsion.  All levels for 1 ... 9 electrons, from the full matrix of 1024 states.
           Odd number of electrons: every level at least twice.  Even number: single levels exist."""
import json, sys, numpy as np
from sheet import S0, SX, SY, SZ, atoms, back, matrix, smooth, trim
Q = 'quick' in sys.argv; out = {}; say = lambda *a: print(*a, flush=True)


def island(seed, nx=9, ny=9, r=5.2):
    g = np.random.default_rng(seed); x, y = atoms(nx, ny); X, Y = x - x.mean(), y - y.mean(); a = np.arctan2(Y, X); edge = r * (1 + .16 * np.cos(2 * a + 1) + .12 * np.cos(3 * a + g.uniform(0, 6)))
    keep = trim(nx, ny, np.hypot(X, Y) < edge); N = 2 * nx * ny; return nx, ny, keep, X[keep], Y[keep], .5 * smooth(nx, ny, 1.2, seed), .35 * g.random(N)


worst, near, over, single = 0, 9, 1, 9
for seed in range(4 if Q else 40):
    nx, ny, keep, X, Y, U, s = island(seed); H = matrix(nx, ny, .1, s=s, hills=U, keep=keep).toarray(); e, u = np.linalg.eigh(H); worst = max(worst, float(abs(e[1::2] - e[::2]).max())); near = min(near, float(np.diff(e[::2]).min()))
    for n in range(0, len(e), 2): w = back(u[:, n]); over = min(over, float(np.linalg.norm(u[:, n:n + 2].conj().T @ w)))                 # the state backwards lies inside the pair
    bare = np.linalg.eigvalsh(matrix(nx, ny, 0., hills=U, keep=keep).toarray()[::2, ::2]); single = min(single, float(np.diff(bare).min()))
nx, ny, keep, X, Y, U, s = island(7); M = np.array([.35, -.25, .9]); M /= np.linalg.norm(M); J = np.linspace(-.12, .12, 13 if Q else 97); lev = np.array([np.linalg.eigvalsh(matrix(nx, ny, .1, s=s, hills=U, keep=keep, J=j * M).toarray()) for j in J]); half = lev.shape[1] // 2; k = slice(half - 8, half + 8)
e, u = np.linalg.eigh(matrix(nx, ny, .1, s=s, hills=U, keep=keep).toarray()); a = u[:, half].reshape(-1, 2); b = back(u[:, half]).reshape(-1, 2); arrow = lambda p: np.stack([2 * (p[:, 0].conj() * p[:, 1]).real, 2 * (p[:, 0].conj() * p[:, 1]).imag, abs(p[:, 0])**2 - abs(p[:, 1])**2], -1)
out['island'] = dict(atoms=int(keep.sum()), pair=worst, neighbour=near, inside=over, single=single, J=J.tolist(), levels=np.round(lev[:, k], 6).tolist(), x=np.round(X, 3).tolist(), y=np.round(Y, 3).tolist(), hills=np.round(U[keep], 3).tolist(), state=np.round((abs(a)**2).sum(1), 5).tolist(), arrow=np.round(arrow(a), 5).tolist(), back=np.round(arrow(b), 5).tolist())
say('islands: largest distance inside a pair %.1e, smallest distance between pairs %.1e, smallest share of the state backwards inside its pair %.12f' % (worst, near, over)); say('no arrow: smallest distance between two levels %.1e;  arrows of the two states add up to %.1e' % (single, abs(arrow(a) + arrow(b)).max()))

# ---- several electrons, with repulsion
A = 5; L = 2 * A; D = 1 << L; bits = np.arange(D); num = np.array([bin(b).count('1') for b in bits])


def lower(p):
    """the matrix that takes an electron out of the seat p (seats in a row, sign = parity of the seats before p)"""
    m = np.zeros((D, D)); full = bits[(bits >> p) & 1 == 1]; m[full ^ (1 << p), full] = [(-1)**bin(b & ((1 << p) - 1)).count('1') for b in full]; return m


C = [lower(p) for p in range(L)]; n = [c.T @ c for c in C]; res = {}
for seed in range(2 if Q else 12):
    g = np.random.default_rng(100 + seed); H = np.zeros((D, D), complex)
    for i in range(A):
        H += g.normal() * (n[2 * i] + n[2 * i + 1]) + g.uniform(1, 4) * n[2 * i] @ n[2 * i + 1]
        for j in range(i):
            v = g.normal(size=4); V = v[0] * S0 + 1j * (v[1] * SX + v[2] * SY + v[3] * SZ); H += g.uniform(0, 1) * (n[2 * i] + n[2 * i + 1]) @ (n[2 * j] + n[2 * j + 1])       # a bridge that turns the arrow in a random way: the film backwards does not change it
            for p in (0, 1):
                for q in (0, 1): h = V[p, q] * C[2 * i + p].T @ C[2 * j + q]; H += h + h.conj().T
    for N in range(1, L):
        k = np.flatnonzero(num == N); e = np.linalg.eigvalsh(H[np.ix_(k, k)]); d = np.diff(e); r = res.setdefault(N, dict(pair=0., single=0)); 
        if N % 2: r['pair'] = max(r['pair'], float(d[::2].max()))
        else: iso = np.concatenate([[9], d]); iso2 = np.concatenate([d, [9]]); r['single'] += int(((iso > 1e-6) & (iso2 > 1e-6)).sum()); r['all'] = r.get('all', 0) + len(e)
    if seed == 0: out['ladder'] = {str(N): np.round(np.linalg.eigvalsh(H[np.ix_(k, k)])[:8], 5).tolist() for N in range(1, 8) for k in [np.flatnonzero(num == N)]}
out['many'] = {str(N): r for N, r in res.items()}
say('several electrons:', {N: ('pairs to %.0e' % r['pair'] if N % 2 else '%d of %d levels single' % (r['single'], r['all'])) for N, r in res.items()})
json.dump(out, open(sys.argv[1], 'w')); say('done')
