"""wire.py OUT.json : a real recipe (Lutchyn, Sau, Das Sarma; Oreg, Refael, von Oppen 2010): a semiconductor wire beside a superconductor in a magnetic field along the wire

    H = (p^2 / 2m - mu + V(x)) tau_z + (alpha / hbar) p s_y tau_z + Z s_x + D tau_x        on (electron up, electron down, hole down, - hole up)
m = .015 m_e, alpha = 50 meV nm (indium antimonide), D = .25 meV (gap that the wire gets from aluminium), Z = g mu_B B / 2 with g = 40, wire of 4 micrometres, step a = 10 nm.
bulk     the gap of the endless wire against Z. Formula: it closes only at Z^2 = D^2 + mu^2 (at k = 0, by the size |Z - sqrt(D^2 + mu^2)|)
map      conductance of one contact at the left end and of one at the right end, for all voltages and fields. The left end is smooth (the wire is emptied slowly by a gate), the right end is sharp.
         The scattering matrix of the contact comes from the matrix of the whole wire, nothing is assumed about its end states
heights  conductance at zero voltage in units of e^2 / h, at the temperature zero and at 30 mK
law      |r_ee r_he| at zero voltage for one open channel must vanish: conductance 0 or 2 e^2 / h
Energies in meV, lengths in nm."""
import json, sys
import numpy as np

hb2m = 38.0998 / .015                                                                                 # hbar^2 / 2m in meV nm^2
ALPHA, GAP, A, L, GF, MUB = 50., .25, 10., 4000., 40., .05788
s0, sx, sy, sz = np.eye(2), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.]).astype(complex)
k2 = lambda t, s: np.kron(t, s)
n = int(L / A); x = (np.arange(n) + 1) * A


def onsite(mu, Z, V, D=GAP): return (2 * hb2m / A ** 2 - mu + V)[:, None, None] * k2(sz, s0) + Z * k2(s0, sx) + (np.zeros(n) + D)[:, None, None] * k2(sx, s0)


HOP = -hb2m / A ** 2 * k2(sz, s0) + ALPHA / (2j * A) * k2(sz, sy)                                     # from site j + 1 to site j: p = -i d/dx


def contact(E, on, side, gam, far):
    """amplitudes 4 x 4 of the reflection from the contact on the first (side 0) or the last site; for all energies E at once: the wire is eliminated site by site from the far end, where the other contact (strength far) also takes electrons out"""
    o = on if side == 0 else on[::-1]; h = HOP if side == 0 else HOP.conj().T; I = np.eye(4)[None]; g = np.linalg.inv(E[:, None, None] * I - o[-1] + .5j * far * I)
    for j in range(n - 2, 0, -1): g = np.linalg.inv(E[:, None, None] * I - o[j] - h @ g @ h.conj().T)
    G = np.linalg.inv(E[:, None, None] * I - o[0] - h @ g @ h.conj().T + .5j * gam * I); return I - 1j * gam * G


def conductance(S): ee, he = abs(S[:, :2, :2]) ** 2, abs(S[:, 2:, :2]) ** 2; return 2 - ee.sum((1, 2)) + he.sum((1, 2))


def warm(E, G, T=30.): kT = .08617 * T / 1000; w = 1 / np.cosh((E[:, None] - E[None]) / (2 * kT)) ** 2; return (G @ (w / w.sum(0)))


def bulk_gap(mu, Z): k = np.linspace(0, .25, 2001); e = hb2m * k * k - mu; H = e[:, None, None] * k2(sz, s0) + ALPHA * k[:, None, None] * k2(sz, sy) + Z * k2(s0, sx) + GAP * k2(sx, s0); return float(abs(np.linalg.eigvalsh(H)).min())


MU, SMOOTH, WIDE, SHARP, GAM = 1.5, 2.2, 300., 5., 50.                                                 # height of the sea, height and width of the smooth wall at the left end, height of the sharp wall at the right end (two sites), strength of the contacts
wall = lambda: SMOOTH * np.exp(-(x / WIDE) ** 2) + SHARP * (x > x[-1] - 1.5 * A)


def ends(Z, E): on = onsite(MU, Z, wall()); return contact(E, on, 0, GAM, GAM), contact(E, on, 1, GAM, GAM)


if __name__ == '__main__':
    R = {}; m = np.linspace(-1.5, 1.5, 7); rows = []
    for mu in (0., .5, 1., 1.5):
        zs = np.linspace(.05, 2.5, 981); g = np.array([bulk_gap(mu, z) for z in zs[::20]]); lo = float(zs[::20][np.argmin(g)]); f = np.linspace(lo - .06, lo + .06, 241); b = [bulk_gap(mu, z) for z in f]; rows.append([mu, float(f[int(np.argmin(b))]), float(np.hypot(mu, GAP)), float(min(b))])
    R['border'] = rows; print('mu, field Z at which the gap closes, sqrt(D^2 + mu^2), gap there'); [print('  ', np.round(r, 4)) for r in rows]
    Z = np.linspace(0, 2.2, 56); E = np.round(np.arange(-.306, .3061, .0015), 5); E = np.sort(np.r_[E, 1e-7]); i0 = int(np.argmin(abs(E - 1e-7))); V = np.linspace(-.3, .3, 81); T = 30.; kT = .08617 * T / 1000
    w = 1 / np.cosh((V[:, None] - E[None]) / (2 * kT)) ** 2 * np.gradient(E)[None]; w /= w.sum(1, keepdims=True); mapL, mapR, cold = [], [], []; w0 = 1 / np.cosh(E / (2 * kT)) ** 2 * np.gradient(E); w0 /= w0.sum()
    for z in Z:
        a, b = (conductance(S) for S in ends(z, E)); mapL.append(w @ a); mapR.append(w @ b); cold.append([float(z), float(w0 @ a), float(w0 @ b), float(a[i0]), float(b[i0]), bulk_gap(MU, z)])
    B = 2 * Z / GF / MUB; R['map'] = dict(Z=Z.tolist(), B=B.tolist(), V=V.tolist(), left=np.round(mapL, 3).tolist(), right=np.round(mapR, 3).tolist()); R['zero'] = cold; R['numbers'] = dict(mu=MU, D=GAP, alpha=ALPHA, a=A, L=L, g=GF, T=T, border=float(np.hypot(MU, GAP)), Bc=float(2 * np.hypot(MU, GAP) / GF / MUB))
    print('border at Z = %.3f meV, B = %.2f T; conductance at zero voltage, 30 mK, in e^2 / h:' % (R['numbers']['border'], R['numbers']['Bc'])); [print('  Z %.2f  B %.2f T  left %.2f  right %.2f' % (c[0], b, c[1], c[2])) for c, b in list(zip(cold, B))[::4]]
    # ---- the end states themselves: weight of the two halves of the lowest level along the wire ----
    from scipy.sparse import bmat
    from scipy.sparse.linalg import eigsh
    prof = {}
    for name, z in (('impostor', 1.25), ('true', 1.9)):
        on = onsite(MU, z, wall()); H = np.zeros((4 * n, 4 * n), complex)
        for j in range(n): H[4 * j:4 * j + 4, 4 * j:4 * j + 4] = on[j]
        for j in range(n - 1): H[4 * j:4 * j + 4, 4 * j + 4:4 * j + 8] = HOP; H[4 * j + 4:4 * j + 8, 4 * j:4 * j + 4] = HOP.conj().T
        from scipy.sparse import csc_matrix
        e, u = eigsh(csc_matrix(H), k=4, sigma=1e-6, which='LM', v0=np.ones(4 * n)); o = np.argsort(abs(e)); C = np.kron(np.eye(n), np.kron(sy, sy)); e0 = e[o[0]]; p = u[:, o[0]]; q = C @ p.conj()                # C K turns a level at E into the one at -E
        q = q * np.exp(-1j * np.angle(p.conj() @ q)) if abs(p.conj() @ q) > .5 else q; g1, g2 = p + q, 1j * (p - q); d = [np.array([(abs(g[4 * j:4 * j + 4]) ** 2).sum() for j in range(n)]) for g in (g1, g2)]; d = [v / v.sum() for v in d]; prof[name] = dict(Z=z, energy=float(abs(e0)), next=float(abs(e[o[2]])), one=[round(float(v), 6) for v in d[0]], two=[round(float(v), 6) for v in d[1]])
        print(name, 'Z %.2f: lowest level %.2e meV, next %.3f meV; middle of the two halves %.0f nm and %.0f nm' % (z, abs(e0), abs(e[o[2]]), (d[0] * x).sum(), (d[1] * x).sum()))
    R['halves'] = prof; json.dump(R, open(sys.argv[1], 'w'))
