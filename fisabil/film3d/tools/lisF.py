"""Does the chosen take say the whole line and nothing else?  python3 skel.py N [i,j,..] [take]
Free listening with both listeners, then the distance between the written and the heard consonants (vowels are ear.py's work).
Prints every line whose better listener is still far away, worst first. ear.py only compares vowels inside words it could match: a short
line that came out as babble passes there."""
import json
import re
import sys
sys.path.insert(0, '/tmp/wt/l6/fisabil/howpuzzle')
import ear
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
import glob, soundfile as sf
torch.set_num_threads(2)
LET, K, M = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
import os; os.makedirs('/tmp/lis', exist_ok=True)
n = -1
for D in sorted(glob.glob(f'/tmp/film/{LET}[0-9][0-9]/final/')):
    T = json.load(open(D + 'timeline.json'))['lines']; v, sr = sf.read(D + 'vo.wav')
    if v.ndim > 1: v = v.mean(1)
    for j, l in enumerate(T):
        n += 1
        if n % M != K or 'tts' not in l: continue
        a = max(l['t0'] - .15, (T[j - 1]['t1'] if j else 0) + .02); z = T[j + 1]['t0'] - .02 if j + 1 < len(T) else len(v) / sr
        p = f'/tmp/lis/{LET}{K}.wav'; sf.write(p, v[int(a * sr):int(min(z, l['t1'] + 1.5) * sr)], sr)
        h = ear.hear2(p); g = ear.g2p_line(l['tts'])
        e = sk([q for x in g for q in (x[1] if isinstance(x, (list, tuple)) and len(x) > 1 and not isinstance(x[1], str) else flat([x]))]); c = sk(h)
        print('%.2f %s %d %s %s | %s | %s' % (dist(e, c) / max(3, len(e)), D[10:14].strip('/'), l['i'], l['who'], l['tts'], ''.join(e), ' '.join(map(str, h))), flush=True)
print('DONE')
