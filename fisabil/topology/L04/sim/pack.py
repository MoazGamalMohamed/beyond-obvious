"""pack.py RESULTS sim.json : the results of the seven programs in the small form the board pages read (bytes as base64)."""
import sys, json, base64, os, numpy as np
D, out = sys.argv[1].rstrip('/') + '/', sys.argv[2]; S = {}
b64 = lambda a: base64.b64encode(np.asarray(a, np.uint8).tobytes()).decode()
if os.path.exists(D + 'split.json'):
    J, Z = json.load(open(D + 'split.json')), np.load(D + 'split.npz'); u, d = Z['up'], Z['down']; m = max(u.max(), d.max()); f = lambda a: 255 * np.clip(a / m, 0, 1) ** .45      # square-root-like scale: the weak rim stays visible
    S['split'] = dict(ny=u.shape[0], nz=u.shape[1], up=b64(f(u)), down=b64(f(d)), T=8.0, T1=1.5, T2=4.5, beta=[round(x, 4) for x in J['beta']], count=J['count'], atoms=J['atoms'])
if os.path.exists(D + 'turn.json'): J = json.load(open(D + 'turn.json')); S['turn'] = dict(rows=[[round(x, 5) for x in r] for r in J['rows']], mixed=[[round(x, 5) for x in r] for r in J['mixed']])
rd = lambda x, n=4: [rd(v, n) for v in x] if isinstance(x, (list, tuple)) else None if x is None else round(float(x), n)
if os.path.exists(D + 'gaps.json'): J = json.load(open(D + 'gaps.json')); S['gaps'] = dict(chance={k: dict(e=rd(v['e'], 5), P=rd(v['P'], 8), slope=rd(v['slope'], 2)) for k, v in J['chance'].items() if k in '32'}, E=rd(J['cross']['E'][::3], 3))      # E: 121 steps of the knob, seven levels
if os.path.exists(D + 'dots.json'): J, Z = json.load(open(D + 'dots.json')), np.load(D + 'dots.npz'); G = Z['gap'][::2, ::3]; S['dots'] = dict(nt=G.shape[0], nf=G.shape[1], gap=b64(np.round(255 * G / G.max())), gmax=rd(G.max()), B=rd(J['B'][::2]), good=rd([r[:2] for r in J['good'][::2]], 5), other=rd([r[:2] for r in J['other'][::2]], 5), s=rd(J['s']), move=rd(J['move'], 5), old=rd(J['old'], 5))
if os.path.exists(D + 'touch.json'): J = json.load(open(D + 'touch.json')); S['touch'] = dict(h0=rd(J['ramp']['h0']), C=rd(J['ramp']['C']), slow=rd(J['slow']), path=rd([[r[0], r[2], r[5], r[8]] for r in J['path'][::3]], 5), pair=[dict(s=rd(r['s']), z=[rd(q[2], 3) for q in r['points']], Q=[round(q) for q in r['Q']], gap=rd(r['gap'], 3)) for r in J['pair']])      # path: angle a and arrow m at h_0 = .5 h_r
if os.path.exists(D + 'walk.json'): J = json.load(open(D + 'walk.json')); S['walk'] = dict(near=dict(e=rd(J['near']['e']), none=rd(J['near']['none'], 7), half=rd(J['near']['half'], 6)), M=J['M'], found=J['found'], n=rd(J['one']['n'], 5), w=rd(J['one']['w'], 5), s=rd(J['one']['s'], 6))
json.dump(S, open(out, 'w')); print({k: len(json.dumps(v)) for k, v in S.items()})
