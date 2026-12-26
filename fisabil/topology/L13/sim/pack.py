"""pack.py RESULTS OUT.json : the numbers of the four simulations of Lecture 13 in the short form that the board pages read."""
import base64, json, sys
import numpy as np

R, O = sys.argv[1:3]; J = lambda n: json.load(open(f'{R}/{n}.json')); r = lambda x, n=4: np.asarray(x, float).round(n).tolist(); P, F, Z, W = J('push'), J('four'), J('zeros'), J('twist'); out = {}
thin = lambda x, n: np.asarray(x)[np.linspace(0, len(x) - 1, n).round().astype(int)]
# the pushed crystal: rows for the three settings of the knob, mean climb for three forces, the crowd in one instant, the hurry
out['rows'] = {str(int(float(k))): dict(q=r(thin(v['q'], 90)), y=r(thin(v['y'], 90)[:, ::4], 3)) for k, v in P['rows'].items()}
out['climb'] = [dict(D=c['D'], F=c['F'], q=r(thin(c['q'], 90)), h=r(thin(c['h'], 90)), step=round(c['step'], 4)) for c in P['climb']]
out['crowd'] = dict(n=P['N'], side=r(P['runners']['side']), curv=r(P['runners']['curv'])); out['haste'] = r(P['haste'])
# four accountants
out['four'] = [[q['D'], *(None if q.get(k) is None else round(q[k], 4) for k in ('push', 'sum', 'tiles', 'lanes'))] for q in F]
# the zero that walks, the three zeros of the second step
b64 = lambda a: base64.b64encode(np.asarray(a, np.uint8).tobytes()).decode()
out['zero'] = dict(S=Z['S'], n=len(Z['film']), way=[[round(f['a'], 4), round(f['b'], 4), f['x'], f['y']] for f in Z['film']], d=b64([f['d'] for f in Z['film']]), second=dict(d=b64(Z['second']['d']), zeros=Z['second']['zeros']), all=Z['zeros'])
# dirty sheets
out['twist'] = dict(sizes=W['sizes'], per=W['PER'], flat=[float('%.2e' % v) for v in W['flat']], maps=[r(W['maps'][str(s)], 5) for s in W['sizes']], many=W['many'])
json.dump(out, open(O, 'w'), separators=(',', ':')); print({k: len(json.dumps(v)) for k, v in out.items()})
