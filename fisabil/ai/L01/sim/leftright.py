"""leftright.py OUT.json : one trainable neuron repeats the public test of July 1958 (squares on the left or on the right of a field; IBM 704, Frank Rosenblatt).
Retina of 20 x 20 points, a point is 1 where the square covers it. The newspaper gives neither the size of the squares nor the wiring, so those are OUR choices:
squares of 4 to 7 points, entirely in one half. Two versions:
  direct   the neuron looks at the 400 points themselves
  random   as in Rosenblatt's design the points first reach units with fixed random wires (5 plus, 5 minus, on above 0); only the last neuron learns
Rule: s = w.x + b; answer +1 (right) if s > 0, else -1 (left); only after a wrong answer: w <- w + y x, b <- b + y.   Nobody tells the program what "left" means."""
import json, sys, numpy as np
N, RUNS, SHOW = 20, 40 if 'quick' in sys.argv else 400, 100


def squares(n, r):
    y = r.choice([-1, 1], n); s = r.integers(4, 8, n); X = np.zeros((n, N, N))
    for i in range(n):
        a = r.integers(0, N // 2 - s[i] + 1) + (N // 2 if y[i] > 0 else 0); t = r.integers(0, N - s[i] + 1); X[i, t:t + s[i], a:a + s[i]] = 1
    return X.reshape(n, -1), y


def wires(r, units=512):
    A = np.zeros((units, N * N))
    for u in range(units): k = r.choice(N * N, 10, replace=False); A[u, k[:5]] = 1; A[u, k[5:]] = -1
    return A


def learn(X, y, T, yT, marks):
    w = np.zeros(X.shape[1]); b = 0.; ok = np.zeros(len(y)); W = []; acc = {}
    for i, (x, a) in enumerate(zip(X, y)):
        if i in marks: acc[i] = float(np.mean(np.where(T @ w + b > 0, 1, -1) == yT))
        g = 1 if w @ x + b > 0 else -1; ok[i] = g == a
        if g != a: w = w + a * x; b += a
        W.append(w.copy())
    acc[len(y)] = float(np.mean(np.where(T @ w + b > 0, 1, -1) == yT))
    return ok, acc, np.array(W), b


if __name__ == '__main__':
    marks = [0, 1, 2, 3, 5, 8, 10, 15, 20, 30, 40, 60, 80]; out = {}
    for name in ('direct', 'random'):
        O, A, C = [], [], []
        for k in range(RUNS if name == 'direct' else RUNS // 4):
            r = np.random.default_rng(1000 + k); X, y = squares(SHOW, r); T, yT = squares(1000 if name == 'direct' else 400, r)
            if name == 'random': H = wires(r); X, T = (X @ H.T > 0) * 1., (T @ H.T > 0) * 1.
            ok, acc, W, b = learn(X, y, T, yT, marks); O.append(ok); A.append([acc[m] for m in marks + [SHOW]]); C.append(SHOW - ok.sum())
        O, A = np.array(O), np.array(A); out[name] = dict(marks=marks + [SHOW], new=A.mean(0).round(4).tolist(), lo=np.quantile(A, .1, axis=0).round(4).tolist(), right100=float(O.sum(1).mean()), right100_q=np.quantile(O.sum(1), [.1, .5, .9]).tolist(), last50=float(O[:, 50:].mean()), corrections=float(np.mean(C)))
        print(name, json.dumps(out[name]))
    r = np.random.default_rng(1958); X, y = squares(SHOW, r); T, yT = squares(4000, r); ok, acc, W, b = learn(X, y, T, yT, marks); w = W[-1].reshape(N, N)
    print('one run: right', int(ok.sum()), 'of 100; corrections at', np.where(ok == 0)[0].tolist(), '; new squares', acc[SHOW], '; b', b, '; mean weight left', w[:, :10].mean().round(3), 'right', w[:, 10:].mean().round(3))
    out['run'] = dict(X=[int(v) for v in X.reshape(SHOW, -1).sum(1)], sq=X.reshape(SHOW, N, N).astype(int).tolist(), y=y.tolist(), ok=ok.astype(int).tolist(), W=W.astype(int).reshape(SHOW, N, N).tolist(), b=b, new=acc[SHOW])
    json.dump(out, open(sys.argv[1], 'w'))
