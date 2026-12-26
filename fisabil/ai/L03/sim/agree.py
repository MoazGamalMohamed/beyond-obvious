"""agree.py DATADIR OUT.json [quick] : distance against angle.
faint: every picture of the test is written with a fainter ink (all numbers times f). Right answers of the nearest average, and of the average with the smallest angle.
table: cosine of the angle between the ten averages. layer: the ten questions asked one by one and as one table W times the picture. two: two tables in a row against their product. sums: rotations and the sum of two angles."""
import json, sys
import numpy as np

tr, te = np.load(sys.argv[1] + '/train.npz'), np.load(sys.argv[1] + '/test.npz'); n = 6 if 'quick' in sys.argv else 1; X, y, T, t = tr['X'][::n].reshape(-1, 784) / 255., tr['y'][::n].astype(int), te['X'][::n].reshape(-1, 784) / 255., te['y'][::n].astype(int); R = {}
M = np.array([X[y == d].mean(0) for d in range(10)]); U = M / np.linalg.norm(M, axis=1)[:, None]; near = lambda Z: ((M * M).sum(1) - 2 * Z @ M.T).argmin(1); ang = lambda Z: (Z @ U.T).argmax(1); pc = lambda a: round(100 * float((a == t).mean()), 2)
R['faint'] = [[f, pc(near(f * T)), pc(ang(f * T))] for f in (1, .9, .8, .7, .6, .5, .4, .3, .2, .1)]; R['angle_answers_changed'] = int((ang(.3 * T) != ang(T)).sum()); R['faint_picks'] = np.bincount(near(.3 * T), minlength=10).tolist(); R['lengths'] = np.linalg.norm(M, axis=1).round(2).tolist()
i = int(np.where((t == 7) & (near(T) == 7) & (near(.3 * T) != 7) & (ang(T) == 7))[0][0]); d = lambda x: np.linalg.norm(M - x, axis=1).round(2).tolist(); R['example'] = dict(index=i, distance=d(T[i]), distance_faint=d(.3 * T[i]), cos=(U @ T[i] / np.linalg.norm(T[i])).round(3).tolist(), says=int(near(.3 * T[i:i + 1])[0]))
R['table'] = (U @ U.T).round(3).tolist(); one = np.array([[sum(a * b for a, b in zip(m, x)) for m in M] for x in T[:3]]); R['layer'] = float(abs(one - T[:3] @ M.T).max())
r = np.random.default_rng(3); A, B, Z = r.standard_normal((10, 64)), r.standard_normal((64, 784)), T[:200].T; R['two'] = dict(error=float(abs(A @ (B @ Z) - (A @ B) @ Z).max()), numbers_in_two=10 * 64 + 64 * 784, numbers_in_one=7840)
rot = lambda a: np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]); a, b = r.uniform(-4, 4, (2, 1000)); R['sums'] = float(max(abs(rot(p) @ rot(q) - rot(p + q)).max() for p, q in zip(a, b)))
u, v = r.standard_normal((2, 5000, 3)); c = (u * v).sum(1); g = np.arccos(c / np.linalg.norm(u, axis=1) / np.linalg.norm(v, axis=1)); law = (u * u).sum(1) + (v * v).sum(1) - 2 * np.linalg.norm(u, axis=1) * np.linalg.norm(v, axis=1) * np.cos(g) - ((u - v) ** 2).sum(1); R['law_of_cosines'] = float(abs(law).max())
json.dump(R, open(sys.argv[2], 'w'), indent=1); print(json.dumps(R))
