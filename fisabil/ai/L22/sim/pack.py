"""pack.py RESULTS OUT.json : what the pages of the film need"""
import json, math, sys
from statistics import mean
J = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); T, F, R, C = J('tower'), J('facts'), J('repeat'), J('checks'); LS = (1, 2, 4, 8, 16, 32); two = [r for r in R if r['blocks'] == 2]; S = T['start']
race = {k: [round(mean(r[3] for r in T['learn'] if r[0] == k and r[1] == L), 3) for L in LS] for k in ('plain', 'add', 'block')}
o = dict(race=race, up=[round(v, 2) for v in S['add']['up']], level=[round(v, 3) for v in S['block']['up']], c2=round(C['walk']['c2'], 4), fade=[round(math.log10(v), 2) for v in S['plain']['down'][:-10:-1]],
         facts={m: round(mean(r[2] for r in F if r[0] == m), 3) for m in (0, 16, 32, 64, 128, 256, 512)}, one=round(mean(r['stranger'] for r in R if r['blocks'] == 1), 3), two=round(mean(r['stranger'] for r in two), 3),
         cut=[round(mean(r[k][1] for r in two), 3) for k in ('cut1', 'cut6')], curve=[round(c[1], 3) for c in two[0]['curve']])
json.dump(o, open(sys.argv[2], 'w')); print({k: v for k, v in o.items() if k not in ('up', 'level')}, o['up'][-1], o['level'][-1])
