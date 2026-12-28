"""problems.py OUT.json : the numbers of the ten problems of Lecture 25, each found a second time without its formula

p1  two electrons without a sea in three dimensions: density of states N0 sqrt(x / w) up to w; the condition 1 = V N0 int sqrt(x/w) / (2x + E) dx has a solution only for N0 V > 1
p2  extra free energy of the odd electron at temperature T, from the two exact partition functions (even and odd numbers of broken pairs), against Delta - kT ln N_eff
p3  size of a pair hbar v / pi Delta in aluminium, with the speed corrected by the measured heat capacity, and the number of other pairs inside it
p4  charge of an excitation, eps / E, from the vector of the matrix [[eps, -D], [-D, -eps]]
p5  two rooms, both moved by mu: energy and time of the slow turning between even and odd
p7  three rooms: splitting |mu1 mu2 mu3| / (2t)^2 for small mu
p8  random mu_j, uniform between -W/2 and W/2 at t = Delta: the halves stay at the ends for W < 4 e t: rate of the decay per room from products of random numbers and from the smallest excitation energy of long chains
p9  peak of width Gam at the temperature T: height at zero voltage against the integral of a Lorentzian
p10 steps of Shapiro: a junction with friction in a radio wave of frequency f, solved in time: plateaus at U = m h f / 2e for pairs, only for even m when single electrons cross
Energies in units of t if no unit is given."""
import json, sys
import numpy as np
from scipy.integrate import quad
from scipy.linalg import solve_triangular
from scipy.optimize import brentq
from model import excitations

R = {}; KB = 8.617333e-5; HB = 6.582120e-16                                      # eV/K, eV s

# p1
f = lambda E: quad(lambda y: 2 * y * y / (2 * y * y + E), 0, 1)[0]               # x = w y^2
R['p1'] = dict(threshold=1 / f(0.), below=.9 * f(1e-9), bound=float(brentq(lambda E: 1.2 * f(E) - 1, 1e-9, 9))); print('p1: smallest N0 V that binds without a sea %.4f; at N0 V = 1.2: E_b = %.4f w' % (R['p1']['threshold'], R['p1']['bound']))


# p2: lead; density of states for both arrows from the measured heat capacity 2.98 mJ / mol K^2 = (pi^2 / 3) kB^2 N (it contains the drag of the lattice), 33 atoms per nm^3
D0 = 1.29e-3; N1 = 2.98e-3 / 6.022e23 * 3 / np.pi ** 2 / (KB * 1.602e-19 * KB); atoms = 33.; NF = N1 * atoms                       # states / (eV nm^3)


def free_odd(T, vol, D=D0):
    """F_odd - F_even: Z_even,odd = (prod (1 + q) +- prod (1 - q)) / 2 with q = exp(-E / kT) for every level"""
    k = KB * T; S = quad(lambda x: 2 * np.arctanh(np.exp((D - np.hypot(x, D)) / k) * np.exp(-D / k)) * np.exp(D / k), 0, 12 * np.sqrt(D * k) + 12 * k, limit=400)[0] * 2 * NF * vol * np.exp(-D / k)      # S = - ln prod tanh(E / 2kT)
    return 2 * k * np.arctanh(np.exp(-S)) if S > 1e-12 else k * (np.log(2) - np.log(S))


rows = []
for vol in (160., 160e9):
    for T in (.3, .5, .7, 1.3): N = vol * NF * np.sqrt(2 * np.pi * D0 * KB * T); rows.append([vol, T, free_odd(T, vol) / D0, 1 - KB * T * np.log(N) / D0, N])
star = brentq(lambda T: D0 - KB * T * np.log(160e9 * NF * np.sqrt(2 * np.pi * D0 * KB * T)), .1, 5); R['p2'] = dict(NF=NF, rows=rows, star=star, small=[[T, free_odd(T, 160.) / D0] for T in (1.3, 3., 5.)])
print('p2: lead has %.1f states per eV nm^3; volume, T, free energy / Delta exact, formula, N_eff:' % NF); [print('    %.0e nm^3  %.1f K  %.3f  %.3f  %.2e' % tuple(r)) for r in rows]; print('    the large piece forgets its number above %.2f K' % star)

# p3: aluminium: speed of a free electron at the surface 2.03e6 m/s, measured heat capacity 1.35 against .912 mJ / mol K^2 of free electrons, Delta = .18 meV, 60.3 atoms per nm^3
v = 2.03e6 * .912 / 1.35; xi = HB * v / np.pi / .18e-3 * 1e9; one = 1.35e-3 / 6.022e23 * 3 / np.pi ** 2 / (KB * 1.602e-19 * KB) * 60.3 / 2; many = xi ** 3 * one * .18e-3
R['p3'] = dict(xi=xi, pairs=many); print('p3: aluminium: speed %.2e m/s, hbar v / pi Delta = %.0f nm; pairs in a cube of this size: %.0e' % (v, xi, many))

# p4
r = []
for e in (-3., -1., 0., 1., 3.): E, u = np.linalg.eigh([[e, -1.], [-1., -e]]); r.append([e, float(E[1]), float(u[0, 1] ** 2 - u[1, 1] ** 2), e / np.hypot(e, 1)])
R['p4'] = r; print('p4: eps / Delta, E / Delta, charge from the vector, eps / E:', np.round(r, 4).tolist())

# p5
T0 = 12.; m = 6.; s = np.sqrt(m * m + T0 * T0) - T0; R['p5'] = dict(split=s, exact=float(excitations([m, m], T0, T0)[0]), time=HB / (s * 1e-6) * 1e9); print('p5: splitting %.3f micro eV (halves %.3f), hbar / splitting = %.2f ns' % (s, R['p5']['exact'], R['p5']['time']))

# p7
r = []
for m in ((.4, .3, .5), (.2, .15, .25), (.1, .075, .125)): r.append([float(excitations(m, 1., 1.)[0]), abs(np.prod(m)) / 4])
R['p7'] = r; print('p7: three rooms, splitting and |mu1 mu2 mu3| / 4:', [[float('%.3g' % x) for x in q] for q in r])

# p8
rng = np.random.default_rng(3); r = []
for W in (3., 4., 5., 6., 7., 8., 9., 10., 12., 14.):
    n = 80; g = []
    for _ in range(300): M = np.diag(-W * (rng.random(n) - .5)) - 2 * np.eye(n, k=-1); g.append(-np.log(np.linalg.norm(solve_triangular(M, np.eye(n), lower=True), 2)) / n)      # smallest singular value from the inverse, which is a table of products without cancellation
    r.append([W, float(np.mean(g)), float(min(0, np.log(W / 4) - 1))])
R['p8'] = dict(rows=r, border=float(4 * np.e)); m = [.7, -.4, 1.1, .3, -.9, .5]; same = 1 / np.linalg.norm(solve_triangular(np.diag(-np.array(m)) - 2 * np.eye(6, k=-1), np.eye(6), lower=True), 2); print('p8: test of the inverse: %.9f %.9f' % (same, excitations(m, 1., 1.)[0])); print('p8: W, mean of ln(E_1) per room, ln(W / 4) - 1 (or 0):', np.round(r, 3).tolist(), ' border 4 e = %.2f' % (4 * np.e))

# p9: a half sits in its room as (electron + hole) / sqrt 2 and leaves it at the rate Gam / hbar: conductance 2 / (1 + (2 eV / Gam)^2)
gam, kt = 4., 86.17 * .045; h = quad(lambda x: 2 / (1 + (2 * x / gam) ** 2) / (4 * kt * np.cosh(x / 2 / kt) ** 2), -40 * kt, 40 * kt)[0]; R['p9'] = dict(height=h); print('p9: height of the peak at 45 mK for Gam = 4 micro eV: %.3f e^2/h' % h)


# p10: a junction fed with the current i + i1 sin(W s) (units: the largest current of the junction, time hbar / (2 e R I0)); all friction, no inertia:  d phi / ds = i + i1 sin(W s) - a sin(phi) - b sin(phi / 2)
def steps(a, b, W=.5, i1=1.2, grid=np.linspace(0, 2.4, 481), ds=.05, wait=30, count=40):
    n = int(round(2 * np.pi / W / ds)); ds = 2 * np.pi / W / n; f = lambda x, s: grid + i1 * np.sin(W * s) - a * np.sin(x) - b * np.sin(x / 2); x = np.zeros_like(grid)
    for k in range((wait + count) * n):
        if k == wait * n: x0 = x.copy()
        s = k * ds; k1 = f(x, s); k2 = f(x + ds / 2 * k1, s + ds / 2); k3 = f(x + ds / 2 * k2, s + ds / 2); x = x + ds / 6 * (k1 + 2 * k2 + 2 * k3 + f(x + ds * k3, s + ds))
    v = (x - x0) / (2 * np.pi * count); return [float((abs(v - m) < 2e-3).sum() * (grid[1] - grid[0])) for m in range(1, 5)]                      # width in current of the steps where phi turns m times in a period of the wave, that is U = m h f / 2e


one, two = steps(1., 0.), steps(0., 1.); mixed = steps(.15, 1.); R['p10'] = dict(pairs=one, single=two, both=mixed, first=[4.135667696e-15 * 3e9 / 2 * 1e6, 4.135667696e-15 * 3e9 * 1e6])
print('p10: width of the steps U = m h f / 2e, m = 1 ... 4: pairs', [round(v, 3) for v in one], ' single electrons', [round(v, 3) for v in two], ' both', [round(v, 3) for v in mixed], '; first step at 3 GHz: %.1f and %.1f microvolt' % tuple(R['p10']['first']))
json.dump(R, open(sys.argv[1], 'w'))
