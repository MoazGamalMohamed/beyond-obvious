"""split.py OUT : the beam of Stern and Gerlach (Lecture 4; Z. Phys. 9, 349 (1922)).
An atom flies along y through a magnet whose field grows along z. Its wave has two components (first state, second state):
   i hbar d psi/dt = [ p_z^2/2m - f(t) z sigma_z ] psi          f(t) = force on the arrow, on only inside the magnet;  y = v t
Split steps with Fourier transforms on a line; units: hbar = m = 1, length = width of the beam. The program is told the two amplitudes a, b at the entrance and nothing else.
  picture  density of the beam in the plane (y, z): one wave goes in, two come out
  count    behind the magnet 1000 atoms are thrown with the density |psi|^2 and counted above and below the middle: the part above against (1 + cos(beta))/2
  phase    the count does not change when both amplitudes are turned by the same angle, nor with the difference of their angles"""
import sys, json, time, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/split'; quick = 'quick' in sys.argv
N = 1024; L = 80.; z = (np.arange(N) - N // 2) * L / N; k = 2 * np.pi * np.fft.fftfreq(N, L / N); T = 8.; S = 640; dt = T / S; T1, T2, F = 1.5, 4.5, 1.5


def fly(a, b, keep=0):                                                                  # amplitudes at the entrance -> wave behind the magnet (and the density on the way)
    g = np.exp(-z ** 2 / 4) / (2 * np.pi) ** .25; p = np.array([a * g, b * g], complex); K = np.exp(-.5j * k ** 2 * dt); D = []
    for s in range(S):
        if keep and s % keep == 0: D.append((np.abs(p) ** 2).copy())
        f = F if T1 < (s + .5) * dt < T2 else 0.; V = np.exp(.5j * f * z * dt); p[0] *= V; p[1] *= V.conj(); p = np.fft.ifft(K * np.fft.fft(p, axis=1), axis=1); p[0] *= V; p[1] *= V.conj()
    return (p, np.array(D)) if keep else p


if __name__ == '__main__':
    t0 = time.time(); g = np.random.default_rng(22); out = {}
    p, D = fly(np.cos(np.pi / 4), np.sin(np.pi / 4), 4); m = np.abs(z) < 30; out['z'] = z[m][::2].tolist(); out['y'] = (np.arange(len(D)) * 4 * dt).tolist(); np.savez_compressed(OUT + '.npz', up=D[:, 0][:, m][:, ::2].astype(np.float32), down=D[:, 1][:, m][:, ::2].astype(np.float32), z=z[m][::2], y=np.arange(len(D)) * 4 * dt, magnet=[T1, T2])
    d = L / N; q = np.abs(p) ** 2; c = [float((z * q[i]).sum() / q[i].sum()) for i in (0, 1)]; w = float(np.sqrt((z ** 2 * q[0]).sum() / q[0].sum() - c[0] ** 2)); print('two waves behind the magnet: middles at %+.2f and %+.2f, width %.2f; classical path: %.2f; overlap of the two densities %.1e' % (*c, w, F * (T2 - T1) * (T - (T1 + T2) / 2), float(np.minimum(q[0], q[1]).sum() * d)))
    B = np.linspace(0, np.pi, 7 if quick else 13); P = []; M = 1000
    for b in B:
        p = fly(np.cos(b / 2), np.sin(b / 2) * np.exp(1j * g.uniform(0, 2 * np.pi))); r = (np.abs(p) ** 2).sum(0); n = g.choice(z, size=M, p=r / r.sum()); P.append(float((n > 0).mean()))
    t = (1 + np.cos(B)) / 2; s = np.sqrt(np.maximum(t * (1 - t), 1e-9) / M); out.update(beta=B.tolist(), count=P, atoms=M); print('part of the atoms above: ' + ' '.join('%.3f' % x for x in P)); print('(1 + cos beta)/2:        ' + ' '.join('%.3f' % x for x in t)); print('largest difference %.3f, expected scatter of %d atoms %.3f' % (max(abs(np.array(P) - t)), M, s.max()))
    q = [float((np.abs(fly(np.cos(.5) * np.exp(1j * u), np.sin(.5) * np.exp(1j * (u + v)))) ** 2).sum(0)[z > 0].sum() * d) for u, v in ((0, 0), (1.3, 0), (0, 2.1))]; print('beta = 1: part above %.6f; both amplitudes turned by 1.3: %.6f; only the second by 2.1: %.6f; (1 + cos 1)/2 = %.6f' % (*q, (1 + np.cos(1)) / 2))
    mu, G, l, M_, v = 9.274e-24, 1000., .035, 1.791e-25, 550.; out['gap_mm'] = 1e3 * mu * G * (l / v) ** 2 / M_; print('silver atoms, gradient %.0f T/m, magnet of %.1f cm, %.0f m/s: the two spots are %.2f mm apart at the end of the magnet' % (G, 100 * l, v, out['gap_mm']))
    json.dump(out, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
