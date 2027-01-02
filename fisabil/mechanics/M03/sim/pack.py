"""pack.py DOUBLE.json LIFT.json OUT.json : the numbers of the simulations in one file for the pages of the film."""
import json, sys
json.dump({k: json.load(open(p)) for k, p in zip(('dbl', 'lift'), sys.argv[1:3])}, open(sys.argv[3], 'w'), separators=(',', ':')); print('ok')
