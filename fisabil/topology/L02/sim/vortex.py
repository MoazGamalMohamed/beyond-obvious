"""vortex.py: what one zero costs. Four independent calculations, each against its formula.

disc   one vortex in a disc cut from the lattice of xy.py (radius R = sqrt(number of arrows / pi)); the arrows are relaxed to the lowest energy.  Formula: E = pi n^2 ln R + constant
rest   the same relaxation as a film: a vortex among disturbed arrows comes to rest (n = 1); a double vortex (n = 2) splits in two, and the two run apart
flow   the equations of Kosterlitz:  dK^-1/dl = 4 pi^3 y^2,  dy/dl = (2 - pi K) y   (K = stiffness / k_B T, y = weight of a vortex, l = ln of the length)
       integrated from the lattice values. Formulas: the transition where C = 2 pi^3 y^2 - 2/K - pi ln K has its lowest end value; K there, on the largest length, is 2/pi
gl     one vortex in a superconductor: the Ginzburg-Landau equations with the magnetic field, solved along r.  Formulas: flux = h/2e; energy per length = (Phi0^2 / 4 pi mu0 lambda^2)(ln kappa + 0.497) for large kappa
   python vortex.py OUT.json [disc rest flow gl]      (all four, or only the parts named; about 2 minutes on one core)
"""
import sys, os, json, base64, numpy as np
from scipy.optimize import brentq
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


def disc(R, n=1):                                                       # energy before and after the arrows have settled (n = 2 is only measured before: it does not stay)
    m = int(R) + 2; c = np.arange(-m, m) + .5; x, y = np.meshgrid(c, c); on = np.hypot(x, y) < R; a = n * np.arctan2(y, x); E0 = energy(a, on); k = relax(a, on, 60000) if n == 1 else 0; return float((on.sum() / np.pi) ** .5), E0, energy(a, on), k


@njit(cache=True)
def settle(a, steps, dt):                                               # arrows with friction: d theta/d tau = sum of sin(theta_neighbour - theta), free edges
    N = a.shape[0]; b = a.copy()
    for _ in range(steps):
        for i in range(N):
            for j in range(N):
                s = 0.
                if i: s += np.sin(a[i - 1, j] - a[i, j])
                if j: s += np.sin(a[i, j - 1] - a[i, j])
                if i < N - 1: s += np.sin(a[i + 1, j] - a[i, j])
                if j < N - 1: s += np.sin(a[i, j + 1] - a[i, j])
                b[i, j] = a[i, j] + dt * s
        a[:] = b


def rest(n, N, noise, T, frames, seed):                                 # film of the settling: frames spaced evenly in tau
    c = np.arange(N) - (N - 1) / 2; x, y = np.meshgrid(c, c); a = n * np.arctan2(y, x) + noise * np.random.default_rng(seed).standard_normal((N, N)); F = []; dt = .05
    for k in range(frames): F.append((np.mod(a, 2 * np.pi) / (2 * np.pi) * 256).astype(np.uint8)); settle(a, int(T / frames / dt), dt)
    return F


def flow(K0, y0, lmax=60., step=.2):
    if y0 < 1e-12: return np.array([0., lmax]), np.array([K0, K0]), np.array([y0, 0.])                                                            # too cold: no vortices at all
    f = lambda l, u: [4 * np.pi ** 3 * u[1] ** 2, (2 - np.pi / u[0]) * u[1]]
    free = lambda l, u: u[1] - .6; free.terminal = True                  # vortices everywhere: the equations end here
    none = lambda l, u: u[1] - 1e-12; none.terminal = True               # no vortices left: K stays as it is
    s = solve_ivp(f, (0, lmax), [1 / K0, y0], events=(free, none), rtol=1e-10, atol=1e-14, max_step=step); return s.t, 1 / s.y[0], s.y[1]


def gl(kappa, n=1, Rm=None):                                            # lengths in xi. psi = f(r) e^{i n phi}, q(r) = n/r - 2 pi A/Phi0 (velocity of the pairs)
    Rm = Rm or 12 * max(1, kappa) + 12; r = np.unique(np.r_[np.geomspace(1e-3, 1, 200), np.linspace(1, Rm, 800)])
    def F(r, u): f, g, a, b = u; q = (n - a) / r; return [g, -g / r + q * q * f - f + f ** 3, b * r, -f * f * q / kappa ** 2]                    # a = r A 2pi/Phi0 (flux inside r / Phi0), b = field
    bc = lambda p, q: [p[0] - p[1] * r[0], q[0] - 1, p[2] - p[3] * r[0] ** 2 / 2, q[2] - n]
    s = solve_bvp(F, bc, r, [np.tanh(r / 1.6), 1 / 1.6 / np.cosh(r / 1.6) ** 2, n * (1 - np.exp(-(r / (kappa + 1)) ** 2 / 2)), n / (kappa + 1) ** 2 * np.exp(-(r / (kappa + 1)) ** 2 / 2)], tol=1e-8, max_nodes=200000); assert s.success, s.message
    r = np.geomspace(1e-3, Rm, 60000); f, g, a, b = s.sol(r); q = (n - a) / r
    e = trapezoid((g ** 2 + q * q * f * f + .5 * (1 - f * f) ** 2 + kappa ** 2 * b * b) * r, r)                                                    # in units Phi0^2 / (4 pi mu0 lambda^2)
    return r, f, a, b, f * f * q, e


if __name__ == '__main__':
    P = sys.argv[2:] or ['disc', 'rest', 'flow', 'gl']; out = json.load(open(sys.argv[1])) if os.path.exists(sys.argv[1]) else {}
    if 'disc' in P:
        Rs = [8, 12, 16, 24, 32, 48, 64, 96, 128]; E = [disc(R) for R in Rs]; E2 = [disc(R, 2) for R in Rs]; fit = lambda e, c: np.polyfit(np.log([x[0] for x in e[3:]]), [x[c] for x in e[3:]], 1); k, k2 = fit(E, 2), fit(E2, 1)
        print('disc: energy = %.4f ln R + %.4f   (formula pi = %.4f);  double vortex %.4f ln R   (formula 4 pi = %.4f)' % (*k, np.pi, k2[0], 4 * np.pi)); out['disc'] = dict(R=[e[0] for e in E], start=[e[1] for e in E], E=[e[2] for e in E], slope=k[0], c=k[1], E2=[e[1] for e in E2], slope2=k2[0], c2=k2[1])
    if 'rest' in P: b64 = lambda F: base64.b64encode(np.array(F, np.uint8).tobytes()).decode(); out['rest'] = dict(N=25, frames=90, a=b64(rest(1, 25, .9, 18., 90, 3))); out['split'] = dict(N=33, frames=120, a=b64(rest(2, 33, .02, 260., 120, 5)))
    if 'flow' in P:
        y = lambda T: np.exp(-(np.pi ** 2 / 2) / T); T1, T2 = .8, 1.8                                                                                # core energy pi^2/2 (Kosterlitz and Thouless 1973)
        while T2 - T1 > 1e-8: Tm = (T1 + T2) / 2; q = flow(1 / Tm, y(Tm), 1e5, 1e4)[2]; T1, T2 = (Tm, T2) if q[-1] < .5 else (T1, Tm)
        C = lambda K, y: 2 * np.pi ** 3 * y * y - 2 / K - np.pi * np.log(K); Ti = brentq(lambda T: C(1 / T, y(T)) - C(2 / np.pi, 0), 1, 1.8); Kf = lambda T: flow(1 / T, y(T), 1e5, 1e4)[1][-1]                   # Kf: stiffness / k_B T on the largest length
        ep = np.array([1e-3, 3e-4, 1e-4, 3e-5]); w = np.polyfit(ep ** .5, [Kf(T1 * (1 - e)) for e in ep], 2)
        print('flow: transition at T = %.6f J (from the constant C: %.6f); K on the largest length tends to %.4f   (formula 2/pi = %.4f)' % (T1, Ti, w[-1], 2 / np.pi)); Ts = T1 * np.r_[np.linspace(.02, .9, 23), 1 - np.geomspace(.08, 1e-6, 17)]; F = {}
        for T in (.6 * T1, .8 * T1, .95 * T1, T1, 1.02 * T1, 1.1 * T1, 1.3 * T1): l, K, q = flow(1 / T, y(T)); F['%.4f' % (T / T1)] = dict(T=T, l=l[::4].tolist(), K=K[::4].tolist(), y=q[::4].tolist())
        out['flow'] = dict(Tc=T1, Kc=float(w[-1]), T=Ts.tolist(), Js=[float(Kf(T) * T) for T in Ts], lines=F)
    if 'gl' in P:
        out['gl'] = []
        for kap in (1, 2, 5, 10, 20, 50):
            r, f, a, b, j, e = gl(kap); i = np.unique(np.searchsorted(r, np.r_[np.linspace(.01, 12, 160), np.linspace(12, r[-1] * .999, 60)])); out['gl'].append(dict(kappa=kap, e=float(e), flux=float(a[-1]), r=r[i].tolist(), f=f[i].tolist(), a=a[i].tolist(), b=b[i].tolist(), j=j[i].tolist()))
            print('kappa %3d: energy %.4f   (ln kappa + 0.497 = %.4f), flux %.4f h/2e' % (kap, e, np.log(kap) + .497, a[-1]))
    json.dump(out, open(sys.argv[1], 'w'))
