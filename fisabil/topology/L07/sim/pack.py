"""pack.py RESULTS sim.json : the results of the five programs in the small form the board pages read (bytes as base64)."""
import os, sys, json, base64, numpy as np
D, out = sys.argv[1].rstrip('/') + '/', sys.argv[2]; S = {}
b64 = lambda a: base64.b64encode(np.asarray(a, np.uint8).tobytes()).decode()
rd = lambda x, n=4: [rd(v, n) for v in x] if isinstance(x, (list, tuple)) else None if x is None else round(float(x), n)
J = json.load(open(D + 'boxes.json')); S['goat'] = {k: [J[k][q] for q in ('three', 'five')] for k in ('goat', 'cup', 'cup with handle')}; S['dents'] = rd(J['dents'], 2)
J = json.load(open(D + 'tiles.json')); g, F = J['sixteen']['1.0']; S['sixteen'] = dict(phase=[[round(v) for v in r] for r in g], flux=[[round(v) for v in r] for r in F], sum=rd(sum(map(sum, g)), 4))
S['dice'] = [[d['levels'], *rd(d['C'], 6)] for d in J['dice']]; S['coarse'] = rd(J['coarse']['1.0'], 4); S['halves'] = dict(formula=rd(J['halves']['formula']), points=rd(J['halves']['points'], 5)); S['led'] = [dict(sum=rd(J['push'][k]['sum']), phases=rd(J['push'][k]['phases'], 2)) for k in '01']
m = np.array(J['map']); S['map'] = dict(n=len(m), lo=float(m.min()), hi=float(m.max()), d=b64(np.round((m - m.min()) / (m.max() - m.min()) * 255)))
J = json.load(open(D + 'seam.json')); S['film'] = [[[*rd(q[:2]), q[2]] for q in f] for f in J['film']]; S['seam'] = {k: rd(J['seam'][k]) for k in ('angle', 'chi', 'radius')}
J = json.load(open(D + 'source.json')); S['lamp'] = rd(J['lamp'], 4); S['knob'] = {k: rd(J['knob']['article'][k], 4) for k in ('delta', 'C', 'gap')}; P = J['push']['0']; S['sideways'] = dict(sum=rd(P['sum']), formula=rd(P['formula']), push=rd(P['push'], 3), F=rd(P['F'], 3))
J = json.load(open(D + 'price.json')); S['bound'] = rd(J['bound'], 4); S['article'] = rd(J['article'], 4); S['room'] = {k: dict(C=rd(v['C'], 3), disc=rd(v['disc']), near=rd(v['near'], 5)) for k, v in J['room'].items()}; S['ceiling'] = rd(J['ceiling'], 4)
S['volume'] = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'curve.json')))                     # theory curve of the article, read from its picture
json.dump(S, open(out, 'w')); print({k: len(json.dumps(v)) for k, v in S.items()})
