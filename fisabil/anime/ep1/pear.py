"""pear.py : gop2.py or leak.py in several processes at the same time, same numbers and same output as one process.
    [NP=3 PTH=1] python pear.py gop2.py|leak.py OUT.json file.wav:LINE [...]"""
import json, os, subprocess, sys, tempfile
prog, out, A = sys.argv[1], sys.argv[2], sys.argv[3:]; old = json.load(open(out)) if prog == 'gop2.py' and os.path.exists(out) else {}
todo = [a for a in A if a not in old]; P = max(1, min(int(os.environ.get('NP', '3')), max(1, len(todo) // 8))); env = dict(os.environ)
if P > 1: env['TH'] = os.environ.get('PTH', '1')
with tempfile.TemporaryDirectory() as d:
    sh = [todo[k::P] for k in range(P)]
    pr = [subprocess.Popen([sys.executable, prog, f'{d}/{k}.json', *s], env=env, stdout=open(f'{d}/{k}.txt', 'w')) for k, s in enumerate(sh)]
    rc = [p.wait() for p in pr]
    if any(rc): sys.exit(f'pear.py: a part of {prog} failed {rc}')
    R = {}; T = [open(f'{d}/{k}.txt').read().split('\n') for k in range(P)]
    for k in range(P): R.update(json.load(open(f'{d}/{k}.json'))) if os.path.exists(f'{d}/{k}.json') else None
assert len(R) == len(set(todo)) or prog != 'gop2.py', (len(R), len(todo))
new = {**old, **R}; key = [a if a in new else a.rsplit(':', 1)[0] for a in A]; res = dict(old)
for a in key:
    if a in new: res[a] = new[a]
for a in new: res.setdefault(a, new[a])
json.dump(res, open(out + '.part', 'w'), ensure_ascii=False); os.replace(out + '.part', out)
if prog == 'gop2.py':
    body = [t[:t.index('== dec')] if '== dec' in t else t for t in T]; dec = [t[t.index('== dec') + 1:] if '== dec' in t else [] for t in T]; pos = {a: n for n, a in enumerate(A)}
    for l in sorted((l for b in body for l in b if l.strip()), key=lambda l: pos.get(l.split(' ')[0], 1e9)): print(l)
    print('== dec'); w = {a.rsplit(':', 1)[0]: n for n, a in enumerate(A)}
    for l in sorted((l for b in dec for l in b if l.strip()), key=lambda l: (l[0], w.get(l.split(' ')[1], 1e9))): print(l)
else:
    for t in T: print('\n'.join(l for l in t if l.strip()))
