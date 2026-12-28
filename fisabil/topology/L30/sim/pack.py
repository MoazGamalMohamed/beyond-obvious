"""pack.py DIR OUT.json : the results of the simulations (DIR) as one small file for the boards of Lecture 30"""
import json, sys
D, r = sys.argv[1], lambda x, n=4: [r(y, n) for y in x] if isinstance(x, list) else round(x, n)
J = lambda f: json.load(open(f'{D}/{f}.json')); a = {k: J('a_' + k) for k in ('alone', 'around', 'outside', 'cluster', 'half', 'exchange')}; run = lambda s: [round(sum(s[:k]), 4) for k in range(len(s) + 1)]
t, o, d, h, f, c = J('telegraph'), J('torus'), J('decoder'), J('haldane'), J('fibonacci'), J('toric')
S = dict(angle={k: dict(turns=r(v['turns'], 3), sum=run(v['steps'])) for k, v in a.items()}, tele={k: dict(g=r(v['g'], 3), n=v['n'], gate=r(v['gate'], 3), g2=r(v['g2'], 3), n2=v['n2'], phases=r(v['phases'], 3), levels=v['levels']) for k, v in t.items()},
         torus=[dict(N=x['N'], shape=x['shape'], clean=r(x['clean']), one=r(x['one']), split=r(sum(x['split']) / len(x['split']), 5)) for x in o['rows']], decoder=dict(p=d['p'], sizes=d['sizes'], fail=r(d['fail'])),
         haldane=dict(ring=r(h['ring']), sz=r(h['sz'], 3), row=[[x['N'], r(x['singlet_triplet']), r(x['next'])] for x in h['row']], stag=[[x['h'], r(x['levels'])] for x in h['stag']]),
         fib={k: dict(eighth=r(f[k]['eighth'], 2), random=r(f[k]['random'], 2), count=f[k]['count']) for k in ('majorana', 'fibonacci')}, toric=dict(field=[[x['f'], r(x['levels'], 5)] for x in c['field']], round=c['round'], patches=[[x['around'], x['S']] for x in c['patches']]))
json.dump(S, open(sys.argv[2], 'w'), separators=(',', ':')); print({k: len(json.dumps(v)) for k, v in S.items()})
