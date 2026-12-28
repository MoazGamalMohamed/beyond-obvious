"""josephson.py OUT.json : turn the phase of the pairs on one side of a weak bridge

phi is the phase of the pairs on the right minus the phase on the left. The phase can be moved from the pairs to the bridge: every electron that crosses then brings exp(i phi / 2), every pair exp(i phi).
1. Two ends of chains with a half on each, joined by a weak bridge of strength t_w (tw in the program). The far ends would only repeat every level, so the chain is bent and its own two ends meet at the bridge:
   H(phi) = many(mu, t, D) - tw (exp(i phi / 2) c_1+ c_N + h.c.), all 2^N occupations, nothing is approximated. The lowest energy with an even and with an odd number of electrons.
   Formula for a small tw and D = t:  E = E_0 -+ (tw / 2) (1 - r^2) cos(phi / 2),  r = mu / 2t   (one sign for even, the other for odd): two turns are needed.
   Seen a second way: two open chains with 14 rooms each, the phase in the bank of the second one, matrix of Bogoliubov and de Gennes.
2. For any tw and also with a push U between neighbours: E_even(phi + 2 pi) = E_odd(phi) up to a rest that dies with the length of the chain.
3. The same ring with |mu| > 2t has no halves: the lowest level is even all the way round, the odd one never touches it, and one turn brings everything back.
4. An ordinary junction that lets almost everything through (share s): its level E = +-sqrt(Delta^2 cos^2(phi / 2) + delta^2 sin^2(phi / 2)) comes down to delta at phi = pi and turns back.
   Chain of 2 x 200 rooms with two arrows and an ordinary bank, phi = omega time: the wave function is carried through phi = pi step by step, and we count how often the level jumps.
   The lowest energy delta at phi = pi is read off the same chain (delta / Delta goes to sqrt(1 - s) when Delta is small against t). Formula of Landau and Zener:
   P = exp(-2 pi delta^2 / (hbar omega sqrt(Delta^2 - delta^2))).  A fast turn also throws a part out of the bridge into the chain; we count the share among what stays.
Energies in units of the bridge t = 1, hbar = 1."""
import sys, json, numpy as np
from scipy.linalg import eigh, eigvalsh
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from model import many, parity


def cross(N):
    """c_1+ c_N in the numbering of model.many (room 1 is bit 0); between the two rooms stand all the others"""
    s = np.arange(2 ** N); n = lambda j: s >> j & 1; m = (n(N - 1) == 1) & (n(0) == 0); between = (-1.) ** sum(n(j) for j in range(1, N - 1)); q = s[m] ^ 1 ^ (1 << (N - 1))
    return coo_matrix((np.broadcast_to(between, s.shape)[m], (q, s[m])), shape=(2 ** N,) * 2).tocsr()


def lowest(H, P, p):
    B = H[P == p][:, P == p]; return eigvalsh(B.toarray(), subset_by_index=[0, 0])[0] if B.shape[0] <= 600 else eigsh(B, k=1, which='SA', tol=1e-13)[0][0]


def ring(N, mu, tw, phis, D=1., U=0.):
    H0, X, P = many(np.full(N, mu), 1., D, U=U), cross(N), parity(N); out = []
    for f in phis: Y = -tw * np.exp(.5j * f) * X; H = (H0 + Y + Y.getH()).tocsr(); out.append([lowest(H, P, 0), lowest(H, P, 1)])
    return np.array(out).T


def joined(phi, n=14, tw=.05, mu=.5):
    """two open chains of n rooms, the bank of the second has the phase phi: positive levels of the matrix of Bogoliubov and de Gennes; two halves far away stay at zero, the other two make the level that moves"""
    N = 2 * n; h = np.zeros((N, N), complex) - mu * np.eye(N); d = np.zeros((N, N), complex)
    for j in range(N - 1):
        if j == n - 1: h[j, j + 1] = h[j + 1, j] = -tw; continue
        h[j, j + 1] = h[j + 1, j] = -1.; p = np.exp(1j * phi) if j >= n else 1.; d[j, j + 1] = -p; d[j + 1, j] = p
    e = np.sort(abs(np.linalg.eigvalsh(np.block([[h, d], [d.conj().T, -h.conj()]]))))[:4]; return float(e[-1])


def through(x): return (2 * x / (1 + x * x)) ** 2                                       # share that a bridge x among bridges 1 lets through at half filling


def lowest_energy(share, Delta, L):
    return jump(share, Delta, None, L)


def jump(share, Delta, omega, L=200, dt=.25):
    """the Andreev level is carried from phi = .3 pi to 1.7 pi; returns the probability that it did not turn back, and the lowest energy on the way"""
    x = (1 - np.sqrt(1 - share)) / np.sqrt(share); n = 2 * L; h = np.zeros((n, n)); i = np.arange(n - 1); h[i, i + 1] = h[i + 1, i] = -1.; h[L - 1, L] = h[L, L - 1] = 0.
    H0 = np.block([[h, Delta * np.eye(n)], [Delta * np.eye(n), -h]]).astype(complex); a, b = L - 1, L                                  # rows: electron with arrow up, hole of arrow down
    def link(f): B = np.zeros((4, 4), complex); B[1, 0] = -x * np.exp(.5j * f); B[0, 1] = np.conj(B[1, 0]); B[3, 2] = x * np.exp(-.5j * f); B[2, 3] = np.conj(B[3, 2]); return B
    J = [a, b, n + a, n + b]
    def full(f): H = H0.copy(); H[np.ix_(J, J)] += link(f); return H
    def level(f): e, v = eigh(full(f), subset_by_index=[n - 1, n]); return e, v
    if omega is None: return level(np.pi)[0][1]
    e, v = eigh(H0); half = (v * np.exp(-.5j * dt * e)) @ v.conj().T; f0, f1 = .3 * np.pi, 1.7 * np.pi; steps = int(np.ceil((f1 - f0) / omega / dt)); E0, V0 = level(f0); psi = V0[:, 0]
    whole = half @ half; psi = half @ psi
    for k in range(steps):
        f = f0 + (f1 - f0) * (k + .5) / steps; w, u = np.linalg.eigh(link(f)); d = (f1 - f0) / omega / steps; psi[J] = (u * np.exp(-1j * d * w)) @ (u.conj().T @ psi[J]); psi = (whole if k < steps - 1 else half) @ psi
    E1, V1 = level(f1); up, down = abs(np.vdot(V1[:, 1], psi)) ** 2, abs(np.vdot(V1[:, 0], psi)) ** 2; return up, down, level(np.pi)[0][1], E0[1]


if __name__ == '__main__':
    R = {}; N, mu, tw = 8, .6, .2; r = mu / 2; phis = np.linspace(0, 4 * np.pi, 97); even, odd = ring(N, mu, tw, phis); mid = (even + odd) / 2; wave = (even - odd) / 2; f = -.5 * tw * (1 - r * r) * np.cos(phis / 2) * np.sign(-wave[0])
    print('two halves over a weak bridge: largest difference from the formula %.4f of its height; the middle of the two moves by %.4f of the height' % (abs(wave - f).max() / abs(f).max(), np.ptp(mid) / abs(f).max()))
    R['two'] = dict(N=N, mu=mu, tw=tw, phi=phis.tolist(), even=(even - mid.mean()).tolist(), odd=(odd - mid.mean()).tolist(), formula=f.tolist()); R['swap'] = []
    small = [[x, float(abs((lambda e, o: (e - o) / 2 + .5 * x * (1 - r * r) * np.cos(phis[:49] / 2) * np.sign(o[0] - e[0]))(*ring(N, mu, x, phis[:49]))).max() / (.5 * x * (1 - r * r)))] for x in (.4, .2, .1, .05)]; print('rest of the formula against tw:', [[a, round(b, 5)] for a, b in small]); R['small'] = small
    for U in (0., .4):
        for N in (4, 6, 8, 10):
            p = np.linspace(.2, 6., 7); e1, o1 = ring(N, mu, .5, p, D=.8, U=U); e2, o2 = ring(N, mu, .5, p + 2 * np.pi, D=.8, U=U); R['swap'].append([U, N, float(abs(e2 - o1).max()), float(abs(e2 - e1).max())])
            print('U', U, 'N', N, ' even after one turn against odd: %.1e ; against even: %.2f' % tuple(R['swap'][-1][2:]))
    q = np.linspace(0, 4 * np.pi, 33); g = np.array([joined(x) for x in q]); R['joined'] = dict(phi=q.tolist(), level=g.tolist(), error=float(abs(g / g[0] - abs(np.cos(q / 2))).max()), top=float(g[0]), formula=.05 * (1 - .25 ** 2)); print('two open chains of 14 rooms: energy at phi = 0 %.5f, tw (1 - r^2) = %.5f; largest distance from |cos(phi / 2)| %.1e' % (g[0], R['joined']['formula'], R['joined']['error']))
    e1, o1 = ring(8, 3., .4, phis); R['plain'] = dict(mu=3., tw=.4, turn=float(abs(e1[48:] - e1[:49]).max()), height=float(np.ptp(e1)), gap=float((o1 - e1).min())); print('no halves (mu = 3), tw .4: the odd level stays at least %.2f above the even one; the wave of the even level is %.1e high' % (R['plain']['gap'], R['plain']['height']))
    R['plain_curve'] = (ring(8, 6., .4, phis)[0]).tolist(); Delta = .1; R['jump'] = []
    R['limit'] = [[D0, float(lowest_energy(.97, D0, L) / D0)] for D0, L in ((.1, 200), (.05, 300), (.025, 450))]; print('lowest energy / Delta for a share .97 against Delta:', [[a, round(b, 4)] for a, b in R['limit']], ' formula', round(np.sqrt(.03), 4))
    for share, W in ((.97, (.05, .08, .12, .2, .3, .45, .6)), (.90, (.15, .25, .4, .6, .8))):
        for w in W:
            up, down, low, e0 = jump(share, Delta, w * Delta); d = low / Delta; P = np.exp(-2 * np.pi * d * d / (np.sqrt(1 - d * d) * w)); R['jump'].append([share, w, float(up / (up + down)), float(P), float(up + down), float(d)])
            print('share', share, 'hbar omega / Delta', w, ' jumps %.3f  formula %.3f ; stays at the bridge %.3f ; lowest energy %.4f Delta' % (up / (up + down), P, up + down, d), flush=True)
    json.dump(R, open(sys.argv[1], 'w')); print('written', sys.argv[1])
