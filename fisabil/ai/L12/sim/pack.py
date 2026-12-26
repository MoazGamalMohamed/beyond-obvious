"""pack.py DATADIR RESULTS OUT.json : what the pictures of Lecture 12 need, in one small file."""
import base64, json, sys
import numpy as np
H, D, F, P = [json.load(open(f'{sys.argv[2]}/{n}.json')) for n in ('hand', 'digits', 'fade', 'price')]; te = np.load(sys.argv[1] + '/test.npz')
q = np.random.default_rng(4).permutation(len(te['y']))[:24]; pic = lambda i: base64.b64encode(te['X'][i].astype(np.uint8).tobytes()).decode()
out = dict(hand=H, time=D['time'], run=D['run'], pairs=D['pairs'], pmax=D['pmax'], price=P, fade=F, pics=[pic(i) for i in q]); json.dump(out, open(sys.argv[3], 'w'), separators=(',', ':')); print(len(json.dumps(out)))
