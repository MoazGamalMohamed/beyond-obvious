"""pages.py: puts the results of the simulations into the one file that the pages read. Use: python pages.py RESULTS_FOLDER OUT.json"""
import json, sys, os
R = {k: json.load(open(f'{sys.argv[1]}/{k}.json')) for k in ('levels', 'drive', 'couple')}
R['paper'] = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'paper1985.json')))   # points of Fig. 2(a) of the paper of 1985, read from the printed figure: current (uA), relative change of the escape rate (one fainter speck far above its neighbours, at 30.411, is print dust and left out)
R.update(f='0110', ex=[5, 2, 7, 0, 7, 0, 5, 2])                          # two small examples that the drawings of Lectures 13 and 14 need
json.dump(R, open(sys.argv[2], 'w'))
