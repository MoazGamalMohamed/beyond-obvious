"""wells.py OUT : one atom, two atoms, a row, a ring (Lecture 5).
An atom is a well for the electron, one unit to each side of its middle and U deep. The Schroedinger equation on a line, units hbar = mass = 1:
   -1/2 psi'' + V(x) psi = E psi,    V = -U inside an atom, 0 outside;  atoms at x = 0, a, 2a ...    U = 3: a single atom has two levels, known from z tan z = sqrt(2U - z^2) and z cot z = -sqrt(2U - z^2), E = z^2/2 - U
  fan     levels of N atoms while they come closer: one level becomes N, inside a strip
  two     two atoms only: their two lowest levels give the level E_0 and the bridge t (half of the distance). Nothing else is taken from the simulation for the formulas
  row     N = 3 ... 20 atoms in a row: all levels against E_0 - 2 t cos(pi m/(N + 1)); the strip against 4 t
  ring    N atoms on a ring: states of equal energy are sorted by the shift by one atom, as in the proof; the shift gives back the same state times a number:
          its length (must be 1), its angle (must be a multiple of 2 pi/N), the energy against E_0 - 2 t cos(angle); part of the electron on every atom (must be 1/N)
  light   a row of 40 atoms seen by light that throws the electron out: |Fourier transform of psi|^2 for every level, as in photoemission (ARPES)
The program puts in atoms and no bridge, no angle and no band."""
import sys, json, time, numpy as np
from scipy.linalg import eigh_tridiagonal, eigh
from scipy.optimize import brentq
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/wells'; quick = 'quick' in sys.argv; U = 3.0
well = lambda x, dx: -U * np.clip((1 + dx / 2 - np.abs(x)) / dx, 0, 1)                             # the part of a grid cell inside the atom: keeps the error at dx^2


def row(N, a, k, dx=.02, rim=9., vec=False):                                                    # k lowest levels of N atoms in a row (three-point differences, error dx^2)
    x = np.arange(-rim, (N - 1) * a + rim + dx / 2, dx); V = sum(well(x - n * a, dx) for n in range(N)); d, e = 1 / dx ** 2 + V, np.full(len(x) - 1, -.5 / dx ** 2)
    r = eigh_tridiagonal(d, e, eigvals_only=not vec, select='i', select_range=(0, k - 1)); return (x, *r) if vec else r


def two(a, dx=.02): E = row(2, a, 4, dx); return (E[0] + E[1]) / 2, (E[1] - E[0]) / 2, (E[2] + E[3]) / 2, (E[3] - E[2]) / 2      # level and bridge of the first and of the second level


def ring(N, a, k, dx):                                                                          # k lowest states on a ring; the shift by one atom is a whole number of grid steps
    s = int(round(a / dx)); M = N * s; x = np.arange(M) * dx; V = np.zeros(M)
    for n in range(-1, N + 2): V += well(x - n * a, dx)
    H = np.diag(1 / dx ** 2 + V) + np.diag(np.full(M - 1, -.5 / dx ** 2), 1) + np.diag(np.full(M - 1, -.5 / dx ** 2), -1); H[0, -1] = H[-1, 0] = -.5 / dx ** 2
    E, S = eigh(H, subset_by_index=(0, k - 1)); out = []; i = 0
    while i < k:
        j = i + 1
        while j < k and E[j] - E[i] < 1e-7: j += 1
        P = S[:, i:j].astype(complex); w, c = np.linalg.eig(P.conj().T @ np.roll(P, -s, axis=0)); Q = P @ c; Q /= np.linalg.norm(Q, axis=0)      # psi(x + a) = w psi(x)
        for q in range(j - i): rho = np.abs(Q[:, q]) ** 2; out.append((float(E[i + q]), complex(w[q]), float(np.abs(np.roll(Q[:, q], -s) - w[q] * Q[:, q]).max() / np.abs(Q[:, q]).max()), [float(np.roll(rho, s // 2)[n * s:(n + 1) * s].sum()) for n in range(N)], Q[:, q])); 
        i = j
    return x, out


if __name__ == '__main__':
    t0 = time.time(); R = {}; A0 = 3.0; dx = .02; k0 = np.sqrt(2 * U)
    one = row(1, A0, 2); ex = [brentq(lambda z: z * np.tan(z) - np.sqrt(k0 ** 2 - z * z), .1, 1.5) ** 2 / 2 - U, brentq(lambda z: z / np.tan(z) + np.sqrt(k0 ** 2 - z * z), 1.6, k0 - 1e-6) ** 2 / 2 - U]; print('one atom: levels %.4f %.4f (exact %.4f %.4f)' % (*one, *ex)); R['one'] = one.tolist()
    al = np.round(np.arange(2.2, 6.01, .2 if quick else .1), 3); R['fan'] = dict(a=al.tolist(), N={str(N): [row(N, a, 2 * N, .04).tolist() for a in al] for N in ((2, 6) if quick else (2, 3, 6, 12))})
    E0, t, E1, t1 = two(A0); R['two'] = dict(a=A0, E0=E0, t=t, E1=E1, t1=t1); print('two atoms at the distance %.1f: E_0 = %.4f, t = %.4f; second level: %.4f, %.4f' % (A0, E0, t, E1, t1))
    R['bridge'] = [[a, *two(a)] for a in (2.5, 3.0, 3.5, 4.0, 4.5)]
    R['row'] = {}
    for N in (3, 5, 10, 20):
        E = row(N, A0, N); F = E0 - 2 * t * np.cos(np.pi * np.arange(1, N + 1) / (N + 1)); R['row'][N] = dict(E=E.tolist(), F=F.tolist()); print('row of %2d atoms: largest difference from the formula %.4f t; strip %.3f t (never more than 4 t = %.4f)' % (N, np.abs(E - F).max() / t, (E[-1] - E[0]) / t, 4 * t))
    R['better'] = []
    for b in (2.5, 3.0, 3.5, 4.0): e, tt = two(b)[:2]; E = row(10, b, 10); R['better'].append([b, float(np.abs(E - (e - 2 * tt * np.cos(np.pi * np.arange(1, 11) / 11))).max() / tt)])
    print('   only next neighbours count: difference from the formula for 10 atoms, unit t, at the distances 2.5, 3, 3.5, 4:', ' '.join('%.3f' % v[1] for v in R['better']))
    N = 12; x, S = ring(N, A0, N, .05 if quick else .03); e0, tt = two(A0, .05 if quick else .03)[:2]; an = np.array([np.angle(w) for _, w, *_ in S]); E = np.array([s[0] for s in S])
    print('ring of %d atoms: length of the number of the shift %.1e from 1; state after the shift against number times state: %.1e; angles x N/2pi are whole numbers up to %.1e: %s' % (N, max(abs(abs(s[1]) - 1) for s in S), max(s[2] for s in S), np.abs(an * N / 2 / np.pi - np.round(an * N / 2 / np.pi)).max(), sorted(int(round(v)) for v in an * N / 2 / np.pi)))
    print('   energy against E_0 - 2 t cos(angle): largest difference %.4f t; part of the electron on each atom: %.6f to %.6f (1/N = %.6f)' % (np.abs(E - (e0 - 2 * tt * np.cos(an))).max() / tt, min(min(s[3]) for s in S), max(max(s[3]) for s in S), 1 / N))
    i = int(np.argmin(np.abs(an - 2 * np.pi * 2 / N))); st = 5; f = S[i][4]; f = f * np.conj(f[0]) / abs(f[0]); R['ring'] = dict(N=N, a=A0, E0=e0, t=tt, angle=an.tolist(), E=E.tolist(), x=x[::st].tolist(), re=f.real[::st].tolist(), im=f.imag[::st].tolist(), pick=float(an[i]))
    M = 20 if quick else 40; x, E, P = row(M, A0, 2 * M, .05, vec=True); q = np.linspace(-1.5, 1.5, 181) * 2 * np.pi / A0; F = np.abs(np.exp(-1j * np.outer(q, x)) @ P) ** 2 * .05 / 2 / np.pi / .05; e = np.linspace(E[0] - .35, E[-1] + .35, 150)
    A = (F[:, :, None] * np.exp(-(e[None, None, :] - E[None, :, None]) ** 2 / 2 / .03 ** 2)).sum(1); np.savez_compressed(OUT + '.npz', q=q * A0 / 2 / np.pi, e=e, A=A.astype(np.float32)); R['light'] = dict(M=M, E=E.tolist())
    json.dump(R, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
