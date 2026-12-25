"""rest.py LNN/script.txt tl.json ENDS.log [ENDS.log ...] [SECONDS] : more time to read a page before it leaves.
ENDS.log is what ends.js printed with the real clock. The pause after the last spoken line of a hurried page grows until its last writing stands for SECONDS (1.3); a writing that was not even finished gets SECONDS + .3.
Afterwards: script.py, tl.py, b.sh, and ends.js once more."""
import json, re, sys
S, T, *logs = sys.argv[1:]; need = float(logs.pop()) if re.fullmatch(r'[\d.]+', logs[-1]) else 1.3; L = sorted((v['s'], i) for i, v in json.load(open(T))['lines'].items()); more = {}
for f in logs:
    for m in re.finditer(r'^(\S+)\s+([\d.]+)\s+(?:written to [\d.]+|([\d.]+) s to read)', open(f, encoding='utf-8').read(), re.M):
        i = [n for s, n in L if s < float(m[2]) - .3][-1]; more[i] = max(more.get(i, 0), need - float(m[3]) if m[3] else need + .3)
R = open(S, encoding='utf-8').read().split('\n')
for k, r in enumerate(R):
    p = r.split('|', 2)
    i = p[0].lstrip('0')
    if len(p) == 3 and i in more: g = float(p[1]) + more.pop(i); R[k] = '%s|%.1f|%s' % (p[0], g, p[2])
open(S, 'w', encoding='utf-8').write('\n'.join(R)); print('lines not found:', list(more))
