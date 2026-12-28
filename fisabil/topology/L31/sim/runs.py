"""runs.py PART OUT.json : the calculations of the lecture with crowd.py. Parts:
scan   : distance of the fourth level from the first and spread of the lowest three, for 21 cells, filling 1/3 and 2/3, for several angles
big    : the levels of 9 holes on 27 cells for every total momentum
flow   : the three lowest levels of 7 holes on 21 cells while the flux through the hole of the torus grows by three flux quanta
chern  : phases collected by the three states over the square of the two fluxes: Hall conductance in e^2/h
order  : structure factor and occupation at two angles: a liquid against a crystal"""
import json
import sys
import numpy as np
from crowd import Crowd

part, out = sys.argv[1:3]; arg = sys.argv[3:]


def lowest(c, k=4):
    L = sorted((float(e), K) for K in range(c.ns) for e in c.low(K, k)); return L


def triple(c):
    """the three lowest states for all momenta: list of (energy, sector, vector)"""
    L = []
    for K in c.corners:
        e, v = c.low(K, 2, True); L.append((float(e[0]), K, v[:, 0]))
    return L


if part == 'scan':
    R = []
    for d in arg[1].split(','):
        c = Crowd(21, int(arg[0]), float(d), eps=float(arg[2]) if len(arg) > 2 else 10.); L = lowest(c, 3); R.append(dict(deg=float(d), N=c.N, low=[(round(e - L[0][0], 4), K) for e, K in L[:8]], spread=L[2][0] - L[0][0], gap=L[3][0] - L[2][0])); print(R[-1], flush=True)
if part == 'big':
    c = Crowd(27, 9, float(arg[0])); R = []
    for K in range(int(arg[1]), int(arg[2])): e = c.low(K, 3); R.append((K, [float(x) for x in e])); print(R[-1], flush=True)
if part == 'flow':
    R = []
    for f in np.arange(0, 3.01, .25): c = Crowd(21, 7, 2., flux=(f, 0)); R.append(dict(flux=float(f), low=[[float(x) for x in c.low(K, 2)] for K in c.corners])); print(R[-1], flush=True)
if part == 'chern':
    N = int(arg[0]); n = int(arg[1]); P = {}
    for i in range(n + 1):
        for j in range(n + 1): c = Crowd(21, N, float(arg[2]), eps=float(arg[3]) if len(arg) > 3 else 10., flux=(i / n, j / n)); P[i, j] = (c.u, triple(c), c.sector)
        print(i, flush=True)
    def over(a, b, t):
        """overlap of two states of the crowd at neighbouring fluxes: every hole brings the overlap of its own wave"""
        ua, ta, sec = P[a]; ub, tb, _ = P[b]; one = np.einsum('ip,ip->i', ua.conj(), ub); st = sec[ta[t][1]]; f = np.ones(len(st), complex)
        for q in range(21): f = np.where(st >> q & 1, f * one[q], f)
        return np.vdot(ta[t][2], f * tb[t][2])
    F = np.zeros((3, n, n)); weak = 1
    for t in range(3):
        for i in range(n):
            for j in range(n):
                o = [over(a, b, t) for a, b in (((i, j), (i + 1, j)), ((i + 1, j), (i + 1, j + 1)), ((i + 1, j + 1), (i, j + 1)), ((i, j + 1), (i, j)))]; F[t, i, j] = -np.angle(np.prod(o)); weak = min(weak, min(map(abs, o)))
    R = dict(N=N, deg=float(arg[2]), each=(F.sum((1, 2)) / 2 / np.pi).tolist(), total=float(F.sum() / 2 / np.pi), smallest_overlap=float(weak), map=(F.sum(0) / 2 / np.pi * n * n).tolist()); print({k: R[k] for k in ('N', 'each', 'total', 'smallest_overlap')})
if part == 'order':
    R = []
    for d in arg:
        c = Crowd(21, 7, float(d)); L = triple(c); S = np.mean([[s for _, s in c.structure(K, v)] for _, K, v in L], 0); q = [x for x, _ in c.structure(L[0][1], L[0][2])]; occ = np.mean([c.occupation(K, v) for _, K, v in L], 0)
        R.append(dict(deg=float(d), q=(np.array(q) / np.linalg.norm(c.m.b1)).tolist(), S=S.tolist(), occupation=occ.tolist())); print(d, sorted(zip(np.round(R[-1]['q'], 3), np.round(S, 3))), 'occ', occ.min().round(3), occ.max().round(3), flush=True)
json.dump(R, open(out, 'w'))
