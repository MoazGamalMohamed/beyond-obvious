"""pages.py RESULTS_DIR OUT.json: the numbers that the pages of the film draw: the programs' results and the measured points of the two papers."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__':
    R = {k: json.load(open(f'{sys.argv[1]}/{k}.json')) for k in ('one', 'two', 'replay')}; R['paper'] = json.load(open(os.path.join(HERE, 'measured.json')))
    for k, v in R['one']['bench'].items():
        if k != 'm': v['some'] = [s[:6] for s in v['some']]
    R.update(f='0110', ex=[5, 2, 7, 0, 7, 0, 5, 2], levels={'f01': 4.735, 'f12': 4.448})                   # small examples that the drawings of earlier lectures need
    json.dump(json.loads(json.dumps(R), parse_float=lambda s: float('%.5g' % float(s))), open(sys.argv[2], 'w'))
