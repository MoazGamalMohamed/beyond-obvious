"""curve.py YI.pdf OUT.json : the theory curve of the volume in Fig. 4(b) of Yi et al., Phys. Rev. Research 5, L032016 (2023), CC BY 4.0, read from the vector graphics of the page.
The step line of the whole number in the same picture (0, -1, 1, 0 with steps at delta = -0.8, 0, 0.8) fixes both axes. Output: 121 pairs [delta, volume]. Needs pdftocairo (poppler)."""
import json, re, subprocess, sys
s = subprocess.run(['pdftocairo', '-svg', '-f', '4', '-l', '4', sys.argv[1], '-'], capture_output=True, text=True, check=True).stdout; L = []
for t in re.findall(r'<path[^>]*?/>', s):
    c, d, m = (re.search(p, t) for p in (r'stroke="([^"]+)"', r' d="([^"]+)"', r'transform="matrix\(([^)]+)\)"'))
    if c and m and 'dasharray' in t: a, _, _, b, e, f = map(float, m.group(1).split(',')); L.append((c.group(1), [(a * float(x) + e, b * float(y) + f) for x, y in re.findall(r'[ML] (-?[\d.]+) (-?[\d.]+)', d.group(1))]))
step = next(P for c, P in L if len(P) == 8 and c.startswith('rgb(0%')); vol = next(P for c, P in L if len(P) > 200)
x0, kx = (step[1][0] + step[5][0]) / 2, (step[5][0] - step[1][0]) / 1.6; y0, ky = step[0][1], (step[2][1] - step[4][1]) / 2
V = [((x - x0) / kx, (y0 - y) / ky) for x, y in vol]; out = []
for i in range(121): d = -1.2 + i / 50; j = min(range(len(V) - 1), key=lambda n: abs(V[n][0] - d)); out.append([round(d, 3), round(V[j][1] if i != 60 else max(v for _, v in V), 4)])
json.dump(out, open(sys.argv[2], 'w')); print(len(V), 'points read; volume at 0: %.2f, smallest value between the outer steps: %.3f' % (max(v for _, v in V), min(v for d, v in V if abs(d) < .8)))
