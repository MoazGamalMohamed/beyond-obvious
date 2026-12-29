"""pages.py RESULTS_DIR OUT.json: the numbers that the pages of the film draw: the program's results and the measured numbers of the experiments.
measured.json: ions = [number of steps, measured fidelity, uncertainty], Lanyon et al., Science 334, 57 (2011), arXiv:1109.1512;
ruler = distance of the two hydrogen nuclei of toluene in angstrom [value, uncertainty]: fit with an ordinary computer, fit with nine qubits of Willow, value known before, arXiv:2510.19550;
echo65 = the echo on 65 qubits, hours of one circuit and the estimated years of a supercomputer, Nature 646, 825 (2025), arXiv:2506.10191;
sites, ions_qubits = Hubbard model on 36 sites in a computer of 98 ions, arXiv:2511.02125."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__':
    R = {**json.load(open(f'{sys.argv[1]}/nature.json')), 'paper': json.load(open(os.path.join(HERE, 'measured.json')))}
    R['hubbard']['levels'] = R['hubbard']['levels'][::6]; R['memory'] = [[a, float(b), float(c)] for a, b, c in R['memory']]
    R.update(f='0110', ex=[5, 2, 7, 0, 7, 0, 5, 2], levels={'f01': 4.735, 'f12': 4.448}, show={'ways': [[], []]}, perfect={}, circuit={})     # small examples that the drawings of earlier lectures need
    json.dump(json.loads(json.dumps(R), parse_float=lambda s: float('%.5g' % float(s))), open(sys.argv[2], 'w'))
