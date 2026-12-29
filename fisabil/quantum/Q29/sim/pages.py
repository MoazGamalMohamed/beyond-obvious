"""pages.py RESULTS_DIR OUT.json: the numbers that the pages of the film draw: the program's results and the measured numbers of the papers.
measured.json: h2 = error of the dissociation energy of hydrogen in thousandths of a hartree [value, uncertainty] by phase estimation and by the search, at the angle calculated on paper, the chemists' goal, lengths of the two circuits in microseconds (Figs. 1 and 4), distance of the nuclei in angstrom: O'Malley et al., PRX 6, 031007 (2016), arXiv:1512.06860;
samples = measurements for one energy with an error of 0.001 hartree (water: 10^8 to 10^9): Wecker, Hastings, Troyer, PRA 92, 042303 (2015), arXiv:1507.08969;
google = largest instance and best number of layers: Harrigan et al., Nature Physics 17, 332 (2021), arXiv:2004.04197;
ibm = Kim et al., Nature 618, 500 (2023); laptop = Tindall et al., PRX Quantum 5, 010308 (2024), arXiv:2306.14887; iron77 = Robledo-Moreno et al., arXiv:2405.05068."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__':
    N = json.load(open(f'{sys.argv[1]}/nisq.json')); H, Q = N['hydrogen'], N['qaoa']['petersen']; r = next(r for r in json.load(open(os.path.join(HERE, 'hydrogen.json')))['rows'] if r[0] == .75)
    R = {'budget': N['budget'], 'scan': H['scan'], 'curve': [v[:5] for v in H['curve']], 'g': r[1:7], 'sea': {'R': H['surface']['R'][4::2], 'theta': H['surface']['theta'], 'E': H['surface']['E'][4::2]}, 'stray': N['stray'], 'shots': N['shots'], 'qaoa': {k: v for k, v in Q.items() if k != 'angles'}, 'plateau': N['plateau'], 'mitigate': N['mitigate'], 'paper': json.load(open(os.path.join(HERE, 'measured.json')))}
    R.update(f='0110', ex=[5, 2, 7, 0, 7, 0, 5, 2], levels={'f01': 4.735, 'f12': 4.448}, show={'ways': [[], []]}, perfect={}, circuit={}, ising={}, steps={}, echo={}, hubbard={}, memory=[], ions={})     # small examples that the drawings of earlier lectures need
    json.dump(json.loads(json.dumps(R), parse_float=lambda s: float('%.5g' % float(s))), open(sys.argv[2], 'w'))
