"""decoder.py OUT.json : errors on the toric code and their repair. Every qubit of an L x L torus is flipped with probability p. Only the ends of the strings are seen.
Repair: grow a region round every end by half an edge at a time until each region holds an even number of ends, then join the ends inside it (union-find decoder of Delfosse and Nickerson).
Failure: the errors together with the repair make a string that goes round the torus."""
import json
import sys
import numpy as np


def build(L):
    E = []; node = lambda x, y: (y % L) * L + x % L
    for y in range(L):
        for x in range(L): E += [(node(x, y), node(x + 1, y)), (node(x, y), node(x, y + 1))]
    A = [[] for _ in range(L * L)]
    for k, (a, b) in enumerate(E): A[a].append(k); A[b].append(k)
    return E, A


def repair(ends, E, A):
    """returns the set of edges to flip; ends: set of nodes that see an odd number of strings"""
    parent = {}; size = {}; odd = {}; nodes = {}; grown = {}

    def find(a):
        while parent[a] != a: parent[a] = parent[parent[a]]; a = parent[a]
        return a

    def add(a):
        if a not in parent: parent[a] = a; size[a] = 1; odd[a] = a in ends; nodes[a] = [a]
    for a in ends: add(a)
    while True:
        roots = {find(a) for a in ends}; active = [r for r in roots if odd[r]]
        if not active: break
        full = []
        for r in active:
            for a in nodes[r]:
                for k in A[a]:
                    if grown.get(k, 0) < 2:
                        grown[k] = grown.get(k, 0) + 1
                        if grown[k] == 2: full.append(k)
        for k in full:
            a, b = E[k]; add(a); add(b); a, b = find(a), find(b)
            if a != b:
                if size[a] < size[b]: a, b = b, a
                parent[b] = a; size[a] += size[b]; odd[a] ^= odd[b]; nodes[a] += nodes[b]
    flip, seen = set(), set(); left = set(ends)
    for start in list(parent):                                                                               # a tree in every region, then peel it from its leaves
        if start in seen: continue
        order, stack = [], [(start, None, None)]; seen.add(start)
        while stack:
            a, up, k = stack.pop(); order.append((a, up, k))
            for q in A[a]:
                if grown.get(q, 0) == 2:
                    b = E[q][0] + E[q][1] - a
                    if b not in seen: seen.add(b); stack.append((b, a, q))
        for a, up, k in reversed(order):
            if a in left and up is not None: flip.add(k); left ^= {a, up}
    return flip


def fails(L, p, tries, rng, example=False):
    E, A = build(L); bad = 0
    for _ in range(tries):
        err = np.where(rng.random(len(E)) < p)[0]; ends = set()
        for k in err: ends ^= {E[k][0], E[k][1]} if E[k][0] != E[k][1] else set()
        total = set(err.tolist()) ^ repair(ends, E, A)
        across = sum(1 for y in range(L) if 2 * (y * L + L - 1) in total) % 2, sum(1 for x in range(L) if 2 * ((L - 1) * L + x) + 1 in total) % 2     # strings through one vertical and one horizontal cut
        bad += any(across)
    return bad / tries


if __name__ == '__main__':
    rng = np.random.default_rng(5); R = dict(p=[.02, .03, .04, .05, .06, .07, .08, .09, .1, .11, .12, .13], sizes=[4, 6, 8, 12], tries=int(sys.argv[2]) if len(sys.argv) > 2 else 3000); R['fail'] = []
    for L in R['sizes']: R['fail'].append([fails(L, p, R['tries'], rng) for p in R['p']]); print(L, np.round(R['fail'][-1], 4), flush=True)
    json.dump(R, open(sys.argv[1], 'w'))
