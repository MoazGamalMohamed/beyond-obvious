"""pack.py RESULTS OUT.json : what the pages of the film need"""
import json, os, sys
J = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); P, L, S, Z, O = J('pairs'), J('look'), J('scale'), J('many'), J('recall18')
mean = lambda k: [0] + [round(sum(r['right'][str(m)] for r in P if r['kind'] == k) / sum(r['kind'] == k for r in P), 4) for m in range(1, 13)]
o = dict(bag=mean('bag'), look=mean('look'), map=next(r['map'] for r in P if r['kind'] == 'look'), scale=dict(raw=S['raw'], div=S['div']), many30=Z['30'], plain={t: round(sum(a for a, _ in r) / len(r), 4) for t, r in O['plain'].items()}, look20={t: round(sum(a[0] for a in r) / len(r), 4) for t, r in L['look'].items()}, longer=L['longer'], back=L['back'], chain=L['chain'], half={d: [Z['half' + d], Z['rule' + d]] for d in ('10', '20', '30')})
json.dump(o, open(sys.argv[2], 'w'), ensure_ascii=False); print(o['bag'], o['look'], o['half'], o['look20'], o['longer'])
