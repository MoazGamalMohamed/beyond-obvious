"""pack.py RESULTS sim.json : the results of the four programs of Lecture 11 in the small form the board pages read.
  python3 orbit.py RESULTS/orbit.json; python3 seats.py RESULTS/seats.json; python3 crowd.py RESULTS/crowd.json; python3 stairs.py RESULTS/stairs.json 90; python3 pack.py RESULTS sim.json"""
import base64, json, sys
import numpy as np
D, out = sys.argv[1].rstrip('/') + '/', sys.argv[2]; S = {}
b64 = lambda a, lo, hi, t=np.uint8: dict(d=base64.b64encode(np.round((np.clip(a, lo, hi) - lo) / (hi - lo) * np.iinfo(t).max).astype(t).tobytes()).decode(), lo=lo, hi=hi, shape=list(np.shape(a)))      # value = lo + number / largest number * (hi - lo)
O, N, C, H = (json.load(open(D + f'{k}.json')) for k in ('orbit', 'seats', 'crowd', 'stairs'))
turn = lambda p: [[round(-y, 3), round(x, 3)] for x, y in p]                                      # the sheet is turned by a quarter: the push of the electric field points down, the walk to the right
S['turns'] = [dict(v=q['v'], path=[[round(x, 3), round(y, 3)] for x, y in q['path']]) for q in O['turns']]; S['drift'] = [dict(v=q['v'], f=q['f'], path=turn(q['path'])) for q in O['drift']]
cat = lambda q, s: dict(n=len(q['pic'][::s]), m=q['m'], d=base64.b64encode(b''.join(base64.b64decode(p) for p in q['pic'][::s])).decode()); S['shape'] = {**cat(O['shape'], 1), 'like': O['shape']['like']}; S['free'] = cat(O['free'], 3)
S['count'] = [{k: q[k] for k in ('L', 'NF', 't', 'step', 'w', 'E')} for q in N['count']]; S['dirt'] = [dict(s=q['s'], n=q['n'], width=q['width'], E=q['E']) for q in N['dirt']]; S['fan'] = N['fan']
R = N['rings']; S['rings'] = dict(l=R['l'], r=R['r'], one=[[round(v, 4) for v in q[:33]] for q in R['one']], sea=[round(v, 4) for v in R['sea']]); S['ringpic'] = b64(np.array(R['pic']), 0, float(np.max(R['pic']))); S['ringpic'].update(n=len(R['pic']), m=len(R['pic'][0]))
L = C['L']; P = np.array([[turn(f) for f in q['path']] for q in C['runs']]); S['crowd'] = dict(L=L, share=[q['share'] for q in C['runs']], ratio=[q['ratio'] for q in C['runs']], path=b64(np.mod(P, L) / L, 0, 1, np.uint16))
S['stairs'] = dict(nu=H['nu'], s=H['s'], mid=H['mid'])
json.dump(S, open(out, 'w'), separators=(',', ':')); print({k: len(json.dumps(v)) for k, v in S.items()})
