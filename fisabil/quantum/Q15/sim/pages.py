"""pages.py SIM_DIR OUT.json : the numbers of qft.json and ions.json that the pages of the film draw"""
import json, sys
q = json.load(open(sys.argv[1] + '/qft.json')); i = json.load(open(sys.argv[1] + '/ions.json')); E = {f"{e['n']}_{e['r']}": e['P'] for e in q['examples']}
near = q['near']; json.dump({'f': '0110', 'ex': [5, 2, 7, 0, 7, 0, 5, 2], 'P': E, 'near': near, 'cut': q['cut'], 'circuit': q['circuit'], 'ions': i['results']}, open(sys.argv[2], 'w'))
