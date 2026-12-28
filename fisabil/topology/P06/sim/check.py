#!/usr/bin/env python3
"""Problem session 6 (Lectures 11 and 12): every answer once more, by a way that does not use the formula of the solution.
  check.py [OUT.json]     prints formula against numerics; with a file name it also writes what the pictures need"""
import json, os, sys, time
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
import numpy as np
from itertools import product
from multiprocessing import Pool
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
OUT = sys.argv[1] if len(sys.argv) > 1 else None
rng = np.random.default_rng(6); out = {}; PI = np.pi; t0 = time.time()
R = lambda x, n=4: [R(v, n) for v in x] if np.ndim(x) else round(float(x), n)
E, H, ME, KB = 1.602176634e-19, 6.62607015e-34, 9.1093837e-31, 1.380649e-23; HB = H / 2 / PI                 # SI units
def newton(f, z0, v0, T, n=4000, **k):
    """path of one particle, acceleration f(t, z, v), z = x + i y"""
    g = lambda t, s: (lambda z, v: (lambda a: [v.real, v.imag, a.real, a.imag])(f(t, z, v)))(complex(s[0], s[1]), complex(s[2], s[3])); s = solve_ivp(g, (0, T), [z0.real, z0.imag, v0.real, v0.imag], t_eval=np.linspace(0, T, n + 1), rtol=1e-10, atol=1e-12 * abs(z0 or 1), **k); return s.t, s.y[0] + 1j * s.y[1], s.y[2] + 1j * s.y[3]

# 1 ---------------------------------------------------------------- the numbers of a real layer
print('1  a layer of gallium arsenide, 3.0e15 electrons per square metre, 10 T'); m, Bf, ne = .067 * ME, 10., 3e15
t, z, v = newton(lambda t, z, v: 1j * E * Bf / m * v, 0j, 2e5 + 0j, 4e-13); ph = np.unwrap(np.angle(v)); T = np.interp(2 * PI, ph, t)
print(f'   Newton: one round takes {T:.3e} s; h over this time {H / T / E * 1e3:.2f} meV;  length {np.sqrt(HB / E / Bf):.2e} m')
free = rng.exponential(38e-12, 200000); print(f'   rounds between two collisions, mean of 200000 free times of mean 38 ps: {free.mean() / T:.0f}')
def torus(L, N):
    """levels of an electron that hops on a closed sheet of L x L places with N flux quanta"""
    H0 = np.zeros((L * L, L * L), complex); a = N / L**2; i = lambda x, y: (x % L) * L + y % L
    for x in range(L):
        for y in range(L): H0[i(x + 1, y), i(x, y)] -= np.exp(2j * PI * a * L * y) if x == L - 1 else 1; H0[i(x, y + 1), i(x, y)] -= np.exp(-2j * PI * a * x)
    return np.linalg.eigvalsh(H0 + H0.conj().T)
for N in (6, 12): w = torus(16, N); g = np.diff(w[:40]); print(f'   closed sheet, {N} flux quanta: states below the first gap {np.argmax(g > .3 * g.max()) + 1}'); out['torus'] = R(w[:30], 4)
sq = 1e-12; seats = sq * E * Bf / H; print(f'   in a square micrometre: {ne * sq:.0f} electrons on {seats:.0f} seats, {ne * sq / seats:.3f} filled levels;  one full level at {ne * H / E:.1f} T, two at {ne * H / E / 2:.1f} T')

# 2 ---------------------------------------------------------------- why Hall did not see steps
print('2  the gold leaf of 1879'); B2, tau, n3, d = .2, 2.7e-14, 5.9e28, 1e-7; t, z, v = newton(lambda t, z, v: 1j * E * B2 / ME * v, 0j, 1.4e6 + 0j, 2e-10); T2 = np.interp(2 * PI, np.unwrap(np.angle(v)), t); nu = n3 * d * H / E / B2
print(f'   one round {T2:.2e} s, time between collisions {tau:.1e} s: part of a round 1/{T2 / tau:.0f};  distance of levels {H / T2 / E * 1e3:.4f} meV, thermal energy at 300 K {KB * 300 / E * 1e3:.1f} meV, ratio {KB * 300 * T2 / H:.0f}')
print(f'   filled levels {nu:.2e}, one level more changes the resistance by one part in {nu:.1e}'); hall = []
for wt in (.001, .1, .5, 1, 3, 10):
    s = rng.exponential(1, 400000); w = np.exp(1j * wt * s); x, vx = 0, 0; a = -1.; dz = a * ((w - 1) / (1j * wt) - s) / (1j * wt); u = dz.sum() / s.sum(); r = -1 / u                # force E along x, electrons start from rest after each collision; field over current, both complex
    hall.append([wt, R(abs(r.imag) / wt, 4), R(r.real * 1., 4)]); print(f'   accidental collisions, angle between two {wt:6}: Hall resistance over B/ne = {abs(r.imag) / wt:.4f}, resistance along the sheet times time / (m / n e^2) = {r.real:.4f}')
out['hall'] = hall

# 3 ---------------------------------------------------------------- a magnet made of rotation
print('3  a cloud in a round trap, seen from a frame that turns'); W = 2 * PI * 100; t, z, v = newton(lambda t, z, v: -W * W * z, 2e-5 + 0j, 1j * .35 * W * 2e-5 + .2 * W * 2e-5, .02); q = z * np.exp(-1j * W * t); c = (q[:2000].mean()); a = np.unwrap(np.angle(q - c)); print(f'   in the turning frame: a circle, radius {abs(q - c).mean():.3e} m with spread {abs(q - c).std() / abs(q - c).mean():.1e}, {abs(a[-1] - a[0]) / 2 / PI / (W * .02 / 2 / PI):.4f} rounds in one round of the frame, sense {"clockwise" if a[-1] < a[0] else "anticlockwise"}'); out['rot'] = {'lab': R(np.c_[z.real, z.imag][:2001:25] / 2e-5, 4), 'turn': R(np.c_[q.real, q.imag][:2001:25] / 2e-5, 4), 'c': R([c.real / 2e-5, c.imag / 2e-5])}
def trap(l, n=1500, L=9.):
    r = (np.arange(n) + .5) * L / n; h = L / n; rp = np.sqrt((r[:-1] + h / 2)**2 / r[:-1] / r[1:]); return eigh_tridiagonal(1 / h**2 + l * l / 2 / r**2 + r * r / 2, -.5 / h**2 * rp, select='i', select_range=(0, 2))[0]
lv = np.array([trap(abs(l)) - l for l in range(8)]); print('   levels minus turning, in units of hbar times the frequency, states with 0 ... 7 turns:', [f'{x.min():.3f} to {x.max():.3f}' for x in lv.T])
M = 3.8e-26; print(f'   100 rounds a second: distance {2 * HB * W / KB:.2e} K, area of a seat {H / 2 / M / W:.2e} m^2, side {np.sqrt(H / 2 / M / W) * 1e6:.1f} micrometres')

# 4 ---------------------------------------------------------------- a hill
print('4  an electron on a hill, k = curvature of the hill over m omega_c^2'); hill = []
for k in (.003, .05, .15, .24, .26, .3):
    T4 = 2500 if k == .003 else 300; t, z, v = newton(lambda t, z, v: 1j * v + k * z, 1 + 0j, 0j, T4 if k < .25 else 40, 12000)
    if k < .25: a = np.unwrap(np.angle(z)); s = np.polyfit(t, a, 1)[0]; far = abs(z).max(); hill.append([k, R(s, 5), R(far, 3)]); print(f'   k = {k}: turns about the summit with {s:.5f} omega_c (exact slow root {(1 - np.sqrt(1 - 4 * k)) / 2:.5f}, contour rule {k:.5f}), farthest distance {far:.2f}')
    else: print(f'   k = {k}: distance after 40 / omega_c is {abs(z[-1]):.1e} times the first: it leaves')
    if k in (.05, .24, .26): out['path' + str(k)[2:]] = R(np.c_[z.real, z.imag][::{.05: 20, .24: 12, .26: 60}[k]][:{.05: 600, .24: 700, .26: 160}[k]], 3)
kap = 2 * 1e-3 * E / (50e-9)**2; mw = E * E * Bf * Bf / m; w4 = kap / E / Bf; print(f'   hill that falls 1 meV over 50 nm at 10 T: k = {kap / mw:.4f}, one walk round it {2 * PI / w4:.1e} s = {2 * PI / w4 / T:.0f} cyclotron rounds; escape when it falls {.25 * mw / 2 * (50e-9)**2 / E * 1e3:.0f} meV'); out['hill'] = hill

# 5 ---------------------------------------------------------------- Hex on a small board
print('5  all boards of Hex')
def won(b, L):
    seen = {(i, 0) for i in range(L) if b[i][0]}; Q = list(seen)
    while Q:
        i, j = Q.pop()
        if j == L - 1: return True
        for a, c in ((0, 1), (1, 0), (-1, 0), (0, -1), (1, -1), (-1, 1)):
            n = (i + a, j + c)
            if 0 <= n[0] < L and 0 <= n[1] < L and b[n[0]][n[1]] and n not in seen: seen.add(n); Q.append(n)
    return False
for L in (1, 2, 3, 4): W5 = [won([x[i * L:(i + 1) * L] for i in range(L)], L) for x in product((0, 1), repeat=L * L)]; print(f'   side {L}: {len(W5)} boards, water connects left and right on {sum(W5)}'); out['hex%d' % L] = [len(W5), sum(W5)] if L != 2 else [len(W5), sum(W5), [int(a) for a in W5]]

# 6 ---------------------------------------------------------------- Laughlin's ring from its energy
print("6  energy of a ring against the flux through its hole")
def ring(j, f, n, slope=.05, w=.35):
    """level n of the seat j on a ring; hbar = m = omega_c = 1, distance of neighbours w, f = flux in quanta, slope = force of the voltage"""
    y0 = (j + f) * w; L, k = 12., 1600; y = np.linspace(y0 - L, y0 + L, k); h = y[1] - y[0]; return eigh_tridiagonal(1 / h**2 + (y - y0)**2 / 2 + slope * y, np.full(k - 1, -.5 / h**2), select='i', select_range=(n, n))[0][0]
F6 = np.linspace(0, 1, 11); M6 = 12
for n in (1, 2): En = np.array([sum(ring(j, f, q) for j in range(M6) for q in range(n)) for f in F6]); V = .05 * .35 * M6; I = np.gradient(En, F6, edge_order=2); print(f'   {n} full levels, {M6} seats each: energy gained with one quantum over e V = {(En[-1] - En[0]) / V:.5f}; e V / (current times h/e) = {V / I.mean():.5f}'); out['E%d' % n] = R((En - En[0]) / V, 5)

# 7 ---------------------------------------------------------------- from end to end: a bar with six contacts, from the Schroedinger equation
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'L12', 'sim'))
import bar
def ends(a):
    n, k = a; w = 2 * bar.F; x = np.arange(bar.LX)[:, None]; V = np.repeat((n - k) * w * np.exp(-((x - bar.LX / 2 + .5) / 9.)**8), bar.LY, 1); T = bar.chances(*bar.bar(bar.LX, bar.LY, V)[:3], {1: 1.02, 2: 1.96, 3: 2.88}[n] * w); G = -T.copy(); np.fill_diagonal(G, 0); G += np.diag(T.sum(0) - np.diag(T)); q = [0, 1, 2, 4, 5]; U = np.zeros(6); U[q] = np.linalg.solve(G[np.ix_(q, q)], np.array([1., 0, 0, 0, 0])); return n, k, U
print('7  from end to end, in units of h/e^2'); J = [(1, 1), (2, 2), (2, 1), (3, 3), (3, 1)]; out['bar'] = []
with Pool(min(3, os.cpu_count())) as p:
    for n, k, U in p.imap(ends, J): out['bar'].append([n, k, *R([U[0], U[1] - U[5], U[1] - U[2]], 4)]); print(f'   {n} lanes, {k} pass the barrier: end to end {U[0]:.4f} (1/{k} = {1 / k:.4f}), Hall {U[1] - U[5]:.4f}, along {U[1] - U[2]:.4f}, sum {U[1] - U[5] + U[1] - U[2]:.4f}')
print(f'{time.time() - t0:.0f} s')
if OUT: json.dump(out, open(OUT, 'w'), separators=(',', ':'))
