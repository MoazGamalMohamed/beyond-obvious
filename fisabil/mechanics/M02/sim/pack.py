"""pack.py SLIDE.json LIGHT.json LIGHT2.json LOWEST.json OUT.json : the numbers of the simulations in one file for the pages of the film."""
import json, sys

s, a, b, o = (json.load(open(p)) for p in sys.argv[1:5]); a['runs'] = b['runs'] + a['runs']
json.dump({'slide': s, 'light': a, 'lowest': o}, open(sys.argv[5], 'w'), separators=(',', ':')); print('ok')
