"""pack.py RESULTS sim.json : the results of the three programs of Lecture 9 in the small form the board pages read.
  python3 edge.py RESULTS/l9_edge.json; python3 plastic.py RESULTS/l9_plastic.json; python3 charge.py RESULTS/l9_charge.json; python3 pack.py RESULTS sim.json"""
import base64, json, sys
import numpy as np
D, out = sys.argv[1].rstrip('/') + '/', sys.argv[2]; S = {}
b64 = lambda a, lo, hi: dict(d=base64.b64encode(np.round((np.clip(a, lo, hi) - lo) / (hi - lo) * 255).astype(np.uint8).tobytes()).decode(), lo=lo, hi=hi, shape=list(np.shape(a)))       # value = lo + byte (hi - lo) / 255
E, P, C = (json.load(open(D + f'l9_{k}.json')) for k in ('edge', 'plastic', 'charge'))
S['end'] = E['end']                                                                                           # half a bridge inside, one outside, 30 cells: probability on the first 16 atoms of the left end state
S['cloud'] = [[a, float(f'{max(e, 1e-12):.1e}')] for a, e in E['cloud'] if abs(a) > .12]                     # dice on the bridges: mean of ln(t1/t2), lowest |E|
S['count'] = E['count']                                                                                       # long bridges: winding number, counted end states
S['rand'] = E['dice']                                                                                         # one chain with thrown bridges: t1, t2 and the hands of its end state
S['wall'] = {k: E['wall'][k] for k in ('p', 'f')}; S['charge'] = E['charge']                                  # state in the middle: atoms -40..40 round the boundary; charge with the level empty and full
F = P['film']; S['film'] = dict(s=b64(np.array([f['s'] for f in F]), -.05, .05), e=[f['e'] for f in F], lv=[f['lv'] for f in F])                                                   # two extra electrons: the atoms look for their places
k = np.argsort(np.abs(P['levels']))[:12]; S['relaxed'] = dict(s=P['s'], levels=sorted(P['levels'][i] for i in k), cost=P['cost'], width=P['width'])
S['window'] = C['window']; S['guard'] = C['guard']                                                            # edge of the window, charge, spread, the same without a boundary; atoms +m, -m: charge, angle in turns
json.dump(S, open(out, 'w'), separators=(',', ':')); print({k: len(json.dumps(v)) for k, v in S.items()}, len(S['cloud']), 'chains with dice,', len(S['count']), 'with long bridges')
