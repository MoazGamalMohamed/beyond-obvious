"""vectors.py DIR OUT.npz [steps] : the training of the lecture (skip-gram with negative sampling). Every word gets a vector W[w], and a second one C[c] for its use as a neighbour. One neuron sees a pair and says how likely it is that the pair came from the text:
sigma(W[w] . C[c]). For every pair of the text there are k random pairs, whose neighbour is chosen with the probability q. We do not choose them one by one: the mean over all choices is known, so every step sees all pairs at once,
   loss = - sum over w, c of  N[w,c] ln sigma(x) + k N[w] q[c] ln sigma(-x),   x = W[w] . C[c],     slope with x = (N + k N q) sigma(x) - N"""
import sys, time
import numpy as np, torch
torch.set_num_threads(int(__import__("os").environ.get("THREADS", 4)))


def train(N, d=100, k=5, power=.75, steps=400, eta=.03, C=None, seed=0, say=None, block=2000):
    """N: words x neighbours. Returns W, C and the mean loss of every step per true pair"""
    N = torch.as_tensor(N); n = N.sum(1); q = N.sum(0) ** power; q = q / q.sum(); g = torch.Generator().manual_seed(seed)
    P = [torch.randn(N.shape[0], d, generator=g) * .1, torch.randn(N.shape[1], d, generator=g) * .1]; m = [0 * p for p in P]; v = [0 * p for p in P]; L = []; total = float(N.sum()); t0 = time.time()
    for t in range(1, steps + 1):
        G = [0 * p for p in P]; l = 0.
        for i in range(0, len(n), block):
            A = N[i:i + block]; E = k * n[i:i + block, None] * q; X = P[0][i:i + block] @ P[1].T; l += float((A * torch.nn.functional.softplus(-X) + E * torch.nn.functional.softplus(X)).sum()); S = (A + E) * torch.sigmoid(X) - A; G[0][i:i + block] = S @ P[1]; G[1] += S.T @ P[0][i:i + block]
        e = eta * min(1, t / 20) * (1 + np.cos(np.pi * t / steps)) / 2; L.append(l / total)
        for j in (0, 1): s = G[j] / total * 1e4; m[j] = .9 * m[j] + .1 * s; v[j] = .999 * v[j] + .001 * s * s; P[j] = P[j] - e * (m[j] / (1 - .9 ** t)) / (torch.sqrt(v[j] / (1 - .999 ** t)) + 1e-8)
        if say and t % say == 0: print(t, round(L[-1], 4), round(time.time() - t0), flush=True)
    return P[0].numpy(), P[1].numpy(), L


if __name__ == '__main__':
    N = np.load(sys.argv[1] + '/pairs.npy', mmap_mode='r')[:, :10000].copy(); W, C, L = train(N, steps=int(sys.argv[3]) if len(sys.argv) > 3 else 400, say=20); np.savez(sys.argv[2], W=W, C=C, L=L)
