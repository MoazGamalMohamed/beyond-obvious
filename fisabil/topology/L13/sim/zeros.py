"""zeros.py OUT.json : why does every step of Landau's ladder carry the number one? One electron on a closed sheet through which exactly one flux quantum passes.

A lattice of S x S places, hopping 1, charge -e, field out of the sheet, total flux h / e. The edges are glued after the hand of the clock is turned by the angle a (right edge to
left edge) or b (upper to lower). For every pair of angles the lowest states are computed from Schroedinger's equation, and the places where the wave is absent are found tile
by tile: the clock turns once round such a tile. Nothing about the plane waves of the ladder or their formulas is put in. Tests:
  one zero    the turns of all tiles together, for the first three steps and all angles: 1
  walk        where the zero of the lowest step stands against the two angles: a straight walk that visits every place of the sheet exactly once
  count       Chern number over the two angles by tiles (Lecture 7), for the first three steps: 1
  film        the strength of the lowest wave while the angle a makes one turn, then b (for the film); second = the wave of the second step with its three zeros and their turns
Units of the output: lengths over the side of the sheet, angles in turns.
"""
import json, sys
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh

S = 28; F = 2 * np.pi / S**2; X, Y = np.meshgrid(np.arange(S), np.arange(S), indexing='ij'); I = np.arange(S * S).reshape(S, S)


def links(a, b):
    """phase of the hop to the right and of the hop upwards from every place; charge -e: the clock turns by -e/hbar x (path of A); the twists sit on the last column and the last row"""
    ux = np.exp(-1j * 0 * X); uy = np.exp(1j * F * X); ux[-1] = np.exp(-1j * F * S * Y[-1]); ux[-1] *= np.exp(1j * a); uy = uy.copy(); uy[:, -1] *= np.exp(1j * b); return ux.conj(), uy.conj()


def sheet(a, b, n=3):
    ux, uy = links(a, b); r, c = np.roll(I, -1, 0), np.roll(I, -1, 1); H = csr_matrix((-np.r_[ux.ravel(), uy.ravel()], (np.r_[r.ravel(), c.ravel()], np.r_[I.ravel(), I.ravel()])), shape=(S * S, S * S)); H = H + H.conj().T
    e, v = eigsh(H, n, sigma=-4.2, which='LM', v0=np.ones(S * S) + .1 * np.arange(S * S) % 7); o = np.argsort(e); return e[o], v[:, o].T.reshape(n, S, S), ux, uy


def turns(p, ux, uy):
    """turns of the clock round every tile, the share of the field taken off; places of the zeros inside the tiles"""
    ax = np.angle(np.roll(p, -1, 0) * np.conj(ux * p)); ay = np.angle(np.roll(p, -1, 1) * np.conj(uy * p)); s = ax + np.roll(ay, -1, 0) - np.roll(ax, -1, 1) - ay; f = np.angle(ux * np.roll(uy, -1, 0) * np.conj(np.roll(ux, -1, 1)) * np.conj(uy))
    w = np.rint((s + f) / (2 * np.pi)).astype(int); out = []
    for i, j in zip(*np.nonzero(w)):                                                  # the wave inside the tile, its four corners seen from the lower left one
        q = [p[i, j], p[(i + 1) % S, j] * np.conj(ux[i, j]), p[i, (j + 1) % S] * np.conj(uy[i, j]), 0]; q[3] = p[(i + 1) % S, (j + 1) % S] * np.conj(ux[i, j]) * np.conj(uy[(i + 1) % S, j]) * np.exp(.5j * F); u = v = .5
        for _ in range(30):                                                           # Newton in the bilinear wave
            z = q[0] * (1 - u) * (1 - v) + q[1] * u * (1 - v) + q[2] * (1 - u) * v + q[3] * u * v; zu = (q[1] - q[0]) * (1 - v) + (q[3] - q[2]) * v; zv = (q[2] - q[0]) * (1 - u) + (q[3] - q[1]) * u; d = zu.real * zv.imag - zu.imag * zv.real
            if abs(d) < 1e-14: break
            u, v = u - (z.real * zv.imag - z.imag * zv.real) / d, v - (zu.real * z.imag - zu.imag * z.real) / d
        out.append(((i + np.clip(u, 0, 1)) / S, (j + np.clip(v, 0, 1)) / S, int(w[i, j])))
    return w, out


if __name__ == '__main__':
    import time; t0 = time.time(); M = 12; A = np.arange(M) * 2 * np.pi / M; W = {}; zs = []; tot = np.zeros((3, M, M), int); num = np.zeros((3, M, M), int); flux = None
    for i, a in enumerate(A):
        for j, b in enumerate(A):
            e, v, ux, uy = sheet(a, b); W[i, j] = v
            for n in range(3): w, z = turns(v[n], ux, uy); tot[n, i, j] = w.sum(); num[n, i, j] = np.abs(w).sum(); (zs.append((a / 2 / np.pi, b / 2 / np.pi, z[0][0], z[0][1])) if n == 0 else None)
    zs = np.array(zs); fx = np.exp(2j * np.pi * (zs[:, 2] - 1 * zs[:, 1])); fx2 = np.exp(2j * np.pi * (zs[:, 2] + zs[:, 1])); fy = np.exp(2j * np.pi * (zs[:, 3] - zs[:, 0])); fy2 = np.exp(2j * np.pi * (zs[:, 3] + zs[:, 0])); pick = lambda p, q: (1, p) if abs(p.mean()) > abs(q.mean()) else (-1, q)
    (sx, px), (sy, py) = pick(fx, fx2), pick(fy, fy2); dev = np.r_[np.angle(px / (px.mean() / abs(px.mean()))), np.angle(py / (py.mean() / abs(py.mean())))] / 2 / np.pi
    print('turns of all tiles together, steps 1 to 3, all angles:', [sorted(set(tot[n].ravel().tolist())) for n in range(3)], ' places without a wave:', [sorted(set(num[n].ravel().tolist())) for n in range(3)])
    print('x of the zero moves with %+d x (upper angle), y with %+d x (right angle); largest distance from the straight walk %.4f of the side' % (sx, sy, np.abs(dev).max()))
    # Chern number by tiles over the two angles: the wave at the next angle in the same gauge
    k = np.arange(M); C = []
    for n in range(3):
        U = np.array([[W[i, j][n] for j in k] for i in k]); s = 0.
        # the twist sits on the last column (row): carried smoothly over the sheet the clock at x turns by a x / S; undo it to compare neighbours
        G = lambda i, j: U[i % M, j % M] * np.exp(-1j * (2 * np.pi * i / M * X / S + 2 * np.pi * j / M * Y / S)); L = lambda p, q: (p.conj() * q).sum()
        for i in k:
            for j in k: s += -np.angle(L(G(i, j), G(i + 1, j)) * L(G(i + 1, j), G(i + 1, j + 1)) * L(G(i + 1, j + 1), G(i, j + 1)) * L(G(i, j + 1), G(i, j)))
        C.append(s / 2 / np.pi)
    print('Chern number over the two angles, steps 1 to 3:', np.round(C, 6)); e = sheet(.3, .7)[0]; print('energies over hbar w above the bottom:', (e + 4) / (2 * F))
    byte = lambda p: np.rint(255 * np.abs(p)**2 / (np.abs(p)**2).max()).astype(int).ravel().tolist(); K = 24; path = [(k / K, 0.) for k in range(K)] + [(0., k / K) for k in range(K + 1)]; film = []
    for a, b in path:
        e, v, ux, uy = sheet(2 * np.pi * a, 2 * np.pi * b); z = turns(v[0], ux, uy)[1][0]; film.append(dict(a=a, b=b, x=round(float(z[0]), 4), y=round(float(z[1]), 4), d=byte(v[0])))
    e, v, ux, uy = sheet(2 * np.pi * .3, 2 * np.pi * .7); z = turns(v[1], ux, uy)[1]; second = dict(d=byte(v[1]), zeros=[[round(float(x), 4), round(float(y), 4), w] for x, y, w in z]); print('second step, places without a wave and their turns:', second['zeros'])
    json.dump(dict(film=film, second=second, S=S, zeros=zs.round(4).tolist(), sx=int(sx), sy=int(sy), dev=float(np.abs(dev).max()), chern=[float(c) for c in C], many=[int(num[n].max()) for n in range(3)]), open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
