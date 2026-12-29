"""pages.py RESULTS_DIR OUT.json: the numbers that the pages of the film draw: the programs' results and the measured points of the papers.
measured.json: kelly = lost information in per cent after eight rounds for one qubit, a row of five and a row of nine (Nature 519, 66 (2015): 2.3 % for nine, and the ratios 8.5 and 2.7 to the single qubit);
google21 = [number of qubits, error of one round] (Nature 595, 383 (2021), abstract)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__':
    R = {k: json.load(open(f'{sys.argv[1]}/{k}.json')) for k in ('code', 'rounds')}; R['paper'] = json.load(open(os.path.join(HERE, 'measured.json')))
    R.update(f='0110', ex=[5, 2, 7, 0, 7, 0, 5, 2], levels={'f01': 4.735, 'f12': 4.448})                   # small examples that the drawings of earlier lectures need
    json.dump(json.loads(json.dumps(R), parse_float=lambda s: float('%.5g' % float(s))), open(sys.argv[2], 'w'))
