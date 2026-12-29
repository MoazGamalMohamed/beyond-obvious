"""pages.py RESULTS_DIR OUT.json: the numbers that the pages of the film draw: the results of the three programs and the measured numbers of the papers.
measured.json: willow = Rosenfeld et al., arXiv:2512.13908 (cultivation on Willow; preprint); ibm = arXiv:2611.22035 (cultivation on IBM Nighthawk; preprint); chip107 = arXiv:2607.01473 (Hadamard, S and CNOT on boards of side 3);
merge125 = arXiv:2606.06598 (two boards of side 3 merged and split); atoms = Sales Rodriguez et al., Nature (2025), 10.1038/s41586-025-09367-3 (five states in, one state out)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__':
    D = {k: json.load(open(f'{sys.argv[1]}/{k}.json')) for k in ('surgery', 'magic', 'bill')}; S, G = D['surgery'], D['magic']
    R = {'turn': S['rotate'], 'whole': S['whole'], 'merge': S['merge'], 'rounds31': S['rounds'], 'distil': G['distil'], 'grow': G['grow'], 'bill': D['bill']['bill'], 'cost': {k: v[:2] + [v[4]] for k, v in D['bill']['papers'].items()}, 'paper': json.load(open(os.path.join(HERE, 'measured.json')))}
    R.update(scan=[[0, 0], [1, 0]], stray={'angle': 0, 'E0': 0}, qaoa={'edges': [[0, 1]]})     # small examples that the drawings of earlier lectures need
    R.update(f='0110', ex=[5, 2, 7, 0, 7, 0, 5, 2], levels={'f01': 4.735, 'f12': 4.448}, show={'ways': [[], []]}, perfect={}, circuit={}, ising={}, steps={}, echo={}, hubbard={}, memory=[], ions={})
    json.dump(json.loads(json.dumps(R), parse_float=lambda s: float('%.5g' % float(s))), open(sys.argv[2], 'w'))
