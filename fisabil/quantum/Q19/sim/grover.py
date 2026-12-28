"""grover.py: Grover's search on the full state of n qubits, gate after gate. The closed formula sin^2((2k+1) theta) is NOT used here; it is only drawn beside the points in notes/figs.py.
One step = the marking gate (the sign of the marked numbers changes) + the reflection about the mean, built as H on every qubit, sign change of every number except 0...0, H on every qubit.
Also: the ions of Figgatt et al. (2017) as measured, the classical search played with random numbers, and the search with random gate errors.
Use: python grover.py OUT.json"""
import json, sys
import numpy as np

S2 = 1 / np.sqrt(2)


def hadamards(a, n):
    """H on each of the n qubits, one after another"""
    a = a.reshape((2,) * n)
    for q in range(n):
        x, y = np.take(a, 0, q), np.take(a, 1, q)
        a = np.stack([(x + y) * S2, (x - y) * S2], q)
    return a.reshape(-1)


def search(n, marked, steps):
    """probability of all marked numbers together after 0, 1, ... steps, and the amplitudes after each half step"""
    a = np.zeros(2 ** n); a[0] = 1; a = hadamards(a, n); marked = list(marked); P = [float(np.sum(a[marked] ** 2))]; A = [a.copy()]
    for _ in range(steps):
        a[marked] *= -1; A.append(a.copy())                                       # the marking gate: one use of the black box
        a = hadamards(a, n); a[1:] *= -1; a = hadamards(a, n); A.append(a.copy())  # the reflection about the mean
        P.append(float(np.sum(a[marked] ** 2)))
    return P, A


def classical(N, M, uses, runs, rng):
    """open drawers in random order; after `uses` drawers without success guess one of the closed ones. Share of the runs that end with a marked drawer"""
    good = 0
    for _ in range(runs):
        o = rng.permutation(N); good += bool((o[:uses] < M).any() or o[uses] < M)
    return good / runs


def average_uses(N, runs, rng):
    """drawers opened until the marked one is found, in random order"""
    return float(np.mean([int(np.argmin(rng.permutation(N))) + 1 for _ in range(runs)]))


def noisy(n, target, steps, p, runs, rng):
    """after each step every qubit suffers with probability p a random Pauli error; average probability of the marked number"""
    N = 2 ** n; out = np.zeros(steps + 1); idx = np.arange(N)
    for _ in range(runs):
        a = np.zeros(N, complex); a[0] = 1; a = hadamards(a, n); out[0] += abs(a[target]) ** 2
        for k in range(steps):
            a[target] *= -1; a = hadamards(a, n); a[1:] *= -1; a = hadamards(a, n)
            for q in np.nonzero(rng.random(n) < p)[0]:
                e, s = rng.integers(3), 1 - 2 * ((idx >> q) & 1)
                if e != 0: a = a * s                    # Z, or the Z part of Y
                if e != 2: a = a[idx ^ (1 << q)]         # X, or the X part of Y
            out[k + 1] += abs(a[target]) ** 2
    return (out / runs).tolist()


if __name__ == '__main__':
    rng = np.random.default_rng(19); R = {}
    R['small'] = {str(2 ** n): search(n, [2 ** n - 2], 12)[0] for n in (2, 3)}
    R['amps8'] = [a.tolist() for a in search(3, [5], 4)[1]]
    R['amps4'] = [a.tolist() for a in search(2, [2], 1)[1]]
    P = search(10, [700], 80)[0]; R['p1024'] = P; R['best1024'] = int(np.argmax(P[:40]))
    best = {}
    for n in range(2, 17):
        P = search(n, [2 ** n // 3], int(.9 * 2 ** (n / 2)) + 2)[0]; k = int(np.argmax(P)); best[str(2 ** n)] = [k, P[k]]
    R['best'] = best
    R['two8'] = search(3, [1, 6], 3)[0]
    R['many'] = {str(M): [int(np.argmax(P)), max(P)] for M in (1, 2, 4, 8, 16, 32) for P in [search(10, rng.choice(1024, M, replace=False), int(26 / np.sqrt(M)) + 1)[0]]}
    R['classical8'] = {'one': classical(8, 1, 1, 200000, rng), 'two': classical(8, 2, 1, 200000, rng)}
    R['average'] = {str(N): average_uses(N, 20000, rng) for N in (8, 64, 1024)}
    R['noisy'] = {str(p): noisy(6, 41, 12, p, 1500, rng) for p in (.0, .01, .03, .1)}
    R['paper'] = {'one': .437, 'two': .753, 'one_bool': .389, 'two_bool': .679, 'classical_one': .25, 'classical_two': .464}
    json.dump(R, open(sys.argv[1], 'w'))
    print('N=4', [round(x, 4) for x in R['small']['4'][:4]]); print('N=8', [round(x, 4) for x in R['small']['8'][:6]]); print('two of 8', [round(x, 4) for x in R['two8']])
    print('N=1024: best', R['best1024'], max(P := R['p1024'][:40]), 'after 50:', R['p1024'][50]); print({k: v[0] for k, v in best.items()}); print(R['many']); print(R['classical8'], R['average']); print({k: [round(x, 3) for x in v] for k, v in R['noisy'].items()})
