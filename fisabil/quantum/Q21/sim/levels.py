"""Energy levels of three circuits, straight from the Schroedinger equation.
1. the experiment of 1985: a current-biased Josephson junction, no fitted number
2. a coil and a capacitor (LC): equal steps
3. the transmon: Cooper pairs on an island, in the basis of the number of pairs n
Units: energies in GHz (energy / h).  python levels.py out.json"""
import json, sys
import numpy as np
from scipy.linalg import eigh_tridiagonal
h, e, kB = 6.62607015e-34, 1.602176634e-19, 1.380649e-23
F0 = h / (2 * e); hb = h / (2 * np.pi)

def tilted(I, I0, C, nlev=4, pts=4000):
    """levels in the well U = -(I0 cos d + I d) F0/2pi; every wave function is set to zero where, behind the barrier, U equals its own energy (as in the paper)"""
    c = F0 / (2 * np.pi); U = lambda d: -(I0 * np.cos(d) + I * d) * c / h / 1e9
    d0 = np.arcsin(I / I0); top = np.pi - d0; low, bar = U(d0), U(top); kin = hb ** 2 / (2 * C * c ** 2) / h / 1e9; out = []
    left = d0 - 3.2 * (top - d0)
    for n in range(nlev):
        E = low + (bar - low) * .5
        for _ in range(25):
            if E >= bar: return out, bar - low
            s = np.linspace(top, top + 3 * (top - d0), 20001); wall = s[np.argmax(U(s) < E)]
            x, dx = np.linspace(left, wall, pts + 2, retstep=True); x = x[1:-1]
            new = eigh_tridiagonal(2 * kin / dx ** 2 + U(x), -kin / dx ** 2 * np.ones(pts - 1), select='i', select_range=(n, n))[0][0]
            if abs(new - E) < 1e-7: break
            E = new
        out.append(E - low)
    return out, bar - low

def berkeley(I0=30.572e-6, C=47.0e-12, f=2.0, span=(30.38, 30.50), n=41):
    Is = np.linspace(*span, n); rows = []
    for I in Is:
        E, B = tilted(I * 1e-6, I0, C); rows.append([I] + [E[k + 1] - E[k] if len(E) > k + 1 else None for k in range(3)] + [B])
    cross = []
    for k in range(3):
        v = [(r[0], r[k + 1]) for r in rows if r[k + 1]]
        cross.append(next((round(a[0] + (b[0] - a[0]) * (a[1] - f) / (a[1] - b[1]), 4) for a, b in zip(v, v[1:]) if a[1] >= f > b[1]), None))
    return rows, cross

def lc(f=5.0, n=6, pts=3000):
    """oscillator with frequency f: kinetic part -f/2 d2/dx2, potential f/2 x^2"""
    x, dx = np.linspace(-9, 9, pts + 2, retstep=True); x = x[1:-1]
    return eigh_tridiagonal(f / dx ** 2 + f / 2 * x ** 2, -f / 2 / dx ** 2 * np.ones(pts - 1), select='i', select_range=(0, n - 1))[0]

def transmon(EJ, EC, ng=0., N=25, k=6, vec=False):
    """H = 4 EC (n - ng)^2 - EJ/2 (|n><n+1| + |n+1><n|)"""
    n = np.arange(-N, N + 1); r = eigh_tridiagonal(4 * EC * (n - ng) ** 2, -EJ / 2 * np.ones(2 * N))
    return (r[0][:k], r[1][:, :k], n) if vec else r[0][:k]

if __name__ == '__main__':
    R = {}
    rows, cross = berkeley(); R['berkeley'] = rows; R['cross'] = cross
    # the error bars of the paper: C = 47 +- 3 pF
    R['cross_lo'] = berkeley(C=50e-12)[1]; R['cross_hi'] = berkeley(C=44e-12)[1]
    b = tilted(30.42e-6, 30.572e-6, 47e-12); R['well'] = [list(b[0]), b[1]]
    R['wells'] = [[I] + (lambda r: [list(r[0]), r[1]])(tilted(I * 1e-6, 30.572e-6, 47e-12)) for I in cross]   # the three wells in which one step is 2 GHz
    R['lc'] = list(lc())
    EC, EJ = .25, 12.5; E = transmon(EJ, EC); R['transmon'] = list(E - E[0]); R['f01'] = E[1] - E[0]; R['f12'] = E[2] - E[1]
    R['formula'] = [np.sqrt(8 * EJ * EC) - EC, -EC]
    E3, V3, n3 = transmon(EJ, EC, vec=True); ph = np.linspace(-np.pi, np.pi, 121); R['n0'] = [[int(k), p] for k, p in zip(n3, V3[:, 0] ** 2) if abs(k) <= 6]
    R['phi'] = [list(abs(np.exp(1j * np.outer(ph, n3)) @ V3[:, m]) ** 2 / 2 / np.pi) for m in range(3)]
    R['ng'] = {str(r): [[ng] + list((transmon(r, 1., ng)[:3])) for ng in np.linspace(-1, 1, 81)] for r in (1, 5, 20, 50)}
    # the same qubit frequency 5 GHz for every ratio: charge dispersion and anharmonicity
    ratio = []
    for r in list(np.geomspace(1, 100, 25)) + [50.]:
        a, b = transmon(r, 1., 0.), transmon(r, 1., .5); s = 5 / (((a[1] - a[0]) + (b[1] - b[0])) / 2)
        ratio.append([r, abs((a[1] - a[0]) - (b[1] - b[0])) * s, ((a[2] - a[1]) - (a[1] - a[0])) * s if r > 9 else None, ((b[2] - b[1]) - (b[1] - b[0])) * s, s])
    R['ratio'] = ratio
    R['heat'] = [[T, float(np.exp(-h * R['f01'] * 1e9 / kB / T))] for T in (.02, .05, .1, .3, 1, 4, 300)]
    json.dump(R, open(sys.argv[1], 'w'), default=float)
    print('crossings', cross, R['cross_lo'], R['cross_hi']); print('well', R['well']); print('lc', np.diff(R['lc'])); print('f01 f12', R['f01'], R['f12'], R['formula'])
    for r in ratio[::6] + ratio[-1:]: print(r)
    print(R['heat'])
