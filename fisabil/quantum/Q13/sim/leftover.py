"""leftover.py: the function is computed by a circuit of ordinary reversible gates (NOT, CNOT, Toffoli) that needs helper qubits. What happens to the algorithm if the helpers are not cleaned?
Random circuits write on the helpers; the last helper holds f(x). Two versions of the same function: (a) the value is copied to the answer qubit and the helpers are left as they are; (b) the circuit is then run backwards.
The amplitudes of ALL qubits are followed. Only functions that come out constant or balanced are kept."""
import json, sys
import numpy as np
rng = np.random.default_rng(4); n, m = 4, 5; Q = n + m + 1; R = {'n': n, 'helpers': m}; out = {('constant', 'left'): [], ('constant', 'clean'): [], ('balanced', 'left'): [], ('balanced', 'clean'): []}
bit = lambda x, q: x >> (Q - 1 - q) & 1; X = np.arange(2 ** Q)


def gate(g, a):
    *c, t = g; on = np.ones(2 ** Q, int)
    for q in c: on &= bit(X, q)
    b = np.empty_like(a); b[X ^ (on << (Q - 1 - t))] = a; return b


def h(a, q): s = 1 << (Q - 1 - q); b = a[X ^ s]; return np.where(bit(X, q) == 0, a + b, b - a) / 2 ** .5


while min(len(v) for v in out.values()) < 40:
    G = []
    for t in range(n, n + m):                                                                    # each helper receives products and sums of earlier qubits
        for _ in range(rng.integers(1, 3)): k = rng.integers(0, 3); G.append((*rng.choice(t, k, replace=False).tolist(), t))
    val, rest = np.zeros(2 ** n, int), []
    for x in range(2 ** n):
        a = np.zeros(2 ** Q); a[x << (Q - n)] = 1
        for g in G: a = gate(g, a)
        end = int(np.argmax(a)); val[x] = bit(end, n + m - 1); rest.append(end >> 1 & 2 ** m - 1)
    kind = 'constant' if val.sum() in (0, 2 ** n) else 'balanced' if val.sum() == 2 ** (n - 1) else None
    if kind is None or len(out[kind, 'left']) >= 40: continue
    R.setdefault('rest ' + kind, []).append([val.tolist(), rest])                                # the table of the function and what stays on the helpers for each input (for the comparison in notes/figs.py)
    a = np.zeros(2 ** Q); a[1] = 1
    for q in [*range(n), Q - 1]: a = h(a, q)
    for g in G: a = gate(g, a)
    a = gate((n + m - 1, Q - 1), a)
    for name, back in (('left', []), ('clean', G[::-1])):
        b = a
        for g in back: b = gate(g, b)
        for q in range(n): b = h(b, q)
        out[kind, name].append(float((b[(X >> (Q - n)) == 0] ** 2).sum()))
for k, v in out.items(): R[' '.join(k)] = v; print(k, 'P(0..0): mean %.3f min %.3f max %.3f' % (np.mean(v), min(v), max(v)))
json.dump(R, open(sys.argv[1], 'w'))
