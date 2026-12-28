"""magnon.py OUT.json : waves of tilted spins (magnons).
1. A honeycomb sheet of spins that prefer one direction (coupling J), with the Dzyaloshinskii-Moriya coupling D between second neighbours: one turned spin moves as the particle of Lecture 16. Energies in units of J S, magnetic field gives the smallest energy B0.
   Heat: kappa_xy per layer in units of k_B^2 J S / hbar is found in two ways: (a) formula of Matsumoto and Murakami with the Berry curvature; (b) every state is pushed slowly and its velocity to the side is measured. (b) knows no curvature.
2. A magnet with two opposite sublattices, whose environments are turned by a quarter turn against each other (altermagnet): coupling J between the sublattices, J1 and J2 inside them. Every spin turns round the field of its neighbours (Landau and Lifshitz equation);
   the frequencies are read from the movement with a Fourier transform and compared with the formula of the notes."""
import json
import os
import sys
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
from scipy.special import spence

D, B0 = .1, .05; a1, a2 = np.array([3 ** .5, 0]), np.array([3 ** .5 / 2, 1.5]); second = (a1, a2 - a1, -a2); first = (np.array([0, 1.]), np.array([3 ** .5 / 2, -.5]), np.array([-3 ** .5 / 2, -.5]))
R = {}; bose = lambda e, T: 1 / np.expm1(e / T)


def h(kx, ky):
    g = -sum(np.exp(1j * (kx * d[0] + ky * d[1])) for d in first); m = 2 * D * sum(np.sin(kx * b[0] + ky * b[1]) for b in second); H = np.zeros(np.shape(kx) + (2, 2), complex); H[..., 0, 0], H[..., 1, 1], H[..., 0, 1], H[..., 1, 0] = 3 + B0 + m, 3 + B0 - m, g, g.conj(); return H


n = 180; G = 2 * np.pi * np.linalg.inv(np.array([a1, a2])).T; s = np.arange(n + 1) / n; K = s[:, None, None] * G[0] + s[None, :, None] * G[1]; e, v = np.linalg.eigh(h(K[..., 0], K[..., 1])); ov = lambda x, y: np.einsum('ijkn,ijkn->ijn', x.conj(), y)
F = -np.angle(ov(v[:-1, :-1], v[1:, :-1]) * ov(v[1:, :-1], v[1:, 1:]) * ov(v[1:, 1:], v[:-1, 1:]) * ov(v[:-1, 1:], v[:-1, :-1])); em = (e[1:, 1:] + e[:-1, :-1] + e[1:, :-1] + e[:-1, 1:]) / 4; R['chern'] = (F.sum((0, 1)) / 2 / np.pi).round(5).tolist(); print('Chern numbers', R['chern'], 'gap', (e[..., 1].min() - e[..., 0].max()).round(3))
li2 = lambda q: spence(1 + q)                                                                                 # Li2(-q)
c2 = lambda q: (1 + q) * np.log((1 + q) / q) ** 2 - np.log(q) ** 2 - 2 * li2(q); Ts = [.1, .2, .3, .5, .75, 1., 1.5]; R['T'] = Ts; R['formula'] = [-float(T * (c2(bose(em, T)) * F).sum() / (2 * np.pi) ** 2) for T in Ts]; R['curve'] = [[float(T), -float(T * (c2(bose(em, T)) * F).sum() / (2 * np.pi) ** 2)] for T in np.linspace(.04, 1.6, 40)]

# every state is pushed: the wave vector grows slowly to the right, the equation of motion is solved step by step, and the velocity to the side is read. What is left after the slope of the band is taken away is the anomalous velocity (Lecture 17)
m = 72; s = (np.arange(m) + .5) / m; K = s[:, None, None] * G[0] + s[None, :, None] * G[1]; kx, ky = K[..., 0], K[..., 1]; d = 1e-4; vy = lambda x: (h(x, ky + d) - h(x, ky - d)) / 2 / d; e0, z = np.linalg.eigh(h(kx, ky)); push, dt = .01, .1; x = kx.copy(); got = np.zeros((m, m, 2)); count = 0; mean = lambda z, A: np.einsum('ijkn,ijkl,ijln->ijn', z.conj(), A, z).real
for step in range(900):
    f = push * np.sin(np.pi / 2 * min(1, step / 600)) ** 2; x = x + f * dt / 2; e1, u = np.linalg.eigh(h(x, ky)); z = np.einsum('ijkn,ijn,ijln,ijlq->ijkq', u, np.exp(-1j * e1 * dt), u.conj(), z); x = x + f * dt / 2
    if step >= 600 and step % 5 == 0: e1, u = np.linalg.eigh(h(x, ky)); A = vy(x); got += (mean(z, A) - mean(u, A)) / push; count += 1
side = got / count; ek = np.linalg.eigvalsh(h(x, ky)); cell = 2 * np.pi * 2 * np.pi / (3 * 3 ** .5 / 2) / m / m; R['pushed_heat'] = [-float(T * (c2(bose(ek, T)) * side).sum() * cell / (2 * np.pi) ** 2) for T in Ts]; R['pushed'] = float(side[..., 0].sum() * cell / 2 / np.pi); print('sum of the sideways velocity of the lower band over 2 pi', round(R['pushed'], 4))
for T, a, b in zip(Ts, R['formula'], R['pushed_heat']): print('T', T, 'curvature', round(a, 5), 'pushed', round(b, 5))
R['scale'] = dict(D=D, B0=B0)

# 2: altermagnet
J0, J1, J2, m = 1., .45, .05, 32; rng = np.random.default_rng(3); S = np.zeros((2, m, m, 3)); S[0, ..., 2], S[1, ..., 2] = 1, -1; S[..., :2] = .001 * rng.normal(size=(2, m, m, 2)); S /= np.linalg.norm(S, axis=-1, keepdims=True); ro = np.roll
def field(S):
    A, B = S; nA = B + ro(B, 1, 0) + ro(B, 1, 1) + ro(B, (1, 1), (0, 1)); nB = A + ro(A, -1, 0) + ro(A, -1, 1) + ro(A, (-1, -1), (0, 1)); return np.stack([-J0 * nA + J1 * (ro(A, 1, 0) + ro(A, -1, 0)) + J2 * (ro(A, 1, 1) + ro(A, -1, 1)), -J0 * nB + J2 * (ro(B, 1, 0) + ro(B, -1, 0)) + J1 * (ro(B, 1, 1) + ro(B, -1, 1))])
rhs = lambda S: np.cross(S, field(S)); dt = .04; every = 5; steps = 2048 * every; keep = []
for i in range(steps):
    if i % every == 0: Z = S[..., 0] + 1j * S[..., 1]; f = np.fft.ifft2(Z, axes=(1, 2)); keep.append(np.stack([f[:, :, 0], f[:, 0, :], f[:, range(m), range(m)]], 0))
    a = rhs(S); b = rhs(S + dt / 2 * a); c = rhs(S + dt / 2 * b); d = rhs(S + dt * c); S = S + dt / 6 * (a + 2 * b + 2 * c + d); S /= np.linalg.norm(S, axis=-1, keepdims=True)
Z = np.array(keep); P = abs(np.fft.fft(Z * np.hanning(len(Z))[:, None, None, None], axis=0)) ** 2; P = P.sum(2); w = 2 * np.pi * np.fft.fftfreq(len(Z), dt * every); k = 2 * np.pi * np.arange(m) / m; R['alter'] = dict(J=[J0, J1, J2], paths=[])
def formula(kx, ky): A = 4 * J0 + 2 * J1 * (1 - np.cos(kx)) + 2 * J2 * (1 - np.cos(ky)); B = 4 * J0 + 2 * J2 * (1 - np.cos(kx)) + 2 * J1 * (1 - np.cos(ky)); g = 4 * J0 * np.cos(kx / 2) * np.cos(ky / 2); r = np.sqrt(((A + B) / 2) ** 2 - g * g); return r + (A - B) / 2, r - (A - B) / 2
worst = 0
for t, (name, kx, ky) in enumerate((('x', k, 0 * k), ('y', 0 * k, k), ('diagonal', k, k))):
    row = []
    for j in range(1, m // 2 + 1):
        peak = lambda sel: abs(w[sel][np.argmax(P[sel, t, j])]); p1, p2 = peak(w < 0), peak(w > 0); f1, f2 = formula(kx[j], ky[j]); row.append([round(float(k[j]), 4), float(p1), float(p2), float(f1), float(f2)]); worst = max(worst, abs(p1 - f1), abs(p2 - f2))
    R['alter']['paths'].append(dict(name=name, rows=row)); print(name, [[round(z, 2) for z in q] for q in row[7::8]])
R['alter']['worst'] = float(worst); R['alter']['resolution'] = float(w[1]); print('largest distance from the formula', round(worst, 4), 'resolution', round(w[1], 4))
json.dump(R, open(sys.argv[1], 'w'), separators=(',', ':'))
