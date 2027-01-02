"""sndcheck.py XNN... : are all the times in sound.json readable, and do their lines exist?"""
import json, re, sys, os
for x in sys.argv[1:]:
    Q = json.load(open(f'{x}/sound.json')); ids = {l.split('|')[0] for l in open(f'{x}/script.txt', encoding='utf8') if re.match(r'\d+\|', l)}; bad = []
    for t in [m[1] for m in Q['music']] + [m[2] for m in Q['music']] + [b[0] for b in Q['bells']] + [c[0] for c in Q.get('clips', [])]:
        m = re.match(r'^(\w+)(?::(e|w\d+|\.\d+|[01]))?([+-][\d.]+)?$', t)
        if not m or (m[1] not in ('0', 'end') and m[1] not in ids): bad.append(t)
    print(x, 'OK' if not bad else bad)
