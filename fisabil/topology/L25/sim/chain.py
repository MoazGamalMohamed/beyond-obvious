"""chain.py OUT.json : twelve rooms with random mu_j beside a bank of pairs; the full matrix of all 4096 occupations, no formula used

gap    lowest odd energy minus lowest even energy, in size, against mu: mean over random rooms (mu_j uniform around mu, width W). The same from the matrix of the halves for 12 and for 60 rooms. Clean chain without the bank's help from outside: border at mu = 2t
who    one chain with mu = .8 t and one with mu = 3 t: electrons in every room in the lowest even and in the lowest odd state. Does any room notice that the number of electrons turned from even to odd?
halves how the odd state follows from the even one: A_j = <odd| a_j |even>, B_j = <odd| b_j |even> / i, with a_j = c_j + c_j+, b_j = (c_j - c_j+) / i
push   the same when neighbours push each other with U = .5 t: no formula of free electrons holds here any more
size   the difference for 4 ... 12 rooms at mu = .8 t: clean chain against the formula 2 t (1 - r^2) r^N, r = mu / 2t
Energies in units of t; D = t if nothing else is said."""
import json, sys
import numpy as np
from scipy.sparse.linalg import eigsh
from model import many, parity, excitations

N = 12; W = 1.5; P = parity(N); R = {}; rng = np.random.default_rng(25)


def lowest(mu, t=1., D=1., U=0., vectors=False):
    """lowest even and lowest odd state from the full matrix"""
    n = len(mu); H = many(mu, t, D, U); Q = parity(n); out = []
    for p in (0, 1):
        s = np.where(Q == p)[0]; h = H[s][:, s]
        if len(s) < 40: E, v = np.linalg.eigh(h.toarray())
        else: E, v = eigsh(h, k=2, which='SA', v0=np.ones(len(s)), tol=1e-11); o = np.argsort(E); E, v = E[o], v[:, o]
        w = np.zeros(2 ** n); w[s] = v[:, 0]; out += [E[0], w]
    return out if vectors else (out[0], out[2])


def rooms(w, n): s = np.arange(2 ** n); return [float((w[s >> j & 1 == 1] ** 2).sum()) for j in range(n)]


def half(even, odd, n):
    """A_j and B_j; c_j on a state with the signs of the rooms before j"""
    s = np.arange(2 ** n); A, B = [], []; low = np.zeros_like(s)
    for j in range(n):
        g = (-1.) ** low; f = s ^ (1 << j); full = (s >> j & 1) == 1; low = low + (s >> j & 1)
        up = np.where(full, g * even[f], 0.); down = np.where(~full, g * even[f], 0.)                                                 # c_j+ |even>, c_j |even>
        A.append(float(odd @ (down + up))); B.append(float(-(odd @ (down - up))))                                                     # <odd| b_j |even> / i = - <odd| (c_j - c_j+) |even>
    return A, B


if __name__ == '__main__':
    mu = np.linspace(0, 4, 21); noise = [W * (rng.random(N) - .5) for _ in range(12)]; far = [W * (rng.random(60) - .5) for _ in range(40)]; g = np.zeros((len(mu), len(noise)))
    for i, m in enumerate(mu):
        for k, x in enumerate(noise): a, b = lowest(m - x); g[i, k] = abs(a - b)
    f = np.array([[excitations(m - x, 1., 1.)[0] for x in noise] for m in mu]); L = np.array([np.mean([excitations(m - x, 1., 1.)[0] for x in far]) for m in mu])
    R['gap'] = dict(mu=mu.tolist(), many=g.mean(1).tolist(), spread=g.std(1).tolist(), halves=f.mean(1).tolist(), long=L.tolist(), error=float(abs(g - f).max())); print('odd - even: full matrix against the halves, largest distance %.1e' % abs(g - f).max())
    for m, a, b in zip(mu, g.mean(1), L): print('mu %.1f  12 rooms %.5f   60 rooms %.2e' % (m, a, b))
    for name, m, U in (('two halves', .8, 0.), ('no halves', 3., 0.), ('push', .8, .5)):
        x = noise[3]; Ee, ve, Eo, vo = lowest(m - x, U=U, vectors=True); a, b = rooms(ve, N), rooms(vo, N); A, B = half(ve, vo, N); d = np.array(b) - a
        R[name] = dict(mu=m, U=U, rooms=(m - x).tolist(), even=a, odd=b, A=A, B=B, difference=float(Eo - Ee)); print('%-11s odd - even %.6f; largest change of a room %.4f, change of the sum %.4f; sum A^2 %.4f, sum B^2 %.4f' % (name, Eo - Ee, abs(d).max(), d.sum(), sum(q * q for q in A), sum(q * q for q in B)))
        print('   A^2', np.round(np.square(A), 3), '\n   B^2', np.round(np.square(B), 3))
    r = .4; rows = []
    for n in range(4, 13): a, b = lowest(np.full(n, .8)); rows.append([n, float(abs(a - b)), float(excitations(np.full(n, .8), 1., 1.)[0]), 2 * (1 - r * r) * r ** n])
    R['size'] = rows; print('rooms, full matrix, halves, formula:'); [print('  %2d  %.3e  %.3e  %.3e' % tuple(q)) for q in rows]
    json.dump(R, open(sys.argv[1], 'w'))
