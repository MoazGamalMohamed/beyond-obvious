"""bar.py OUT.json [quick]: Hall's experiment in the computer: a bar cut from the film, six wires, no field from outside. Schroedinger's equation for the scattering of electrons between the wires, and nothing else: no Chern number, no street, no formula of the lecture.

The film is one floor of building.py with a small bridge t1 between its two rooms: the two faces of a thin film and their whisper.
Wires: 1 the whole left end, 4 the whole right end, 2 and 3 on the upper side, 6 and 5 on the lower side. A wire takes electrons out at the rate GAM (energy -i GAM / 2 on its sites).
T[i][j] = number of electrons per unit of energy, in units of 1/h, that enter through wire j and leave through wire i.  Then I_i = (e^2/h) sum_j T_ij (V_i - V_j); a current goes in at 1 and out at 4, the other wires only read V (Landauer, Buettiker)."""
import json, sys, time, numpy as np
from scipy.sparse import coo_matrix, csc_matrix
from scipy.sparse.linalg import splu
from scipy.ndimage import gaussian_filter
from building import S0, SX, SY, SZ, K
S, T3, TW, J0, GAM = .6, .8, .12, .4, 1.6                                    # turning bridge, slanted bridge between the rooms, whisper, magnet, rate of a wire
R1, R2 = np.diag([1., 0]), np.diag([0, 1.])
TX, TY = S / 2j * K(SZ, SY) - T3 / 2 * K(SX, S0), -S / 2j * K(SZ, SX) - T3 / 2 * K(SX, S0)          # amplitudes from the neighbour at +x, +y


class Bar:
    def __init__(s, L=60, W=24, mask=None, w=6, ends=1):
        s.L, s.W = L, W; s.mask = np.ones((L, W), bool) if mask is None else mask; s.id = -np.ones((L, W), int); s.id[s.mask] = np.arange(s.mask.sum()); s.n = int(s.mask.sum()); s.xy = np.argwhere(s.mask); a, b = L // 3 - w // 2, 2 * L // 3 - w // 2
        def side(x0, up):                                                    # the two outermost sites of every column under the wire
            o = []
            for x in range(x0, x0 + w): y = np.flatnonzero(s.mask[x]); o += [s.id[x, j] for j in (y[-2:] if up else y[:2])]
            return np.array(o)
        s.wires = [s.id[:ends][s.mask[:ends]], side(a, 1), side(b, 1), s.id[L - ends:][s.mask[L - ends:]], side(b, 0), side(a, 0)]; s.far = b - a

    def matrix(s, J, U=0., tw=TW):
        """J and U (energy of the seat) may differ from house to house; U may be a pair: the landscape of the first room and that of the second"""
        n = s.n; J = np.broadcast_to(J, (s.L, s.W))[s.mask]; U1, U2 = (np.broadcast_to(u, (s.L, s.W))[s.mask] for u in (U if isinstance(U, (tuple, list)) else (U, U))); T0 = (tw + 2 * T3) * K(SX, S0); R, C, D = [], [], []
        def put(i, j, M): a, b = np.nonzero(abs(M).max(0) if M.ndim == 3 else M); R.append((4 * i[:, None] + a).ravel()); C.append((4 * j[:, None] + b).ravel()); D.append((M[:, a, b] if M.ndim == 3 else np.broadcast_to(M[a, b], (len(i), len(a)))).ravel())
        i = np.arange(n); put(i, i, T0 + U1[:, None, None] * K(R1, S0) + U2[:, None, None] * K(R2, S0) - J[:, None, None] * K(S0, SZ))
        for (dx, dy), T in (((1, 0), TX), ((0, 1), TY)):
            a = s.id[:s.L - dx, :s.W - dy]; b = s.id[dx:, dy:]; ok = (a >= 0) & (b >= 0); put(a[ok], b[ok], T); put(b[ok], a[ok], T.conj().T)
        return csc_matrix(coo_matrix((np.concatenate(D), (np.concatenate(R), np.concatenate(C))), shape=(4 * n, 4 * n)))

    def between(s, H, E=0., wave=None):
        """T[i][j]; with wave = wire: also the weight, on every house, of the electrons that came in through that wire"""
        n = 4 * s.n; g = np.zeros(n); o = [(4 * w[:, None] + np.arange(4)).ravel() for w in s.wires]
        for q in o: g[q] = GAM
        A = csc_matrix((np.full(n, E) + .5j * g, (np.arange(n), np.arange(n))), shape=(n, n)) - H; F = splu(A, permc_spec='MMD_AT_PLUS_A', options=dict(SymmetricMode=True, DiagPivotThresh=.01)); T = np.zeros((6, 6)); out = None
        for j, q in enumerate(o):
            r = np.zeros((n, len(q)), complex); r[q, np.arange(len(q))] = 1; G = F.solve(r)
            for i, p in enumerate(o):
                if i != j: T[i, j] = GAM * GAM * np.sum(abs(G[p]) ** 2)
            if wave == j: out = np.zeros((s.L, s.W)); out[s.mask] = GAM * (abs(G) ** 2).sum(1).reshape(s.n, 4).sum(1)
        return (T, out) if wave is not None else T


def read(T):
    """what the meters show: resistance along the upper side, along the lower side, Hall resistance at the two pairs of wires (all in units of h/e^2), and between 1 and 4"""
    G = np.diag(T.sum(1)) - T; V = np.zeros(6); V[[0, 1, 2, 4, 5]] = np.linalg.lstsq(G[:, [0, 1, 2, 4, 5]], np.array([1., 0, 0, -1, 0, 0]), rcond=None)[0]
    return dict(up=V[1] - V[2], down=V[5] - V[4], left=V[1] - V[5], right=V[2] - V[4], ends=V[0] - V[3])


def noise(L, W, r, seed):
    """smooth random numbers, spread evenly between 0 and 1; r = size of the spots"""
    z = gaussian_filter(np.random.default_rng(seed).normal(size=(L, W)), r, mode='wrap'); o = np.empty(L * W); o[np.argsort(z.ravel())] = (np.arange(L * W) + .5) / (L * W); return o.reshape(L, W)


def hills(L, W, r, seed, h):
    """two landscapes, one for every face of the film, with heights between -h and h"""
    return [h * (2 * noise(L, W, r, seed + s) - 1) for s in (1000, 5000)]


def heat(E, kT):
    """how much every energy counts at temperature T: minus the slope of Fermi's step; the weights add up to one"""
    w = 1 / (4 * kT * np.cosh(np.clip(E / (2 * kT), -300, 300)) ** 2); return w / w.sum()


def wall(b, seed, rough=2.5, J=J0, U=.3):
    """arrows down on the left, up on the right of a crooked wall in the middle of the bar; U = height of the hills of the landscape"""
    g = np.random.default_rng(seed); z = gaussian_filter(g.normal(size=b.W + 40), 3)[20:-20]; z = z / z.std() * rough; X = np.arange(b.L)[:, None] - (b.L - 1) / 2 - np.round(z)[None]
    return np.where(X < 0, -J, J), hills(b.L, b.W, 2., seed, U)


def jobs(q):
    """the four experiments; every one is a list of independent films, so that they can be shared out"""
    o = [('field', k, dict(J=float(J))) for k, J in enumerate(np.linspace(-J0, J0, 9 if q else 33))]
    o += [('flip', k * 100 + s, dict(p=float(p), seed=s)) for k, p in enumerate(np.linspace(0, 1, 5 if q else 17)) for s in range(2 if q else 16)]
    o += [('wall', s, dict(seed=s)) for s in range(4 if q else 64)]
    o += [('warm', k * 100 + s, dict(E=float(E), seed=s)) for k, E in enumerate(np.linspace(-.6, .6, 9 if q else 61)) for s in range(-1, 1 if q else 4)]
    return o


def one(a):
    kind, k, q = a; b = Bar(60, 24) if kind != 'wall' else Bar(84, 30)
    if kind == 'field': return kind, k, q, b.between(b.matrix(q['J'])).tolist()
    if kind == 'flip': return kind, k, q, b.between(b.matrix(np.where(noise(60, 24, 3.2, q['seed']) < q['p'], -J0, J0), hills(60, 24, 1.5, q['seed'], .15))).tolist()
    if kind == 'wall': return kind, k, q, b.between(b.matrix(*wall(b, q['seed']))).tolist()
    return kind, k, q, b.between(b.matrix(JW, hills(60, 24, 2.5, q['seed'], HILL) if q['seed'] >= 0 else 0.), q['E']).tolist()


JW, HILL = .3, .22                                                           # the magnet and the hills in the experiment with heat
if __name__ == '__main__':
    from multiprocessing import Pool
    Q = 'quick' in sys.argv; t0 = time.time(); say = lambda *a: print(f'{time.time() - t0:5.1f} s ', *a, flush=True); b = Bar(); out = dict(size=[b.L, b.W], J0=J0, tw=TW, JW=JW, hill=HILL)
    T = b.between(b.matrix(J0)); out['clean'] = dict(T=T.tolist(), up=read(T), down=read(b.between(b.matrix(-J0)))); say('arrows up  ', {k: round(float(v), 5) for k, v in out['clean']['up'].items()}); say('arrows down', {k: round(float(v), 5) for k, v in out['clean']['down'].items()})
    with Pool(int(sys.argv[sys.argv.index('jobs') + 1]) if 'jobs' in sys.argv else 4) as p: R = p.map(one, jobs(Q), chunksize=4)
    say(len(R), 'films solved'); Z = {k: [r for r in R if r[0] == k] for k in ('field', 'flip', 'wall', 'warm')}

    out['field'] = [dict(J=q['J'], **{k: float(v) for k, v in read(np.array(T)).items()}) for _, _, q, T in Z['field']]
    ps = sorted({q['p'] for _, _, q, _ in Z['flip']}); out['flip'] = [dict(p=x, **{k: float(v) for k, v in read(np.mean([T for _, _, q, T in Z['flip'] if q['p'] == x], 0)).items()}) for x in ps]
    for r in out['flip']: say(f"flipped {r['p']:.2f}: along {r['up']:.3f} {r['down']:.3f}  Hall {(r['left'] + r['right']) / 2:+.3f}")

    # a wall across the bar: p = share of the electrons that come back to their own side at the end of the wall; then the resistance is 1 / (1 - p) along the side where the wall takes them in and (2p - 1) / (1 - p) along the other side
    w = []
    for _, _, q, T in Z['wall']:
        T = np.array(T); r = read(T); w.append([q['seed'], T[5, 1] / (T[5, 1] + T[4, 1]), r['up'], r['down']])
    w = np.array(w); m = read(np.mean([T for *_, T in Z['wall']], 0)); out['wall'] = dict(each=w.tolist(), up=float(m['up']), down=float(m['down']), left=float(m['left']), right=float(m['right'])); a = w[:, 1]
    say('walls', len(w), ' share', round(float(a.mean()), 3), '+-', round(float(a.std() / len(a) ** .5), 3), ' mean over all walls: along', round(m['up'], 3), round(m['down'], 3), ' Hall', round(m['left'], 3), round(m['right'], 3)); out['wall']['miss'] = [float(np.median(abs(1 / w[:, 2] - (1 - a)))), float(np.median(abs(w[:, 3] / w[:, 2] - (2 * a - 1))))]; say('   one by one: 1 / R against 1 - p, and the ratio of the two sides against 2p - 1:', out['wall']['miss'])

    # heat: electrons of all energies near the middle of the gap take part
    Es = np.array(sorted({q['E'] for _, _, q, _ in Z['warm']})); kT = np.array([.015, .02, .025, .03, .035, .04, .05, .06, .07, .08, .1]); out['warm'] = dict(kT=kT.tolist(), gap=JW - TW, E=Es.tolist())
    for name, seeds in (('clean', [-1]), ('rough', sorted({q['seed'] for _, _, q, _ in Z['warm']} - {-1}))):
        F = np.array([np.mean([T for _, _, q, T in Z['warm'] if q['E'] == E and q['seed'] in seeds], 0) for E in Es]); fine = np.linspace(Es[0], Es[-1], 1201); G = np.array([[np.interp(fine, Es, F[:, i, j]) for j in range(6)] for i in range(6)]); c = [read(G @ heat(fine, x)) for x in kT]
        out['warm'][name] = dict(along=[(r['up'] + r['down']) / 2 for r in c], hall=[(r['left'] + r['right']) / 2 for r in c], street=[float((G[0, 1] + G[1, 2] + G[2, 3] + G[3, 4] + G[4, 5] + G[5, 0]) @ heat(fine, x) / 6) for x in kT], F=F.tolist()); y = np.array(out['warm'][name]['along'])
        say(name, 'along', np.round(y, 4), ' Hall', np.round(out['warm'][name]['hall'], 4)); ok = (y > 1e-3) & (y < .3); out['warm'][name]['slope'] = float(-np.polyfit(1 / kT[ok], np.log(y[ok]), 1)[0]) if ok.sum() > 2 else None; say('   energy of the jump from the slope:', out['warm'][name]['slope'], ' half the gap:', round(JW - TW, 3))
    json.dump(out, open(sys.argv[1], 'w')); say('done')
