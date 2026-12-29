"""pages.py CHECK.json OUT.json: the numbers that the pages of the film read (results of check.py, and two checks of the code of 144 qubits made again from its rule; the last lines are small examples that drawings of older lectures ask for when they are loaded)."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'Q32', 'sim'))
from questions import CODES, bicycle
R = json.load(open(sys.argv[1])); X, Z = bicycle(*CODES['144'][:4]); near = lambda j: [int(j // 72), int(j % 72 // 6), int(j % 6)]
R['checks'] = [[near(j) for j in np.nonzero(X[i])[0]] for i in (3 * 6 + 2, 8 * 6 + 1)]; R['race']['ratio'] = 3e5
for k in ('perfect', 'rounds', 'circuit', 'chains', 'levels', 'ising', 'echo', 'hubbard', 'ions', 'paper', 'steps', 'whole', 'rounds31', 'grow', 'bill', 'cost', 'waves', 'bursts', 'losses', 'cats'): R.setdefault(k, {})
R['paper'] = json.load(open('Q23/sim/measured.json'))
R.update(show={'ways': [[], []]}, memory=[], merge=[], smallest=[], allowed=[[0]], good=[0], poor=[0], top=[0], f='01' * 8, ex=[5, 2, 7, 0, 7, 0, 5, 2], levels={'f01': 4.735, 'f12': 4.448}, scan=[[0, 0], [1, 0]], stray={'angle': 0, 'E0': 0}, qaoa={'edges': [[0, 1]]})
json.dump(json.loads(json.dumps(R), parse_float=lambda s: float('%.5g' % float(s))), open(sys.argv[2], 'w'))
