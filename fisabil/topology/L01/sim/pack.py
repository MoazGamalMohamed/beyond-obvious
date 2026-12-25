"""pack.py SIMDIR OUT.json : the results of hallbar.py, winding.py and ring.py in one small file for the pictures of the lecture (rounded; every second point of the slow ramp; the dirt of the chips in meV on every third site)."""
import json, sys, numpy as np
D, OUT = sys.argv[1:3]; w, r, g = json.load(open(D + '/winding.json')), json.load(open(D + '/ring.json')), np.load(D + '/gate.npz'); q = r['ramp']; n = len(q['flux']); U = g['U'].transpose(0, 2, 1)[:, ::3, ::3]
ramp = {k: v[::2] if isinstance(v, list) and len(v) == n else v for k, v in q.items()}
gate = {'E': [round(x * 1e3, 1) for x in g['E']], 'R': [[round(min(30., max(-.05, x / 1e3)), 4) for x in c] for c in g['RH']], 'cl': [round(min(30., x / 1e3), 4) for x in g['classical']], 'U': [[[round(x * 1e3, 2) for x in row] for row in c] for c in U]}
json.dump({'noise': w['noise'], 'shift': w['shift'], 'poly': w['poly'], 'gate': gate, 'heat': r['heat'], 'growth': r['growth'], 'ramp': ramp}, open(OUT, 'w'))
