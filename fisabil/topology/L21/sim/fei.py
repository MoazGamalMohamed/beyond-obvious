"""fei.py PICTURE OUT.json : points read off the printed Figure 1 (g: two sheets, h: one sheet) of Z. Fei et al., Nature Physics 13, 677 (2017): conductance between two wires on one border against the gate.
For every temperature: the curve (gate, conductance) and its smallest value (mean over the flat part)."""
import json, sys
import numpy as np
from PIL import Image

im = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int); y0, y1 = 800., 292.
C = dict(blue=(0, 0, 255), green=(0, 255, 0), red=(255, 0, 0), cyan=(0, 255, 255), teal=(0, 128, 128), black=(0, 0, 0), magenta=(255, 0, 255), violet=(128, 0, 255), orange=(255, 128, 0))
P = {'two': dict(x0=639.6, a=476, b=805, top=700., T={'red': 300, 'magenta': 200, 'black': 100, 'teal': 70, 'cyan': 40, 'red2': 20, 'green': 10, 'blue': 1.6}),
     'one': dict(x0=1027.2, a=863, b=1192, top=300., T={'red': 300, 'magenta': 200, 'violet': 150, 'orange': 120, 'black': 100, 'teal': 80, 'cyan': 40, 'red2': 20, 'green': 9, 'blue': 1.6})}
A = np.array([*C.values(), (255, 255, 255)]); near = np.abs(im[:, :, None] - A[None, None]).sum(3); which = near.argmin(2); keys = [*C]
out = {}
for name, p in P.items():
    out[name] = {}
    for col, T in p['T'].items():
        d = (which == keys.index(col.rstrip('2'))) & (near.min(2) < 150); V, G = [], []
        for x in range(p['a'], p['b']):
            v = (x - p['x0']) / 44.7; r = np.nonzero(d[294:799, x])[0] + 294
            if abs(v) > 3.5 or not len(r): continue
            g = (y0 - r) / (y0 - y1) * p['top']
            if col == 'red': g = g[g > .45 * p['top'] * (1.1 if name == 'one' else 1)]            # the warm red curve
            if col == 'red2':                                                                         # the cold red curve lies below the warm one
                g = g[(g < (175 if name == 'one' else 355))] if abs(v) < 1.4 else g[:0]
            if col == 'black' and v > .3 and name == 'one': g = g[g > 60]                              # letters and leader lines
            if col in ('black',) and name == 'two' and v > .6: g = g[g > 300]
            if len(g) and np.ptp(g) < .3 * p['top']: V.append(round(float(v), 3)); G.append(round(float(np.median(g)), 2))
        V, G = np.array(V), np.array(G); s = np.convolve(G, np.ones(9) / 9, 'valid') if len(G) > 12 else G; w = (V > -.75) & (V < .1) if name == 'two' else (V > -1.2) & (V < .3); low = float(np.sort(G[w])[:max(3, int(w.sum() * .3))].mean()) if w.any() else float(G.min())
        out[name][str(T)] = dict(V=V.tolist(), G=G.tolist(), low=round(low, 1), flat=round(float(np.mean(G[w])), 1) if w.any() else None)
    print(name, {T: (r['low'], r['flat'], len(r['V'])) for T, r in out[name].items()})
# the lowest point of every curve, read by eye at four times the size (the curves cross each other there): conductance in microsiemens at each temperature in kelvin
out['low'] = {'one': [[300, 180], [200, 135], [150, 71], [120, 37], [100, 20], [80, 14], [40, 11], [20, 14], [9, 14], [1.6, 15]], 'two': [[300, 366], [200, 365], [100, 254], [70, 150], [40, 49], [20, 14], [10, 5], [1.6, 4]]}
print('at 300 K two sheets / one sheet:', round(366 / 180, 2))
json.dump(out, open(sys.argv[2], 'w'))
