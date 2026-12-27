"""drop.py DATA OUT.json : dropout. A network with two hidden layers of 800 rectifiers learns from only 5000 pictures of handwritten digits, with Adam (eta = 0.001, cooled in a straight line to 0), 4000 steps of 100 pictures.
keep = 0.5: in a step every hidden neuron is silent with probability 1/2, a new lot for every picture; in the exam all speak, each at half its strength, so that the mean of what arrives stays as it was. keep = 1: nobody is silent.
Written for three starts each: the errors in the 5000 pictures of the lessons, in 10,000 pictures that the network never saw, and in the same 10,000 when a random half of the hidden neurons is silenced (the other half at double strength, so again the mean stays)."""
import json, sys
import numpy as np
from data import load

XT, yT, XV, yV, X, y = load(sys.argv[1]); R = {}; F = np.float32; N, H_, B, STEPS = 5000, 800, 100, 4000
for keep in (1., .5):
    out = []
    for seed in range(3):
        q = np.random.default_rng(seed); j = q.permutation(XT.shape[1])[:N]; A, a = np.ascontiguousarray(XT[:, j]), yT[j]; S = [784, H_, H_, 10]
        W = [(q.normal(size=(m, n)) * np.sqrt(2 / n)).astype(F) for n, m in zip(S, S[1:])]; b = [np.zeros((m, 1), F) for m in S[1:]]; P = W + b; M = [np.zeros_like(p) for p in P]; V = [np.zeros_like(p) for p in P]

        def say(Z, half=False):   # the answer of the network; half = a random half of the hidden neurons is silent
            h = Z
            for l in range(3):
                h = W[l] @ h + b[l]
                if l < 2: h = np.maximum(h, 0); h = h * (q.random(h.shape, F) < .5) * F(2 * keep) if half else h * F(keep)
            return h.argmax(0)
        for t in range(1, STEPS + 1):
            i = q.integers(0, N, B); H, K = [A[:, i]], []
            for l in range(3):
                s = W[l] @ H[-1] + b[l]
                if l < 2:
                    k = s > 0
                    if keep < 1: k &= q.random(s.shape, F) < keep
                    K.append(k); s = s * k
                H.append(s)
            p = np.exp(H[3] - H[3].max(0)); p /= p.sum(0); p[a[i], np.arange(B)] -= 1; D = p / B; G = [0] * 6
            for l in (2, 1, 0): G[l], G[3 + l] = D @ H[l].T, D.sum(1, keepdims=True); D = (W[l].T @ D) * K[l - 1] if l else 0
            r = .001 * (1 - t / STEPS) / (1 - .9 ** t); c = 1 / (1 - .999 ** t)
            for w, g, m, v in zip(P, G, M, V): m *= F(.9); m += F(.1) * g; v *= F(.999); v += F(.001) * g * g; w -= F(r) * m / (np.sqrt(v * F(c)) + F(1e-8))
        out.append([float((say(A) != a).mean()), float((say(X) != y).mean()), float((say(X, True) != y).mean())]); print('keep', keep, 'seed', seed, 'errors: lessons %.4f, exam %.4f, half of them silent %.4f' % tuple(out[-1]), flush=True)
    R[str(keep)] = out
json.dump(R, open(sys.argv[2], 'w'))
