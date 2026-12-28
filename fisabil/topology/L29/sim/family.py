"""family.py OUT.json : N electrons with the repulsion 1/r at every number of flux quanta 2Q. Each case gives the total L of the lowest state and the gap above it.
Comparison (written only in expected()): free composite fermions, that is N fermions WITHOUT repulsion in the smaller field 2Q* = 2Q - 2 (N - 1), filling shells of angular momentum |Q*|, |Q*| + 1, ... as electrons fill an atom (Hund: largest L of the open shell)."""
import json
import sys
from sphere import coulomb, levels


def expected(N, Q2):
    q2 = abs(Q2 - 2 * (N - 1)); left, n = N, 0                                 # q2 = 2|Q*|
    while left > q2 + 2 * n + 1: left -= q2 + 2 * n + 1; n += 1
    l2 = q2 + 2 * n; full = left == l2 + 1; return dict(L=sum(l2 - 2 * i for i in range(left)) / 2, shells=n + 1 if full else None, field=Q2 - 2 * (N - 1), open=0 if full else left, places=l2 + 1)


if __name__ == '__main__':
    R = []
    for N, qs in ((6, range(9, 19)), (7, range(11, 21)), (8, range(12, 25))):
        for Q2 in qs:
            e, L, _, _ = levels(N, Q2, coulomb(Q2), 8); x = expected(N, Q2); g = next((float(a - e[0]) for a, b in zip(e, L) if a - e[0] > 1e-7), None)
            R.append(dict(N=N, Q2=Q2, L=float(L[0]), gap=g, **{'cf_' + k: v for k, v in x.items()})); print(N, Q2, 'L', round(L[0], 3), 'free composite fermions', x['L'], 'shells full:', x['shells'], 'field', x['field'], 'gap', round(g, 4))
    print('agree', sum(abs(r['L'] - r['cf_L']) < 1e-3 for r in R), 'of', len(R)); json.dump(R, open(sys.argv[1], 'w'))
