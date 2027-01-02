"""mix.py LECTURE_DIR tl.json LINES_DIR MUSIC_DIR OUT.wav : the sound of a lecture. Voice in the middle and always on top; a little music only where LECTURE_DIR/sound.json asks for it; a few soft bells made here from sines.
sound.json: {"music": [[track, from, to, start second in the track, level in dB under the voice, fade in, fade out], ...], "bells": [[time, [frequencies], level in dB], ...]};
times are written "ID" (start of a line), "ID:e" (its end), "ID:.4" (share of it), "ID:w3" (its 3rd word), with "+1.2" / "-.5" behind it if wanted; "0" and "end" also work."""
import json, re, subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
L, TLF, LN, MUS, OUT = sys.argv[1:6]; S = 48000; TL = json.load(open(TLF)); Q = json.load(open(L + '/sound.json')); N = int(TL['dur'] * S); rng = np.random.default_rng(3)


def at(t):
    m = re.match(r'^(\w+)(?::(e|w\d+|\.\d+|[01]))?([+-][\d.]+)?$', t); a, f, o = m.groups(); o = float(o or 0)
    if a == '0': return o
    if a == 'end': return TL['dur'] + o
    l = TL['lines'][str(int(a))]
    if f is None: return l['s'] + o
    if f == 'e': return l['e'] + o
    if f[0] == 'w': return l['w'][int(f[1:]) - 1][0] + o
    return l['s'] + (l['e'] - l['s']) * float(f) + o


db = lambda g: 10 ** (g / 20); rms = lambda x: float(np.sqrt((x ** 2).mean()) + 1e-9)
voice = np.zeros(N, np.float32); used = []
for i, l in TL['lines'].items():
    x, _ = sf.read(f'{LN}/{i}.wav', dtype='float32'); a = int(l['s'] * S); voice[a:a + len(x)] += x[:N - a]; used.append(rms(x))
V = float(np.median(used)); duck = np.ones(N // 480 + 2)
for l in TL['lines'].values(): duck[int(l['s'] * 100) - 25:int(l['e'] * 100) + 30] = 0
k = np.hanning(60); duck = np.convolve(np.pad(duck, 30, 'edge'), k / k.sum(), 'same')[30:-30]; duck = np.interp(np.arange(N) / 480, np.arange(len(duck)), duck)
bus = np.zeros((N, 2), np.float32)
for name, a, b, off, g, fi, fo in Q['music']:
    t0, t1 = max(0, at(a)), min(TL['dur'], at(b)); n = int((t1 - t0) * S); raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(off), '-t', str(t1 - t0 + .1), '-i', f'{MUS}/{name}.mp3', '-f', 'f32le', '-ac', '2', '-ar', str(S), '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, 2)[:n].copy(); x = np.pad(x, ((0, n - len(x)), (0, 0))); x *= V / rms(x) * db(g); q = np.arange(n) / S; e = np.minimum(1, q / fi) * np.minimum(1, (q[-1] - q) / fo); a = int(t0 * S)
    bus[a:a + n] += x * (np.sin(np.clip(e, 0, 1) * np.pi / 2) ** 2)[:, None] * (1 + duck[a:a + n, None] * (db(5) - 1))       # 5 dB more where nobody speaks
wet = np.zeros_like(bus)
# ticks [time, how many, how many a second, level]: the dry clicks of a cell; the scene draws them at the same moments (tick j at t + j/r + .22/r*sin(7.3 j))
for t, n, r, g in Q.get('ticks', []):
    for j in range(n):
        a = int((at(t) + j / r + .22 / r * np.sin(7.3 * j)) * S); q = np.arange(int(.05 * S)) / S; x = (np.sin(2 * np.pi * 1500 * q) + .5 * np.sin(2 * np.pi * 2900 * q)) * np.exp(-q * 160) * V * db(g) * 2; x = x[:max(0, N - a)]; bus[a:a + len(x)] += x[:, None]
# clips [time, file in the film's folder, level]: a real recorded sound, played where nobody speaks
for t, f, g in Q.get('clips', []):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{L}/{f}', '-f', 'f32le', '-ac', '1', '-ar', str(S), '-'], capture_output=True, check=True).stdout, np.float32); a = int(at(t) * S); x = x[:max(0, N - a)]; bus[a:a + len(x)] += x[:, None] * db(g)
for t, fs, g in Q['bells']:
    a = int(at(t) * S); q = np.arange(int(3.2 * S)) / S
    for j, f in enumerate(fs):
        x = sum(h * np.sin(2 * np.pi * f * m * q) * np.minimum(1, q / .006) * np.exp(-q * r) for m, h, r in ((1, 1, 2.2), (2.004, .28, 4), (3.01, .08, 7))); d = int(j * .09 * S); x = x[:max(0, N - a - d)] * V * db(g) * 1.4; p = .5 + (.22 if j % 2 else -.22); wet[a + d:a + d + len(x), 0] += x * (1 - p) * 2; wet[a + d:a + d + len(x), 1] += x * p * 2
q = np.arange(int(1.6 * S)) / S; ir = np.stack([sosfilt(butter(1, 3500, fs=S, output='sos'), rng.standard_normal(len(q))) * np.exp(-q * 4.2) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); bus += wet + .35 * np.stack([fftconvolve(wet[:, c], ir[:, c])[:N] for c in (0, 1)], 1)
mix = voice[:, None] + bus; f = int(1.6 * S); mix[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5; sf.write(OUT + '.t.wav', mix, S, subtype='FLOAT')
e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', OUT + '.t.wav', '-af', 'ebur128=framelog=verbose', '-f', 'null', '-'], capture_output=True, text=True).stderr; g = -14.5 - float(re.findall(r'I:\s+(-[\d.]+)', e)[-1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT + '.t.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.84:level=false:attack=4:release=80', '-c:a', 'pcm_s16le', OUT], check=True); subprocess.run(['rm', OUT + '.t.wav'])
for n, a, b, *_ in Q['music']:
    i, j = int(max(0, at(a)) * S), int(min(TL['dur'], at(b)) * S); print(f'{n}: {at(a):.1f} to {at(b):.1f} s, music {20 * np.log10(rms(bus[i:j]) / V):.1f} dB from the voice')
print('gain %.1f dB, length %d:%02d' % (g, N / S // 60, N / S % 60))
