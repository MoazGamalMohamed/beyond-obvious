"""gates.py OUT.json : how far do reversible gates reach? Counted, no theorem is used.
   two       all 24 reversible gates on two bits, put on any two of three wires, one after another in every order: how many different machines on three bits can be reached?
   three     the same with one more gate, the gate of Toffoli.
   and       is there one among them that writes (a and b) on some wire, when the third wire starts as 0 or as 1?
   short     how many gates (NOT, CNOT, Toffoli) does the shortest circuit of every machine on three bits need?
A machine on three bits is a list: where does each of the 8 inputs go?"""
import itertools, json, sys, time
import numpy as np
t0 = time.time(); R = {}; bit = lambda v, w: v >> w & 1


def on(pair, p):
    """gate p (a permutation of 0 ... 3) on the two wires of pair, as a list of 8 numbers"""
    i, j = pair; out = []
    for v in range(8): q = p[bit(v, i) | bit(v, j) << 1]; out.append(v & ~(1 << i) & ~(1 << j) | (q & 1) << i | (q >> 1) << j)
    return tuple(out)


def reach(gates):
    """all machines, by the number of gates of their shortest circuit"""
    start = tuple(range(8)); seen, front, levels = {start}, [start], [1]
    while front:
        new = []
        for m in front:
            for g in gates:
                k = tuple(g[v] for v in m)
                if k not in seen: seen.add(k); new.append(k)
        front = new; levels.append(len(new))
    return seen, levels[:-1]


toffoli = [tuple(v ^ (1 << t) if all(bit(v, c) for c in range(3) if c != t) else v for v in range(8)) for t in range(3)]
pairs = sorted({on(p, g) for p in ((0, 1), (0, 2), (1, 2)) for g in itertools.permutations(range(4))}); A, _ = reach(pairs); B, _ = reach(pairs + toffoli)


def makes_and(machines):
    """machines in which some wire ends as (a and b), a and b on two wires, the third wire fixed"""
    n = 0
    for m in machines: n += any(all(bit(m[bit(x, 0) << i | bit(x, 1) << j | c << k], w) == (bit(x, 0) & bit(x, 1)) for x in range(4)) for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)) for c in (0, 1) for w in range(3))
    return n


NOT = [on((i, (i + 1) % 3), (1, 0, 3, 2)) for i in range(3)]; CNOT = [on((c, t), (0, 3, 2, 1)) for c in range(3) for t in range(3) if c != t]; C, levels = reach(NOT + CNOT + toffoli)
R = {'all': 40320, 'two': len(A), 'three': len(B), 'and_two': makes_and(A), 'and_three': makes_and(B), 'levels': levels, 'reached': len(C)}
json.dump(R, open(sys.argv[1], 'w')); print(R, '%.0f s' % (time.time() - t0))
