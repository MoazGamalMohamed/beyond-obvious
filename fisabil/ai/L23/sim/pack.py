"""pack.py RESULTS OUT.json : what the pages of the film need"""
import json, sys
J = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); C, K, P, N = J('cheat'), J('look'), J('pieces'), J('count'); run = {(r['mask'], r['every']): r for r in C['runs']}; a, b, z = run[(False, True)], run[(True, True)], run[(True, False)]
o = dict(exam=[round(100 * a['exam'][0]), round(100 * b['exam'][0])], bits=[round(a['exam'][1], 2), round(b['exam'][1], 2)], alone=[round(100 * a['alone'][0]), round(100 * b['alone'][0])], last=round(100 * z['alone'][0]), say=[dict(f).get('ة') for f in K['say']['جمهورية مصر العربي']], learn=[[round(v, 2) for v in r['curve'][::2]] for r in (a, b)], cause=dict(place=K['cause']['place'], mask=[round(v, 3) for v in K['cause']['mask']]), layers=[round(v, 2) for v in K['layers']],
         once=round(P['once'] / P['kinds'], 3), letters=round(P['letters'], 2), pieces=[[k, round(v, 2)] for k, v in P['curve']], first=[r[2] for r in P['first'][:4]], gpt2={k: N['gpt2'][k] for k in ('embedding', 'positions', 'attention', 'feed_forward', 'norm')})
json.dump(o, open(sys.argv[2], 'w')); print({k: v for k, v in o.items() if k not in ('learn', 'cause')})
