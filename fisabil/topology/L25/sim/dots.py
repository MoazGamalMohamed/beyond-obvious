"""dots.py OUT.json : two rooms beside a bank of pairs

four   the energies of the four occupations 00, 11 (even) and 10, 01 (odd) at price zero of both rooms. Formula: even -+ D, odd -+ t
map    difference between the lowest even and the lowest odd energy for all prices e1, e2 of the two rooms, for t > D, t = D, t < D.
       Formula: sqrt((e1 + e2)^2 / 4 + D^2) - sqrt((e1 - e2)^2 / 4 + t^2): the line of equal energies is e1 e2 = t^2 - D^2
touch  the splitting of the two parities when one room or both are touched. Formulas: one room at t = D: 0 for every touch; both rooms by e: sqrt(e^2 + t^2) - t = e^2 / 2t
half   how much of an electron each of the two rooms holds in the even and in the odd state while room 1 is touched
knob   a third room between the two, joined to a superconductor (gap G, price z of its own level): the bridge t and the bank D between the outer rooms are read off the full matrix of 8 x 4 states.
       Its level holds a pair with share v^2 and is empty with share u^2: formula for weak links tau (keeps the arrow) and sigma (turns it): t = tau^2 z / E^2 ... , D = 2 tau sigma ... G / E^2, E = sqrt(z^2 + G^2)
Energies in units of t."""
import json, sys
import numpy as np
from model import many, parity, halves

R = {}


def two(e1, e2, t, D):
    """lowest even and lowest odd energy and the mean occupations in both, from the full 4 x 4 matrix"""
    H = many([e1, e2], t, D).toarray(); P = parity(2); r = []
    for p in (0, 1): s = np.where(P == p)[0]; E, u = np.linalg.eigh(H[np.ix_(s, s)]); w = u[:, 0] ** 2; r += [E, [float(w[s >> j & 1 == 1].sum()) for j in (0, 1)]]
    return r


R['four'] = {k: dict(t=t, D=D, even=[float(x) for x in two(0, 0, t, D)[0]], odd=[float(x) for x in two(0, 0, t, D)[2]]) for k, t, D in (('bridge', 1., .5), ('equal', 1., 1.), ('bank', .5, 1.))}
for k, v in R['four'].items(): print(k, v)
g = np.linspace(-3, 3, 61); bad = 0; R['map'] = dict(e=[round(float(x), 3) for x in g])
for k, t, D in (('bridge', 1., .5), ('equal', .75, .75), ('bank', .5, 1.)):
    m = np.array([[(lambda q: q[0][0] - q[2][0])(two(x, y, t, D)) for x in g] for y in g]); X, Y = np.meshgrid(g, g); f = np.sqrt((X - Y) ** 2 / 4 + t * t) - np.sqrt((X + Y) ** 2 / 4 + D * D); bad = max(bad, abs(m - f).max()); R['map'][k] = [[round(float(x), 3) for x in r] for r in m]
print('map: largest distance from the formula %.1e' % bad); R['map']['error'] = float(bad)
x = np.linspace(0, 2, 41); one = [(lambda q: q[0][0] - q[2][0])(two(a, 0, 1, 1)) for a in x]; both = [(lambda q: q[2][0] - q[0][0])(two(a, a, 1, 1)) for a in x]
R['touch'] = dict(e=x.tolist(), one=[float(a) for a in one], both=[float(a) for a in both], formula=(np.sqrt(x * x + 1) - 1).tolist()); print('one room touched: largest splitting %.1e; both: largest distance from sqrt(e^2 + 1) - 1: %.1e, splitting at e = .2: %.4f (e^2 / 2 = .02)' % (max(map(abs, one)), max(abs(np.array(both) - R['touch']['formula'])), both[4]))
R['half'] = dict(e=x.tolist(), even=[two(a, 0, 1, 1)[1] for a in x], odd=[two(a, 0, 1, 1)[3] for a in x]); print('untouched: electrons in rooms 1, 2: even', two(0, 0, 1, 1)[1], 'odd', two(0, 0, 1, 1)[3], '; room 1 touched by 1: even', np.round(two(1, 0, 1, 1)[1], 4), 'odd', np.round(two(1, 0, 1, 1)[3], 4))
json.dump(R, open(sys.argv[1], 'w'))
