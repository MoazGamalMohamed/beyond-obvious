"""packets.py OUT.json : a wave packet of a silver atom in the magnet of Stern and Gerlach, from the Schrödinger equation alone.

The atom has a height z and a spin with the two states up and down. The field pushes the two parts of the wave in opposite directions:
      i d psi_up/dt = [ -(1/2) d2/dz2 - F(t) z ] psi_up          i d psi_down/dt = [ -(1/2) d2/dz2 + F(t) z ] psi_down            (units with hbar = m = 1)
Two runs: 'apart' (the force acts once, and the two packets fly away from each other) and 'back' (the force is turned round, so that the packets stop, meet again and stand on each other).
From the wave alone we read at every moment the three averages x, y, z of the spin (the Bloch vector). What the program does not contain: a measurement, a collapse, a loss of the phase."""
import base64, json, sys, time
import numpy as np

M, BOX = 4096, 160.0                                           # points and length of the line z
S0 = 1.5                                                       # width of the packet at the start
A = 1.0                                                        # when the force begins
F1, TAU1 = .36, 5.0                                            # 'apart': strength of the force, and how long it acts
F2, TAU2 = .75, 2.0                                            # 'back': the same for the first of its pushes
TEND, DT, FR = 18.0, .005, 181                                 # time of flight, step, pictures
UP2 = .64                                                      # probability of up at the start: amplitudes 4/5 and 3/5
z = (np.arange(M) - M / 2) * BOX / M; dz = z[1] - z[0]; k = 2 * np.pi * np.fft.fftfreq(M, dz)


def force(kind, t):
    if kind == 'apart': return F1 * (A <= t < A + TAU1)
    g = (TEND - 2 * A - 4 * TAU2) / 2; b = A + TAU2 + g; c = b + 2 * TAU2 + g      # push, wait, push back twice as long, wait, push
    return F2 * ((A <= t < A + TAU2) * 1. - (b <= t < b + 2 * TAU2) * 1. + (c <= t < c + TAU2) * 1.)


def fly(kind, up2):
    g = np.exp(-z ** 2 / (4 * S0 ** 2)).astype(complex); g /= np.sqrt((abs(g) ** 2).sum() * dz); u, d = np.sqrt(up2) * g, np.sqrt(1 - up2) * g; kin = np.exp(-.5j * DT * k ** 2); n = int(round(TEND / DT)); every = n // (FR - 1); T, Rv, Pu, Pd = [], [], [], []
    for i in range(n + 1):
        if i % every == 0: c = 2 * (np.conj(u) * d).sum() * dz; a, b = (abs(u) ** 2).sum() * dz, (abs(d) ** 2).sum() * dz; T.append(i * DT); Rv.append([c.real, c.imag, a - b]); Pu.append(abs(u) ** 2); Pd.append(abs(d) ** 2)
        f = force(kind, (i + .5) * DT); h = np.exp(.5j * DT * f * z); u, d = u * h, d * h.conj(); u, d = np.fft.ifft(kin * np.fft.fft(u)), np.fft.ifft(kin * np.fft.fft(d)); u, d = u * h, d * h.conj()
    return np.array(T), np.array(Rv), np.array(Pu), np.array(Pd)


if __name__ == '__main__':
    t0 = time.time(); out = sys.argv[1]; res = {'up2': UP2, 'S0': S0, 'magnet': [A, A + TAU1], 'tend': TEND}
    for kind in ('apart', 'back'):
        T, Rv, Pu, Pd = fly(kind, UP2); q = 16; lo, hi = M // 2 - 1024, M // 2 + 1024; cut = lambda P: P[:, lo:hi].reshape(len(P), -1, q).mean(2); a, b = cut(Pu), cut(Pd); top = max(a.max(), b.max())
        mid = (z * Pu).sum(1) / Pu.sum(1), (z * Pd).sum(1) / Pd.sum(1); right = Pu[:, z > 0].sum(1) / Pu.sum(1)
        res[kind] = {'t': np.round(T, 4).tolist(), 'r': np.round(Rv, 5).tolist(), 'z_up': np.round(mid[0], 3).tolist(), 'z_down': np.round(mid[1], 3).tolist(), 'n': len(T), 'w': a.shape[1], 'zmax': float(-z[lo]), 'up': base64.b64encode(np.round(np.sqrt(a / top) * 255).astype(np.uint8).tobytes()).decode(), 'down': base64.b64encode(np.round(np.sqrt(b / top) * 255).astype(np.uint8).tobytes()).decode()}
        s = np.linalg.norm(Rv, axis=1); print(kind, 'length of the vector: start %.4f, smallest %.2e at t = %.1f, end %.4f; z from %.3f to %.3f; end places %.1f and %.1f; up found above the middle at the end: %.5f' % (s[0], np.hypot(Rv[:, 0], Rv[:, 1]).min(), T[np.argmin(np.hypot(Rv[:, 0], Rv[:, 1]))], s[-1], Rv[0, 2], Rv[-1, 2], mid[0][-1], mid[1][-1], right[-1]))
    json.dump(res, open(out, 'w')); a, b = (np.array(res[k]['r']) for k in ('apart', 'back')); print('%.0f s' % (time.time() - t0))
    assert np.hypot(*a[-1, :2]) < 1e-3 and abs(np.linalg.norm(b[-1]) - 1) < 1e-3 and abs(a[:, 2] - a[0, 2]).max() < 1e-6 and np.hypot(b[:, 0], b[:, 1]).min() < 1e-2
