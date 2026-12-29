"""pages.py CHECK.json OUT.json: the numbers that the pages of the film read (results of check.py; the last lines are small examples that drawings of older lectures ask for when they are loaded)."""
import json, sys
R = json.load(open(sys.argv[1])); R['valleyc'] = R['valley'].pop('curve')
for k in ('perfect', 'rounds', 'circuit', 'chains', 'levels', 'ising', 'echo', 'hubbard', 'ions', 'paper'): R.setdefault(k, {})
R['paper'] = json.load(open('Q23/sim/measured.json'))
R.update(show={'ways': [[], []]}, memory=[], f='01' * 8, ex=[5, 2, 7, 0, 7, 0, 5, 2], levels={'f01': 4.735, 'f12': 4.448}, scan=[[0, 0], [1, 0]], stray={'angle': 0, 'E0': 0}, qaoa={'edges': [[0, 1]]})
json.dump(json.loads(json.dumps(R), parse_float=lambda s: float('%.5g' % float(s))), open(sys.argv[2], 'w'))
