"""problems.py OUT.json : independent checks of the problems of Lecture 28.

(a) four source and sink points of Na3Bi when the s and the p levels are shifted differently by a magnetic field: found by a search for zero gaps, compared with the formula of the notes;
(b) a plate with quarter turns without the half flux quantum: levels of one square and the smallest gap of the bands;
(c) all cards of one band and of two bands: how many are atomic, fragile, topological; is a card with number 0 modulo 4 always a sum or difference of atomic cards?
(d) the masses of the four cones of tin telluride for a displacement u, by the determinant of the notes."""
import itertools
import json
import sys
import numpy as np
from scipy.optimize import minimize_scalar
from axis import H, M0, M1
from corner import bloch4
from catalogue import atomic_cards, verdict, chern_card

if __name__ == '__main__':
    R = {}
    d = .01; Z = d * np.diag([1., 0, -1, 0]); R['field'] = []                    # the field moves the two s levels by +d and -d; order (s up, p up, s down, p down)
    for b in (0, 2):
        f = lambda k: (lambda e: abs(e[1] - e[0]))(np.linalg.eigvalsh((H(0, 0, k) + Z)[b:b + 2, b:b + 2])); r = minimize_scalar(f, bounds=(.05, .13), method='bounded', options=dict(xatol=1e-12)); g = (1 if b == 0 else -1) * d / 2
        R['field'].append([float(r.x), float(np.sqrt(-(M0 + g) / M1)), float(r.fun)])
    print('crossings (search, formula, gap left):', R['field'])
    sq = lambda s: np.array([[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, s], [1, 0, s, 0]], float); R['square'] = [np.linalg.eigvalsh(sq(1)).round(6).tolist(), np.linalg.eigvalsh(sq(-1)).round(6).tolist()]; print('one square without and with half a flux quantum:', R['square'])
    k = 2 * np.pi * np.arange(48) / 48
    def noflux(x, y, g, l): h = bloch4(x, y, g, l).copy(); h[3, 2] *= -1; h[2, 3] *= -1; return h
    R['bands'] = [float(min(e[2] - e[1] for x in k for y in k for e in [np.linalg.eigvalsh(F(x, y, .4, 1.))])) for F in (noflux, bloch4)]; print('smallest gap in the middle without and with the flux:', R['bands'], 'formula with flux:', 2 * np.sqrt(2) * .6)
    A = atomic_cards(); R['cards'] = {}
    for n in (1, 2):
        four = [c for c in itertools.product(range(n + 1), repeat=4) if sum(c) == n]; two = [c for c in itertools.product(range(n + 1), repeat=2) if sum(c) == n]; V = [(verdict(g + m + x, A), chern_card(list(g + m + x))) for g in four for m in four for x in two]
        R['cards'][n] = dict(all=len(V), **{v: sum(a == v for a, _ in V) for v in ('atoms', 'fragile', 'topological')}, zero=sum(c == 0 for _, c in V)); assert all((a == 'topological') == (c != 0) for a, c in V)
    print('cards:', R['cards'])
    K = [(1, 1), (-1, -1), (1, -1), (-1, 1)]; R['mass'] = {n: [u[0] * q[1] - u[1] * q[0] for q in K] for n, u in (('111', (1, 1)), ('100', (1, 0)), ('001', (0, 0)))}; print('masses:', R['mass'])
    json.dump(R, open(sys.argv[1], 'w'))
