"""amplify.py: amplitude amplification of ANY algorithm, and counting with phase estimation, on the full state, gate after gate.
The closed formulas (sin^2((2k+1) theta) and the bounds of the notes) are NOT used here; they are only drawn beside the points in notes/figs.py.
(1) A = a random circuit on 6 qubits with a given set of good outcomes: probability of a good outcome after k steps. One step = sign of the good outcomes, A backwards, sign of every number except 0, A.
(2) counting: t counting qubits control the powers of the step on N drawers; the probabilities of the outcomes m, and the error of the estimate against the number of uses, beside opening drawers at random.
Use: python amplify.py OUT.json"""
import json, sys
import numpy as np

S2 = 1 / np.sqrt(2)


def one(a, g, q, n):
    """gate g (2x2) on qubit q of the state a"""
    a = np.moveaxis(a.reshape((2,) * n), q, 0).reshape(2, -1); a = g @ a
    return np.moveaxis(a.reshape((2,) * n), 0, q).reshape(-1)


def circuit(n, layers, rng):
    """list of gates: random turns on every qubit, then controlled signs between neighbours"""
    L = []
    for _ in range(layers):
        for q in range(n):
            t, f, l = rng.random(3) * (np.pi, 2 * np.pi, 2 * np.pi)
            L.append((np.array([[np.cos(t / 2), -np.exp(1j * l) * np.sin(t / 2)], [np.exp(1j * f) * np.sin(t / 2), np.exp(1j * (f + l)) * np.cos(t / 2)]]), q))
        L += [('cz', q) for q in range(n - 1)]
    return L


def cz(a, q, n):
    i = np.arange(2 ** n); b = (i >> (n - 1 - q)) & (i >> (n - 2 - q)) & 1; return a * (1 - 2 * b)


def run(a, L, n, back=False):
    for g, q in (reversed(L) if back else L): a = cz(a, q, n) if isinstance(g, str) else one(a, g.conj().T if back else g, q, n)
    return a


def amplify(L, n, good, steps):
    a = np.zeros(2 ** n, complex); a[0] = 1; a = run(a, L, n); P = [float(np.sum(abs(a[good]) ** 2))]
    for _ in range(steps):
        a[good] *= -1; a = run(a, L, n, True); a[1:] *= -1; a = run(a, L, n); P.append(float(np.sum(abs(a[good]) ** 2)))
    return P


def counting(N, marked, t):
    """probabilities of the outcomes m of phase estimation with the step on N drawers; the register of the drawers starts in the equal superposition"""
    T = 2 ** t; f = np.ones(N); f[marked] = -1; a = np.full(N, 1 / np.sqrt(N)); X = np.zeros((T, N))
    for x in range(T): X[x] = a / np.sqrt(T); a = f * a; a = 2 * a.mean() - a          # |x> step^x |start>: the controlled powers, one step after another
    return (np.abs(np.fft.fft(X, axis=0) / np.sqrt(T)) ** 2).sum(1)                     # inverse Fourier transform, all states of the drawers summed


def estimate(N, m, T): return N * np.sin(np.pi * m / T) ** 2


if __name__ == '__main__':
    rng = np.random.default_rng(20); R = {}; n = 6; L = circuit(n, 4, rng); a = np.zeros(64, complex); a[0] = 1; P0 = abs(run(a, L, n)) ** 2
    o = np.argsort(P0); c = np.cumsum(P0[o]); R['any'] = []
    for want in (.01, .1): good = o[:int(np.searchsorted(c, want)) + 1]; R['any'].append({'a': float(P0[good].sum()), 'M': len(good), 'P': amplify(L, n, good, 24 if want < .05 else 10)})
    a = np.zeros(64, complex); a[0] = 1; R['back'] = float(abs(run(run(a, L, n), L, n, True)[0]) ** 2)
    N, M = 1024, 100; mk = rng.choice(N, M, replace=False)
    R['count'] = {'N': N, 'M': M, 't': 6, 'P': counting(N, mk, 6).tolist()}
    E = []
    for t in range(3, 12):
        T = 2 ** t; p = counting(N, mk, t); e = abs(estimate(N, np.arange(T), T) - M); s = np.argsort(e); q = float(e[s][np.searchsorted(np.cumsum(p[s]), 8 / np.pi ** 2)])
        d = abs(rng.binomial(1, M / N, (4000, T)).mean(1) * N - M); E.append([T, q, float(np.quantile(d, 8 / np.pi ** 2)), float(p[e <= 2 * np.pi * np.sqrt(M * (N - M)) / T + np.pi ** 2 * N / T ** 2].sum())])
    R['error'] = E; json.dump(R, open(sys.argv[1], 'w'))
    for q in R['any']: print('a', round(q['a'], 5), 'M', q['M'], [round(x, 4) for x in q['P']])
    p = np.array(R['count']['P']); s = np.argsort(-p)[:4]; print('counting t=6: outcomes', s, p[s].round(3), 'estimates', estimate(N, s, 64).round(1)); print('T, error with 81 %: phase estimation, random drawers, probability inside the bound'); [print(x) for x in E]
