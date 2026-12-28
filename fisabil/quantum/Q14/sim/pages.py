# pages.py RESULTS OUT.json: the numbers that the pages of the film draw: the results of bv.py and simon.py (f: the example with three bits)
import json, sys
R, out = sys.argv[1:3]; V, S = (json.load(open(f'{R}/{n}.json')) for n in ('bv', 'simon')); r = lambda v, k=4: [round(float(x), k) for x in v]
json.dump({'f': '0110', 'ex': S['example']['f'], 'P': r(S['example']['P']), 'quantum': [r(v[:2]) for v in S['quantum']], 'ordinary': [r(v[:2]) for v in S['ordinary']], 'noise': [[e, [r(q) for q in row]] for e, row in S['noise']], 'game': V['game']['counts'], 'shots': V['game']['shots'], 'mean': round(V['game']['mean'], 3), 'ideal': [r(v) for v in V['ideal']]}, open(out, 'w'))
