"""pack.py DIR OUT.json : the results of the simulations (DIR) as one small file for the boards of Lecture 32"""
import base64, json, sys
import numpy as np
D = sys.argv[1]; J = lambda f: json.load(open(f'{D}/{f}.json')); r = lambda x, n=3: [r(y, n) for y in x] if isinstance(x, (list, tuple)) else round(x, n)
def table(a, lo, hi):                    # a table of numbers as bytes
    a = np.array(a, float); return dict(d=base64.b64encode(np.round((np.clip(a, lo, hi) - lo) / (hi - lo) * 255).astype(np.uint8).tobytes()).decode(), lo=lo, hi=hi, shape=list(a.shape))
o, g, m, l = J('ocean'), J('gyro'), J('magnon'), J('loss'); F = np.array(o['film']['h'], float)[:22]
S = dict(ocean=dict(count=o['count'], profile=o['profile'], levels=r(o['levels'], 2), sphere=o['sphere'], unit=o['unit'], speed=o['speed'], shape=o['shape'], film=dict(nx=F.shape[1], ny=F.shape[2], every=2, Lx=o['film']['Lx'], Ly=o['film']['Ly'], **table(F.reshape(len(F), -1) / 100, -.5, 1))),
         gyro={k: dict(P=v['P'], bonds=v['bonds'], edge=[a[1] for a in v['f']], start=v['start'], film=table(np.array(v['frames'], float) / 100, 0, 1), angle=r(v['angle'], 2)) for k, v in g.items()},
         magnon=dict(T=m['T'], formula=r(m['formula'], 5), pushed=r(m['pushed_heat'], 5), alter={p['name']: r(p['rows']) for p in m['alter']['paths']}),
         loss=dict(ring=l['row']['ring'], open=l['row']['open'], place=l['row']['place'], packet=r(l['packet']), theorem=l['theorem'], V=l['hall']['V'], loop=r(l['hall']['loop']), track=l['ep']['round it']['track'], beside=l['ep']['beside it']['track']))
json.dump(S, open(sys.argv[2], 'w'), separators=(',', ':')); print({k: len(json.dumps(v)) for k, v in S.items()})
