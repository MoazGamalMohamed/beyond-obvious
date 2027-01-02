"""pack.py ACTION.json NEUTRON.json OUT.json : the numbers of both simulations in one file for the pages of the film."""
import json, sys

a, n = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
json.dump({'action': a, 'neutron': n}, open(sys.argv[3], 'w'), separators=(',', ':')); print('ok')
