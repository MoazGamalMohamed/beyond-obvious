"""edge.py DATADIR OUT.json [eta ...] : a small network learns 1000 handwritten digits by plain gradient descent with a fixed step, all pictures at every step.
Every few steps the largest curvature lambda of the loss is measured by power iteration: H u = (g(t + h u) - g(t - h u)) / 2h. The program never uses 2 / eta; it is only drawn beside the curve.
Network: 784 -> 32 tanh -> 10, loss = mean over the pictures of the squared error summed over the ten outputs. Derivatives: tape.py, the machine of Lecture 6, with one new operation."""
import json, os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import numpy as np; from tape import T
T.tanh = lambda a: T(np.tanh(a.v), (a,), (lambda g: g * (1 - np.tanh(a.v) ** 2),))
D, OUT = sys.argv[1:3]; ETA = [float(a) for a in sys.argv[3:]] or [.2, .4, .8]; N, M, STEPS, EVERY = 1000, 32, 6000, 25
tr = np.load(D + '/train.npz'); y = tr['y'].astype(int); pick = np.sort(np.random.default_rng(8).choice(len(y), N, replace=False)); X = tr['X'][pick].reshape(N, 784) / 255.; X = X - X.mean(0); X /= X.std(); Y = np.eye(10)[y[pick]]; X /= 784 ** .5
SH = [(784, M), (1, M), (M, 10), (1, 10)]; CUT = np.cumsum([0] + [a * b for a, b in SH]); split = lambda t: [t[CUT[i]:CUT[i + 1]].reshape(SH[i]) for i in range(4)]
def grad(t):
    W, b, V, c = P = [T(p) for p in split(t)]; O = (T(X, need=False) @ W + b).tanh() @ V + c - Y; L = (O * O).sum() * (1 / N); L.backward(); return float(L.v), np.concatenate([p.g.ravel() for p in P]), O.v
def sharp(t, u, tol=2e-4, most=60, h=1e-4):                                   # the largest curvature; u = the direction found last time
    lam = 0.
    for k in range(most):
        Hu = (grad(t + h * u)[1] - grad(t - h * u)[1]) / (2 * h); new = float(u @ Hu); u = Hu / np.linalg.norm(Hu)
        if abs(new - lam) < tol * abs(new): break
        lam = new
    return new, u
if __name__ == '__main__':
    r = np.random.default_rng(1); t0 = np.concatenate([(r.standard_normal((784, M))).ravel(), np.zeros(M), (r.standard_normal((M, 10)) / M ** .5).ravel(), np.zeros(10)]); R = dict(N=N, parameters=len(t0), every=EVERY, runs={})
    for eta in ETA:
        t = t0.copy(); u = r.standard_normal(len(t)); u /= np.linalg.norm(u); L, S = [], []
        for k in range(STEPS + 1):
            l, g, O = grad(t); L.append(round(l, 6))
            if not np.isfinite(l) or l > 1e6: print(eta, 'exploded at', k); break
            if k % EVERY == 0: s, u = sharp(t, u); S.append(round(s, 4))
            t = t - eta * g
        up = sum(b > a for a, b in zip(L, L[1:])); right = float(((O + Y).argmax(1) == Y.argmax(1)).mean()); R['runs'][str(eta)] = dict(L=L, S=S, up=up, right=right); print(eta, '2/eta', 2 / eta, 'curvature', S[::24], 'loss', L[0], L[::600], 'steps where the loss rose', up, 'right', right, flush=True)
    json.dump(R, open(OUT, 'w'))
