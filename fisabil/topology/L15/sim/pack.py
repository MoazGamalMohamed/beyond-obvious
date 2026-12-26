"""pack.py RESULTS OUT.json : the numbers of the eight simulations of Lecture 15 in the short form that the board pages read. Pictures are kept as bytes, every second frame."""
import base64, json, sys
import numpy as np

R, O = sys.argv[1:3]; J = lambda n: json.load(open(f'{R}/{n}.json')); r = lambda x, n=4: np.asarray(x, float).round(n).tolist()
C, P, W, B, L, S, H, G = (J(n) for n in ('cones', 'packets', 'wall', 'border', 'loops', 'steps', 'halves', 'light'))
bytes_ = lambda a: base64.b64encode(np.asarray(a, dtype=np.uint8).tobytes()).decode()


def film(rec, **o):
    """every second picture of a film, brightest point = 255 in the whole film"""
    a = np.asarray(rec['pic'], float)[::2]; return dict(n=a.shape[0], ny=a.shape[1], nx=a.shape[2], d=bytes_(np.round(255 * a / a.max())), **o)


out = {}
out['tips'] = [[r(v['t3'], 2), r(sorted(v['zeros'])), r(max(v['gap'], 0.))] for v in C['tips']]                                      # strength of the third bridge, places of the tips, gap
out['mass'] = r(C['mass'], 5)                                                                                                       # electrons per 1e12 cm^2, energy (eV), mass of the turning electron, theory
out['race'] = dict(T=P['T'], box=P['box'], unit=P['unit'], honey=[film(v, q=v['q'], v=r(v['v']), way=r(np.array(v['way'])[::2, 1], 1)) for v in P['honey']], plain=[film(v, q=v['q'], v=r(v['v']), way=r(np.array(v['way'])[::2, 1], 1)) for v in P['squares']])
out['wall'] = dict(box=W['film'][0]['box'], films=[film(v, kind=v['kind'], deg=v['deg'], D=v['D'], T=v['T'], share=r(np.array(v['share'])[::2], 3)) for v in W['film']], deg=W['angles']['deg'], T=r(W['angles']['bridges'], 3), cone=r(W['angles']['cone'], 3), walls=W['walls'])
out['border'] = dict(box=B['film'][0]['box'], films=[film(v, valley=v['valley'], T=v['T'], v=r(v['v'], 3), way=r(np.array(v['way'])[::2, 1], 1)) for v in B['film']], bands=[dict(m=v['m'], pts=r(v['points'])) for v in B['bands']])
out['loops'] = {k: r(v, 6) for k, v in L['loops'].items()}
out['ladder'] = [[b, r(e, 5), r(t, 5)] for b, e, t, *_ in S['ladder']]; out['count'] = S['count']; out['raised'] = S['raised']
out['valleys'] = r(H['valleys']); out['moment'] = r(H['moment']); out['winding'] = r(H['winding'])
out['light'] = dict(curve=r(G['curve'], 6), share=r(G['share'], 6), layers=r(G['layers'], 4), speed=r(G['speed'], 6))
json.dump(out, open(O, 'w'), separators=(',', ':')); print('packed', round(len(json.dumps(out)) / 1000), 'kB', {k: len(json.dumps(v)) // 1000 for k, v in out.items()})
