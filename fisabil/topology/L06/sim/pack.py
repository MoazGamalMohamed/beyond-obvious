"""pack.py RESULTS sim.json : the results of the five programs in the small form the board pages read (bytes as base64)."""
import sys, json, base64, os, numpy as np
D, out = sys.argv[1].rstrip('/') + '/', sys.argv[2]; S = {}
b64 = lambda a: base64.b64encode(np.asarray(a, np.uint8).tobytes()).decode()
rd = lambda x, n=4: [rd(v, n) for v in x] if isinstance(x, (list, tuple)) else None if x is None else round(float(x), n)
J = json.load(open(D + 'cat.json')); r = J['right']; S['cat'] = dict(t=rd(r['t']), aF=rd(r['aF']), aB=rd(r['aB']), psi=rd(r['psi']), f=rd(r['f']), film=rd(r['film'], 3), end=rd(r['end']), area=rd(r['area']), speed=rd(J['speed']), random=rd(J['random'], 5), shape=rd(J['shape']))
J = json.load(open(D + 'carry.json')); S['carry'] = dict(roads=rd(J['roads']), road=rd(J['road']), foucault=rd(J['foucault'], 3))
J = json.load(open(D + 'slow.json')); S['slow'] = {k: rd(J[k], 7 if k == 'leave' else 4) for k in ('leave', 'film_fast', 'film_middle', 'film_slow', 'phase', 'speed', 'speed_area', 'echo', 'hands', 'cyclic')}
J = json.load(open(D + 'ab.json')); C = np.array(J['counts']); S['ab'] = dict(y=[J['y'][0], J['y'][-1]], counts=rd((C / C.max()).tolist()), shift=rd(J['shift'], 4), NX=J['NX'], NY=J['NY'], wall=J['wall'], magnet=J['magnet'], screen=J['screen'], fringe=rd(J['fringe'], 2))
for k in ('0', '0.5'):
    n = J['film' + k]; a = np.fromfile(f'{D}ab_film{k}.bin', np.uint8).reshape(n); S['ab']['film' + ('half' if '.' in k else '')] = dict(n=n, d=b64(a))
J = json.load(open(D + 'ringphase.json')); S['ring'] = {k: {q: rd(v, 4) for q, v in J[k].items()} for k in ('b1', 'b045')}; S['ring']['chains'] = rd(J['chains'], 5); S['ring']['loops'] = {k: rd(v, 4) for k, v in J['loops'].items()}
json.dump(S, open(out, 'w')); print({k: len(json.dumps(v)) for k, v in S.items()})
