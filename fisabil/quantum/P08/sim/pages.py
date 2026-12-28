"""pages.py CHECK.json MEASURED.json REPLAY.json OUT.json: the numbers that the pages of the film read (results of check.py, and the two measured experiments of Lecture 23)."""
import json, sys
R = json.load(open(sys.argv[1])); R['paper'] = json.load(open(sys.argv[2])); R['replay'] = json.load(open(sys.argv[3])); R['replay'].pop('runs', None); R['f'] = '01' * 8; R['ex'] = []; R['levels'] = {}      # the last three are asked for by drawings of older lectures that this film does not show
json.dump(json.loads(json.dumps(R), parse_float=lambda s: float('%.6g' % float(s))), open(sys.argv[4], 'w'))
