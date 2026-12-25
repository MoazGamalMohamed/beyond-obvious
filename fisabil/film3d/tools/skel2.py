"""Does the chosen take say the whole line and nothing else?  python3 skel.py N [i,j,..] [take]
Free listening with both listeners, then the distance between the written and the heard consonants (vowels are ear.py's work).
Prints every line whose better listener is still far away, worst first. ear.py only compares vowels inside words it could match: a short
line that came out as babble passes there."""
import json
import re
import sys
sys.path.insert(0, '/tmp/wt/l6/fisabil/howpuzzle')
import ear
N = sys.argv[1]
W = f'/tmp/film/F{N}W'
b, L = json.load(open(W + '/best.json')), json.load(open(W + '/lines.json'))
ids = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else range(len(L))
F = {'S': 's', 'D': 'd', 'T': 't', 'H': 'h', 'Z': 'z', 'q': 'k', '*': 'z', '^': 's', 'x': 'h', 'g': 'g', 'E': '', '<': '', "'": ''}


def sk(p):
    o = []
    for x in (p.split() if isinstance(p, str) else p):
        x = str(x)
        if re.fullmatch('[aiuAIU]+', x):
            continue
        c = ''.join(F.get(k, k) for k in x[:1])
        if c and not (o and o[-1] == c):
            o.append(c)
    return o


def dist(a, c):
    d = list(range(len(c) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(c, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return d[-1]


def flat(g):
    r = []
    for x in g:
        if isinstance(x, (list, tuple)):
            r += flat(x)
        else:
            r.append(x)
    return r


import torch
torch.set_num_threads(2)
for i in ids:
    p = f'{W}/t_0/line_{i:02d}.wav'
    h = ear.hear2(p)
    g = ear.g2p_line(L[i][1])
    e = sk([q for x in g for q in (x[1] if isinstance(x, (list, tuple)) and len(x) > 1 and not isinstance(x[1], str) else flat([x]))])
    c = sk(h)
    print('%d %.2f %s %s | %s | %s' % (i, dist(e, c) / max(3, len(e)), L[i][0], L[i][1], ''.join(e), ' '.join(map(str, h))), flush=True)
print('DONE')
