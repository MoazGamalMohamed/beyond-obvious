"""qft.py: the circuit of the quantum Fourier transform, followed gate by gate: Hadamard gates, controlled phase gates, and the reading in reversed order.
(1) n = 1 to 10: the circuit acts on random states and is compared with the definition, a sum over all inputs calculated without any circuit; the gates are counted while they act.
(2) Repeating functions: a random function with the step r, one use, the second register is measured, then the circuit; the probabilities of the outcomes, for steps that divide N = 2^n and for steps that do not.
(3) The small phase gates are left out: only turns of at least 1/2^m are kept; how often does the outcome still fall next to a multiple of N/r?
Nothing here knows where the peaks should be, or how high they are."""
import json, sys
import numpy as np
rng = np.random.default_rng(15); R = {}


def circuit(a, n, m=99):
    """a: amplitudes of n qubits, the first qubit is the bit of x with the largest value; m: the smallest turn that is kept is 1/2^m of a full turn. Returns the amplitudes of y and the number of gates."""
    a = a.reshape((2,) * n).astype(complex); g = 0
    for i in range(n):
        u, v = np.take(a, 0, i), np.take(a, 1, i); a = np.stack([u + v, u - v], i) / 2 ** .5; g += 1                                     # Hadamard gate on qubit i
        for j in range(i + 1, n):                                                                                                        # controlled phase gates: a turn only if both qubits are 1
            k = j - i + 1
            if k > m: continue
            s = [slice(None)] * n; s[i] = s[j] = 1; a[tuple(s)] *= np.exp(2j * np.pi / 2 ** k); g += 1
    return a.transpose(range(n - 1, -1, -1)).reshape(-1), g                                                                              # qubit 1 holds the last bit of y: read in reversed order


def definition(a, N): x = np.arange(N); return np.array([(a * np.exp(2j * np.pi * x * y / N)).sum() for y in range(N)]) / N ** .5


R['circuit'] = []
for n in range(1, 11):
    N = 2 ** n; d = 0
    for _ in range(5): a = rng.normal(size=N) + 1j * rng.normal(size=N); a /= np.linalg.norm(a); b, g = circuit(a, n); d = max(d, abs(b - definition(a, N)).max())
    R['circuit'].append([n, g, float(d)])
print('n, gates, largest difference', R['circuit'])


def repeating(N, r):
    """a random function with the step r; one use on all inputs, then the second register is measured: only the inputs with the measured value are left"""
    f = rng.permutation(10 * N)[:r][np.arange(N) % r]; v = f[rng.integers(N)]; a = (f == v).astype(float); return a / np.linalg.norm(a)


R['examples'] = []
for n, r in ((3, 1), (3, 2), (3, 4), (3, 8), (6, 4), (6, 10), (10, 10)):
    P = np.mean([abs(circuit(repeating(2 ** n, r), n)[0]) ** 2 for _ in range(200)], 0); R['examples'].append({'n': n, 'r': r, 'P': P.round(6).tolist()}); print(n, r, P[:16].round(3))
near = lambda N, r: sorted({int(np.floor(N * c / r + .5)) % N for c in range(r)})
R['near'] = []
for n in range(4, 13):
    N = 2 ** n; q = []
    for _ in range(60): r = int(rng.integers(2, int(N ** .5) + 1)); q.append((abs(circuit(repeating(N, r), n)[0]) ** 2)[near(N, r)].sum())
    R['near'].append([n, float(np.mean(q)), float(np.min(q))])
print('outcome next to a multiple of N/r: n, average, smallest', R['near'])
R['cut'] = []; n = 12; N = 2 ** n; T = [int(rng.integers(20, 60)) for _ in range(30)]; S = [repeating(N, r) for r in T]
for m in (1, 2, 3, 4, 5, 6, 8, 12):
    q = []
    for r, a in zip(T, S): b, g = circuit(a, n, m); q.append((abs(b) ** 2)[near(N, r)].sum())
    R['cut'].append([m, g, float(np.mean(q)), float(np.std(q) / len(q) ** .5)])
print('smallest turn kept 1/2^m: m, gates, near a multiple', R['cut'])
json.dump(R, open(sys.argv[1], 'w'))
