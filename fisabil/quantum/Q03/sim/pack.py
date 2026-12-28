"""pack.py neutron.json chips.json FILM_PREFIX OUT.json : one file for the pages of the lecture: the results of both simulations and the three films of the neutron wave (PNG, as text)."""
import base64, json, sys
n, c, prefix, out = sys.argv[1:5]
png = ['data:image/png;base64,' + base64.b64encode(open(f'{prefix}{k}.png', 'rb').read()).decode() for k in range(3)]
json.dump({'neutron': json.load(open(n)), 'chips': json.load(open(c)), 'png': png}, open(out, 'w'))
