"""pendulum.py OUT : a row of equal pendulums joined by weak springs (Lecture 5; the demonstration that Felix Bloch remembered in 1980).
Newton's equation for small swings:   x_n'' = -w0^2 x_n + c (x_{n+1} - x_n) + c (x_{n-1} - x_n)          w0 = 2 pi x 0.5 per second (string of one metre), c = strength of a spring
Fourth order steps of Runge and Kutta. The program knows the forces and nothing about waves.
  pair   two pendulums, one is pulled: the motion walks to the other and back; the two frequencies in the record against w0^2 and w0^2 + 2 c
  row    sixteen pendulums, the first is pulled: the motion walks along the row; the frequencies in the record against w^2 = w0^2 + 2 c (1 - cos(pi m/N)), m = 0 ... N - 1"""
import sys, json, time, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/pendulum'; quick = 'quick' in sys.argv; W0 = 2 * np.pi * .5


def swing(N, c, T, dt=.005, keep=1):                                                            # places x_n(t), start: the first pendulum pulled aside by 1 and let go
    def f(y): x, v = y; a = -W0 ** 2 * x; a[1:] += c * (x[:-1] - x[1:]); a[:-1] += c * (x[1:] - x[:-1]); return np.array([v, a])
    y = np.zeros((2, N)); y[0, 0] = 1; X = []
    for i in range(int(round(T / dt))):
        if i % keep == 0: X.append(y[0].copy())
        a = f(y); b = f(y + dt / 2 * a); d = f(y + dt / 2 * b); e = f(y + dt * d); y = y + dt / 6 * (a + 2 * b + 2 * d + e)
    return np.array(X)


def lines(x, dt, n):                                                                            # the n strongest frequencies in the records: peaks of the Fourier transform, sharpened by a parabola
    w = np.hanning(len(x))[:, None]; F = (np.abs(np.fft.rfft(x * w, 8 * len(x), axis=0)) ** 2).sum(1); f = 2 * np.pi * np.fft.rfftfreq(8 * len(x), dt); L = np.log(F + 1e-300)
    P = [i for i in range(1, len(F) - 1) if F[i] > F[i - 1] and F[i] >= F[i + 1]]; P = sorted(sorted(P, key=lambda i: -F[i])[:n]); return np.array([f[i] + (f[1] - f[0]) * .5 * (L[i - 1] - L[i + 1]) / (L[i - 1] - 2 * L[i] + L[i + 1]) for i in P])


if __name__ == '__main__':
    t0 = time.time(); R = dict(w0=W0); c = 1.0; T = 200 if quick else 400
    X = swing(2, c, T, keep=4); f = lines(X, .02, 2); g = np.sqrt([W0 ** 2, W0 ** 2 + 2 * c]); print('two pendulums: frequencies %.4f %.4f per second x 2 pi, formula %.4f %.4f' % (*f, *g)); R['pair'] = dict(c=c, f=f.tolist(), g=g.tolist(), dt=1 / 15, x=np.round(swing(2, c, 24, dt=1 / 300, keep=20), 4).tolist())
    N, c = 16, 2.4; T = 500 if quick else 1000; X = swing(N, c, T, dt=.01, keep=8); f = lines(X, .08, N); g = np.sqrt(W0 ** 2 + 2 * c * (1 - np.cos(np.pi * np.arange(N) / N)))
    print('row of %d: %d frequencies found, largest difference from the formula %.1e of the frequency' % (N, len(f), np.abs(f - g).max() / W0 if len(f) == N else np.nan)); R['row'] = dict(N=N, c=c, f=f.tolist(), g=g.tolist(), dt=1 / 15, x=np.round(swing(N, c, 40, dt=1 / 300, keep=20), 4).tolist())
    json.dump(R, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
