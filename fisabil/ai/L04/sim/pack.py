"""pack.py SIMDIR DATADIR OUT.json : what the pictures of Lecture 4 need, in one small file (28 x 28 pictures as base64 bytes; 128 = zero for weights and gradients)."""
import base64, json, sys
import numpy as np

S = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); L, C, N = S('slope'), S('cell'), S('learn'); te = np.load(sys.argv[2] + '/test.npz'); Z, t = te['X'].reshape(-1, 784), te['y'].astype(int)
b64 = lambda a: base64.b64encode(np.asarray(a, np.uint8).tobytes()).decode(); sg = lambda v: b64(np.round(128 + 127 * np.array(v))); r3 = lambda D: [[float(f'{x:.4g}') for x in d] for d in D]
cell = {k: dict(ends=C[k]['ends'], up=C[k]['up'], rate=C[k]['rate'], tracks=[[[round(p[0]), round(p[1])] for p in tr[::2]] for tr in C[k]['tracks'][:30]]) for k in ('sense', 'none', 'trick')}
json.dump(dict(error=r3(L['error']), around=r3(L['around']), random=r3(L['random']), cell=cell, down=r3(N['down']), blind=r3(N['blind']), g0=sg(N['g0']), w={k: sg(v) for k, v in N['w'].items()}, two=[b64(Z[np.where(t == 2)[0][k]]) for k in (3, 40, 77, 114)], three=[b64(Z[np.where(t == 3)[0][k]]) for k in (3, 40, 77, 114)]), open(sys.argv[3], 'w'), separators=(',', ':'))
