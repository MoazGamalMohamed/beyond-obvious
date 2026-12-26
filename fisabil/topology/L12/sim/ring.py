"""ring.py OUT.json [SEED] : Laughlin's ring with dirt: one flux quantum is sent through the hole, in time, and the electrons that pass a circle in the middle are counted.

A ring of LX x LY places (closed along x, a wall at the inner edge y = 0 and at the outer edge), hopping 1, charge -e, field out of the sheet, a landscape by dice. The flux in the
hole grows from 0 to h / e during the time TIME; it enters the Schroedinger equation as a voltage round the ring, and nothing else is told to the electrons. Printed:
  whole number   electrons that pass the middle circle outwards, against the number of electrons on the ring (one run gives all fillings of the first two steps)
  absent ones    how many states of the first step stay at home, and how far the others go, with dirt and without
  warm electrons the same count for electrons at the small temperature KT (every state filled with its probability), with dirt and without: a step and a straight line
  energies       of all states while the flux grows (stationary states, flux by flux)
"""
import json, os, sys
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
import numpy as np
from multiprocessing import Pool
from scipy.sparse import csr_matrix, diags
from scipy.special import jv

LX, LY, F, HILLS, REACH, TIME, STEPS, NS, TOP, KT = 48, 46, .16, .22, 1.6, 1900., 190, 118, 1.95, .015         # places, flux through a square, height of the hills (rms over hbar w), reach (over l), time, steps, states kept, highest energy used, temperature (over hbar w)


def parts(V):
    """Places numbered along the ring first. H(phi) = R exp(i phi) + its conjugate + the rest; phi = extra turn of the clock hand for one step along x."""
    i = np.arange(LX * LY).reshape(LY, LX); y = np.repeat(np.arange(LY)[:, None], LX, 1); n = LX * LY
    R = csr_matrix((-np.exp(1j * F * (y - LY / 2)).ravel(), (np.roll(i, -1, 1).ravel(), i.ravel())), shape=(n, n)); U = csr_matrix((-np.ones((LY - 1) * LX), (i[1:].ravel(), i[:-1].ravel())), shape=(n, n)); return R, (U + U.T + diags(4 + V.ravel())).tocsr()


def ham(R, S, phi): A = R * np.exp(1j * phi); return (A + A.conj().T + S).tocsr()


def lowest(H, X, cut, top, rounds, deg=36):
    """Better and better lowest states: a polynomial that is large below cut and small from cut to top, then a small matrix. X = first guess."""
    c, h = (top + cut) / 2, (top - cut) / 2
    for _ in range(rounds):
        A, B = X, (H @ X - c * X) / h
        for _ in range(deg - 1): A, B = B, 2 * (H @ B - c * B) / h - A
        X = np.linalg.qr(B)[0]; e, u = np.linalg.eigh(X.conj().T @ (H @ X)); X = X @ u
    return e, X, np.linalg.norm(H @ X - X * e, axis=0)


def land(rng, l):
    kx, ky = np.fft.fftfreq(LX) * 2 * np.pi, np.fft.fftfreq(2 * LY) * 2 * np.pi; v = np.fft.ifft2(np.fft.fft2(rng.normal(size=(2 * LY, LX))) * np.exp(-(ky[:, None] ** 2 + kx[None] ** 2) * (REACH * l) ** 2 / 4)).real[:LY]; v -= v.mean(); return v / v.std()


def warm(E, Q):
    """Electrons at the temperature KT: their mean number, and how many of them pass the middle circle outwards. Every state is filled with the probability f of Fermi and Dirac."""
    q = np.diff(np.r_[0, Q[-1]]); mu = np.linspace(-.2, 1.75, 235); f = 1 / (1 + np.exp(np.clip((E[None] - mu[:, None]) / KT, -60, 60))); return f.sum(1), f @ q


def work(job):
    name, height, seed = job; l, w = F ** -.5, 2 * F; V = height * w * land(np.random.default_rng(seed), l); R, S = parts(V); top = 8 + 8 * height * w; rng = np.random.default_rng(1); y = np.repeat(np.arange(LY)[:, None], LX, 1).ravel(); up = y >= LY / 2; q = 2 * np.pi / LX
    E, X, err = lowest(ham(R, S, 0), rng.normal(size=(LX * LY, NS)) + 1j * rng.normal(size=(LX * LY, NS)), 2.7 * w, top, 7); fan = [E]; Y = X
    for k in range(1, 41): e, Y, _ = lowest(ham(R, S, -q * k / 40), Y, 2.7 * w, top, 1); fan.append(e)
    m = int((E < TOP * w).sum()); P = X[:, :m].astype('c8'); a = top / 2; z = a * TIME / STEPS; n = int(z + 6 * z ** (1 / 3) + 6); J = jv(np.arange(n), z); rho = lambda P: (abs(P) ** 2).reshape(LY, LX, -1); q0, m0 = up @ abs(P) ** 2, y @ abs(P) ** 2; Q = [q0]; one = diags(np.ones(LX * LY)); film = [rho(P)]
    for k in range(STEPS):
        H = ((ham(R, S, -q * (k + .5) / STEPS) - a * one) / a).tocsr().astype('c8'); A, B = P, H @ P; Z = np.complex64(J[0]) * A + np.complex64(-2j * J[1]) * B
        for j in range(2, n): C = H @ B; C *= 2; C -= A; A, B = B, C; Z += np.complex64(2 * (-1j) ** j * J[j]) * C
        P = Z * np.complex64(np.exp(-1j * z))
        if k % 5 == 4: Q.append(up @ abs(P) ** 2)
        if k % 19 == 18: film.append(rho(P))
    Q = np.array(Q); move = (y @ abs(P) ** 2 - m0) / l; return name, E[:m] / w, np.cumsum(Q - Q[0], 1), move, np.array(fan)[:, :m] / w, V / w, err[:m].max() / w, abs((abs(P) ** 2).sum(0) - 1).max(), np.array(film)


if __name__ == '__main__':
    import time; t0 = time.time(); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 6; l, w = F ** -.5, 2 * F; out = dict(LX=LX, LY=LY, l=l, w=w, HILLS=HILLS, REACH=REACH, TIME=TIME * w, KT=KT); keep = {}
    with Pool(2) as p: got = p.map(work, (('dirt', HILLS, seed), ('clean', 0., seed)))
    for name, E, Q, move, fan, V, err, norm, film in got:
        print('%s: %d states, error of a state %.0e, probability kept to %.0e (%.0f s)' % (name, len(E), err, norm, time.time() - t0)); first = E < 1; out[name] = dict(E=E.round(5).tolist(), Q=Q.round(4).tolist(), move=move.round(4).tolist(), fan=fan.round(4).tolist())
        for n in range(4, len(E) + 1, 8): print('   %3d electrons: %+.3f pass outwards' % (n, Q[-1, n - 1]), end='' if n % 16 == 4 else '\n')
        N, W = warm(E, Q); out[name]['warm'] = dict(N=N.round(3).tolist(), Q=W.round(4).tolist()); print('   warm: ' + ' '.join('%d:%.2f' % (n, np.interp(n, N, W)) for n in range(8, 105, 8)))
        rest = abs(move[first]) < .5 * 2 * np.pi * l / LX * 1.; print('\n   first step: %d states, %d of them move by less than half a seat; the others move outwards by %.2f l on average (a clean seat is %.2f l wide); all steps of the first step together: %.1f l' % (first.sum(), rest.sum(), move[first][~rest].mean(), 2 * np.pi * l / LX, move[first].sum())); keep[name] = film[:, :, :, :int(first.sum()) + 4]; keep['V_' + name] = V
    json.dump(out, open(sys.argv[1], 'w')); np.savez_compressed(sys.argv[1].replace('.json', '.npz'), **{k: v.astype('f4') for k, v in keep.items()})
