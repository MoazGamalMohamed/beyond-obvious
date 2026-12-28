"""pages.py: puts the results of the three simulations into the one file that the pages read. Use: python pages.py RESULTS_FOLDER OUT.json"""
import json, sys
R = {k: json.load(open(f'{sys.argv[1]}/{k}.json')) for k in ('shor', 'order', 'ions')}
R['shor']['p21']['P'] = [round(p, 7) for p in R['shor']['p21']['P']]
R.update(f='0110', ex=[5, 2, 7, 0, 7, 0, 5, 2])                          # two small examples that the drawings of Lectures 13 and 14 need
json.dump(R, open(sys.argv[2], 'w'))
