"""pack.py HOOP.json OUT.json : the numbers of the simulation in one file for the pages of the film."""
import json, sys
json.dump({'hoop': json.load(open(sys.argv[1]))}, open(sys.argv[2], 'w'), separators=(',', ':')); print('ok')
