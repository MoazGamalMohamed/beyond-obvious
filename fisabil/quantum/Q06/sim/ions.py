"""ions.py : two (and four) ions that share one vibration, and one laser pulse on all of them (Lecture 6, steps 3 and 4).
python3 ions.py MEASURED.json OUT.json

    i d|Psi>/dt = 2 pi H(t) |Psi>
    H(t) = nu n + W cos(2 pi (nu - d) t) sum_j ( s+_j exp(i eta e_j (a + a')) + h.c. )        first pulse: two frequencies, nu - d above and nu - d below the frequency of one ion
    H    = nu n + W/2              sum_j ( s+_j exp(i phi) exp(i eta e_j (a + a')) + h.c. )   second pulse: the frequency of one ion, its phase phi is ours to choose

n counts the quanta of the shared vibration, a takes one away; e_j = +1, -1, +1, -1: neighbours move against each other. The full exponential is kept.
Nothing in this file knows a gate, a pair state or a rule about entanglement. Numbers of the experiment: C. A. Sackett et al., Nature 404, 256 (2000): nu = 8.8 MHz, W = 0.5 MHz, eta = 0.23/sqrt(N), d = 2 eta W.
MEASURED.json holds the points of its Figure 2."""
import json, sys
import numpy as np

NU, W, ETA, LEVELS = 8.8, .5, .23, 9


def ions(N):
    """everything that does not depend on time, for N ions"""
    eta = ETA / N ** .5; a = np.diag(np.arange(1, LEVELS) ** .5, 1); x = a + a.T; e, V = np.linalg.eigh(x); up = np.array([[0, 0], [1, 0]]); S = np.zeros((2 ** N * LEVELS,) * 2, complex); size = 2 ** N
    for j in range(N):
        kick = (V * np.exp(1j * eta * (-1) ** j * e)) @ V.T; S += np.kron(np.kron(np.kron(np.eye(2 ** j), up), np.eye(2 ** (N - 1 - j))), kick)
    return eta, S, np.tile(np.arange(LEVELS), size), size


def pulse(psi, M, vib, time, wave, dt=.0015):
    """psi: columns; H(t) = nu vib + wave(t) M"""
    n = int(np.ceil(time / dt)); dt = time / n; m, U = np.linalg.eigh(M); half = np.exp(-1j * np.pi * NU * vib * dt)[:, None]; Ud = U.conj().T
    for k in range(n): psi = half * (U @ (np.exp(-2j * np.pi * m * wave((k + .5) * dt) * dt)[:, None] * (Ud @ (half * psi))))
    return psi


def experiment(N, angles):
    eta, S, vib, size = ions(N); M = S + S.conj().T; d = 2 * eta * W; T = 1 / d; psi = np.zeros((size * LEVELS, 1), complex); psi[0] = 1      # all ions 0, no vibration
    psi = pulse(psi, M, vib, T, lambda t: W * np.cos(2 * np.pi * (NU - d) * t)); p = (np.abs(psi.reshape(size, LEVELS)) ** 2).sum(1); ones = np.array([bin(k).count('1') for k in range(size)]); sign = (-1.) ** ones
    rho = psi.reshape(size, LEVELS) @ psi.reshape(size, LEVELS).conj().T; coin = np.zeros((size * LEVELS, 2), complex); coin[0, 0] = coin[(size - 1) * LEVELS, 1] = 1; rows = []
    for phi in angles:
        A = S * np.exp(1j * np.radians(phi)); A = A + A.conj().T; both = pulse(np.hstack([psi, coin]), A, vib, 1 / (4 * W), lambda t: W / 2); q = (np.abs(both.reshape(size, LEVELS, 3)) ** 2).sum(1); par = sign @ q; rows.append([phi, float(par[0]), float((par[1] + par[2]) / 2), float(sum(q[k, 0] for k in range(size) if k < size // 2))])
    return {'N': N, 'eta': eta, 'd': d, 'T': T, 'vibration_left': float(1 - (np.abs(psi.reshape(size, LEVELS)[:, 0]) ** 2).sum()), 'by_ones': [float(p[ones == k].sum()) for k in range(N + 1)], 'link': float(abs(rho[0, -1])), 'rows': rows}


def fit(rows, n):
    a = np.radians([r[0] for r in rows]); y = np.array([r[1] for r in rows]); A = np.c_[np.cos(n * a), np.sin(n * a), np.ones_like(a)]; c = np.linalg.lstsq(A, y, rcond=None)[0]; return float(np.hypot(c[0], c[1])), float(np.degrees(np.arctan2(c[1], c[0])) / n)


if __name__ == '__main__':
    measured = json.load(open(sys.argv[1])); out = {'measured': measured, 'NU': NU, 'W': W, 'ETA': ETA}
    for N, key, step in ((2, 'two', 10), (4, 'four', 10)):
        r = experiment(N, range(0, 361, step)); r['fit'] = fit(r['rows'], N); r['lab'] = fit(measured[key], N); out[key] = r
        print('%d ions: pulse of %.2f microseconds; probabilities for 0, 1, .. ions in state 1: %s; vibration left %.4f' % (N, r['T'], np.round(r['by_ones'], 3), r['vibration_left']))
        print('   second pulse: the signal goes as cos(%d phi) with amplitude %.3f (in Boulder %.3f); a coin gives at most %.4f; one ion alone is in state 0 with probability %.3f to %.3f' % (N, r['fit'][0], r['lab'][0], max(abs(x[2]) for x in r['rows']), min(x[3] for x in r['rows']), max(x[3] for x in r['rows'])))
    json.dump(out, open(sys.argv[2], 'w'))
