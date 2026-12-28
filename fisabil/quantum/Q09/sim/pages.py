# pages.py RESULTS OUT.json: the numbers that the pages of the film draw, taken from the results of the three simulations
import json, sys
R, out = sys.argv[1:3]; P, L, D = (json.load(open(f'{R}/{n}.json')) for n in ('protocol', 'listener', 'distill')); r = lambda v: [round(x, 4) for x in v]
json.dump({'twenty': P['twenty'], 'spied': P['twenty_listener'], 'direction': [r(v) for v in P['direction']], 'length': [r(v[:2]) for v in P['length']], 'random': [r(v) for v in L['random'][:3000]], 'best': [r(v) for v in L['best']], 'mix': D['mix'], 'repair': D['repair']}, open(out, 'w'))
