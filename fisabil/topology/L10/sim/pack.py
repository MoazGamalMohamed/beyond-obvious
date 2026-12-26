"""pack.py RESULTS sim.json : the results of the four programs of Lecture 10 in the small form the board pages read.
  python3 pump.py RESULTS/pump.json; python3 drive.py RESULTS/drive.json; python3 ends.py RESULTS/ends.json; python3 repel.py RESULTS/repel8.json 8; python3 pack.py RESULTS sim.json"""
import base64, json, sys
import numpy as np
D, out = sys.argv[1].rstrip('/') + '/', sys.argv[2]; S = {}
b64 = lambda a, lo, hi: dict(d=base64.b64encode(np.round((np.clip(a, lo, hi) - lo) / (hi - lo) * 255).astype(np.uint8).tobytes()).decode(), lo=lo, hi=hi, shape=list(np.shape(a)))       # value = lo + byte (hi - lo) / 255
P, V, E, R = (json.load(open(D + f'{k}.json')) for k in ('pump', 'drive', 'ends', 'repel8'))
S['circle'] = P['circle']; S['upper'] = P['upper']; S['beside'] = P['beside']; S['share'] = P['share']      # centre of a packet (houses, the first atom at 1/4) every 2 degrees: round the well, upper band, beside the well; share on the first atom
S['packets'] = b64(np.array(P['packets']).reshape(73, 18), 0, 1); S['ramp'] = P['ramp']; S['dice'] = [[round(q, 3), n] for q, n, g in P['dice']]; S['ways'] = P['ways']; S['mess'] = P['mess']      # mess = the disordered row wound on a clock: places of the 12 packets every 5 degrees
S['slow'] = {k: [[round(v, 5) for v in V[k][1]]] for k in ('slow50', 'slow100', 'slow200')}; S['speed'] = V['speed']; S['zurich'] = V['zurich']; S['seen'] = V['seen']
S['levels'] = E['levels']; S['place'] = E['place']; S['density'] = E['density']; S['slide'] = {k: E[k] for k in E if k.startswith('slide')}; S['wells'] = R['wells']; S['turns'] = R['turns']
json.dump(S, open(out, 'w'), separators=(',', ':')); print({k: len(json.dumps(v)) for k, v in S.items()})
