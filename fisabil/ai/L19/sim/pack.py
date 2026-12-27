"""pack.py RESULTS OUT.json : what the pages of the film need"""
import json, os, sys
J = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); c, f, u = J('count')['sizes'], J('facts'), J('cut'); R = c['100000000']
o = dict(test=[round(r['bits'], 3) for r in R], own=[round(r['own'], 3) for r in R], new10=R[10]['new'], old6=R[8]['old6'], letter=f['letter'], sun=f['الشمس تدور حول'], quantum=f['ميكانيكا'], cut={k: u[k] for k in ('cut', 'lot', 'place', 'first', 'rest')})
if os.path.exists(sys.argv[1] + '/probe.json'): p = J('probe'); o['net'] = {k: {a: p[k][a] for a in ('weights', 'log', 'bits', 'unseen')} for k in ('window', 'door')}; o['end'] = p['end']; o['line'] = p['line']; o['code'] = J('code')
json.dump(o, open(sys.argv[2], 'w'), ensure_ascii=False); print(o['test'], o['own'], o['new10'])
