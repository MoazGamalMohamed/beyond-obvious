"""sim.py L01_SIM.json L02_SIM.json LIMITS.json OUT.json : the numbers and pictures that the boards of problem video 1 take from the two lectures."""
import json, sys
a, b, c = [json.load(open(p)) for p in sys.argv[1:4]]; S = {k: a[k] for k in ('hand',)} | {k: b[k] for k in ('colour', 'wave', 'cone', 'mean', 'seven', 'eight', 'sevens')}
S |= {'moved': c['moved'], 'centred': c['centred'], 'stroke': c['stroke'], 'fair': c['fair']}; json.dump(S, open(sys.argv[4], 'w'))
