"""pages.py RESULTS_DIR OUT.json: the numbers that the pages of the film draw: the program's results and the measured points of the experiment.
measured.json, all from L. Egan et al., Nature 598, 281 (2021), arXiv:2009.11482: spam = error of preparation and readout in per cent (one ion, logical qubit);
keep = how long the superposition lasts in milliseconds (one ion, logical qubit after the correction); wrong = how often each of the four helpers is wrong, in per cent."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__':
    R = {'codes': json.load(open(f'{sys.argv[1]}/codes.json')), 'paper': json.load(open(os.path.join(HERE, 'measured.json')))}
    R.update(f='0110', ex=[5, 2, 7, 0, 7, 0, 5, 2], levels={'f01': 4.735, 'f12': 4.448})                   # small examples that the drawings of earlier lectures need
    json.dump(json.loads(json.dumps(R), parse_float=lambda s: float('%.5g' % float(s))), open(sys.argv[2], 'w'))
