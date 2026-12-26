#!/usr/bin/env python3
"""Problem session 1 (Lectures 1 and 2): every answer once more, by a way that does not use the formula of the solution.
  check.py [OUT.json]     prints formula against numerics; with a file name it also writes what the pictures need"""
import json, sys
import numpy as np
from scipy.special import iv, kv, ive
from scipy.integrate import quad
from scipy.optimize import brentq
rng = np.random.default_rng(1); out = {}
def wind(z): return np.angle(np.roll(z, -1) / z).sum() / (2 * np.pi)

print('1  winding numbers, counted with 4000 points')
t = np.arange(4000) * 2 * np.pi / 4000
for name, z, w in [('3 e^{-2it}', 3 * np.exp(-2j * t), -2), ('2 + e^{3it}', 2 + np.exp(3j * t), 0), ('e^{it}(2 + cos 5t)', np.exp(1j * t) * (2 + np.cos(5 * t)), 1), ('cos t + 2i sin t', np.cos(t) + 2j * np.sin(t), 1)]:
    print(f'   {name:20s} {wind(z):+.6f}   by eye {w:+d}')
for N in (3, 4, 5, 6, 12):
    s = np.arange(N) * 2 * np.pi / N; print(f'   e^{{2it}} seen at {N:2d} points: {wind(np.exp(2j * s)):+.3f}')
out['seen'] = [[N, round(float(wind(np.exp(2j * np.arange(N) * 2 * np.pi / N))))] for N in (3, 5, 6, 7, 8, 9, 10, 11, 12)]       # N = 4: every step is half a turn, both ways are equally short, no answer

print('2  e^{2it} + a e^{-it}')
for a in (.5, .99, 1.01, 2.): print(f'   a = {a:4.2f}: W = {wind(np.exp(2j * t) + a * np.exp(-1j * t)):+.3f}')
f = np.abs(np.exp(2j * t) + np.exp(-1j * t)); k = np.sort(np.argsort(f)[:3]); print('   smallest length at a = 1 for t/pi =', np.round(t[k] / np.pi, 3), '  formula 1/3, 1, 5/3')

out['jump'] = [[round(float(a), 3), round(float(wind(np.exp(2j * t) + a * np.exp(-1j * t))))] for a in np.linspace(.05, 1.95, 20)]

print('3  flux in a cylinder with a thin wall: London equation solved in the wall (Bessel functions) against 1/(1 + 2 lam^2/(R d))')
def exact(R, d, lam):
    M = np.array([[iv(0, R / lam), kv(0, R / lam)], [iv(0, (R + d) / lam), kv(0, (R + d) / lam)]]); a, b = np.linalg.solve(M, [1., 0.])      # B(R) = 1, B(R + d) = 0
    slope = (a * iv(1, R / lam) - b * kv(1, R / lam)) / lam; return 1 / (1 - 2 * lam**2 * slope / R)
for R, d, lam in [(1000, 20, 60), (1000, 5, 60), (1000, 60, 60), (1000, 300, 60)]:
    print(f'   R {R} d {d:3d} lam {lam} nm: {exact(R, d, lam):.4f}   formula {1 / (1 + 2 * lam**2 / (R * d)):.4f}')
out['cyl'] = {str(d): [[R, round(float(exact(R, d, 60)), 4)] for R in (200, 400, 700, 1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500)] for d in (20, 60)}

print('4  largest current of the uniform state')
Q = np.linspace(0, 1, 200001); J = Q * (1 - Q**2); print(f'   maximum {J.max():.4f} at Q = {Q[J.argmax()]:.4f}   formula {2 / (3 * 3**.5):.4f} at {1 / 3**.5:.4f}')
def ring(Q0, L=2 * np.pi * 40, n=2048, T=60., dt=.004, amp=1e-3):
    """time-dependent Ginzburg-Landau equation on a ring; a small ripple is laid on a uniform twist. Returns times, ripple of the phase gradient, last state"""
    turns = round(Q0 * L / (2 * np.pi)); q = 2 * np.pi * turns / L; x = np.arange(n) * L / n; k = 2 * np.pi * np.fft.fftfreq(n, L / n); m = 4; kr = 2 * np.pi * m / L
    psi = np.sqrt(1 - q * q) * np.exp(1j * (q * x + amp * np.sin(kr * x))); prop = np.exp(-(k**2) * dt); ts = []; rip = []
    for i in range(int(T / dt) + 1):
        if i % 250 == 0:
            g = np.imag(np.fft.ifft(1j * k * np.fft.fft(psi)) / psi) - q; ts.append(i * dt); rip.append(2 * abs(np.mean(g * np.exp(-1j * kr * x))))
        psi = psi + dt / 2 * (1 - np.abs(psi)**2) * psi; psi = np.fft.ifft(prop * np.fft.fft(psi)); psi = psi + dt / 2 * (1 - np.abs(psi)**2) * psi
    return q, kr, np.array(ts), np.array(rip), psi, x
film = {}
for Q0 in (.45, .65):                                                          # the pictures: a longer run on a coarser ring, rate from the last two thirds
    q, kr, ts, rip, psi, x = ring(Q0, n=512, T=300., dt=.02); film[str(Q0)] = {'q': round(q, 4), 'k': round(kr, 4), 'D': round((1 - 3 * q * q) / (1 - q * q), 4), 't': [round(float(v), 1) for v in ts[::3]], 'a': [round(float(v), 4) for v in (rip / rip[0])[::3]]}
    s = np.polyfit(ts[len(ts) // 3:], np.log(rip[len(ts) // 3:]), 1)[0]; print(f'   picture run Q = {q:.3f}: rate {s:+.5f}   formula {-(1 - 3 * q * q) / (1 - q * q) * kr**2:+.5f}   ripple after 300 units {rip[-1] / rip[0]:.3f}')
out['rip'] = film
for Q0 in (.4, .55, .6, .65):
    q, kr, ts, rip, psi, x = ring(Q0); s = np.polyfit(ts[len(ts) // 3:], np.log(rip[len(ts) // 3:]), 1)[0]; a2 = 1 - q * q
    ex = -(kr**2 + a2) + np.sqrt(4 * q * q * kr**2 + a2**2); print(f'   Q = {q:.3f}: ripple grows at rate {s:+.5f}   -J\'(Q) k^2/(1 - Q^2) = {-(1 - 3 * q * q) / a2 * kr**2:+.5f}   full formula {ex:+.5f}')

print('5  chain of arrows: cos of the angle between two arrows r steps apart')
K = 3.; ratio = ive(1, K) / ive(0, K); M = 40000; n = 61
def draw(K, size):                                                              # von Mises angles by rejection from a uniform box, no library sampler
    o = np.empty(0)
    while len(o) < size:
        d = rng.uniform(-np.pi, np.pi, 2 * size); o = np.append(o, d[rng.random(2 * size) < np.exp(K * (np.cos(d) - 1))])
    return o[:size]
th = np.cumsum(draw(K, M * n).reshape(M, n), 1); c = np.cos(th).mean(0)
for r in (1, 5, 10, 20): print(f'   K = 3, r = {r:2d}: counted {c[r - 1]:.4f}   (I1/I0)^r = {ratio**r:.4f}')
print(f'   correlation length {-1 / np.log(ratio):.3f} steps, for low temperature 2K = {2 * K:.0f};  at K = 30: {-1 / np.log(ive(1, 30.) / ive(0, 30.)):.2f} against 60')
out['chain'] = {'K': K, 'c': [round(float(v), 4) for v in c[:40]], 'ratio': round(float(ratio), 6), 'one': [round(float(v), 3) for v in th[7][:40]]}

print('6  helium film at 1.2 K')
kB, hb, h, m = 1.380649e-23, 1.054571817e-34, 6.62607015e-34, 6.6464731e-27
rho = 2 / np.pi * kB * 1.2 * (m / hb)**2; print(f'   rho_s = {rho:.3e} kg/m^2, atoms per m^2 {rho / m:.3e}, eta = {kB * 1.2 / (2 * np.pi * (2 / np.pi) * kB * 1.2):.3f}')

print('7  first vortex in NbTi')
P0 = h / (2 * 1.602176634e-19); lam, xi = 240e-9, 4e-9; print(f'   Phi0 = {P0:.4e} Wb, mu0 Hc1 = {P0 / (4 * np.pi * lam**2) * (np.log(lam / xi) + .497):.3e} T, spacing at 1 T {np.sqrt(2 * P0 / 3**.5) * 1e9:.1f} nm, vortices per mm^2 {1e-6 / P0:.2e}')
e1 = quad(lambda r: r * kv(1, r)**2 + r * kv(0, r)**2, xi / lam, 40)[0]; print(f'   energy of field and current outside the core, in units of the prefactor: {e1:.3f}   ln(lam/xi) + 0.116 = {np.log(lam / xi) + np.log(2) - .5772:.3f}')
if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':'))
