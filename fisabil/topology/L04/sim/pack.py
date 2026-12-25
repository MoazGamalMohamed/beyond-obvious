"""pack.py RESULTS sim.json : the results of the seven programs in the small form the board pages read (bytes as base64)."""
import sys, json, base64, os, numpy as np
D, out = sys.argv[1].rstrip('/') + '/', sys.argv[2]; S = {}
b64 = lambda a: base64.b64encode(np.asarray(a, np.uint8).tobytes()).decode()
if os.path.exists(D + 'split.json'):
    J, Z = json.load(open(D + 'split.json')), np.load(D + 'split.npz'); u, d = Z['up'], Z['down']; m = max(u.max(), d.max()); f = lambda a: 255 * np.clip(a / m, 0, 1) ** .45      # square-root-like scale: the weak rim stays visible
    S['split'] = dict(ny=u.shape[0], nz=u.shape[1], up=b64(f(u)), down=b64(f(d)), T=8.0, T1=1.5, T2=4.5, beta=[round(x, 4) for x in J['beta']], count=J['count'], atoms=J['atoms'])
if os.path.exists(D + 'turn.json'): J = json.load(open(D + 'turn.json')); S['turn'] = dict(rows=[[round(x, 5) for x in r] for r in J['rows']], mixed=[[round(x, 5) for x in r] for r in J['mixed']])
json.dump(S, open(out, 'w')); print({k: len(json.dumps(v)) for k, v in S.items()})
