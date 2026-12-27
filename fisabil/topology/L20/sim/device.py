"""device.py OUT.json [quick] [jobs N]: the experiment of Wuerzburg in the computer: a piece of the sandwich, 640 nm long and 240 nm wide, with six wires (or seven).
Schroedinger's equation for the electrons that travel between the wires and nothing else: no needle, no street, no inn, no ring of resistors goes in.

Every place of the lattice (4 nm apart) has four amplitudes: s-like and p-like, arrow up and arrow down.  H = [m + b k^2] sz + v (kx sx - ky sy) for the arrow up, its film run backwards for the arrow down;
a small bridge that turns the arrow, DZ = 1.6 meV (a crystal of mercury and tellurium has no centre of inversion; size from Koenig et al., J. Phys. Soc. Jpn. 77, 031007 (2008)); a rough landscape of +-5 meV.
m and v belong to every thickness and come from well.py; b = 68.6 eV A^2 is the published number for 7.0 nm.
Wires: 1 the whole left end, 4 the whole right end, 2 and 3 on the upper side, 6 and 5 on the lower side; the seventh stands between 2 and 3.  A wire takes electrons out at the rate GAM.
T[i][j] = number of electrons per unit of energy, in units of 1/h, that enter through wire j and leave through wire i; I_i = (e^2/h) sum_j T_ij (V_i - V_j) (Landauer, Buettiker)."""
import json, sys, time, numpy as np, well
from scipy.ndimage import gaussian_filter
from scipy.sparse import coo_matrix, csc_matrix
from scipy.sparse.linalg import splu
B, D, DZ, A, GAM, HILL = 68.6, -51.2, .0016, 40., .15, .005; SX, SY, SZ, S0 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1]), np.eye(2); UP, DN = np.diag([1., 0]), np.diag([0, 1.]); IY = np.array([[0, 1.], [-1, 0]]); K = np.kron


class Device:
    def __init__(s, L=160, W=60, seventh=False, w=16, deep=3):
        s.L, s.W, s.n = L, W, L * W; id = np.arange(s.n).reshape(L, W); a, b = L // 4 - w // 2, 3 * L // 4 - w // 2; top = lambda x: id[x:x + w, W - deep:].ravel(); low = lambda x: id[x:x + w, :deep].ravel(); s.id = id
        s.wires = [id[:2].ravel(), top(a), top(b), id[L - 2:].ravel(), low(b), low(a)] + ([top(L // 2 - w // 2)] if seventh else [])

    def matrix(s, m, v, U=0., dz=DZ, dd=0.):
        e = 4 / A**2; H0 = K(UP + DN, (m + B * e) * SZ - dd * e * S0) + dz * (K(np.array([[0, 1], [0, 0]]), IY) + K(np.array([[0, 0], [1, 0]]), IY.T)); t = -B / A**2 * SZ + dd / A**2 * S0
        TX = K(UP + DN, t) + v / (2j * A) * K(UP - DN, SX); TY = K(UP + DN, t) - v / (2j * A) * K(UP + DN, SY); R, C, V = [], [], []
        def put(i, j, M): x, y = np.nonzero(M); R.append((4 * i[:, None] + x).ravel()); C.append((4 * j[:, None] + y).ravel()); V.append(np.broadcast_to(M[x, y], (len(i), len(x))).ravel())
        i = s.id.ravel(); put(i, i, H0); u = np.repeat(np.broadcast_to(U, (s.L, s.W)).ravel(), 4); R.append(np.arange(4 * s.n)); C.append(np.arange(4 * s.n)); V.append(u.astype(complex))
        for a, b, T in ((s.id[:-1].ravel(), s.id[1:].ravel(), TX), (s.id[:, :-1].ravel(), s.id[:, 1:].ravel(), TY)): put(a, b, T); put(b, a, T.conj().T)
        return csc_matrix(coo_matrix((np.concatenate(V), (np.concatenate(R), np.concatenate(C))), shape=(4 * s.n, 4 * s.n)))

    def between(s, H, E=0., wave=False):
        """T[i][j]; with wave: also the picture of the extra electrons on every place when wire 1 has the voltage 1 and wire 4 the voltage 0 and the other wires take no current: sum over the wires of their voltage times the weight of the electrons that came in through them"""
        n = 4 * s.n; g = np.zeros(n); o = [(4 * w[:, None] + np.arange(4)).ravel() for w in s.wires]
        for q in o: g[q] = GAM
        F = splu(csc_matrix((np.full(n, E) + .5j * g, (np.arange(n), np.arange(n))), shape=(n, n)) - H, permc_spec='MMD_AT_PLUS_A', options=dict(SymmetricMode=True, DiagPivotThresh=.01)); N = len(o); T = np.zeros((N, N)); came = []
        for j, q in enumerate(o):
            r = np.zeros((n, len(q)), complex); r[q, np.arange(len(q))] = 1; G = F.solve(r)
            for i, p in enumerate(o):
                if i != j: T[i, j] = GAM * GAM * np.sum(abs(G[p]) ** 2)
            if wave: came.append(GAM * (abs(G) ** 2).sum(1).reshape(s.L, s.W, 4).sum(2))
        if not wave: return T
        V = volts(T, 1, 4); return T, sum(x * w for x, w in zip((V - V[3]) / (V[0] - V[3]), came))


def volts(T, a, b):
    """a current 1 goes in at wire a and out at wire b (counted from 1); the voltages of all wires in units of h/e^2"""
    N = len(T); G = np.diag(T.sum(1)) - T; I = np.zeros(N); I[a - 1], I[b - 1] = 1, -1; k = [i for i in range(N) if i != b - 1]; V = np.zeros(N); V[k] = np.linalg.solve(G[np.ix_(k, k)], I[k]); return V


def read(T): V, W, X = volts(T, 1, 4), volts(T, 1, 2), volts(T, 1, 3); return dict(up=V[1] - V[2], down=V[5] - V[4], side=V[1] - V[5], ends=V[0] - V[3], sixth=W[4] - W[3], sixth_b=W[5] - W[4], third=X[5] - X[4], G=1 / (V[0] - V[3]))


def hills(L, W, seed, r=2.5): z = gaussian_filter(np.random.default_rng(seed).normal(size=(L, W)), r, mode='wrap'); o = np.empty(L * W); o[np.argsort(z.ravel())] = (np.arange(L * W) + .5) / (L * W); return HILL * (2 * o.reshape(L, W) - 1)


def one(q):
    q = dict(q); p = well.pair(q['d'], nb=45); m, v = float(p['M']), p['A']; g = Device(L=q.get('L', 160), W=q.get('W', 60), seventh=q.get('seventh', False)); U = hills(g.L, g.W, q['seed']) if q.get('seed', -1) >= 0 else 0.; R = g.between(g.matrix(m, v, U, dz=q.get('dz', DZ), dd=q.get('dd', 0.)), wave=q.get('wave', False)); T, w = R if q.get('wave') else (R, None)
    return dict(q, m=m, T=T.tolist(), **({'w': w.tolist()} if w is not None else {}))


if __name__ == '__main__':
    from multiprocessing import Pool
    Q = 'quick' in sys.argv; t0 = time.time(); say = lambda *a: print(f'{time.time() - t0:5.1f} s ', *a, flush=True); rnd = lambda r: {k: round(float(x), 4) for k, x in r.items()}
    ds = [55., 73.] if Q else [55., 57., 58., 59., 60., 61., 62., 63., 64., 65., 66., 68., 70., 73., 76.]; J = [dict(kind='thick', d=d, seed=s, **({} if s else {'wave': True})) for d in ds for s in ((0,) if Q else (0, 1, 2))]
    J += [dict(kind='seven', d=73., seed=0, seventh=True)] + ([] if Q else [dict(kind='clean', d=73.), dict(kind='common', d=73., seed=0, dd=D), dict(kind='nowhisper', d=73., seed=0, dz=0.), dict(kind='narrow', d=73., seed=0, W=30)])
    with Pool(int(sys.argv[sys.argv.index('jobs') + 1]) if 'jobs' in sys.argv else 3) as p: R = p.map(one, J, chunksize=1)
    out = dict(size=[160, 60], step=A, hill=HILL, dz=DZ, thick=[]); say(len(R), 'devices solved')
    for d in ds:
        r = [read(np.array(q['T'])) for q in R if q['kind'] == 'thick' and q['d'] == d]; m = [q['m'] for q in R if q['kind'] == 'thick' and q['d'] == d][0]; out['thick'].append(dict(d=d, m=m, each=r)); say('%.1f nm  m = %+5.1f meV:' % (d / 10, 1e3 * m), rnd({k: np.mean([x[k] for x in r]) for k in ('G', 'up', 'down', 'sixth', 'third')}))
    for q in R:
        if q['kind'] in ('clean', 'common', 'nowhisper', 'narrow'): out[q['kind']] = read(np.array(q['T'])); say(q['kind'], rnd(out[q['kind']]))
        if 'w' in q: out.setdefault('map', []).append(dict(d=q['d'], w=q['w'], T=q['T']))                        # where the extra electrons are, one picture for every thickness
        if q['kind'] == 'seven': V = volts(np.array(q['T']), 1, 4); out['seven'] = dict(up=V[1] - V[2], left=V[1] - V[6], right=V[6] - V[2], down=V[5] - V[4]); say('seventh wire between 2 and 3: meter 2-3 %.4f (ring: 6/7 = .8571), 6-5 %.4f (ring: 4/7 = .5714)' % (V[1] - V[2], V[5] - V[4]))
    json.dump(out, open(sys.argv[1], 'w')); say('done')
