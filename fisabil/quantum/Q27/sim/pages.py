"""pages.py RESULTS_DIR OUT.json: the numbers that the pages of the film draw: the program's results and the measured numbers of the experiments.
measured.json: old = error of the logical qubit in one round, in per cent, distance 3 and 5: Google Quantum AI, Nature 614, 676 (2023), arXiv:2207.06431.
All the others from Google Quantum AI, Nature 638, 920 (2025), arXiv:2408.13687: new = the same error on Willow, distance 3, 5, 7 (neural-network decoder); lambda = suppression factor;
life = lifetime of the logical qubit, of the best transmon on the chip and the median of the transmons, in microseconds; t1 = mean T1 of the transmons on the older chip (20) and on Willow (68), in microseconds;
round = length of a round in microseconds; wait = mean delay of the real-time decoder at distance 5, in microseconds; rep = the repetition code: largest distance, suppression factor, error floor; chips = number of transmons."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__':
    R = {**json.load(open(f'{sys.argv[1]}/threshold.json')), 'paper': json.load(open(os.path.join(HERE, 'measured.json')))}
    R.update(f='0110', ex=[5, 2, 7, 0, 7, 0, 5, 2], levels={'f01': 4.735, 'f12': 4.448})                   # small examples that the drawings of earlier lectures need
    json.dump(json.loads(json.dumps(R), parse_float=lambda s: float('%.5g' % float(s))), open(sys.argv[2], 'w'))
