"""record.py JOB.json SHARD OUT : one of several free computers of GitHub records its share of the lines of a lecture, listens to them and marks them.
JOB.json = {"lecture": "L01", "takes": 8, "keep": 3, "shards": 12, "n": 12, "first": 0, "ids": [..] (optional), "half": true, "stop": 190 (optional)}
A share is every SHARDS-th line. OUT gets the best KEEP takes of every line (ID_k.flac) and marks.json: the same files as the graphics card brings (kaggle/kernel.py).
   python record.py merge IN OUT        puts the shares together in one folder"""
import glob, json, os, re, shutil, subprocess, sys, time

V = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); E = os.path.dirname(V); TOP = os.path.dirname(E); PY = sys.executable; T0 = time.time()


def say(*a): print(f'[{(time.time() - T0) / 60:5.1f} min]', *a, flush=True)


def sh(c, env=None): say('$', c[:200]); return subprocess.call(c, shell=True, env={**os.environ, **(env or {})})


def rank(r): return (r['words'] or 0) + 25 * max(0, .84 - r.get('line', 0)) + 20 * max(0, .62 - r.get('low', 0)) + .25 * max(0, (r.get('tone') or -60) + 40)


def report(M):
    b = [v[0] for v in M.values()]; a = [r for r in b if r['words'] is not None]
    say(len(M), 'lines; best takes: words mark above 2:', sum(r['words'] > 2 for r in a), '| narrator below .84:', sum(r.get('line', 1) < .84 for r in a), '| weakest window below .62:', sum(r.get('low', 1) < .62 for r in a), '| tone above -40:', sum((r.get('tone') or -60) > -40 for r in b))


if sys.argv[1] == 'merge':
    src, out = sys.argv[2:4]; os.makedirs(out, exist_ok=True); M = {}
    for d in sorted(glob.glob(src + '/*/marks.json')): M.update(json.load(open(d))); [shutil.copy(f, out) for f in glob.glob(os.path.dirname(d) + '/*.flac')]
    json.dump(dict(sorted(M.items(), key=lambda x: int(x[0]))), open(out + '/marks.json', 'w'), ensure_ascii=False); report(M); sys.exit()

import soundfile as sf
J = json.load(open(sys.argv[1])); k, OUT = int(sys.argv[2]), os.path.abspath(sys.argv[3]); W = os.environ.get('RUNNER_TEMP', '/tmp') + '/w'; T, H = W + '/takes', W + '/heard'
for d in (T, H, OUT): os.makedirs(d, exist_ok=True)
sh(f'{PY} {E}/script.py {TOP}/{J["lecture"]}/script.txt {W}/all.json'); L = [l for l in json.load(open(f'{W}/all.json'))['lines'] if not J.get('ids') or l[0] in J['ids']][k::J['shards']]
json.dump({'lines': L}, open(f'{W}/full.json', 'w'), ensure_ascii=False); say(len(L), 'lines,', J['takes'], 'takes each')
sf.write(f'{W}/N_ref.wav', *sf.read(f'{V}/narrator.flac')); shutil.copy(f'{V}/narrator.txt', f'{W}/N_ref.txt')
BF16 = 'avx512_bf16' in open('/proc/cpuinfo').read(); HALF = '1' if J.get('half') and BF16 else ''; say('numbers of 16 bits' if HALF else 'numbers of 32 bits (this processor has no avx512_bf16: 16 bits would be 4-5 times slower)')
K = ','.join(str(J.get('first', 0) + i) for i in range(J['takes'])); need = len(L) * J['takes']; env = dict(VREF=W, NOTE='', MODE='ref', DEV='cpu', TH='4', N=str(J.get('n', 12)), HALF=HALF, STOP=str(60 * J.get('stop', 1e6)))      # stop: minutes; a slow computer then keeps fewer takes of every line and still finishes in time
for again in range(3):                                                    # a second start picks up what a crash left out
    sh(f'{PY} {V}/say.py {W}/full.json {T} {K} > {W}/say.log 2>&1', env); print(open(f'{W}/say.log', errors='replace').read()[-700:]); have = len(glob.glob(T + '/*_*.wav')); say('recorded', have, 'of', need)
    if have >= need or time.time() - T0 > 60 * J.get('stop', 1e6): break
F = sorted(glob.glob(T + '/*_*.wav')); TXT = {l[0]: l[2] for l in L}; idof = lambda f: int(os.path.basename(f).split('_')[0]); AR = [f for f in F if re.search('[\u0621-\u064a]', TXT[idof(f)])]
open(f'{W}/list', 'w').write(' '.join(f'{f}:{idof(f)}' for f in AR)); ev = dict(LINES=f'{W}/full.json', TH='4', HOWPUZZLE=V, PYTHONPATH=V, EMC=f'{W}/emc')
sh(f'xargs -s 1500000 -a {W}/list -n 100000 {PY} {V}/gop2.py {H}/gop.json > {H}/gop.log 2>&1', ev); say('heard once'); sh(f'xargs -s 1500000 -a {W}/list -n 100000 {PY} {V}/leak.py {H}/leak.json > {H}/leak.log 2>&1', ev); say('heard twice')
sh(f'{PY} {V}/pick.py {T} {W}/full.json {H}/leak.json {H}/gop.json {H}/gop.log {H}/best.json {H}/all.json | tail -3')
sh(f'cd {V} && SPK={W}/spk.onnx NARRATOR={V}/narrator.npy JOBS=4 {PY} {V}/kaggle/voice_marks.py {W}/voice.json {T}')
MK, VO = json.load(open(f'{H}/all.json')), json.load(open(f'{W}/voice.json')); rows, M = {}, {}
for f in F: t = os.path.basename(f)[:-4]; m = MK.get(t); rows.setdefault(idof(f), []).append(dict(take=t.split('_')[1], words=m[0] if m else None, why=m[1] if m else [], **VO.get(t, {})))
for i, R in sorted(rows.items()):
    R.sort(key=rank); M[i] = [dict(r, rank=round(rank(r), 2)) for r in R]
    for r in R[:J.get('keep', 3)]: y, s = sf.read(f'{T}/{i:03d}_{r["take"]}.wav'); sf.write(f'{OUT}/{i:03d}_{r["take"]}.flac', y, s, subtype='PCM_16')
json.dump(M, open(f'{OUT}/marks.json', 'w'), ensure_ascii=False); report(M)
