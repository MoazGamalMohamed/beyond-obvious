"""fill.py OUT : why a full ring of electrons carries no current (Lecture 5).
Forty atoms (wells of wells.py) on a closed ring, n electrons of one spin direction in the n cheapest states of the ring. Then a push F is switched on gently and the Schroedinger equation is solved for
every electron:   i d psi/d tau = [ (p + S)^2/2 + V(x) ] psi,  S = int F d tau       (hbar = mass = 1; the push stands in the momentum, so the ring stays closed)
  current   sum of the mean speeds of all electrons until the push has given h/a, for n = 10, 20, 30, 40 (40 = every place of the first band taken) and for 50 (second band begun)
  sum       largest current against the filling, compared with the slope of the band summed over the taken places
States that run left and right have equal energy; the start takes their even and odd sums, so the answer does not depend on how the computer picks one of the two.
Electrons do not feel each other here; two electrons never share a state, because the states stay orthogonal. The program knows no band, no place and no rule about full rings."""
import sys, json, time, numpy as np
from scipy.linalg import eigh
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); from wells import well
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/fill'; quick = 'quick' in sys.argv


def ring(N, a, s): M = N * s; dx = a / s; x = np.arange(M) * dx; return x, dx, sum(well(x - n * a, dx) for n in range(N + 1)), 2 * np.pi * np.fft.fftfreq(M, dx)


def start(V, p, n):                                                                             # the n cheapest states of the closed ring, in plane waves
    M = len(V); W = np.fft.fft(V) / M; i = np.arange(M); H = W[(i[:, None] - i[None, :]) % M] + np.diag(p ** 2 / 2); E, S = eigh(H, subset_by_index=(0, n))
    for j in np.flatnonzero(np.diff(E) < 1e-9 * np.ptp(E)): g = S[:, j:j + 2]; S[:, j:j + 2] = g @ eigh(g.conj().T @ g[-i % M])[1]      # two states of equal energy: take the even and the odd one, which stand still before the push
    return E[:n], np.fft.ifft(S[:, :n], axis=0) * np.sqrt(M)


if __name__ == '__main__':
    t0 = time.time(); N, a, s = (20, 2.5, 10) if quick else (40, 2.5, 10); x, dx, V, p = ring(N, a, s)                                      # the step in time is short enough that no wave of the grid turns by a full 2 pi in one step (p^2/2 dt < 2 pi)
    nmax = N * 5 // 4; E, psi = start(V, p, nmax); F = .01; T = 2 * np.pi / (F * a) * 1.1; S = int(T / .035); dt = T / S; A = lambda t: 2 * np.pi / a * (lambda u: np.where(u < .2, u * u / .4, u - .1) / .9)(t / T)       # S(T): the push grows during the first fifth, then it is constant
    print('ring of %d atoms: first band %.4f to %.4f, second from %.4f; push x distance = %.3f, period %.1f' % (N, E[0], E[N - 1], E[N], F * a, T)); half = np.exp(-.5j * dt * V)[:, None]; J, Tt = [], []; keep = S // 100
    for i in range(S + 1):
        t = i * dt
        if i % keep == 0: Q = np.abs(np.fft.fft(psi, axis=0)) ** 2; Q /= Q.sum(0); J.append((Q * (p + A(t))[:, None]).sum(0)); Tt.append(float(A(t) * a / 2 / np.pi))
        psi = half * psi; psi = np.fft.ifft(np.exp(-.5j * dt * (p + A(t + dt / 2)) ** 2)[:, None] * np.fft.fft(psi, axis=0), axis=0); psi = half * psi
    J = np.array(J); C = np.cumsum(J, 1); n = [N // 4, N // 2, 3 * N // 4, N, nmax]; big = np.abs(C[:, N // 2 - 1]).max()
    for m in n: print('   %2d electrons: largest current %.4f of the half-full ring' % (m, np.abs(C[:, m - 1]).max() / big))
    k = np.abs(C).max(0) / big; f = np.arange(1, nmax + 1) / N; g = np.sin(np.pi * f); print('largest current against the filling: largest difference from sin(pi n/N) in the first band %.3f' % np.abs(k[:N] - g[:N]).max())
    json.dump(dict(N=N, T=Tt, n=n, C=[[round(float(v), 6) for v in C[:, m - 1] / big] for m in n], fill=f.tolist(), top=k.tolist(), E=E.tolist()), open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
