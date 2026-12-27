"""ladder.py OUT.json : the levels in the middle of a vortex, when the pairs turn M times on a circle round it

A pair of the electron part u and the hole part v shares the turns of the pairs: u ~ e^{i (j + M/2) theta}, v ~ e^{i (j - M/2) theta}. Both must close after one round, so j + M/2 is a whole number:
M even: j = 0, +-1, +-2 ...;   M odd: j = +-1/2, +-3/2 ...
    s      pairs with opposite arrows, one vortex:        M = 1
    p + ip the pairs turn with the direction (1) and round the vortex (+-1):  M = 2 or 0;  without a vortex M = 1
Every circle j is solved on its own in the functions of Bessel (disc of radius RD):   H = [[p^2 - 1, P], [P+, 1 - p^2]],   s: P = D(r) e^{i n theta},   p + ip: P = half of {D(r) e^{i n theta}, p_x + i p_y}.
D(r) = D0 tanh(r / X). Energies in units of the depth of the sea E_F (h^2 k^2 / 2m = k^2), lengths in 1 / k_F.
Then: the step of the ladder against the formula of Caroli, de Gennes and Matricon, and the shape of the level at zero against the exact formula for a constant D:  u = exp(-D r / 2) J_l(r sqrt(1 - D^2 / 4)), l = M / 2."""
import json, sys
import numpy as np
from scipy.special import jv, jn_zeros

RD, D0, KMAX = 70., .25, 2.2; X = 2 / D0 / np.pi; r = (np.arange(2800) + .5) * RD / 2800; h = r[1] - r[0]                 # X = v_F / (pi D0) with v_F = 2: the coherence length of Lecture 25
flat = False                                                                   # True: D(r) = D0 everywhere (for the comparison with the exact formula)


def prof(n): return D0 * (np.tanh(r / X) if n and not flat else np.ones_like(r))


def J(l, x): return jv(abs(l), x) * ((-1) ** l if l < 0 else 1)


def basis(l):
    z = jn_zeros(abs(l), 90); z = z[z / RD < KMAX]; k = z / RD; return k, np.sqrt(2) / (RD * abs(jv(abs(l) + 1, z)))


def circle(kind, n, two_j):
    """levels E > 0 or all of the circle with j = two_j / 2, and the share of each level at r < 15"""
    M = n + (kind == 'p'); l, lv = (two_j + M) // 2, (two_j - M) // 2; assert (two_j + M) % 2 == 0
    k, N = basis(l); q, Q = basis(lv); u = N[:, None] * J(l, np.outer(k, r)); v = Q[:, None] * J(lv, np.outer(q, r)); w = r * h * prof(n)
    if kind == 's': P = (u * w) @ v.T
    else: P = 1j / 2 * ((u * w) @ (q[:, None] * Q[:, None] * J(lv + 1, np.outer(q, r))).T + (k[:, None] * N[:, None] * J(l - 1, np.outer(k, r)) * w) @ v.T)
    H = np.block([[np.diag(k * k - 1), P], [P.conj().T, np.diag(1 - q * q)]]); E, c = np.linalg.eigh(H); g = (r < 15) * r * h
    a, b = c[:len(k)].T @ u, c[len(k):].T @ v; return E, ((abs(a) ** 2 + abs(b) ** 2) * g).sum(1), a, b


def zero(n):
    """circle j = 0 of p + ip with one vortex: the two levels nearest to zero (the half in the vortex and its partner at the edge of the disc), their energies, and the electron part of the one that sits inside"""
    E, _, a, b = circle('p', n, 0); o = np.argsort(abs(E))[:2]; g = (r < RD / 2) * r * h; U, V = a[o], b[o]; W = (U.conj() * g) @ U.T + (V.conj() * g) @ V.T; w, c = np.linalg.eigh(W); f, q = c[:, 1] @ U, c[:, 1] @ V
    return E[o], float(w[1]), f * np.exp(-1j * np.angle(f[np.argmax(abs(f))])), q


def step(n):
    """the step of the ladder for small j (Caroli, de Gennes, Matricon 1964): mean of D(r) / (k_F r) over the state, with weight exp(-2 K), K = (1 / v_F) times the integral of D"""
    d = prof(n); K = np.cumsum(d) * h / 2; w = np.exp(-2 * K); return float((d / r * w).sum() / w.sum())


if __name__ == '__main__':
    R = {}
    for key, name, kind, n in (('s', 'opposite arrows, one vortex', 's', 1), ('p1', 'p + ip, one vortex', 'p', 1), ('p-1', 'p + ip, one vortex the other way', 'p', -1), ('p0', 'p + ip, no vortex', 'p', 0)):
        M = n + (kind == 'p'); rows = []
        for tj in range(M % 2, 12, 2):
            E, s, _, _ = circle(kind, n, tj); i = [m for m in range(len(E)) if s[m] > .6 and abs(E[m]) < .97 * D0]; rows += [[tj / 2, float(E[m]), float(s[m])] for m in i if tj > 0]
        if M % 2 == 0: E, s, f, q = zero(n); rows.append([0., float(E[0]), s]); R['zero%d' % n] = dict(E=[float(e) for e in E], inside=s); print(name, ': j = 0: energies %.1e %.1e, inside %.3f' % (*E, s))
        rows.sort(); R[key] = dict(M=M, levels=rows); print(name, '(M = %d):' % M, [(a, round(e, 4)) for a, e, s in rows][:7])
    R['step'] = step(1); print('step for small j: formula %.4f, s: %.4f, p + ip: %.4f' % (R['step'], R['s']['levels'][0][1] / .5, abs(R['p1']['levels'][1][1])))
    flat = True; T = {}
    for n in (1, -1):
        E, s, f, q = zero(n); l = (n + 1) // 2; g = np.exp(-D0 * r / 2) * jv(l, r * np.sqrt(1 - D0 ** 2 / 4)); i = r < RD / 2; f, g = f.real / np.sqrt((abs(f[i]) ** 2 * r[i] * h).sum()), g / np.sqrt((g[i] ** 2 * r[i] * h).sum()); o = float(abs((f[i] * g[i] * r[i] * h).sum())); same = float((abs(abs(f[i]) - abs(q[i]) / np.sqrt((abs(q[i]) ** 2 * r[i] * h).sum()))).max())
        T[n] = dict(E=float(abs(E[0])), overlap=o, u_v=same, r=r[::20][:70].round(3).tolist(), numeric=(f * np.sign((f[i] * g[i] * r[i]).sum()))[::20][:70].round(5).tolist(), formula=g[::20][:70].round(5).tolist()); print('D = constant, vortex %+d: energy %.1e, overlap with exp(-D r / 2) J_%d(r sqrt(1 - D^2 / 4)) = %.6f, | |u| - |v| | <= %.1e' % (n, T[n]['E'], l, o, same))
    R['exact'] = {str(k): v for k, v in T.items()}; json.dump(R, open(sys.argv[1], 'w'))
