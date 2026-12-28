"""ideal.py OUT.json : four holes on twelve cells of an IDEAL band. Every state of the band is psi_k = f_k(z) exp(-z z*/4 l^2) B(r): a wave of the lowest Landau level (one flux quantum per cell) times one fixed positive periodic function B.
The holes repel each other only when they meet: energy = sum over pairs of |psi_i grad psi_j - psi_j grad psi_i|^2 at the meeting point (the shortest repulsion of equal fermions). Claim to be tested: three states have energy exactly zero, however strongly B varies.
As a control the same is done with a band whose B changes from state to state, so that it is not ideal."""
import json
import sys
import numpy as np
from crowd import SHEET, states

ns, N = 12, 4; p, q = SHEET[ns]; a = 1.; A1, A2 = np.array([a, 0]), np.array([-a / 2, a * 3 ** .5 / 2]); area = a * a * 3 ** .5 / 2; l2 = area / (2 * np.pi)                        # one flux quantum per cell
B = 2 * np.pi * np.linalg.inv(np.array([A1, A2])).T; grid = [(i, j) for i in range(ns) for j in range(ns) if (i * p + j * q) % ns == 0 and (i * (p - q) + j * p) % ns == 0]; pos = {g: k for k, g in enumerate(grid)}; G = np.array(grid)
add = np.array([[pos[tuple((x + y) % ns)] for y in G] for x in G]); sub = np.array([[pos[tuple((x - y) % ns)] for y in G] for x in G]); K, st = states(ns, N, add)
m = 30; s = np.arange(m) / m; X, Y = [np.add.outer(s * A1[d], s * A2[d]) for d in (0, 1)]                      # points of one cell


def wave(k, X, Y):
    """Bloch wave of the lowest Landau level: a Gaussian packet repeated over the lattice with magnetic translations; z means x + i y, and the gradient d/dz of the analytic part"""
    f = 0; df = 0; x0 = .23 * A1 + .11 * A2                                                                 # the packet starts at a general point, so that no k gives zero
    for i in range(-7, 8):
        for j in range(-7, 8):
            R = i * A1 + j * A2; c = R + x0; w = np.exp(1j * (k @ R) - ((X - c[0]) ** 2 + (Y - c[1]) ** 2) / (4 * l2) + 1j * (X * R[1] - Y * R[0]) / (2 * l2) * SIGN + 1j * np.pi * i * j + 1j * SIGN * (X * x0[1] - Y * x0[0]) / (2 * l2) + 1j * SIGN * (x0[0] * R[1] - x0[1] * R[0]) / (2 * l2)); f = f + w; df = df + w * ((c[0] - 1j * c[1]) / (2 * l2))
    return f, df                                                                                             # psi = f(z) e^{-|z|^2/4l^2}: exponent of one packet is c* z / 2 l^2 - |z|^2/4l^2 - |c|^2/4l^2


SIGN = -1                                                                                                   # direction of the field


def solve(strength, spoil):
    b = sum(np.cos(X * g[0] + Y * g[1]) for g in (B[0], B[1], B[0] - B[1])); psi = []; d = []
    for n, g in enumerate(G):
        k = g @ B / ns; f, df = wave(k, X, Y); w = np.exp(strength * b * (1 + spoil * np.cos(2 * np.pi * n * 5 / 12))); f, df = f * w, df * w; c = 1 / np.sqrt((abs(f) ** 2).mean() * area * ns); psi.append(f * c); d.append(df * c)
    psi, d = np.array(psi), np.array(d); P = psi[:, None] * d[None] - d[:, None] * psi[None]; W = np.zeros((ns,) * 4, complex)      # the common factor of the gradient drops out of the difference
    for i in range(ns):
        for j in range(ns):
            for x in range(ns): y = sub[add[i, j], x]; W[x, y, i, j] = (P[x, y].conj() * P[i, j]).mean() * area * ns
    from crowd import fill; E = []
    for t in range(ns):
        S = st[K == t]; ptr, ind, val = fill(S, np.zeros(ns), W.astype(np.complex64), add, sub, ns, False); H = np.zeros((len(S),) * 2, complex)
        for c in range(len(S)): H[ind[ptr[c]:ptr[c + 1]], c] += val[ptr[c]:ptr[c + 1]]
        assert abs(H - H.conj().T).max() < 1e-3 * abs(H).max(), abs(H - H.conj().T).max(); E += [(float(e), t) for e in np.linalg.eigvalsh(H)]
    return sorted(E), b


if __name__ == '__main__':
    k = np.array([.4, .7]); x, y = np.array([.31]), np.array([.17]); f, _ = wave(k, x, y)                     # test: the modulus is periodic, and f is analytic
    for A in (A1, A2): print('periodic modulus', abs(wave(k, x + A[0], y + A[1])[0]) / abs(f))
    e = 1e-5; F = lambda x, y: wave(k, x, y)[0] * np.exp((x * x + y * y) / (4 * l2)); print('analytic', abs((F(x + e, y) - F(x - e, y)) + 1j * (F(x, y + e) - F(x, y - e))) / abs(F(x + e, y) - F(x - e, y)))
    R = []
    for s, sp in ((0, 0), (.3, 0), (.6, 0), (.3, .5)):
        E, b = solve(s, sp); top = np.exp(2 * s * (b.max() - b.min())); R.append(dict(strength=s, spoil=sp, variation=float(top), low=[[e / E[3][0], K] for e, K in E[:6]])); print(s, sp, 'B^2 varies by', round(top, 1), [(round(e / E[3][0], 6), K) for e, K in E[:5]])
    json.dump(R, open(sys.argv[1], 'w'))
