"""check.py DATADIR OUT.json : the numbers of problem video 2, computed without the formulas of the board, and what the boards draw from them.
1 the matrix of a transformation from two outputs · 2 two reflections · 3 the null space of Dalton's eye · 4 the number of steps · 5 the best learning rate for one step · 6 one neuron with three learning rates (the program is walker.py)."""
import base64, json, sys
import numpy as np

A = np.array([[2, -1], [1, 3]]); print('1.', A @ [3, 2], 'area', round(np.linalg.det(A), 9), 'comes from', np.linalg.solve(A, [0, 7]))
S = lambda f: (lambda u: 2 * np.outer(u, u) - np.eye(2))(np.array([np.cos(f), np.sin(f)])); Rot = lambda a: np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]); r = np.random.default_rng(1).uniform(0, np.pi, (1000, 2))
print('2. two reflections against a rotation by twice the angle:', max(np.abs(S(b) @ S(a) - Rot(2 * (b - a))).max() for a, b in r))
E3 = np.array([[5, 4, 1], [1, 5, 1], [0, 0, 8]]); t = np.linspace(-2, 2, 400001); C = np.array([3, 2, 1]) + t[:, None] * np.array([4, -5, 0]); ok = (C >= 0).all(1); a = C[ok] @ E3.T; print('3. t from', round(t[ok][0], 5), 'to', round(t[ok][-1], 5), 'responses', a.min(0).round(3), a.max(0).round(3), C[ok][0].round(3), C[ok][-1].round(3))
w, k = 1., 0
while abs(w) >= 1e-3: w -= .1 * 2 * w; k += 1
print('4. steps', k, 'then', w)
F = lambda p: p[0] ** 2 + 2 * p[1] ** 2; e = np.linspace(0, .6, 600001); f = (1 - 2 * e) ** 2 + 2 * (1 - 4 * e) ** 2; i = f.argmin(); print('5. best learning rate', e[i], 5 / 18, 'output', f[i], 2 / 9, 'place', 1 - 2 * e[i], 1 - 4 * e[i])


def pick(z): k = (z['y'] == 2) | (z['y'] == 3); X = z['X'][k].reshape(-1, 784) / 255; return np.hstack([X, np.ones((len(X), 1))]), np.where(z['y'][k] == 3, 1., -1.)


(X, y), (T, u) = pick(np.load(sys.argv[1] + '/train.npz')), pick(np.load(sys.argv[1] + '/test.npz')); H = X.T @ X / len(X); g = X.T @ y / len(X); top = np.linalg.eigvalsh(H)[-1]; b64 = lambda v: base64.b64encode(np.round(128 + 127 * v / np.abs(v).max()).astype(np.uint8).tobytes()).decode(); O = {'limit': 1 / top, 'E': {}, 'w': {}}
for eta in (.01, .04, .05):
    w = np.zeros(785); D = [1.]
    for k in range(50): w = w - eta * 2 * (H @ w - g); D.append(float(w @ H @ w - 2 * w @ g + 1))
    O['E'][eta] = [float(f'{v:.4g}') for v in D]; O['w'][eta] = b64(w[:784]); print('6.', eta, round(D[-1], 4), 100 * float((np.sign(T @ w) == u).mean()), 'E at 1, 5, 10, 20, 30:', [round(D[j], 3) for j in (1, 5, 10, 20, 30)], 'lowest', round(min(D), 3), 'at', int(np.argmin(D)))
print('   stability limit', 1 / top); json.dump(O, open(sys.argv[2], 'w'), separators=(',', ':'))
