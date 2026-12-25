"""vortex.py: what one zero costs. Three independent calculations, each against its formula.

disc   one vortex in a disc of radius R cut from the lattice of xy.py; the arrows are relaxed to the lowest energy.  Formula: E(R) = pi ln R + constant  (n = 1), 4 pi ln R (n = 2, unstable)
flow   the equations of Kosterlitz:  dK^-1/dl = 4 pi^3 y^2,  dy/dl = (2 - pi K) y   (K = stiffness / k_B T, y = weight of a vortex, l = ln of the length)
       integrated from the lattice values; formula: K at the transition, on the largest length, is 2/pi
gl     one vortex in a superconductor: the Ginzburg-Landau equations with the magnetic field, solved along r.  Formulas: flux = h/2e; energy per length = (Phi0^2 / 4 pi mu0 lambda^2)(ln kappa + 0.497) for large kappa
   python vortex.py OUT.json
"""
import sys, json, numpy as np
from scipy.integrate import solve_bvp, solve_ivp, trapezoid
from numba import njit


@njit(cache=True)
def relax(a, on, sweeps):                                               # every arrow turns to the field of its neighbours, again and again (over-relaxed Gauss-Seidel)
    N = a.shape[0]
    for k in range(sweeps):
        big = 0.
        for i in range(1, N - 1):
            for j in range(1, N - 1):
                if not on[i, j]: continue
                s = c = 0.
                for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                    if on[x, y]: s += np.sin(a[x, y]); c += np.cos(a[x, y])
                d = np.arctan2(s, c) - a[i, j]; d -= 2 * np.pi * np.round(d / (2 * np.pi)); a[i, j] += 1.6 * d; big = max(big, abs(d))
        if big < 1e-9: break
    return k


def energy(a, on): return float((1 - np.cos(a[1:] - a[:-1]))[on[1:] & on[:-1]].sum() + (1 - np.cos(a[:, 1:] - a[:, :-1]))[on[:, 1:] & on[:, :-1]].sum())


def disc(R):
    n = int(R) + 2; c = np.arange(-n, n) + .5; x, y = np.meshgrid(c, c); r = np.hypot(x, y); on = r < R; a = np.arctan2(y, x); E0 = energy(a, on); k = relax(a, on, 60000); return E0, energy(a, on), k


def flow(K0, y0, lmax=60.):
    f = lambda l, u: [4 * np.pi ** 3 * u[1] ** 2, (2 - np.pi / u[0]) * u[1]]
    stop = lambda l, u: u[1] - .6; stop.terminal = True
    s = solve_ivp(f, (0, lmax), [1 / K0, y0], events=stop, rtol=1e-10, atol=1e-14, max_step=.2); return s.t, 1 / s.y[0], s.y[1]


def gl(kappa, n=1, Rm=None):                                            # lengths in xi. psi = f(r) e^{i n phi}, q(r) = n/r - 2 pi A/Phi0 (velocity of the pairs)
    Rm = Rm or 12 * max(1, kappa) + 12; r = np.unique(np.r_[np.geomspace(1e-3, 1, 200), np.linspace(1, Rm, 800)])
    def F(r, u): f, g, a, b = u; q = (n - a) / r; return [g, -g / r + q * q * f - f + f ** 3, b * r, -f * f * q / kappa ** 2]                    # a = r A 2pi/Phi0 (flux inside r / Phi0), b = field
    bc = lambda p, q: [p[0] - p[1] * r[0], q[0] - 1, p[2] - p[3] * r[0] ** 2 / 2, q[2] - n]
    s = solve_bvp(F, bc, r, [np.tanh(r / 1.6), 1 / 1.6 / np.cosh(r / 1.6) ** 2, n * (1 - np.exp(-(r / (kappa + 1)) ** 2 / 2)), n / (kappa + 1) ** 2 * np.exp(-(r / (kappa + 1)) ** 2 / 2)], tol=1e-8, max_nodes=200000); assert s.success, s.message
    r = np.geomspace(1e-3, Rm, 60000); f, g, a, b = s.sol(r); q = (n - a) / r
    e = trapezoid((g ** 2 + q * q * f * f + .5 * (1 - f * f) ** 2 + kappa ** 2 * b * b) * r, r)                                                    # in units Phi0^2 / (4 pi mu0 lambda^2)
    return r, f, a, b, f * f * q, e


if __name__ == '__main__':
    out = {}; Rs = [8, 12, 16, 24, 32, 48, 64, 96, 128]; E = [disc(R) for R in Rs]; k = np.polyfit(np.log(Rs[3:]), [e[1] for e in E[3:]], 1)
    print('disc: energy = %.4f ln R + %.4f   (formula pi = %.4f)' % (k[0], k[1], np.pi)); out['disc'] = dict(R=Rs, start=[e[0] for e in E], E=[e[1] for e in E], slope=k[0], c=k[1])
    y = lambda T: np.exp(-(np.pi ** 2 / 2) / T); T1, T2 = .3, 1.5                                                                                    # core energy pi^2/2 (Kosterlitz and Thouless 1973)
    end = lambda T: flow(1 / T, y(T))
    while T2 - T1 > 1e-9: Tm = (T1 + T2) / 2; l, K, q = end(Tm); T1, T2 = (Tm, T2) if q[-1] < .5 else (T1, Tm)
    F = {}
    for T in (.6 * T1, .8 * T1, .95 * T1, T1, 1.02 * T1, 1.1 * T1, 1.3 * T1): l, K, q = end(T); F['%.4f' % (T / T1)] = dict(T=T, l=l[::4].tolist(), K=K[::4].tolist(), y=q[::4].tolist())
    l, K, q = flow(1 / T1, y(T1), 400.); print('flow: transition at T = %.4f J, K on the largest length %.4f   (formula 2/pi = %.4f)' % (T1, K[q < .2][-1], 2 / np.pi)); out['flow'] = dict(Tc=T1, Kc=float(K[q < .2][-1]), lines=F)
    out['gl'] = []
    for kap in (1, 2, 5, 10, 20, 50):
        r, f, a, b, j, e = gl(kap); i = np.unique(np.searchsorted(r, np.r_[np.linspace(.01, 12, 160), np.linspace(12, r[-1] * .999, 60)])); out['gl'].append(dict(kappa=kap, e=float(e), flux=float(a[-1]), r=r[i].tolist(), f=f[i].tolist(), a=a[i].tolist(), b=b[i].tolist(), j=j[i].tolist()))
        print('kappa %3d: energy %.4f   (ln kappa + 0.497 = %.4f), flux %.4f h/2e' % (kap, e, np.log(kap) + .497, a[-1]))
    json.dump(out, open(sys.argv[1], 'w'))
