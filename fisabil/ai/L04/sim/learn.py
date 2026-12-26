"""learn.py DATADIR OUT.json : the gradient of the error of one neuron that must tell 3 from 2 (Arabic digits, MADBase).
Error E(w,b) = average over the training pictures of (w.x + b - y)^2, y = +1 for a 3, -1 for a 2. 785 numbers to choose (784 weights and b).
formula: gradient = average of 2 (answer - y) x.  check: the same 785 numbers from two-sided differences, 1570 calculations of E.
down: E and right answers (test pictures) after k steps against the gradient. blind: the same number of steps, a random direction of the same length, kept only if E falls."""
import json, sys, time
import numpy as np

tr, te = np.load(sys.argv[1] + '/train.npz'), np.load(sys.argv[1] + '/test.npz')


def pick(z): k = (z['y'] == 2) | (z['y'] == 3); X = z['X'][k].reshape(-1, 784) / 255.; return np.hstack([X, np.ones((len(X), 1))]), np.where(z['y'][k] == 3, 1., -1.)


(X, y), (T, t) = pick(tr), pick(te); n = len(X); E = lambda w: float(((X @ w - y) ** 2).mean()); grad = lambda w: 2 * (X @ w - y) @ X / n; right = lambda w: 100 * float((np.sign(T @ w) == t).mean())
r = np.random.default_rng(5); w0 = np.zeros(785); w1 = r.standard_normal(785) * .02; R = dict(pictures=n, test=len(T))
A, b, c = X.T @ X / n, X.T @ y / n, 1.; Eq = lambda W: np.einsum('ij,jk,ik->i', W, A, W) - 2 * W @ b + c; h = 1e-3; I = np.eye(785); num = (Eq(w1 + h * I) - Eq(w1 - h * I)) / (2 * h); R['check'] = dict(largest_difference=float(np.abs(num - grad(w1)).max()), largest_number=float(np.abs(grad(w1)).max()), same_E=abs(float(Eq(w1[None])[0]) - E(w1)))
t0 = time.time(); [E(w1) for _ in range(3)]; tE = (time.time() - t0) / 3; t0 = time.time(); [grad(w1) for _ in range(3)]; tg = (time.time() - t0) / 3; R['time'] = dict(E=tE, gradient=tg, differences=2 * 785 * tE)
g0 = grad(w0); m3, m2 = X[y > 0].mean(0), X[y < 0].mean(0); R['first'] = dict(E=E(w0), is_difference_of_averages=float(np.abs(g0 + (m3 * (y > 0).mean() - m2 * (y < 0).mean()) * 2).max()), length=float(np.linalg.norm(g0)))
top = float(np.linalg.eigvalsh(A)[-1]); R['largest_eta'] = 1 / top; eta = .01; R['eta'] = eta; w = w0.copy(); D = [[0, E(w), 50.]]; W = {0: w.copy()}
for k in range(1, 1001):
    w = w - eta * grad(w)
    if k <= 50 or k % 50 == 0: D.append([k, E(w), right(w)])
    if k in (1, 10, 100, 1000): W[k] = w.copy()
R['down'] = D; R['one_step'] = dict(promised=E(w0) - eta * float(g0 @ g0), real=D[1][1])
v = w0.copy(); e = E(v); B = [[0, e, 50.]]; kept = 0
for k in range(1, 1001):
    u = r.standard_normal(785); u *= eta * np.linalg.norm(grad(v)) / np.linalg.norm(u); z = v + u; ez = float(Eq(z[None])[0])
    if ez < e: v, e = z, ez; kept += 1
    if k <= 50 or k % 50 == 0: B.append([k, e, right(v)])
R['blind'] = B; R['blind_kept'] = kept; R['g0'] = (g0[:784] / np.abs(g0[:784]).max()).round(3).tolist(); R['w'] = {k: (x[:784] / max(np.abs(x[:784]).max(), 1e-9)).round(3).tolist() for k, x in W.items()}
json.dump(R, open(sys.argv[2], 'w')); print({k: v for k, v in R.items() if k not in ('g0', 'w', 'down', 'blind')}); print([D[i] for i in (0, 1, 2, 3, 5, 10, 20, 50)], D[-1]); print([B[i] for i in (0, 1, 10, 50)], B[-1])
