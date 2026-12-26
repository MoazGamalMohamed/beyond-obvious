"""pack.py SIMDIR DATADIR OUT.json : everything the pictures of Lecture 2 need, in one small file. Pictures of 28 x 28 are written as base64 bytes."""
import base64, json, sys, os
import numpy as np

S = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); C, D, V = S('colour'), S('digits'), S('space'); H = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(H + '/table.json'))
tr, te = np.load(sys.argv[2] + '/train.npz'), np.load(sys.argv[2] + '/test.npz'); X, y, Z, t = tr['X'], tr['y'].astype(int), te['X'], te['y'].astype(int)
b64 = lambda a: base64.b64encode(np.asarray(a, np.uint8).tobytes()).decode(); F = X.reshape(-1, 784) / 255.; G = Z.reshape(-1, 784) / 255.; M = np.array([F[y == d].mean(0) for d in range(10)])
grid = [b64(Z[np.where(t == d)[0][k * 71 + 5]]) for k in range(6) for d in range(10)]                         # six writers of the test for every digit
k78 = np.where((t == 7) | (t == 8))[0]; far = lambda x, m: ((x - m) ** 2).sum(-1); guess = np.where(far(G[k78], M[7]) < far(G[k78], M[8]), 7, 8); bad = k78[guess != t[k78]]; assert len(bad) == D['pairs']['78']['wrong_average'] == 1
w = M[7] - M[8]; wh = w / np.linalg.norm(w); mid = (M[7] + M[8]) / 2; Q = G[k78] - mid; a = Q @ wh; R = Q - a[:, None] * wh; R -= R.mean(0); pc = np.linalg.svd(R, full_matrices=False)[2][0]; b = Q @ pc; pick = np.arange(0, len(k78), 5)
seven, eight = np.where(t == 7)[0][12], np.where(t == 8)[0][30]; ten = [np.where(t == d)[0][j] for d, j in ((3, 40), (7, 12), (9, 8))]
# shares of the three lamps in each pure light: weights by the 3 x 3 system of the eye, divided by their sum
_W = np.array(T['wavelength'], float); _K = np.array(T['cones'], float); _E = np.array(C['eye_of_lamps'])
_i = (_W >= 425) & (_W <= 690); _w = np.linalg.solve(_E.T if abs(_E[0][0] - _K[_W == 625][0][0]) < .01 else _E, _K[_i].T).T; _s = _w / _w.sum(1, keepdims=True)
xy = dict(line=[[round(float(a), 4), round(float(b), 4), int(n)] for (a, b, _), n in zip(_s, _W[_i])], lamps=[[1, 0], [0, 1], [0, 0]], c500=[round(float(v), 4) for v in _s[list(_W[_i]).index(500)][:2]])
out = dict(xy=xy, badd=[round(float(np.sqrt(far(G[bad[0]], M[d]))), 2) for d in (7, 8)], wave=T['wavelength'], cone=[[round(v, 4) for v in r] for r in T['cones']], match=[[round(v, 4) for v in r] for r in T['matches']], colour=C, grid=grid, mean=[b64(255 * m) for m in M], ghosts=[[b64(255 * F[y == 7][:n].mean(0)) for n in (1, 3, 10, 40, 200, 6000)]][0],
           sevens=[b64(x) for x in X[y == 7][:24]], bad=b64(Z[bad[0]]), seven=b64(Z[seven]), eight=b64(Z[eight]), wrange=round(float(abs(w).max()), 4), w=b64(128 + 127 * w / abs(w).max()), ten=[dict(img=b64(Z[i]), is_=int(t[i]), d=[round(float(np.sqrt(far(G[i], m))), 2) for m in M]) for i in ten],
           mirror=dict(half=round(float(np.linalg.norm(w) / 2), 3), pts=[[round(float(a[i]), 3), round(float(b[i]), 3), int(t[k78[i]])] for i in pick], bad=[round(float(a[guess != t[k78]][0]), 3), round(float(b[guess != t[k78]][0]), 3)]), acc=D['all_ten']['right'], pairs=D['pairs'], moved=D['moved_by_3'], moved_acc=D['test_moved_by_3'], angles={k: v['hist'] for k, v in V.items() if k.isdigit()}, spread={k: v['angle_spread'] for k, v in V.items() if k.isdigit()})
json.dump(out, open(sys.argv[3], 'w'), separators=(',', ':')); print({k: (len(v) if hasattr(v, '__len__') else v) for k, v in out.items()}, [(d['is_'], d['d'], int(np.argmin(d['d']))) for d in out['ten']])
