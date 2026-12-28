"""pack.py DIR OUT.json : the results of the simulations (DIR) as one small file for the boards of Lecture 31"""
import json, os, sys
D, r = sys.argv[1], lambda x, n=4: [r(y, n) for y in x] if isinstance(x, (list, tuple)) else round(x, n)
J = lambda f: json.load(open(f'{D}/{f}.json')); has = lambda f: os.path.exists(f'{D}/{f}.json')
bands = J('bands') if has('bands') else J('bands_test'); scan = {n: sorted(sum((J(f'scan{n}{k}') for k in 'ab'), []), key=lambda x: x['deg']) for n in (7, 14)}
big = [(K, r(e, 3)) for k in 'abc' if has('big_' + k) for K, e in J('big_' + k)]; e0 = min((e[0] for _, e in big), default=0); order = []
for x in J('order'):
    S = {}
    for q, s in zip(x['q'], x['S']): S.setdefault(round(q, 3), s)
    order.append(dict(deg=x['deg'], S=[[q, round(s, 3)] for q, s in sorted(S.items())]))
flow = J('flow'); f0 = min(min(l) for x in flow for l in x['low'])
S = dict(bands=[[x['deg'], r(x['width'], 3), r(x['gap'], 3), r(abs(x['C'][0]), 2), r(x['trace'], 3)] for x in bands['angle']], path=bands.get('path', []), scan={n: [[x['deg'], r(x['spread'], 3), r(x['gap'], 3)] for x in v] for n, v in scan.items()},
         big=[[K, r([v - e0 for v in e], 3)] for K, e in big], order=order, flow=[[x['flux'], [r([v - f0 for v in l], 3) for l in x['low']]] for x in flow], chern={k: r([abs(v) for v in J('chern' + k)['each']]) for k in ('7', '14', '7c', '14e')},
         ideal=[dict(top=r(x['variation'], 1), spoil=x['spoil'], low=[r(e) for e, _ in x['low']]) for x in J('ideal')], strong={n: r(J(f'scan{n}e')[0]['gap'], 3) for n in (7, 14)}, edge=J('edge'))
json.dump(S, open(sys.argv[2], 'w'), separators=(',', ':')); print({k: len(json.dumps(v)) for k, v in S.items()}); print(S['bands'], S['scan'], S['chern'], S['strong'], S['ideal'], [(x['deg'], x['S']) for x in S['order']], len(S['big']))
