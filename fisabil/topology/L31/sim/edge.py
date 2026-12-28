"""edge.py OUT.json : conductance between two leads of a sample whose edge carries pairs of opposite channels (Landauer and Buettiker). Every contact sends g e^2/h V to its two neighbours; contacts that are not connected carry no net current.
Four ways of connecting four contacts, as in Kang et al. (2024). The measured numbers were read off their Fig. 3 at zero displacement field."""
import json
import sys
import numpy as np

HOW = {'pairs': ((0, 3), (1, 2)), 'three': ((0,), (1, 2)), 'next': ((0,), (1,)), 'far': ((0,), (2,))}
READ = {2: (1.95, 1.52, 1.27, 1.04), 3: (3.0, 2.15, 1.9, 1.5), 4: (4.2, 3.15, 2.6, 2.1)}


def conductance(g, high, low, n=4):
    G = np.zeros((n, n))
    for i in range(n):
        for j in ((i + 1) % n, (i - 1) % n): G[i, i] += g; G[i, j] -= g
    V = np.full(n, np.nan); V[list(high)] = 1; V[list(low)] = 0; free = np.isnan(V); V[free] = 0
    if free.any(): V[free] = np.linalg.solve(G[np.ix_(free, free)], -G[free] @ V)
    return float((G @ V)[list(high)].sum())


if __name__ == '__main__':
    R = [dict(nu=nu, computed=[conductance(nu / 2, *h) for h in HOW.values()], measured=READ[nu]) for nu in READ]
    for r in R: print(r)
    json.dump(dict(how=list(HOW), rows=R), open(sys.argv[1], 'w'))
