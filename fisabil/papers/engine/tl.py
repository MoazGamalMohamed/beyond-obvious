"""tl.py full.json OUT.json [lines.json]: the clock of the lecture. Without lines.json (measured word times) it invents them (1.65 words a second), so pictures can be made before the voice.
OUT: {lines: {id: {s, e, w: [[start, end]...]}}, sections, dur}. HEAD = seconds before the first word."""
import sys, json, re
J = json.load(open(sys.argv[1])); real = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
HEAD = float(__import__("os").environ.get("HEAD", 2.2)); t, out = HEAD, {}
for i, who, tts, show, *_ in J['lines']:
    r = real.get(str(i)); W = show.split()
    if r: ws, d = r['w'], r['d']
    else:
        n = [max(2, len(re.sub(r'[^\u0621-\u064aA-Za-z]', '', w))) + (4 if w[-1] in '،.!؟:' else 0) for w in W]; d = len(W) / 1.65 + .3; k = d / sum(n); ws, x = [], 0
        for a in n: ws.append([x, x + a * k]); x += a * k
    out[str(i)] = {'s': round(t, 3), 'e': round(t + d, 3), 'w': [[round(t + a, 3), round(t + b, 3)] for a, b in ws]}; t += d + J['gaps'][str(i)]
json.dump({'lines': out, 'sections': J['sections'], 'dur': round(t + 2.5, 3)}, open(sys.argv[2], 'w')); print('length %d:%02d' % divmod(t + 2.5, 60))
