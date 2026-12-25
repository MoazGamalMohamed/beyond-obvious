"""turn.py OUT : the neutron that needs two turns (Lecture 4).
A wave with two components (spin up, spin down) runs through a region with a magnetic field; a copy of it runs through empty space; then the two are added, as in a neutron interferometer.
   i hbar d psi/dt = [ p^2/2m + (hbar w(x)/2) n.sigma ] psi        n = direction of the field, w(x) = its strength as a turning rate (zero outside the magnet)
Split steps with Fourier transforms on a line. The program knows no angle and no formula of rotations; it measures
   the angle by which the arrow m = <sigma> has turned, and the part of the wave that leaves in the first direction, I = |(psi_1 + psi_2)/2|^2,
and only then compares with alpha = w L/v and with I = (1 + cos(alpha/2))/2. Units hbar = m = 1. Last part: the numbers of the experiment of 1975 (Phys. Lett. A 54, 425)."""
import sys, json, time, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/turn'; quick = 'quick' in sys.argv
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]); state = lambda b, f: np.array([np.cos(b / 2), np.exp(1j * f) * np.sin(b / 2)])
arrow = lambda p: np.array([np.vdot(p, np.einsum('ij,jx->ix', s, p)).real for s in S]) / np.vdot(p, p).real


def way(w, n, chi, k0=6., X=240., N=4096, L=20., dt=.02):                            # the wave starts at -X/4 with momentum k0 and stops at +X/4; field between -L/2 and L/2 with soft ends
    x = (np.arange(N) - N / 2) * X / N; k = 2 * np.pi * np.fft.fftfreq(N, X / N); p = np.exp(-(x + X / 4) ** 2 / 4 / 6 ** 2 + 1j * k0 * x) * chi[:, None]; p /= np.sqrt(np.vdot(p, p).real)
    shape = .5 * (np.tanh(x + L / 2) - np.tanh(x - L / 2)); a = w * shape * dt / 4; ns = np.einsum('i,ijk->jk', n, S); c, s = np.cos(a), np.sin(a); T = X / 2 / k0; m = int(round(T / dt)); kin = np.exp(-.5j * k * k * dt)
    half = lambda p: c * p - 1j * s * (ns @ p)
    for _ in range(m): p = half(p); p = np.fft.ifft(np.fft.fft(p, axis=1) * kin, axis=1); p = half(p)
    return p, float(shape.sum() * X / N) / k0                                         # wave at the end, time spent in the field


if __name__ == '__main__':
    t0 = time.time(); out = dict(rows=[]); g = np.random.default_rng(4); n = np.array([0, 0, 1.]); chi = state(np.pi / 2, 0.); free, tau = way(0., n, chi); worst = [0, 0]; last = 0.; turned = 0.
    for al in np.linspace(0, 4 * np.pi, 9 if quick else 33):
        p, _ = way(al / tau, n, chi); m = arrow(p); f = np.arctan2(m[1], m[0]); turned += np.angle(np.exp(1j * (f - last))); last = f; I = float((abs((p + free) / 2) ** 2).sum()); out['rows'].append([float(al), float(turned), I]); worst = [max(worst[0], abs(turned - al)), max(worst[1], abs(I - (1 + np.cos(al / 2)) / 2))]
    print('arrow across the field: angle it has turned against w L/v, largest difference %.4f rad; intensity against (1 + cos(alpha/2))/2, largest difference %.4f' % tuple(worst))
    for nm, al in (('one turn', 2 * np.pi), ('two turns', 4 * np.pi)): p, _ = way(al / tau, n, chi); print('   %-9s: arrow back to %s, overlap with the wave of the other way %+.4f %+.4fi' % (nm, np.round(arrow(p), 3) + 0., *(lambda z: (z.real, z.imag))(np.vdot(free, p))))
    R = []                                                                             # unpolarized neutrons: arrows in all directions, field in a tilted direction
    n2 = np.array([1., 2., 2.]) / 3
    for al in np.linspace(0, 4 * np.pi, 5 if quick else 13):
        z = []
        for i in range(6): c2 = state(*[[0, 0], [np.pi, 0], [np.pi / 2, 0], [np.pi / 2, np.pi], [np.pi / 2, np.pi / 2], [np.pi / 2, -np.pi / 2]][i]); a, _ = way(al / tau, n2, c2, N=2048, dt=.04); b, _ = way(0., n2, c2, N=2048, dt=.04); z.append(float((abs((a + b) / 2) ** 2).sum()))
        R.append([float(al), float(np.mean(z))])
    out['mixed'] = R; print('arrows in all directions (no preferred one), tilted field: largest difference from (1 + cos(alpha/2))/2 = %.4f' % max(abs(I - (1 + np.cos(a / 2)) / 2) for a, I in R))
    h, mn, gam = 6.62607015e-34, 1.67492750e-27, 1.83247171e8; lam = 1.82e-10; v = h / mn / lam; Bl = 4 * np.pi * v / gam; out['neutron'] = dict(v=v, Bl=Bl * 1e6); print('neutron, wavelength 1.82 angstrom: speed %.0f m/s; two turns need a field times length of %.0f gauss cm (measured period in 1975: 144 +- 8, that is %.0f degrees)' % (v, Bl * 1e6, 720 * 144 / (Bl * 1e6)))
    json.dump(out, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
