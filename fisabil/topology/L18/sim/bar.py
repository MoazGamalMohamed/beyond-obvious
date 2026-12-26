"""bar.py OUT.json [quick]: Hall's experiment in the computer: a bar cut from the film, six wires, no field from outside. Schroedinger's equation for the scattering of electrons between the wires, and nothing else: no Chern number, no street, no formula of the lecture.

The film is one floor of building.py with a small bridge t1 between its two rooms: the two faces of a thin film and their whisper.
Wires: 1 the whole left end, 4 the whole right end, 2 and 3 on the upper side, 6 and 5 on the lower side. A wire takes electrons out at the rate GAM (energy -i GAM / 2 on its sites).
T[i][j] = number of electrons per unit of energy, in units of 1/h, that enter through wire j and leave through wire i.  Then I_i = (e^2/h) sum_j T_ij (V_i - V_j); a current goes in at 1 and out at 4, the other wires only read V (Landauer, Buettiker)."""
import json, sys, time, numpy as np
from scipy.sparse import coo_matrix, csc_matrix
from scipy.sparse.linalg import splu
from scipy.ndimage import gaussian_filter
from building import S0, SX, SY, SZ, K
V, B0, TW, J0, GAM = .6, .8, .12, .4, 1.6                                    # turning bridge, bridge between the rooms along a step, whisper, magnet, rate of a wire
TX, TY = V / 2j * K(SZ, SY) - B0 / 2 * K(SX, S0), -V / 2j * K(SZ, SX) - B0 / 2 * K(SX, S0)          # amplitudes from the neighbour at +x, +y


class Bar:
    def __init__(s, L=60, W=24, mask=None, w=6, ends=1):
        s.L, s.W = L, W; s.mask = np.ones((L, W), bool) if mask is None else mask; s.id = -np.ones((L, W), int); s.id[s.mask] = np.arange(s.mask.sum()); s.n = int(s.mask.sum()); s.xy = np.argwhere(s.mask); a, b = L // 3 - w // 2, 2 * L // 3 - w // 2
        def side(x0, up):                                                    # the two outermost sites of every column under the wire
            o = []
            for x in range(x0, x0 + w): y = np.flatnonzero(s.mask[x]); o += [s.id[x, j] for j in (y[-2:] if up else y[:2])]
            return np.array(o)
        s.wires = [s.id[:ends][s.mask[:ends]], side(a, 1), side(b, 1), s.id[L - ends:][s.mask[L - ends:]], side(b, 0), side(a, 0)]; s.far = b - a

    def matrix(s, J, U=0., tw=TW):
        """J and U (energy of the seat) may differ from house to house"""
        n = s.n; J = np.broadcast_to(J, (s.L, s.W))[s.mask]; U = np.broadcast_to(U, (s.L, s.W))[s.mask]; T0 = (tw + 2 * B0) * K(SX, S0); R, C, D = [], [], []
        def put(i, j, M): a, b = np.nonzero(abs(M).max(0) if M.ndim == 3 else M); R.append((4 * i[:, None] + a).ravel()); C.append((4 * j[:, None] + b).ravel()); D.append((M[:, a, b] if M.ndim == 3 else np.broadcast_to(M[a, b], (len(i), len(a)))).ravel())
        i = np.arange(n); put(i, i, T0 + U[:, None, None] * np.eye(4) - J[:, None, None] * K(S0, SZ))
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


if __name__ == '__main__':
    t = time.time(); b = Bar(); H = b.matrix(J0)
    for J in (J0, -J0, 0.): T = b.between(b.matrix(J)); print(J, {k: round(v, 5) for k, v in read(T).items()}, 'sums', np.round(T.sum(0) - T.sum(1), 6), round(time.time() - t, 1))
    print(np.round(b.between(H), 4))
