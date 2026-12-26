"""shake.py OUT.json: how a laboratory gives the shortcuts their angle. The sheet is shaken (Zurich 2014) or lit by light whose field turns (Hamburg 2020). In both cases every electron feels a push that goes round
in a circle, so its momentum goes round in a small circle too: k(tau) = k + a (cos w tau, turn sin w tau), a = (push amplitude) b / (hbar w).

1. tips     the shaken sheet with the first atom raised by m: evolution over one period with 240 short steps, no average and no expansion. Gap at each tip and the whole number of the lower band
            against m, for shaking to and fro (line) and round in both senses. Theory: to and fro changes nothing for the second guard, so the two tips close together; round, one closes earlier.
2. curve    the mass that the shaking round gives to a tip of the bare sheet. Theory (first order in 1 / w): 3 sqrt(3) s, s = (t^2 / hbar w) sum_n (2 / n) J_n(a)^2 sin(2 pi n / 3), an imaginary shortcut: phi = 90 degrees.
3. light    one Dirac cone in turning light, at the tip: evolution over one period against the exact answer of the turning frame (Lecture 4): m = sqrt((hbar w / 2)^2 + W^2) - hbar w / 2, W = hbar v a / b.
            With the numbers of the Hamburg experiment.
Units of haldane.py; hbar w = 9 t for the sheet, larger than all energies in it."""
import json, sys, time
from math import pi, sqrt
import numpy as np
from haldane import A1, A2, TIP, V, steps, tiles

t0 = time.time(); R = {}; OM = 9.; SENSE = float(np.sign(np.linalg.det(np.array([A1, A2]))))


def period(field, w, n=240):
    """product of n short evolutions exp(- i H dtau) over one period; field(tau) gives dx, dy, dz of the cloth. Result: the 2 x 2 matrix as (a, b) with U = [[a, b], [-b*, a*]]"""
    dt = 2 * pi / w / n; a, b = 1., 0.
    for i in range(n):
        dx, dy, dz = field((i + .5) * dt); e = np.sqrt(dx * dx + dy * dy + dz * dz) + 1e-300; c, s = np.cos(e * dt), np.sin(e * dt) / e; p, q = c - 1j * s * dz, -1j * s * (dx - 1j * dy); a, b = p * a - q * np.conj(b), p * b + q * np.conj(a)
    return a, b


def quasi(a, b, w):
    """U = exp(- i T (d . sigma)): the effective cloth d, with |d| T between 0 and pi"""
    c = np.clip(a.real, -1, 1); g = np.arccos(c); s = np.sin(g); s = np.where(np.abs(s) < 1e-14, 1e-14, s); T = 2 * pi / w; nz, nx, ny = -a.imag / s, -b.imag / s, -b.real / s; return g / T * nx, g / T * ny, g / T * nz


def sheet(kx, ky, m, a, how):
    def f(tau):
        c, s = a * np.cos(OM * tau), a * np.sin(OM * tau); q = {'line': (c, 0.), 'left': (c, s), 'right': (c, -s)}[how]; k = np.stack([kx + q[0], ky + q[1]], -1); k1, k2 = steps(k)
        z = (1 + np.exp(1j * k1) + np.exp(1j * k2)) * np.exp(-1j * k[..., 1]); return -z.real, -z.imag, m                    # true places of the atoms: the second one stands one bridge above the first
    return f


def cloth(kx, ky, m, a, how): return quasi(*period(sheet(np.asarray(kx, float), np.asarray(ky, float), m, a, how), OM), OM)
def mass(d): return float(np.sign(d[2]) * np.sqrt(sum(np.real(x)**2 for x in d)))                                             # half the gap; the sign says which atom carries the lower state. (During the period the arrow d nods a little; its length does not depend on the moment at which the period begins)
def gap(k, m, a, how): d = cloth(k[0], k[1], m, a, how); return 2 * float(np.sqrt(sum(x * x for x in d)))


def chern(m, a, how, n=30):
    from haldane import low
    q = (np.arange(n) + .5) / n; G = 2 * pi * np.linalg.inv(np.array([A1, A2])).T; X, Y = np.meshgrid(np.arange(n + 1) / n + .5 / n, np.arange(n + 1) / n + .5 / n, indexing='ij'); k = X[..., None] * G[0] + Y[..., None] * G[1]; u = low(*cloth(k[..., 0], k[..., 1], m, a, how))
    u[..., 1] = u[..., 1] * np.exp(1j * k[..., 1]); return SENSE * float(tiles(u, False).sum()) / 2 / pi                       # back to the phase of the house, in which the cloth closes


def shortcut(a):
    from scipy.special import jv
    return sum(2 / n * jv(n, a)**2 * np.sin(2 * pi * n / 3) for n in range(1, 12)) / OM


if __name__ == '__main__':
    from scipy.optimize import minimize
    from scipy.special import jv
    A = 1.; m0 = 3 * sqrt(3) * shortcut(A); R.update(a=A, w=OM, m0=m0, tips=[]); print('shaking round with a = %.1f: theory s = %.4f t, 3 sqrt3 s = %.4f t; bridges weakened to J0(a) = %.3f t' % (A, shortcut(A), m0, jv(0, A)))
    for how in ('line', 'left', 'right'):
        for m in np.linspace(-2, 2, 17) * m0:
            g = []
            for s in (1, -1):
                k = s * TIP
                if how == 'line': r = minimize(gap, k, (m, A, how), method='Nelder-Mead', options=dict(xatol=1e-5, fatol=1e-9, initial_simplex=[k, k + [.15, 0], k + [0, .1]])); g.append(float(r.fun))                                   # to and fro makes the bridges unequal: the tip moves (Lecture 15), so look for it
                else: g.append(gap(k, m, A, how))
            R['tips'].append([how, float(m / m0), *g, chern(m, A, how) if min(g) > .02 else None])
        r = [x for x in R['tips'] if x[0] == how]; print('%-6s first tip closes at m = %+.2f m0, second tip at %+.2f m0; whole numbers against m: %s' % (how, *[r[int(np.argmin([x[c] for x in r]))][1] for c in (2, 3)], [None if x[4] is None else round(x[4], 6) + 0. for x in r]))
    R['curve'] = [[float(a), mass(cloth(*TIP, 0., a, 'left')) if a else 0., mass(cloth(*-TIP, 0., a, 'left')) if a else 0., 3 * sqrt(3) * shortcut(a)] for a in np.linspace(0, 1.6, 17)]
    for r in R['curve'][4::4]: print('a = %.1f: masses at the tips %+.4f %+.4f, theory +- %.4f' % tuple(r))
    R['light'] = []
    for x in np.linspace(0, .8, 17):                                                                                         # W / (hbar w)
        for valley in (1, -1): d = quasi(*period(lambda tau: (valley * x * np.cos(tau) + 0j, x * np.sin(tau) + 0j, 0.), 1., 2000), 1.); R['light'].append([float(x), valley, mass(d) if x else 0., sqrt(.25 + x * x) - .5])
    print('cone in turning light, W / hbar w = %.1f: masses %+.5f and %+.5f hbar w at the two tips, exact %.5f' % (*R['light'][16][:1], R['light'][16][2], R['light'][17][2], R['light'][16][3]), '; largest difference %.1e' % max(abs(abs(r[2]) - r[3]) for r in R['light']))
    hw, E, v, e, hbar = .191, 2.6e7, 1.0e6, 1.602176634e-19, 1.054571817e-34; w = hw * e / hbar; W = v * E / w; m = sqrt(hw**2 / 4 + W * W) - hw / 2; R['hamburg'] = [hw, E, v, W, m]; print('Hamburg 2020: hbar w = %.0f meV, field in the sheet %.1e V/m: W = %.0f meV, gap 2 m = %.0f meV (their calculation: 69 meV)' % (1e3 * hw, E, 1e3 * W, 2e3 * m))
    json.dump(R, open(sys.argv[1], 'w'), separators=(',', ':')); print('%.0f s' % (time.time() - t0))
