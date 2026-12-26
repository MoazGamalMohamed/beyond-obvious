"""pack.py SIMDIR DATADIR OUT.json : what the pictures of Lecture 5 need, in one small file (28 x 28 pictures as base64 bytes)."""
import base64, json, sys
import numpy as np

S = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); L, A, N = S('lorenz'), S('anscombe'), S('learn'); tr = np.load(sys.argv[2] + '/train.npz'); X, y = tr['X'].reshape(-1, 784), tr['y'].astype(int)
b64 = lambda a: base64.b64encode(np.round(np.asarray(a)).astype(np.uint8).tobytes()).decode(); th = X[y == 3][:1000]; r = lambda v: [float(f'{x:.3g}') for x in v]
json.dump(dict(a=L['a'][::4], b=L['b'][::4], D=L['D'][::8], S=[[s[0], s[2]] for s in L['S'][::2]], ours=L['ours'], table1=L['table1'], acc=L['acc'], H=L['H'], rate=L['rate'], quartet=A, typed=N['typed'], err=r(np.abs(N['1']['e'])), dist=r(N['1']['d']),
               three=[b64(p) for p in th[[3, 40, 77, 114, 260, 391]]], mean=b64(th.mean(0))), open(sys.argv[3], 'w'), separators=(',', ':'))
