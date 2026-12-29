"""pages.py RESULTS_DIR OUT.json: the numbers that the pages of the film draw: the program's results and the measured numbers of the experiment.
measured.json, all from S. Krinner et al., Nature 605, 669 (2022), arXiv:2112.03708: life = lifetime of the logical qubit T1,L and mean lifetime of one transmon T1 (half of the 65 microseconds that the paper gives for 2 T1), in microseconds;
round = length of a round in microseconds; wrong = logical error in one round, in per cent (states of Z_L and of X_L); gate = error of a gate between two qubits, in per cent."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__':
    R = {**json.load(open(f'{sys.argv[1]}/surface.json')), 'paper': json.load(open(os.path.join(HERE, 'measured.json')))}
    R.update(f='0110', ex=[5, 2, 7, 0, 7, 0, 5, 2], levels={'f01': 4.735, 'f12': 4.448})                   # small examples that the drawings of earlier lectures need
    json.dump(json.loads(json.dumps(R), parse_float=lambda s: float('%.5g' % float(s))), open(sys.argv[2], 'w'))
