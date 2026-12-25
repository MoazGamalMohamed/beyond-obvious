"""push.py OUT : a constant push and nobody runs away (Lecture 5; Ben Dahan, Peik, Reichel, Castin and Salomon, Phys. Rev. Lett. 76, 4508 (1996)).
A caesium atom in a standing wave of light (wavelength 852 nm: one valley every a = 426 nm, depth 2.3 recoil energies), pushed by F = M x 0.85 m/s^2. The Schroedinger equation
   i hbar d psi/d tau = [ p^2/2M + U sin^2(pi x/a) - F x ] psi
is solved by split steps; the push is put into the momentum (p -> p + F tau), so the ring of valleys has no edge. The atom starts as a wide wave at rest, the light is switched on slowly, then the push begins.
  speed    mean speed of the atom during three periods; its period against h/(F a); the speed against the slope of the energy band, taken from a separate calculation of the band (table of plane waves)
  peaks    how much of the atom has which momentum, at nine moments of one period: the peak walks to +hbar pi/a, fades, and a second one comes up at -hbar pi/a
  free     the same push without light: the speed grows for ever
Nothing in the program says that momentum is a ring."""
import sys, json, time, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/push'; quick = 'quick' in sys.argv
h, u = 6.62607015e-34, 1.66053907e-27; M = 132.905452 * u; lam = 852.35e-9; a = lam / 2; hb = h / 2 / np.pi; kL = 2 * np.pi / lam; ER = (hb * kL) ** 2 / 2 / M; tau = hb / ER; vR = hb * kL / M; ACC = .85; TB = h / (M * ACC * a)
# units inside: length 1/kL, energy ER, time hbar/ER; then p^2/2M is p^2, a is pi, the push is f = F/(ER kL), one period is 2/f
f = M * ACC / (ER * kL); U = 2.3


def band(k, U, n=0, m=9): G = 2 * np.arange(-m, m + 1); return np.array([np.linalg.eigvalsh(np.diag((q + G) ** 2 + U / 2) + np.diag(np.full(2 * m, -U / 4), 1) + np.diag(np.full(2 * m, -U / 4), -1))[n] for q in np.atleast_1d(k)])


def drive(U, periods, sites, width, dt, frames, spec=()):
    n = 16; N = sites * n; x = np.arange(N) * np.pi / n; p = 2 * np.pi * np.fft.fftfreq(N, np.pi / n); psi = np.exp(-(x - x.mean()) ** 2 * width ** 2).astype(complex); psi /= np.linalg.norm(psi); V = np.sin(x) ** 2; on = 40.; m = int(on / dt)
    for i in range(m): c = U * np.sin(np.pi / 2 * (i + .5) / m) ** 2; psi *= np.exp(-.5j * dt * c * V); psi = np.fft.ifft(np.exp(-1j * dt * p ** 2) * np.fft.fft(psi)); psi *= np.exp(-.5j * dt * c * V)
    half = np.exp(-.5j * dt * U * V); S = int(round(periods * 2 / f / dt)); every = max(1, S // frames); T, v, P = [], [], []; w = [int(round(q * 2 / f / dt)) for q in spec]
    for i in range(S + 1):
        t = i * dt
        if i % every == 0 or i in w:
            F = np.abs(np.fft.fft(psi)) ** 2; F /= F.sum()
            if i % every == 0: T.append(t * f / 2); v.append(float((F * (p + f * t)).sum()))                    # time in periods h/(Fa); speed in recoil speeds hbar kL/M
            if i in w: o = np.argsort(p); P.append(((p + f * t)[o], F[o] / (p[1] - p[0]), t * f / 2))
        psi = half * psi; psi = np.fft.ifft(np.exp(-1j * dt * (p + f * (t + dt / 2)) ** 2) * np.fft.fft(psi)); psi = half * psi
    return np.array(T), np.array(v), P


if __name__ == '__main__':
    t0 = time.time(); per = 2 if quick else 3; T, v, P = drive(U, per, 96 if quick else 192, .06, .05, 240, spec=np.arange(9) / 8); R = dict(TB_ms=TB * 1e3, vR_mm=vR * 1e3, a_nm=a * 1e9, ER_Hz=ER / h, U=U)
    print('caesium: recoil energy %.0f Hz x h, recoil speed %.2f mm/s; period h/(F a) = %.2f ms (measured 1996: 8.2 ms)' % (ER / h, vR * 1e3, TB * 1e3))
    z = [i for i in range(1, len(v)) if v[i - 1] > 0 >= v[i]]; c = [T[i - 1] + (T[i] - T[i - 1]) * v[i - 1] / (v[i - 1] - v[i]) for i in z]; per1 = np.diff(c).mean(); print('period of the speed in the simulation, unit h/(F a): %.4f' % per1)
    k = T * 2; q = np.linspace(-1, 1, 401)[:-1]; E = band(q, U); s = np.gradient(np.r_[E[-2:], E, E[:2]], q[1] - q[0])[2:-2] / 2; W = np.exp(-(((q + 1) % 2 - 1)) ** 2 / 2 / .06 ** 2)                         # slope dE/dk / 2 = speed in recoil speeds (hbar = 1, M = 1/2)
    vb = np.array([np.average(np.interp((q + kk + 1) % 2 - 1, q, s, period=2), weights=W) for kk in k]); print('speed against the slope of the band: largest difference %.4f of the largest speed %.3f mm/s' % (np.abs(v - vb).max() / np.abs(vb).max(), np.abs(v).max() * vR * 1e3))
    dx = np.r_[0, np.cumsum((v[1:] + v[:-1]) / 2 * np.diff(T))] * TB * vR; print('the atom swings over %.2f micrometres = %.1f valleys; width of the band over the push: %.1f valleys' % (np.ptp(dx) * 1e6, np.ptp(dx) / a, np.ptp(E) / f / np.pi))
    T2, v2, _ = drive(0., 1, 96, .06, .05, 60); print('without light: speed after one period %.3f recoil speeds, F T/M gives %.3f' % (v2[-1], 2 * T2[-1])); R.update(T=T.tolist(), v=v.tolist(), vb=vb.tolist(), x_um=(dx * 1e6).tolist(), free=[T2.tolist(), v2.tolist()], band=[q.tolist(), E.tolist()], period=per1)
    R['peaks'] = []
    g = np.linspace(-2, 2, 201)
    for pk, F, tt in P: R['peaks'].append(dict(t=tt, F=np.round(np.interp(g, pk, F), 4).tolist()))
    R['g'] = g.tolist(); json.dump(R, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
