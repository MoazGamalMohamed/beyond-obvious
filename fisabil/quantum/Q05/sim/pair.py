#!/usr/bin/env python3
"""Lecture 5, test 1: two particles, each at its own beam splitter (the last step of the Geneva experiment, Tittel et al. 1998).

What the program knows: the Schroedinger equation of two particles that do not interact,
      i d(psi)/dt = [ -(1/2) d2/dx1^2 - (1/2) d2/dx2^2 + V(x1) + V(x2) ] psi(x1, x2, t)        (hbar = m = 1),
the starting wave (both particles on their short paths, or both on their long paths) and two phase plates, one for each particle.
What it does NOT know: the table of four amplitudes, the product rule, the gate matrices, the formula (1 + cos(phi1 + phi2))/2.

      python3 pair.py OUT.json          about one minute on three processors
Each particle comes to the thin barrier at x = 0 from the left (path 0) or from the right (path 1); half of the wave goes through, half is thrown back.
Detector 0 of particle 1 stands on the right, detector 0 of particle 2 on the left (the two devices are mirror images of one another)."""
import base64, json, sys
import numpy as np
from multiprocessing import Pool
from scipy.fft import fft2, ifft2, fft, ifft

L, N = 44.0, 320                       # each coordinate runs from -L to L on N points
K0, S, D = 4.0, 3.5, 16.0              # mean wave number, width and starting distance of the wave packets
DT, T = 0.0125, 8.0                    # time step, duration
x = np.linspace(-L, L, N, endpoint=False); dx = x[1] - x[0]; k = 2 * np.pi * np.fft.fftfreq(N, dx)
CUT = slice(N // 2 - 80, N // 2 + 80)  # the part of each coordinate that is kept for the pictures: 160 points, from -22 to 22
packet = lambda side: np.exp(-(x - side * D) ** 2 / (4 * S * S) - 1j * side * K0 * x)

def barrier(g):
    v = np.zeros(N); v[N // 2] = g / dx; return v
def through(g):
    """how much of one packet passes a barrier of strength g (one particle, one coordinate)"""
    p = packet(-1); p = p / np.sqrt((abs(p) ** 2).sum()); A, B = np.exp(-0.5j * DT * barrier(g)), np.exp(-0.5j * DT * k * k)
    for _ in range(round(T / DT)): p = A * ifft(B * fft(A * p))
    return (abs(p[x > 0]) ** 2).sum()
def half():
    """the strength for which exactly one half passes (found by halving the interval)"""
    a, b = 1.0, 9.0
    for _ in range(26):
        m = (a + b) / 2; a, b = (m, b) if through(m) > 0.5 else (a, m)
    return (a + b) / 2

def run(job):
    phi1, phi2, g, keep = job                                                # keep > 0: keep that many pictures of the density
    l, r = packet(-1), packet(+1)
    psi = np.outer(l, l) + np.outer(r, r) if keep >= 0 else np.outer(l + r, l + r)      # both on path 0, or both on path 1: nothing tells which.  keep < 0: the control, two particles with nothing in common
    psi = psi / np.sqrt((abs(psi) ** 2).sum())
    psi = psi * np.exp(1j * phi1 * (x > 0))[:, None]                         # the plate in the long path of particle 1 acts on x1 only
    psi = psi * np.exp(1j * phi2 * (x > 0))[None, :]                         # the plate in the long path of particle 2 acts on x2 only
    v = np.exp(-0.5j * DT * barrier(g)); V = v[:, None] * v[None, :]; q = np.exp(-0.5j * DT * k * k); Q = q[:, None] * q[None, :]
    n = round(T / DT); shots = []
    for i in range(n + 1):
        if keep > 0 and i % (n // keep) == 0: shots.append((abs(psi[CUT, CUT]) ** 2).astype(np.float32))
        if i < n: psi = V * ifft2(Q * fft2(V * psi))
    P = abs(psi) ** 2; one, two = x > 0, x < 0                               # detector 0 of each particle
    p = [[P[np.ix_(a, b)].sum() for b in (two, ~two)] for a in (one, ~one)]  # joint probabilities p[result of 1][result of 2]
    return dict(phi1=phi1, phi2=phi2, p=[[float(c) for c in r_] for r_ in p], norm=float(P.sum())), shots

def pictures(g):
    """three short films of the density in the plane (x1, x2), for phi1 + phi2 = 0, 180 and 90 degrees; every picture is the square root of the density in 256 steps"""
    with Pool(2) as pool: A = pool.map(run, [(0.0, 0.0, g, 40), (np.pi / 2, np.pi / 2, g, 40), (np.pi / 4, np.pi / 4, g, 40)])
    top = np.sqrt(max(s.max() for _, S_ in A for s in (S_[0], S_[-1])))
    code = lambda S_: [base64.b64encode(np.clip(255 * np.sqrt(f) / top, 0, 255).astype(np.uint8).tobytes()).decode() for f in S_]
    return dict(n=160, half=float(-x[CUT][0]), dt=T / 40, frames=[code(S_) for _, S_ in A])

if __name__ == '__main__':
    out = sys.argv[1]; g = half(); print(f'strength of the barrier {g:.4f}, passes {through(g):.6f}')
    jobs = [(np.pi * i / 6, np.pi * j / 3, g, 0) for j in range(3) for i in range(13)] + [(np.pi * i / 6, 0.0, g, -1) for i in range(13)]
    with Pool(3) as pool: res = [r for r, _ in pool.imap(run, jobs)]
    pairs, control = res[:39], res[39:]; worst = 0
    print(' phi1  phi2 | results equal: wave   (1+cos)/2 | result 0 of the first alone, of the second alone')
    for r in pairs:
        p = np.array(r['p']); same, law = p[0, 0] + p[1, 1], (1 + np.cos(r['phi1'] + r['phi2'])) / 2
        r['same'], r['one'], r['two'] = float(same), float(p[0].sum()), float(p[:, 0].sum()); worst = max(worst, abs(same - law), abs(p[0].sum() - .5), abs(p[:, 0].sum() - .5))
        print(f"{np.degrees(r['phi1']):5.0f} {np.degrees(r['phi2']):5.0f} | {same:8.4f} {law:8.4f} | {r['one']:.4f} {r['two']:.4f}")
    print(f'largest difference from the law: {worst:.4f}')
    print('control, two particles with nothing in common: result 0 of the first alone, a - b test (p00 p11 - p01 p10)')
    for r in control:
        p = np.array(r['p']); r['one'] = float(p[0].sum()); print(f"{np.degrees(r['phi1']):5.0f} | {r['one']:.4f} | {p[0, 0] * p[1, 1] - p[0, 1] * p[1, 0]:+.5f}")
    json.dump(dict(g=g, k0=K0, sigma=S, d=D, runs=pairs, control=control, worst=float(worst), film=pictures(g)), open(out, 'w'))
