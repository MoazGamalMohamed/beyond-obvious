"""wall.py OUT.json: can a wall of voltage stop these electrons?

1. angles   share T that passes a wall of height 0.2 eV and width 100 nm, for electrons of energy 0.08 eV at every angle, from the bridges alone. Along the wall the sheet repeats, so every
            angle is one chain of atoms with the bridges t and 2 t cos(sqrt(3) k_x b / 2) in turn. Theory: the two-part waves of the cone, matched at two sharp edges.
2. scale    the same wall, all energies 3 and 10 times smaller and the wall as many times wider: the difference between bridges and cone should shrink with the energy (the tip is a perfect cone only near its point).
3. walls    head-on electrons (angle zero) against walls of many heights and widths. Theory: T = 1 for all. The same walls for the electrons of gallium arsenide.
4. film     a packet meets the wall head-on, the same packet at 40 degrees, and an electron of gallium arsenide with the same energy meets the same wall.
The edges of the wall are smooth over one nanometre: several bridges, but short against the wave of the electron (50 nm)."""
import json, sys, time
from math import cos, pi, radians, sin, sqrt
from multiprocessing import Pool
import numpy as np
import scipy.sparse as S
from honey import B_NM, E, HBAR, ME, TIP, T_EV, V, atoms, go, matrix, packet

NM, EDGE = 1 / B_NM, .25 / B_NM                                                                                              # one nanometre in bridges; tanh edges
wall = lambda y, D, v, edge=EDGE: v / 2 * (np.tanh((y + D / 2) / edge) - np.tanh((y - D / 2) / edge))


def share(en, qx, D, v):
    """the share that passes one chain. The far side holds only the wave that goes away; from there we walk back, house by house, and read how much had to come in"""
    tau = 2 * cos(sqrt(3) * (TIP[0] + qx) / 2); R = int((D / 2 + 10 * EDGE) / 1.5) + 3; y = 1.5 * np.arange(-R, R + 2); U1, U2 = wall(y, D, v), wall(y + 1, D, v)
    c = (en * en - 1 - tau * tau) / (2 * tau)                                                                                # free chain, step factor z: E psi2 = -(1 + tau z) psi1 and E psi1 = -(1 + tau / z) psi2
    if abs(c) >= 1: return 0.
    z = np.exp(1j * np.arccos(c)); state = lambda z: np.array([1., -(1 + tau * z) / en]); flow = lambda z: (2j * tau * np.conj(state(z)[1]) * z).real          # flow over the bridge to the next house
    if flow(z) < 0: z = z.conjugate()
    a, b = state(z) * z**(R + 1)
    for n in range(2 * R, -1, -1): b = -((en - U1[n + 1]) * a + b) / tau; a = -(en - U2[n]) * b - tau * a
    come, back = np.linalg.solve(np.array([state(z) * z**-R, state(z.conjugate()) * z.conjugate()**-R]).T, np.array([a, b])); return float(1 / abs(come)**2)


def cone(en, th, D, v):
    """theory of the cone: H = v (q_x sigma_x + q_y sigma_y), both parts of the wave continuous at y = 0 and y = D"""
    qx = en / V * sin(th)

    def pair(e):
        k = np.sqrt(complex((e / V)**2 - qx * qx)) * (1 if e > 0 else -1); return k, np.array([1, V * (qx + 1j * k) / e]), np.array([1, V * (qx - 1j * k) / e])

    k, r, l = pair(en); q, p, m = pair(en - v); x, y = np.exp(1j * q * D), np.exp(-1j * q * D)
    A = np.array([[-l[0], p[0], m[0], 0], [-l[1], p[1], m[1], 0], [0, p[0] * x, m[0] * y, -r[0]], [0, p[1] * x, m[1] * y, -r[1]]]); return float(abs(np.linalg.solve(A, np.array([r[0], r[1], 0, 0]))[3])**2)


def heavy(en, D, v, m=.067):
    """an ordinary electron, m electron masses, against the same sharp wall head-on (en, v in eV, D in nm)"""
    u = HBAR**2 / (2 * m * ME) / E * 1e18; k, q = sqrt(en / u), np.sqrt(complex((en - v) / u)); return float(1 / abs(np.cos(q * D) - .5j * (k / q + q / k) * np.sin(q * D))**2)


GX, GY, FR = 100, 60, 32; W, L, KICK = 85., 85., .06; HI = 1.6                                                                # film: grid of the pictures, frames, packet, push, height of the wall in energies of the packet


def film(kind):
    D, T = 100., 380.; deg = 40 if kind == 'slant' else 0; box = (-240., 240., -330., 330.)
    if kind == 'gaas':
        G = 5.; ts = HBAR**2 / (2 * .067 * ME * (G * B_NM * 1e-9)**2) / (T_EV * E); nx, ny = 120, 220; i, j = np.meshgrid(np.arange(nx), np.arange(ny)); x, y = (G * (i - (nx - 1) / 2)).ravel(), (G * (j - (ny - 1) / 2)).ravel(); e = lambda n: S.diags([np.ones(n - 1)] * 2, [1, -1])
        en = V * KICK; k = sqrt(en / ts) / G; H = (S.diags(4 * ts + wall(y, D, HI * en, 4.)) - ts * (S.kron(S.eye(ny), e(nx)) + S.kron(e(ny), S.eye(nx)))).tocsr().astype(complex); y0 = -200.; psi = np.exp(-(x / (2 * L))**2 - ((y - y0) / (2 * W))**2 + 1j * k * y); T = T * V / (2 * ts * k * G * G); bound = 8 * ts + 1
    else:
        nx, ny = 350, 720; x, y = (v.ravel() for v in atoms(nx, ny)); x = x - x.mean(); y = y - y.mean(); en = V * KICK; H = matrix(nx, ny, wall(y, D, HI * en, 4.)); a = radians(deg); y0 = -200.; X0 = -200 * np.tan(a); psi = packet(x, y, nx, ny, TIP + KICK * np.array([sin(a), cos(a)]), X0, y0, L, W); T = T / cos(a); bound = 3.3
    psi = psi / np.linalg.norm(psi); bx = np.floor((x - box[0]) / (box[1] - box[0]) * GY).astype(int); by = np.floor((y - box[2]) / (box[3] - box[2]) * GX).astype(int); ok = (bx >= 0) & (bx < GY) & (by >= 0) & (by < GX); c = (bx * GX + by)[ok]; n0 = np.bincount(c, minlength=GX * GY).clip(1); F, P = [], []
    for i in range(FR + 1):
        d = np.abs(psi)**2; F.append((np.bincount(c, d[ok], GX * GY) / n0).reshape(GY, GX)); P.append([float(d[y < -D / 2].sum()), float(d[np.abs(y) <= D / 2].sum()), float(d[y > D / 2].sum())])
        if i < FR: psi = go(H, psi, T / FR, bound)
    F = np.array(F); print('film %s: before, inside, behind the wall at the end: %.3f %.3f %.3f' % (kind, *P[-1]), flush=True); return dict(kind=kind, deg=deg, D=D, box=box, T=T, share=np.round(P, 4).tolist(), pic=np.round(255 * np.sqrt(F / F[0].max())).clip(0, 255).astype(int).tolist())


if __name__ == '__main__':
    t0 = time.time(); R = {}; en, v, D = .08 / T_EV, .2 / T_EV, 100 * NM; th = np.radians(np.arange(0, 88.1, 1)); L1 = np.array([share(en, en / V * sin(a), D, v) for a in th]); F1 = np.array([cone(en, a, D, v) for a in th]); s = [0, 10, 20, 30, 45, 60]
    R['angles'] = dict(deg=np.degrees(th).round(1).tolist(), bridges=np.round(L1, 4).tolist(), cone=np.round(F1, 4).tolist()); print('wall 0.2 eV, 100 nm: T at 0, 10, 20, 30, 45, 60 degrees: bridges', L1[s].round(3), 'cone', F1[s].round(3), 'largest difference %.3f' % np.abs(L1 - F1).max())
    R['scale'] = []
    for f in (1, 3, 10): w = np.arange(0, 88, 2); d = max(abs((share(en / f, en / f / V * sin(a), D * f, v / f) + share(en / f, -en / f / V * sin(a), D * f, v / f)) / 2 - cone(en, a, D, v)) for a in np.radians(w)); R['scale'].append([f, d]); print('energies / %d: largest difference from the cone, mean of the angles +a and -a: %.3f' % (f, d))
    R['walls'] = [[v, D, share(en, 0., D * NM, v / T_EV), heavy(.08, D, v)] for v in (.1, .2, .4) for D in (5, 20, 100)]
    for v, D, a, b in R['walls']: print('head-on, wall %.1f eV, %3d nm: bridges %.6f, gallium arsenide %.1e' % (v, D, a, b))
    if '--short' not in sys.argv:
        with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else None) as P: R['film'] = P.map(film, ('head', 'slant', 'gaas'), 1)
    json.dump(R, open(sys.argv[1], 'w'), separators=(',', ':')); print('%.0f s' % (time.time() - t0))
