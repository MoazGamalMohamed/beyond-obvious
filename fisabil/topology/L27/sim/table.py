"""table.py OUT.json PART.json [PART.json ...] : reads the pieces found by masses.py, writes them as the periodic table and compares it with the printed one."""
import json
import os
import sys
from classes import CLASSES, REAL

R = {}
for f in sys.argv[2:]:
    R.update(json.load(open(f)))
D = 1 + max(int(k.split(',')[1]) for k in R); T = {}
for cl in CLASSES:
    row = []
    for d in range(D):
        r = R[f'{cl},{d}']; p = r['pieces']
        parent = 'AIII' if CLASSES[cl][2] else 'A'; big = r['size'] // R[f'{parent},{d}']['size'] if R[f'{parent},{d}']['pieces'] == [2, 3, 4] else 1
        row.append({(2, 3, 4): 'Z' if big == 1 else f'{big}Z', (2, 2, 2): 'Z2', (1, 1, 1): '0'}.get(tuple(p), str(p)))
    T[cl] = row; print(f'{cl:5s}', ' '.join(f'{x:>3s}' for x in row), '   masses of one copy', [R[f'{cl},{d}']['masses'] for d in range(D)])
P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'printed.json'))); same = sum(T[c][d] == P[c][d] for c in CLASSES for d in range(D)); print('boxes that agree with the printed table:', same, 'of', 10 * D)
diag = all(T[REAL[s]][d] == T[REAL[(s + 1) % 8]][d + 1] for s in range(8) for d in range(D - 1)) and all(T[a][d] == T[b][d + 1] for a, b in (('A', 'AIII'), ('AIII', 'A')) for d in range(D - 1))
mass = all(R[f'{REAL[s]},{d}']['masses'] == R[f'{REAL[(s + 1) % 8]},{d + 1}']['masses'] for s in range(8) for d in range(D - 1))
print('one step down and one step to the right changes nothing:', diag, '; also for the number of masses:', mass)
json.dump(dict(table=T, masses={c: [R[f'{c},{d}']['masses'] for d in range(D)] for c in CLASSES}, size={c: [R[f'{c},{d}']['size'] for d in range(D)] for c in CLASSES}, agree=same, boxes=10 * D, diagonal=diag), open(sys.argv[1], 'w'))
