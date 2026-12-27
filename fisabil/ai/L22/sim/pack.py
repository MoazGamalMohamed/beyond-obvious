"""pack.py RESULTS OUT.json : what the pages of the film need"""
import json, sys
from statistics import mean
J = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); T, F, R = J('tower'), J('facts'), J('repeat'); LS = (1, 2, 4, 8, 16, 32)
race = {k: [round(mean(r[3] for r in T['learn'] if r[0] == k and r[1] == L), 3) for L in LS] for k in ('plain', 'add', 'block')}
o = dict(race=race, up=[round(v, 2) for v in T['start']['add']['up']], facts={m: round(mean(r[2] for r in F if r[0] == m), 3) for m in (0, 16, 32, 64, 128, 256, 512)}, one=round(mean(r['stranger'] for r in R if r['blocks'] == 1), 3), two=round(mean(r['stranger'] for r in R if r['blocks'] == 2), 3), curve=[round(c[1], 3) for c in next(r for r in R if r['blocks'] == 2 and r['seed'] == 0)['curve']])
json.dump(o, open(sys.argv[2], 'w')); print({k: v for k, v in o.items() if k != 'up'}, o['up'][-1])
