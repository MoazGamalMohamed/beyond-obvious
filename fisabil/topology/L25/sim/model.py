"""model.py : a chain of rooms beside a bank of pairs (the chain of Kitaev), written twice

Room j = 1 ... N holds no electron or one (all electrons have the same arrow, so two never share a room).
    H = - sum over j of mu_j (n_j - 1/2) - sum over j of t_j (c_{j+1}+ c_j + h.c.) + sum over j of D_j (c_j c_{j+1} + h.c.) + sum over j of U (n_j - 1/2)(n_{j+1} - 1/2)
    mu_j what an electron gains when it lives in room j (chemical potential, measured from the level of the room); in a clean chain all are equal to mu
    t_j  bridge between room j and the next one: one electron walks
    D_j  the bank: it takes one electron from each of the two rooms, a pair, or puts a pair there
    U    push between neighbours (0 in the lecture; only for a test)
many(...)  the full matrix of all 2^N occupations, with the signs of electrons (Jordan and Wigner): nothing is approximated
bogo(...)  the matrix of Bogoliubov and de Gennes, 2N x 2N, rows: electron in room j, then hole in room j. Its positive levels are the excitation energies.
halves(...) the same H for the two halves of every room: c_j = (a_j + i b_j) / 2,  H = (i / 2) sum over j, l of M_jl a_j b_l (true for real t and D), M is N x N
Energies are in units of the bridge t = 1, hbar = 1."""
import numpy as np
from scipy.sparse import coo_matrix

arr = lambda x, n: np.broadcast_to(np.asarray(x, float), (n,)).copy()


def many(mu, t, D, U=0., ring=False, twist=1.):
    """sparse 2^N x 2^N; bit j of the number of a state is the occupation of room j; a state is c+_0^n0 c+_1^n1 ... |empty>; ring: the last room is joined to the first with twist * (t, D)"""
    N = len(mu); links = N if ring else N - 1; t, D = arr(t, links), arr(D, links); s = np.arange(2 ** N); n = lambda j: s >> j & 1; low = [np.zeros_like(s)]
    for j in range(N): low.append(low[-1] + n(j))                                                                                    # low[j] = electrons in the rooms before j
    I, J, V = [s], [s], [-sum(mu[j] * (n(j) - .5) for j in range(N)) + sum(U * (n(j) - .5) * (n((j + 1) % N) - .5) for j in range(links))]
    for l in range(links):
        i, j = l, (l + 1) % N; f = twist if j < i else 1.
        a, b = min(i, j), max(i, j); between = (-1.) ** (low[b] - low[a + 1])                                                         # sign of passing the electrons that stand between the two rooms
        m = (n(i) == 1) & (n(j) == 0); q = s[m] ^ (1 << i) ^ (1 << j); I += [q, s[m]]; J += [s[m], q]; V += [-f * t[l] * between[m]] * 2       # c_j+ c_i and back
        m = (n(i) == 1) & (n(j) == 1); q = s[m] ^ (1 << i) ^ (1 << j); g = between[m] * (-1. if i < j else 1.)                       # c_i c_j on a pair
        I += [q, s[m]]; J += [s[m], q]; V += [f * D[l] * g] * 2
    return coo_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), shape=(2 ** N,) * 2).tocsr()


def parity(N): s = np.arange(2 ** N); return sum(s >> j & 1 for j in range(N)) % 2


def halves(mu, t, D, ring=False, twist=1.):
    """M in H = (i/2) sum M_jl a_j b_l : -mu_j in the room, -(t + D) from the right half of a room to the left half of the next one, (D - t) for the crossed link"""
    N = len(mu); links = N if ring else N - 1; t, D = arr(t, links), arr(D, links); M = np.diag(-np.asarray(mu, float))
    for l in range(links): i, j = l, (l + 1) % N; f = twist if j < i else 1.; M[j, i] += -f * (t[l] + D[l]); M[i, j] += f * (D[l] - t[l])
    return M


def bogo(mu, t, D, ring=False, twist=1.):
    """[[h, d], [-d, -h]] with h the matrix of the rooms and d antisymmetric; acts on (electron, hole)"""
    N = len(mu); links = N if ring else N - 1; t, D = arr(t, links), arr(D, links); h = np.diag(-np.asarray(mu, float)); d = np.zeros((N, N))
    for l in range(links): i, j = l, (l + 1) % N; f = twist if j < i else 1.; h[i, j] -= f * t[l]; h[j, i] -= f * t[l]; d[i, j] -= f * D[l]; d[j, i] += f * D[l]
    return np.block([[h, d], [-d, -h]])


def excitations(mu, t, D, **k): return np.linalg.svd(halves(mu, t, D, **k), compute_uv=False)[::-1]                                          # excitation energies, smallest first


if __name__ == '__main__':
    rng = np.random.default_rng(1); from scipy.linalg import eigvalsh
    for ring in (False, True):
        for tw in ((1., -1.) if ring else (1.,)):
            N = 7; mu = rng.normal(size=N); t = 1 + .3 * rng.normal(size=N if ring else N - 1); D = .7 + .3 * rng.normal(size=N if ring else N - 1); H = many(mu, t, D, ring=ring, twist=tw).toarray(); P = parity(N); assert abs(H - H.T).max() < 1e-12 and abs(H[P == 0][:, P == 1]).max() == 0
            E = np.sort(eigvalsh(H)); p = excitations(mu, t, D, ring=ring, twist=tw); b = np.sort(eigvalsh(bogo(mu, t, D, ring=ring, twist=tw))); all_ = np.array([sum(x * (1 if k >> i & 1 else -1) for i, x in enumerate(p)) / 2 for k in range(2 ** N)])
            even = np.linalg.eigvalsh(H[P == 0][:, P == 0])[0]; odd = np.linalg.eigvalsh(H[P == 1][:, P == 1])[0]; print('ring' if ring else 'open', 'twist', tw, ' halves against matrix of Bogoliubov %.1e' % abs(np.sort(p) - b[N:]).max(), ' lowest energy: all states %.6f, half sum %.6f, |odd - even| %.6f, smallest excitation energy %.6f' % (E[0], -p.sum() / 2, abs(odd - even), p[0]), ' whole spectrum, open or one parity only %.1e' % abs(np.sort(all_) - E).max())
