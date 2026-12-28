"""pack.py RESULTS OUT.json : what the pages of the film need"""
import json, sys
J = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); P, N, D, C = J('pronoun'), J('neighbours'), J('depth'), J('checks'); R = lambda M: [[round(v, 3) for v in r] for r in M]
two = next(r for r in P if r['layers'] == 2 and r['seed'] == 0 and r['place']); one = next(r for r in P if r['layers'] == 1 and r['heads'] == 1); h = next(r for r in N if r['name'] == 'two' and r['seed'] == 0)
o = dict(big=[R(m) for m in two['look']['big']], small=[R(m) for m in two['look']['small']], one=one['right'], curve=[one['curve'], two['curve']], heads=[R(m) for m in h['map']], single=R(next(r for r in N if r['name'] == 'one' and r['seed'] == 0)['map'][0]), before=[[r['name'], r['seed'], r['before'], r['after']] for r in N], pure=D['pure'], added=D['added'], dist=C['by_distance'], ayn=J('more'))
json.dump(o, open(sys.argv[2], 'w'), ensure_ascii=False); print(o['one'], o['curve'][1][:12], o['before'], o['heads'][0][5], o['heads'][1][5], o['big'][0][1], o['big'][1][4], o['small'][0], o['small'][1][4])
