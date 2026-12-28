"""srt.py FULL.json tl.json OUT.srt [TRANSLATION.txt] : captions. A line is cut into pieces of at most 74 letters at commas and full stops; every piece is shown while its words are spoken.
With TRANSLATION.txt (rows ID|text) the same line is shown in the other language: its pieces share the time of the spoken line by their number of letters; the English terms stay as they are."""
import sys, json, re
F = json.load(open(sys.argv[1])); L = json.load(open(sys.argv[2]))['lines']; SYM = {'آر': 'r', 'فاي': 'φ', 'زد': 'z', 'إكس': 'x', 'واي': 'y', 'ألفا': 'α', 'بيتا': 'β', 'ثيتا': 'θ', 'إس': 'S', 'تي': 'T', 'دي': 'd', 'إي': 'e', 'آي': 'i', 'إن.': 'n.'}      # «إن» is the letter n only before a full stop
TR = dict(l.rstrip('\n').split('|', 1) for l in open(sys.argv[4], encoding='utf-8') if '|' in l) if len(sys.argv) > 4 else None
ts = lambda t: '%02d:%02d:%02d,%03d' % (t // 3600, t // 60 % 60, t % 60, round(t % 1 * 1000) % 1000); out = []
def pieces(w, full=74, some=60):
    cut, a = [], 0
    for k in range(len(w)):
        n = len(' '.join(w[a:k + 1])); rest = len(' '.join(w[k + 1:]))
        if k == len(w) - 1 or (w[k][-1] in '.!؟?' and n > 18) or (w[k][-1] in '،:,;' and n > 30 and n + rest > full) or (n > some and rest > 14): cut.append((a, k + 1)); a = k + 1
    return cut
for i, who, tts, show, *_ in F['lines']:
    if TR and str(i) in TR:
        w = TR[str(i)].split(); c = pieces(w, 84, 72); s, e = L[str(i)]['s'], L[str(i)]['e']; n = [len(' '.join(w[a:b])) + 6 for a, b in c]; x = s
        for (a, b), m in zip(c, n): out.append([x, x + (e - s) * m / sum(n), ' '.join(w[a:b])]); x += (e - s) * m / sum(n)
        continue
    if TR and i < 9000: sys.exit(f'no translation for line {i}')
    w, T = show.split(), L[str(i)]['w']
    for a, b in pieces(w):
        t = ' '.join(re.sub(r'^(و?)(\S+?)([،.!؟:]?)$', lambda m: m[1] + SYM[m[2] + m[3]] if m[2] + m[3] in SYM else m[1] + SYM[m[2]] + m[3] if m[2] in SYM else m[0], x) for x in w[a:b]).replace('معرفة الطريق d', 'معرفة الطريق D'); out.append([T[a][0], T[b - 1][1], t])
for k, c in enumerate(out): c[1] = min(max(c[1] + .35, c[0] + 1.1), out[k + 1][0] - .04 if k + 1 < len(out) else 1e9)
open(sys.argv[3], 'w', encoding='utf-8').write('\n'.join(f'{k + 1}\n{ts(a)} --> {ts(b)}\n{t}\n' for k, (a, b, t) in enumerate(out))); print(len(out), 'captions, longest', max(len(c[2]) for c in out), 'fastest', round(max(len(c[2]) / (c[1] - c[0]) for c in out), 1), 'letters a second')
