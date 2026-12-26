"""pack.py SIMDIR DATADIR OUT.json : what the pictures of Lecture 3 need, in one small file (28 x 28 pictures as base64 bytes)."""
import base64, json, sys
import numpy as np

S = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); D, G = S('dalton'), S('agree'); tr, te = np.load(sys.argv[2] + '/train.npz'), np.load(sys.argv[2] + '/test.npz'); X, y, Z, t = tr['X'].reshape(-1, 784) / 255., tr['y'].astype(int), te['X'].reshape(-1, 784), te['y'].astype(int)
b64 = lambda a: base64.b64encode(np.asarray(a, np.uint8).tobytes()).decode(); M = np.array([X[y == d].mean(0) for d in range(10)]); i = G['example']['index']; hundred = [b64(Z[np.where(t == k % 10)[0][k // 10 * 71 + 5]]) for k in range(30)]
q = Z[i] / 255.; assert int(((M - .3 * q) ** 2).sum(1).argmin()) == G['example']['says'] == 3 and t[i] == 7
json.dump(dict(S=D['screen']['S'], pink=D['pink'], red=D['red'], board=D['board'], seven=b64(Z[i]), faint=b64(.3 * Z[i]), ex=G['example'], mean=[b64(255 * m) for m in M], few=hundred, table=G['table'], ink=G['faint'], answers=G["example"]["cos"]), open(sys.argv[3], 'w'), separators=(',', ':'))
print("closest pair", max((G["table"][a][b], a, b) for a in range(10) for b in range(a)))
