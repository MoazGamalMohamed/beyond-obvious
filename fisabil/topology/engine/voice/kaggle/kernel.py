"""kernel.py : runs on a free Kaggle GPU session (2 x T4), or on ordinary processors (GitHub, topology_voice_cpu.yml: every machine takes a share of the lines). It records the lines
of the lectures named in JOB with say.py, lets the two listeners and the tests for the background tone and for the narrator hear every take, and keeps the best takes of every line.
Started by job.py on Kaggle; elsewhere JOB, SHARD ("2/10"), WORK (scratch folder) and OUTDIR come from the environment and the programs are already installed.

Output: LNN.tar with ID_k.flac (the best KEEP takes of every line) and marks.json (all marks of all takes), and log.txt."""
import glob, json, os, re, subprocess, sys, time

HOME = 'SHARD' in os.environ; JOB = json.loads(os.environ['JOB'] if HOME else r'''__JOB__''')
W, OUT, T0 = os.environ.get('WORK', '/tmp/w'), os.environ.get('OUTDIR', '/kaggle/working'), time.time(); os.makedirs(W, exist_ok=True); os.makedirs(OUT, exist_ok=True)
E = os.path.abspath(__file__).split('/engine/')[0] if HOME else f'{W}/r/fisabil/topology'; V = f'{E}/engine/voice'; PY = sys.executable


def say(*a):
    s = f'[{(time.time() - T0) / 60:5.1f} min] ' + ' '.join(str(x) for x in a); print(s, flush=True); open(OUT + '/log.txt', 'a').write(s + '\n')


def sh(c, env=None, log=None):
    say('$', c[:400]); return subprocess.call(c, shell=True, env={**os.environ, **(env or {})}, stdout=open(log, 'a') if log else None, stderr=subprocess.STDOUT)


def together(jobs):
    """[(command, environment, log)] run side by side; the return codes"""
    P = [subprocess.Popen(c, shell=True, env={**os.environ, **e}, stdout=open(l, 'a'), stderr=subprocess.STDOUT) for c, e, l in jobs]; return [p.wait() for p in P]


def tail(f, n=6): return ' / '.join(open(f, errors='replace').read().replace('\r', '\n').strip().split('\n')[-n:])[-700:] if os.path.exists(f) else '-'


if not HOME: sh('nvidia-smi -L; df -h /tmp /kaggle/working | tail -2; nproc; free -g | head -2; python --version; pip list 2>/dev/null | grep -iE "^(torch|torchaudio|transformers|numpy|librosa|onnxruntime|soundfile) "')
if not HOME: sh(f'git clone -q --depth 1 --filter=blob:none --sparse -b {JOB["branch"]} https://github.com/{JOB["repo"]}.git {W}/r && cd {W}/r && git sparse-checkout set fisabil/topology/engine ' + ' '.join(f'fisabil/topology/{l}' for l in JOB['lectures']))
if not HOME: sh('pip install -q --no-deps voxcpm==2.0.3 && pip install -q einops addict simplejson sortedcontainers argbind inflect wetext==0.2.1 modelscope onnxruntime librosa soundfile')
if sh(f'cd /tmp && {PY} -c "import voxcpm; from voxcpm import VoxCPM; print(\'voice model program ready\')"'): sh('pip install -q voxcpm==2.0.3')
sh(f'cd /tmp && {PY} -c "from huggingface_hub import snapshot_download as s, hf_hub_download as h; s(\'openbmb/VoxCPM2\'); s(\'MostafaMaroof/w2v-bert-2.0-arabic-phoneme-asr\'); s(\'MostafaMaroof/wav2vec2-arabic-phoneme-asr\'); import shutil; shutil.copy(h(\'Wespeaker/wespeaker-voxceleb-resnet34-LM\', \'voxceleb_resnet34_LM.onnx\'), \'{W}/spk.onnx\')"')

# one table for all lectures: line id = lecture * 100000 + its own id
num = lambda l: int(l[1:]) + 500 * (l[0] == 'P')                     # L01 -> 1, the problem session P01 -> 501
BEGIN = time.time()
ALL = {'lines': []}; only = JOB.get('ids', {})
for l in JOB['lectures']:
    sh(f'{PY} {E}/engine/script.py {E}/{l}/script.txt {W}/{l}.json'); n = num(l)
    for i, who, tts, show, note in json.load(open(f'{W}/{l}.json'))['lines']:
        if l not in only or i in only[l]: ALL['lines'].append([n * 100000 + i, who, tts, show, note])
if HOME: k, n = (int(x) for x in os.environ['SHARD'].split('/')); ALL['lines'] = ALL['lines'][k::n]
if JOB.get('share'): k, n = (int(x) for x in JOB['share'].split('/')); ALL['lines'] = ALL['lines'][k::n]               # a session without a graphics card takes its part of the lines
json.dump(ALL, open(f'{W}/all.json', 'w'), ensure_ascii=False); T = f'{W}/takes'; os.makedirs(T, exist_ok=True); say(len(ALL['lines']), 'lines,', JOB['takes'], 'takes each')
import torch, soundfile as sf, numpy as np
CARD = torch.cuda.device_count() > 0; DEV = 'cuda:0' if CARD else 'cpu'; G = max(1, torch.cuda.device_count()); say('graphics cards:', [torch.cuda.get_device_name(g) for g in range(torch.cuda.device_count())])
K = [str(JOB.get('first', 0) + k) for k in range(JOB['takes'])]
sf.write(f'{W}/N_ref.wav', *sf.read(f'{V}/narrator.flac')); open(f'{W}/N_ref.txt', 'w').write(open(f'{V}/narrator.txt').read())
base = dict(VREF=W, NOTE=JOB.get('note', ''), MODE=JOB.get('mode', 'ref'), DEV=DEV, TH='2' if CARD else str(os.cpu_count() or 4), N=str(JOB.get('n', 16) if CARD else 8))
for again in range(3):                                                    # a second and third start pick up what a crash or a full memory left out
    rc = together([(f'timeout {int(max(60, 9 * 3600 - time.time() + BEGIN))} {PY} {V}/say.py {W}/all.json {T} {",".join(K[g::G])}', dict(base, CUDA_VISIBLE_DEVICES=str(g)), f'{OUT}/say{g}.log') for g in range(G) if K[g::G]])
    have = len(glob.glob(f'{T}/*_*.wav')); say('recorded', have, 'of', len(ALL['lines']) * len(K), rc, '|', tail(f'{OUT}/say0.log', 2))
    if have >= len(ALL['lines']) * len(K) or time.time() - BEGIN > 8.5 * 3600: break
    base['N'] = str(max(4, int(base['N']) * 2 // 3))

os.makedirs(f'{W}/raw', exist_ok=True)                                    # every take is saved before the listening: a session that ends too early loses only the tests
for f in glob.glob(f'{T}/*_*.wav'): sf.write(f'{W}/raw/{os.path.basename(f)[:-4]}.flac', *sf.read(f))
sh(f'cd {W} && tar cf {OUT}/raw.tar raw')

F = sorted(glob.glob(f'{T}/*_*.wav')); TXT = {l[0]: l[2] for l in ALL['lines']}; idof = lambda f: int(os.path.basename(f).split('_')[0]); AR = [f for f in F if re.search('[\u0621-\u064a]', TXT[idof(f)])]
P = min(4, os.cpu_count() or 4) if CARD else 2; H = f'{W}/heard'; os.makedirs(H, exist_ok=True); ev = lambda k: dict(LINES=f'{W}/all.json', TH='1' if CARD else '2', HOWPUZZLE=V, PYTHONPATH=V, EARDEV=DEV, CUDA_VISIBLE_DEVICES=str(k % G), EMC=f'{W}/emc{k}')
for k in range(P): open(f'{W}/list{k}', 'w').write(' '.join(f'{f}:{idof(f)}' for f in AR[k::P]))
say('the two listeners:', together([(f'xargs -s 1500000 -a {W}/list{k} -n 100000 {PY} {V}/gop2.py {H}/gop_{k}.json > {H}/gop_{k}.log 2>&1; xargs -s 1500000 -a {W}/list{k} -n 100000 {PY} {V}/leak.py {H}/leak_{k}.json', ev(k), f'{OUT}/ear{k}.log') for k in range(P)]), tail(f'{OUT}/ear0.log', 2))
c = ','; sh(f'{PY} {V}/pick.py {T} {W}/all.json ' + ' '.join(c.join(f'{H}/{a}_{k}.{x}' for k in range(P)) for a, x in (('leak', 'json'), ('gop', 'json'), ('gop', 'log'))) + f' {H}/best.json {H}/all.json', log=f'{OUT}/pick.log')
sh(f'cd {V} && SPK={W}/spk.onnx NARRATOR={V}/narrator.npy JOBS=4 {PY} {V}/kaggle/voice_marks.py {W}/voice.json {T} && cp {W}/voice.json.npy {OUT}/narrator.npy', log=f'{OUT}/voice.log'); say(tail(f'{OUT}/voice.log', 3))
MK = json.load(open(f'{H}/all.json')) if os.path.exists(f'{H}/all.json') else {}; VO = json.load(open(f'{W}/voice.json'))
rows = {}
for f in F:
    t = os.path.basename(f)[:-4]; i = idof(f); v = VO.get(t, {}); m = MK.get(t); rows.setdefault(i, []).append(dict(take=t, words=m[0] if m else None, why=m[1] if m else [], **v))
sys.path.insert(0, V); from choose import rank                          # the same order as in choose.py: the listeners' known error on the endings of ta marbuta does not count
for l in JOB['lectures']:
    n = num(l); D = f'{OUT}/{l}'; os.makedirs(D, exist_ok=True); M = {}
    for i in sorted(x for x in rows if x // 100000 == n):
        R = sorted(rows[i], key=rank); M[i % 100000] = [dict(r, take=r['take'][len(str(i)) + 1:], rank=round(rank(r), 2)) for r in R]
        for r in R[:JOB.get('keep', 3)]:
            y, s = sf.read(f'{T}/{r["take"]}.wav'); sf.write(f'{D}/{i % 100000:03d}_{r["take"].split("_")[1]}.flac', y, s, subtype='PCM_16')
    json.dump(M, open(f'{D}/marks.json', 'w'), ensure_ascii=False)
    if JOB.get('cpu'): sh(f'TH=4 PYTHONPATH={V} HOWPUZZLE={V} {PY} {V}/taa.py {D}/ta.json {l} $(ls {D}/*_*.flac | grep -v "/9[0-9][0-9][0-9]_")', log=f'{OUT}/taa.log')   # the ending of every feminine t
    sh(f'cd {OUT} && tar cf {l}.tar {l} && rm -r {l}'); b = [v[0] for v in M.values()]; a = [r for r in b if r['words'] is not None]
    say(l, len(M), 'lines; best takes: words mark above 2:', sum(r['words'] > 2 for r in a), '| narrator below .84:', sum(r.get('line', 1) < .84 for r in a), '| weakest window below .62:', sum(r.get('low', 1) < .62 for r in a), '| tone above -40:', sum((r.get('tone') or -60) > -40 for r in b))
sh(f'rm -f {OUT}/raw.tar'); say('end')
