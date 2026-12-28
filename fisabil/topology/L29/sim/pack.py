"""pack.py DIR OUT.json : the results of the simulations (DIR) as one small file for the boards of Lecture 29"""
import json, os, sys
D, r = sys.argv[1], lambda x, n=4: [r(y, n) for y in x] if isinstance(x, list) else round(x, n)
J = lambda f: json.load(open(f'{D}/{f}.json')); g, f, a, w = J('ground'), J('family'), J('rain'), J('weigh')
P = {k: J('p' + k)[k] for k in ('10', '11', '30', '31', '32')}; M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'measured.json')))
S = dict(ground=dict(size=[[x['N'], r(x['gap']), r(x['overlap'], 5)] for x in g['size']], levels=r(g['levels'])),
         plasma={k: dict(edge=r(v['edge'], 3), inside=r(v['inside'], 3), rho=r(v['rho'], 3), pic=r(v['picture'], 2), **({'gx': r(v['gx'], 3), 'gr': r(v['gr'], 4)} if 'gr' in v else {})) for k, v in P.items()},
         family=[[x['N'], x['Q2'], x['L'], x['cf_L'], x['cf_open'], x['cf_places'], x['cf_shells'], x['cf_field']] for x in f],
         rain=dict(runs=[[x['name'], r(x['I']), r(x['S']), r(x['theory'])] for x in a['runs']], slopes=r([a['one_slope'], a['third_slope']], 3)),
         weigh=dict(q=r(w['q'], 3), dq=r(w['dq'], 3), S0=r(w['S0']), curve=r(w['curve'], 3), points=M['current_pA_noise_1e28A2perHz'], error=M['error']))
json.dump(S, open(sys.argv[2], 'w'), separators=(',', ':')); print({k: len(json.dumps(v)) for k, v in S.items()})
