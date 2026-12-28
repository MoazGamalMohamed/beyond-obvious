"""loss.py OUT.json : systems that exchange energy with the outside, so that their energies are complex numbers.
1. A row whose hopping to the right (tR) and to the left (tL) differ (Hatano and Nelson 1996): energies of a closed ring and of an open row, and where the states of the open row sit.
2. Random rows with hopping up to second neighbours: for points E of the complex plane, the winding of the energy loop round E (counted from the loop alone) against the number of states that end on the left wall minus those that end on the right wall, found from the open row itself (smallest singular values).
3. The contacts of a quantum Hall sample whose edge runs one way (Ochkan and others 2024): currents and voltages from the currents of the contacts alone.
4. Two coupled resonators, one of them with loss: two energies that meet at an exceptional point, and what happens to them on a road round it."""
import json
import os
import sys
os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np

R = {}; tR, tL, n = 1., .4, 40
ring = np.diag(np.full(n - 1, tR), -1) + np.diag(np.full(n - 1, tL), 1); row = ring.copy(); ring[0, -1], ring[-1, 0] = tR, tL; e1 = np.linalg.eigvals(ring); s = (tL / tR) ** .5
e2, v = np.linalg.eig(row.astype(float)); p = (abs(v) ** 2 / (abs(v) ** 2).sum(0)).sum(1) / n; R['row'] = dict(tR=tR, tL=tL, ring=[[round(float(z.real), 4), round(float(z.imag), 4)] for z in e1], open=[[round(float(z.real), 4), round(float(z.imag), 4)] for z in e2], place=[float(f'{x:.4g}') for x in p])
print('ring: largest imaginary part', abs(e1.imag).max().round(3), 'open row', abs(e2.imag).max().round(6), 'largest energy', e2.real.max().round(4), 'formula 2 sqrt(tR tL) cos', round(2 * s * tR * np.cos(np.pi / (n + 1)), 4), 'weight on the last ten places', p[-10:].sum().round(3))
grow = p[8:32]; R['row']['slope'] = float(np.polyfit(np.arange(24), np.log(grow), 1)[0]); print('growth per place', round(R['row']['slope'], 3), 'ln(tR/tL)', round(np.log(tR / tL), 3))
# a packet in the open row: it grows and stops at the wall
psi = np.exp(-(np.arange(n) - 8.) ** 2 / 8).astype(complex); w, U = np.linalg.eig(row); Ui = np.linalg.inv(U); R['packet'] = []
from scipy.linalg import expm
step = expm(-1j * row * .5)
for i in range(61):
    if i % 4 == 0: q = abs(psi) ** 2; R['packet'].append((q / q.sum()).round(4).tolist())
    psi = step @ psi

rng = np.random.default_rng(1); good = total = 0; m = 200; seen = {}
for _ in range(30):
    t = {j: rng.normal() + 1j * rng.normal() for j in (-2, -1, 0, 1, 2)}; T = sum(t[j] * np.eye(m, k=-j) for j in t); k = np.linspace(0, 2 * np.pi, 4001); loop = sum(t[j] * np.exp(-1j * k * j) for j in t)
    for _ in range(14):
        E = 1.5 * (rng.normal() + 1j * rng.normal())
        if abs(loop - E).min() < .5: continue
        wind = int(round(np.unwrap(np.angle(loop - E))[[0, -1]] @ [-1, 1] / 2 / np.pi)); u, sv, vh = np.linalg.svd(T - E * np.eye(m)); small = int((sv < 1e-6).sum()); left = sum((abs(vh[-1 - i]) ** 2)[:m // 2].sum() > .5 for i in range(small)); net = left - (small - left); total += 1; good += net == wind; seen[wind] = seen.get(wind, 0) + 1
R['theorem'] = dict(tried=int(total), agree=int(good), windings={str(a): b for a, b in sorted(seen.items())}); print('winding against the number of states at a wall:', good, 'of', total, seen)

# contacts: contact j receives from contact j-1 through the edge; its outer arm is connected to the ground: I_j = g (2 V_j - V_(j-1)), in units of e^2/h
arms = 8; G = 2 * np.eye(arms) - np.diag(np.ones(arms - 1), -1); V = np.linalg.solve(G, np.eye(arms)[0]); closed = G.copy(); closed[0, -1] = -1; Vc = np.linalg.solve(closed, np.eye(arms)[0]); R['hall'] = dict(V=V.tolist(), closed=Vc.tolist(), matrix=G.tolist(), loop=[[float(z.real), float(z.imag)] for z in np.linalg.eigvals(closed)])
print('voltages of the arms', V.round(4), 'ratio', (V[1:] / V[:-1]).round(3)); both = 2 * np.eye(arms) - .5 * (np.diag(np.ones(arms - 1), -1) + np.diag(np.ones(arms - 1), 1)); R['hall']['both'] = np.linalg.solve(both, np.eye(arms)[3]).tolist()

# two resonators: frequencies +-d/2, coupling 1, loss 2g in the second
ep = lambda d, g: np.linalg.eigvals(np.array([[d / 2, 1], [1, -d / 2 - 2j * g]])) + 1j * g
R['ep'] = dict(g=np.linspace(0, 2, 81).round(3).tolist(), E=[[[float(z.real), float(z.imag)] for z in sorted(ep(0, g), key=lambda z: (round(z.real, 9), z.imag))] for g in np.linspace(0, 2, 81)])
for name, c in (('round it', 1.), ('beside it', 1.8)):
    tr = [ep(.6 * np.cos(0), c + .4 * np.sin(0))]
    for a in np.linspace(0, 2 * np.pi, 401)[1:]:
        z = ep(.6 * np.cos(a), c + .4 * np.sin(a)); tr.append(z if abs(z - tr[-1]).sum() < abs(z[::-1] - tr[-1]).sum() else z[::-1])
    swap = abs(tr[-1] - tr[0][::-1]).sum() < 1e-6; R['ep'][name] = dict(swap=bool(swap), track=[[[round(float(q.real), 4), round(float(q.imag), 4)] for q in z] for z in tr[::8]]); print('road', name, 'the exceptional point: the two energies change places' if swap else 'the exceptional point: each comes back to itself')
json.dump(R, open(sys.argv[1], 'w'), separators=(',', ':'))
