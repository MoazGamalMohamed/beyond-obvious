"""pack.py DATADIR RESULTS OUT.json : what the pictures of Lecture 11 need, in one small file."""
import base64, json, sys
import numpy as np
S, G, F, D = [json.load(open(f'{sys.argv[2]}/{n}.json')) for n in ('stairs', 'ring', 'folds', 'digits')]; te = np.load(sys.argv[1] + '/test.npz')
q = np.random.default_rng(4).permutation(len(te['y']))[:24]; pic = lambda i: base64.b64encode(te['X'][i].astype(np.uint8).tobytes()).decode()
out = dict(learn=S['learn'], X=G['X'], y=G['y'], nets={n: dict(th=v['th'], test=v['test']) for n, v in G['nets'].items()}, fit=F['fit'], law=F['law'], depth=F['depth'], rows=D['rows'], cost=D['cost'], pics=[pic(i) for i in q])
json.dump(out, open(sys.argv[3], 'w'), separators=(',', ':')); print(len(json.dumps(out)))
