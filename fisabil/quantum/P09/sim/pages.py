"""pages.py CHECK.json MEASURED.json OUT.json: the numbers that the pages of the film read (results of check.py, and the measured readings of Lecture 25; those of Lecture 23 are only asked for by older drawings)."""
import json, sys
R = json.load(open(sys.argv[1])); R['paper'] = {**json.load(open('Q23/sim/measured.json')), **json.load(open(sys.argv[2]))}; R['pairmap'] = R['pairs'].pop('map'); R['f'] = '01' * 8; R['ex'] = []; R['levels'] = {}      # the last three are asked for by drawings of older lectures that this film does not show
json.dump(json.loads(json.dumps(R), parse_float=lambda s: float('%.6g' % float(s))), open(sys.argv[3], 'w'))
