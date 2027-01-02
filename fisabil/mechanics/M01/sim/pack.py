"""pack.py ACTION.json NEUTRON.json RAMPS.json OUT.json : the numbers of the three simulations in one file for the pages of the film."""
import json, sys

a, n, r = (json.load(open(p)) for p in sys.argv[1:4])
json.dump({'action': a, 'neutron': n, 'ramps': r}, open(sys.argv[4], 'w'), separators=(',', ':')); print('ok')
