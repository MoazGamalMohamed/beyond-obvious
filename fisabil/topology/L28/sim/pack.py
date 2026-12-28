"""pack.py DIR OUT.json : the results of the simulations (DIR) as one small file for the boards of Lecture 28"""
import json, sys
D, r = sys.argv[1], lambda x, n=4: [r(y, n) for y in x] if isinstance(x, list) else round(x, n)
J = lambda f: json.load(open(f'{D}/{f}.json')); m, a, h, c, t = J('mirror'), J('axis'), J('hour'), J('corner'), J('cat')
S = dict(mirror=dict(k=r(m['k']), on=r(m['mirror'][0]['levels']), off=r(m['none'][0]['levels']), at=[x['at'][0] for x in m['mirror']], gap=[[x['gap'], y['gap']] for x, y in zip(m['mirror'], m['none'])], tilt=r(m['tilt'])),
         axis=dict(kc=r(a['kc']), k=r(a['k']), E=r(a['levels']), flux=r(a['flux']['up'] + a['flux']['down'], 3), rand=[[float('%.1e' % y) for y in x] for x in a['rand']]),
         hour=dict(k=r(h['k'][::3], 3), on=r(h['glide_levels'][::3], 3), off=r(h['broken_levels'][::3], 3)),
         corner=dict(map=r(c['full']['map'], 3), states=r(c['full']['states'], 3), levels=r(c['full']['levels'][14:46], 3), count=c['count'], gammas=r(c['gammas'], 3), nu=r([x for x in c['nested']['full']['nu']], 3), p=[r(c['nested'][n]['p'], 3) for n in ('empty', 'full')]),
         cat=dict(C=[x['C'] for x in t['crystals']], card=[x['from_card'] for x in t['crystals']], v=''.join(x['verdict'][0] for x in t['crystals']), atomic=t['atomic'], missed=t['missed']))
json.dump(S, open(sys.argv[2], 'w'), separators=(',', ':')); print({k: len(json.dumps(v)) for k, v in S.items()})
