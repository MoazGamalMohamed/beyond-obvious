"""jet.py OUT.json : the jet of current in an ordinary conductor, and how two voltages see through it (step 5 of Lecture 24)

A thin plate, length a along x, width w along y; field B along x. The current I enters through a small pad (width d) in the middle of the side x = 0 and leaves through the same pad on the side x = a.
Ohm's law with two conductivities, sigma_par along B and sigma_perp across it, and conservation of charge:  sigma_par d2V/dx2 + sigma_perp d2V/dy2 = 0,  no current through the free sides.
The field bends the paths across it: sigma_perp = sigma_par / (1 + (omega_c tau)^2), so u = sigma_par / sigma_perp = 1 + (omega_c tau)^2 grows although sigma_par stays the same (omega_c tau = angle turned between two collisions): an ordinary metal without any Weyl point.
Two pairs of voltmeters, both the way l apart: one pair on the middle line (it reads R_m), one on the edge y = w / 2 (it reads R_e); both are divided by the current.
    numbers : finite volumes, Nx x Ny cells, one sparse system
    formula : V = - (I / sigma_par) [ (x - a / 2) / w + sum over even n of 2 b_n cos(n pi y' / w) sinh(k_n (x - a / 2)) / (w k_n cosh(k_n a / 2)) ],  y' = y + w / 2, k_n = n pi / (w sqrt(u)), b_n = mean of the cosine over the pad
Squeeze test (Liang and others 2018): R_e / R_m depends on u alone, so it tells u, and then rho_par = R_m / (what the plate with this u gives for rho = 1).
The shape of the plate (a, d, l) is chosen so that the formula gives both calibration curves of that paper; then the same program judges their measured points of bismuth, Na3Bi and GdPtBi."""
import json, os, sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl

pi = np.pi; W = 1.; A, D, LV = 1.286, .067, 1.160                                    # width, length, pad, way between the voltmeters (in units of the width)


def solve(u, Nx=206, Ny=161):
    """V on the plate for sigma_par = 1, sigma_perp = 1 / u, total current 1 (per unit of thickness)"""
    dx, dy = A / Nx, W / Ny; gx, gy = dy / dx, dx / dy / u; X = sp.diags([np.r_[gx, 2 * gx * np.ones(Nx - 2), gx], -gx * np.ones(Nx - 1), -gx * np.ones(Nx - 1)], [0, 1, -1]); Y = sp.diags([np.r_[gy, 2 * gy * np.ones(Ny - 2), gy], -gy * np.ones(Ny - 1), -gy * np.ones(Ny - 1)], [0, 1, -1])
    M = (sp.kron(X, sp.identity(Ny)) + sp.kron(sp.identity(Nx), Y)).tolil(); y = (np.arange(Ny) + .5) * dy - W / 2; edge = np.clip((D / 2 - (abs(y) - dy / 2)) / dy, 0, 1); pad = edge / edge.sum(); b = np.zeros((Nx, Ny)); b[0] += pad; b[-1] -= pad
    M[0, 0] += 1e-9; v = sl.spsolve(M.tocsc(), b.ravel()).reshape(Nx, Ny); return (np.arange(Nx) + .5) * dx, y, v - v.mean()


def series(u, x, y, n=4000):
    """the formula, for the same current 1 and sigma_par = 1"""
    m = np.arange(2, n, 2); k = m * pi / W / u ** .5; b = np.cos(m * pi / 2) * np.sinc(m * D / 2 / W); X = x - A / 2; r = np.exp(k * (abs(X) - A / 2)) * (1 - np.exp(-2 * k * abs(X))) / (1 + np.exp(-k * A)) * np.sign(X)
    return -X / W - (np.cos(m * pi * (y + W / 2) / W) * r * 2 * b / W / k).sum()


def pair(u): f = lambda y: series(u, (A - LV) / 2, y) - series(u, (A + LV) / 2, y); return f(0.), f(W / 2)


U = np.geomspace(1, 220, 160); T = np.array([pair(u) for u in U]); T0 = T[0]


def judge(spine, edge):
    """from the two readings to the anisotropy u and to the resistance along the field that has no jet in it, both relative to the first point"""
    s, e = np.asarray(spine, float), np.asarray(edge, float); G = np.log((e / s) / (e[0] / s[0])); F = np.log(T[:, 1] / T[:, 0] / (T0[1] / T0[0])); u = np.exp(np.interp(-G, -F, np.log(U))); return u, s / s[0] / np.interp(np.log(u), np.log(U), T[:, 0] / T0[0])


def lines(u, n=15, m=48):
    """paths of the current: between two neighbours flows the same share. The share of the current between the lower edge and y is the integral of the formula's J_x"""
    x = np.linspace(.004, 1, m) * A / 2; y = np.linspace(-W / 2, W / 2, 241); q = np.arange(2, 1200, 2); k = q * pi / W / u ** .5; b = np.cos(q * pi / 2) * np.sinc(q * D / 2 / W); out = []
    for z in x:
        r = np.exp(-k * z) * (1 + np.exp(-2 * k * (A / 2 - z))) / (1 + np.exp(-k * A)); S = (y + W / 2) / W + (np.sin(q * pi * (y[:, None] + W / 2) / W) * 2 * b * r / (q * pi)).sum(1); out.append(np.interp((np.arange(n) + .5) / n, S, y))
    return x, np.array(out).T


if __name__ == '__main__':
    turn = np.array([0., .5, 1., 1.5, 2., 3., 4., 6., 8., 10., 14.]); rows = []
    for m in turn:
        u = 1 + m * m; x, y, v = solve(u); at = lambda f: np.interp((A - LV) / 2, x, f) - np.interp((A + LV) / 2, x, f); num = (at(v[:, len(y) // 2]), at(v[:, -1])); th = pair(u); rows.append([float(m), u] + [float(q) for q in num + th])
        print('omega_c tau %4.1f  u %6.1f   R_m %.4f (formula %.4f)   R_e %.4f (formula %.4f)' % (m, u, num[0], th[0], num[1], th[1]))
    M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'measured.json'))); t = M['template']; f = np.array([pair(u) for u in t['u']]) / T0
    print('their calibration curves / ours: ratio', (np.array(t['ratio']) / (f[:, 1] / f[:, 0])).round(2)[::3], ' spine', (np.array(t['spine']) / f[:, 0]).round(2)[::3]); found = {}
    for n in ('Bi', 'Na3Bi', 'GdPtBi'):
        u, r = judge(M[n]['spine'], M[n]['edge']); found[n] = dict(B=M[n]['B'], u=u.tolist(), rho=r.tolist()); print(n, 'B', M[n]['B'], '\n   u', u.round(2), '\n   along the field, no jet', r.round(3), *(['\n   theirs', (np.array(M[n]['theirs']) / M[n]['theirs'][0]).round(3)] if 'theirs' in M[n] else []))
    P = [lines(1 + m * m) for m in np.arange(0, 6.01, .25)]; json.dump(dict(shape=[A, W, D, LV], rows=rows, template=[U.tolist(), (T / T0).tolist()], found=found, x=P[0][0].tolist(), turn=np.arange(0, 6.01, .25).tolist(), lines=[p[1].round(4).tolist() for p in P]), open(sys.argv[1], 'w'))
