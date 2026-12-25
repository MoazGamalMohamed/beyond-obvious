"""srt.py FULL.json tl.json OUT.srt : captions. A line is cut into pieces of at most 74 letters at commas and full stops; every piece is shown while its words are spoken."""
import sys, json, re
F = json.load(open(sys.argv[1])); L = json.load(open(sys.argv[2]))['lines']; SYM = {'آر': 'r', 'فاي': 'φ', 'زد': 'z', 'إكس': 'x', 'واي': 'y', 'ألفا': 'α', 'إس': 's'}
ts = lambda t: '%02d:%02d:%02d,%03d' % (t // 3600, t // 60 % 60, t % 60, round(t % 1 * 1000) % 1000); out = []
for i, who, tts, show, *_ in F['lines']:
    w, T = show.split(), L[str(i)]['w']; cut, a = [], 0
    for k in range(len(w)):
        n = len(' '.join(w[a:k + 1])); rest = len(' '.join(w[k + 1:]))
        if k == len(w) - 1 or (w[k][-1] in '.!؟?' and n > 18) or (w[k][-1] in '،:,;' and n > 30 and n + rest > 74) or (n > 60 and rest > 14): cut.append((a, k + 1)); a = k + 1
    for a, b in cut:
        t = ' '.join(re.sub(r'^(و?)(\S+?)([،.!؟:]?)$', lambda m: m[1] + SYM[m[2]] + m[3] if m[2] in SYM else m[0], x) for x in w[a:b]); out.append([T[a][0], T[b - 1][1], t])
for k, c in enumerate(out): c[1] = min(max(c[1] + .35, c[0] + 1.1), out[k + 1][0] - .04 if k + 1 < len(out) else 1e9)
open(sys.argv[3], 'w', encoding='utf-8').write('\n'.join(f'{k + 1}\n{ts(a)} --> {ts(b)}\n{t}\n' for k, (a, b, t) in enumerate(out))); print(len(out), 'captions, longest', max(len(c[2]) for c in out))
