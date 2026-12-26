"""steps.py OUT.json: the honeycomb in a magnetic field, from its bridges alone. The field turns the clock on every bridge (Lecture 14), nothing else changes.

1. ladder   real fields from 1 to 15 tesla: the energies next to zero. Theory: E_N = +- v sqrt(2 e hbar B N), N = 0, 1, 2 ... and one step at zero in every field.
2. count    how many states lie below each gap, for many fields; the slope is the whole number C (Streda, Lecture 14). Theory for one spin: C = 2 N + 1.
3. chern    the same number from the states themselves: the phase round every tile of the doughnut, summed (Lecture 7).
4. zero     where does the step at zero live? Theory: electrons of one valley on the second atoms only, of the other valley on the first atoms only.
5. raised   the first atom raised by m, the second lowered. Theory: E = +- sqrt(m^2 + E_N^2) for N > 0, and the zero step splits: -m in one valley, +m in the other.
Row j of the sheet is a chain with the bridges 1 and tau_j = 2 cos(sqrt(3) k_x / 2 - pi phi (j + 5/6)), phi = flux through one house in units of h / e, field towards us, charge -e."""
import json, sys, time
from math import pi, sqrt
import numpy as np
from scipy.linalg import eigh, eigh_tridiagonal
from honey import B_NM, E, HBAR, HOUSE, KB, T_EV, V

FLUX = 2 * pi * HBAR / E / (HOUSE * (B_NM * 1e-9)**2)                                                                         # tesla for one flux quantum through one house
tau = lambda j, kx, phi: 2 * np.cos(sqrt(3) * kx / 2 - pi * phi * (j + 5 / 6))
rule = lambda n, phi: V * np.sqrt(2 * n * 2 * pi * phi / HOUSE)                                                                # theory: v sqrt(2 N) / l with 1 / l^2 = 2 pi phi / house


def chain(phi, kx, rows, m=0., j0=0):
    """diagonal and side diagonal of the open chain psi1(0), psi2(0), psi1(1), ..."""
    d = np.tile([m, -m], rows).astype(float); s = np.empty(2 * rows - 1); s[::2] = -1.; s[1::2] = -tau(np.arange(rows - 1) + j0, kx, phi); return d, s


def near(phi, top, m=0.):
    """energies within +- top of zero, and the states, for a chain long enough for both valleys. The chain is cut where tau = 0 or 2, far from both"""
    rows = int(round(1 / phi)); j0 = int(round(-.5 * rows)); d, s = chain(phi, 0., rows, m, j0); e, u = eigh_tridiagonal(d, s, select='v', select_range=(-top, top)); return e, u.reshape(rows, 2, -1), np.arange(rows) + j0


def ring(phi_p, q, kx, ky):
    """one magnetic house of q rows, closed with the angle ky. After q rows tau has gone through p half turns: sign (-1)^p"""
    j = np.arange(q); t = tau(j, kx, phi_p / q); H = np.zeros((2 * q, 2 * q), complex); H[2 * j + 1, 2 * j] = -1; n = 2 * ((j + 1) % q); f = np.ones(q, complex); f[-1] = np.exp(1j * ky) * (-1)**phi_p; H[2 * j + 1, n] += -t * f; return H + H.conj().T


if __name__ == '__main__':
    t0 = time.time(); R = {}; print('one flux quantum through one house: %.0f tesla' % FLUX)
    # 1. ladder
    R['ladder'] = []
    for B in range(1, 16):
        phi = B / FLUX; e, u, j = near(phi, 3.4 * rule(1, phi)); inner = np.array([(np.abs(u[:, :, i])**2)[len(j) // 50:-len(j) // 50].sum() > .5 for i in range(len(e))]); e = e[inner]; N = np.arange(0, 11); got = [float(np.abs(np.abs(e) - rule(n, phi)).min()) for n in N]
        l = np.array([e[np.argmin(np.abs(e - rule(n, phi)))] for n in N]); R['ladder'].append([B, (l * T_EV).tolist(), (rule(N, phi) * T_EV).tolist(), [int((np.abs(e - x) < .02 * rule(1, phi)).sum()) for x in l[:6]]])
    B, l, f, n = R['ladder'][9]; print('10 tesla: E_1 ... E_4 = %s eV, formula %s eV; E_1 / k_B = %.0f K; zero step at %.0e eV; states of each step in the chain: %s' % (np.round(l[1:5], 4), np.round(f[1:5], 4), l[1] * E / KB, abs(l[0]), n)); print('largest difference from the formula, all fields, N <= 4: %.2f %%' % (100 * max(abs(a / b - 1) for r in R['ladder'] for a, b in zip(r[1][1:5], r[2][1:5]))))
    # 2. count
    R['count'] = []; qs = [150, 170, 190, 210, 230, 250]; below = []
    for q in qs:
        e = np.sort(np.linalg.eigvalsh(ring(1, q, .3, .7))); g = [q + 1 + 2 * n for n in range(-3, 3)]; below.append([x / q for x in g]); gaps = [e[x] - e[x - 1] for x in g]; assert min(gaps) > 20 * max(e[x - 1] - e[x - 2] for x in g[1:])
    for i in range(6): c = np.polyfit([1 / q for q in qs], [b[i] for b in below], 1); R['count'].append([i - 3, float(c[0]), float(c[1])]); print('gap %+d: states below it = %.4f x flux + %.4f' % (i - 3, *c))
    # 3. chern
    q, M = 15, 48; a = np.arange(2 * M) * 2 * pi / sqrt(3) / M; b = np.arange(M // 4) * 2 * pi / (M // 4); U = np.array([[np.linalg.eigh(ring(1, q, x, y))[1] for y in b] for x in a]); R['chern'] = []
    for occ in range(q - 3, q + 5, 2):
        W = U[..., :occ]; link = lambda s, ax: np.linalg.det(np.einsum('xyia,xyib->xyab', W.conj(), np.roll(W, -s, ax))); X, Y = link(1, 0), link(1, 1); F = -np.angle(X * np.roll(Y, -1, 0) * np.roll(X, -1, 1).conj() * Y.conj()); c = F.sum() / 2 / pi / 2; R['chern'].append([occ - q, float(c)])                   # k_x runs twice round
    print('from the states, flux 1/%d: bands above the middle and C:' % q, [(a, round(b, 6)) for a, b in R['chern']])
    # 4. zero
    phi = 10 / FLUX; e, u, j = near(phi, .3 * rule(1, phi)); z = np.sum(np.abs(u)**2, 0); R['zero'] = []
    H1 = np.einsum('jsa,s,jsb->ab', u, [1., -1.], u); w, r = np.linalg.eigh(H1); u = u @ r; t = tau(j, 0., phi)
    for i in range(len(w)): p = np.abs(u[:, :, i])**2; c = float((p.sum(1) * j).sum()); R['zero'].append([float(w[i]), float(p[:, 0].sum()), c * 1.5, float(np.interp(c, j, t))]); print('state at zero: first atoms %.6f, second atoms %.6f, centre where the second bridge is %+.4f' % (p[:, 0].sum(), p[:, 1].sum(), R['zero'][-1][3]))
    i = int(np.argmin(np.abs(np.array([r[0] for r in R['zero']]) + 1))); R['shape'] = (np.abs(u[:, 1, i])**2)[::4].round(7).tolist()
    # 5. raised
    m = .02; phi = 10 / FLUX; e, u, j = near(phi, .1, m); e = e[[(np.abs(u[:, :, i])**2)[len(j) // 50:-len(j) // 50].sum() > .5 for i in range(len(e))]]; f = np.sqrt(m * m + rule(np.arange(1, 4), phi)**2); R['raised'] = dict(m=m, low=[float(x) for x in e[np.abs(np.abs(e) - m) < 1e-4]], up=[float(e[np.argmin(np.abs(e - x))]) for x in f], theory=f.tolist())
    print('raised by m = %.2f t, 10 tesla: zero step now at %s; next steps %s, theory %s' % (m, np.round(R['raised']['low'], 5), np.round(R['raised']['up'], 4), np.round(f, 4))); json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
