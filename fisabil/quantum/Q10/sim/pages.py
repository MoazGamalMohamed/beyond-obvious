# pages.py RESULTS OUT.json: the numbers that the pages of the film draw, taken from the results of the four simulations
import json, sys
R, out = sys.argv[1:3]; E, G, C, S = (json.load(open(f'{R}/{n}.json')) for n in ('erase', 'gates', 'clean', 'spins')); r = lambda v, k=4: [round(x, k) for x in v]
heat = lambda k: [r([d['tau'], d['heat'], d['error']]) for d in E[k]]
json.dump({'erase': heat('erase'), 'mix': heat('mix'), 'hist': E['erase_hist'], 'pathE': [r(v, 3) for v in E['erase_paths'][::2]], 'pathM': [r(v, 3) for v in E['mix_paths'][::2]], 'gates': {k: G[k] for k in ('all', 'two', 'three', 'levels')}, 'weak': [r(v) for v in C['weak']], 'clean': {'cases': C['cases'], 'dirty': C['dirty']['mean'], 'clean': round(C['clean']['mean'], 6)}, 'spins': {'table': [r(v) for v in S['table']], 'truth': S['truth'], 'time': S['time'], 'lines': S['lines']}}, open(out, 'w'))
