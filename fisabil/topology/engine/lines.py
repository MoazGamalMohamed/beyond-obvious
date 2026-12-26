"""lines.py FULL.json PICKS.json OUTDIR : chosen takes -> trimmed, levelled lines OUTDIR/ID.wav (48 kHz) and OUTDIR/lines.json {id: {d, w: [[start, end] of every shown word]}}.
PICKS.json = {id: path of the take, or [path, end second] to cut there}. Arabic words are timed by forced alignment of their sounds (Wav2Vec2), English lines by Whisper, which also prints what it heard.
A line that is already in lines.json with the same take is left alone. HOWPUZZLE = folder of ear.py."""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf, librosa, torch
sys.path.insert(0, os.environ['HOWPUZZLE']); sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'voice')); import ear, clean as quiet, dehum
torch.set_num_threads(int(os.environ.get('TH', '4')))
FULL, PICKS, OUT = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3]; os.makedirs(OUT, exist_ok=True)
LJ = OUT + '/lines.json'; R = json.load(open(LJ)) if os.path.exists(LJ) else {}
F = 'highpass=f=70,equalizer=f=170:t=q:w=0.9:g=-3,equalizer=f=2200:t=q:w=0.8:g=1.5,acompressor=threshold=-22dB:ratio=2.2:attack=12:release=160:makeup=3'
PAUSE = .55                                             # a pause inside a line is never longer than this


def lufs(p, f):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', f + ',ebur128=framelog=verbose', '-f', 'null', '-'], capture_output=True, text=True).stderr; return float(re.findall(r'I:\s+(-[\d.]+)', e)[-1])


def clean(src, end, dst):
    x, s = sf.read(src, dtype='float32'); x = x if x.ndim == 1 else x.mean(1); x = x[:int(end * s)] if end else x; assert s == 48000, src
    x = dehum.dehum(x, quiet=-40.)[0]; n = int(.01 * s)                  # the tone of the voice model goes out before anything makes the take louder; a clean take stays as it is
    e = np.sqrt(np.convolve(x**2, np.ones(n) / n, 'same')); on = np.where(e > max(.012, e.max() * .028))[0]
    a, b = max(0, on[0] - int(.05 * s)), min(len(x), on[-1] + int(.12 * s)); x, e = x[a:b], e[a:b]; q = e < .008; out, st, j = [], 0, 0
    while j < len(x):
        if q[j]:
            m = j
            while m < len(x) and q[m]: m += 1
            if m - j > PAUSE * s: c = (j + m) // 2; h = int(PAUSE / 2 * s); out.append(x[st:j + h]); st = m - h
            j = m
        else: j += 1
    out.append(x[st:]); x = np.concatenate(out); f, g = int(.012 * s), int(.06 * s); x[:f] *= np.linspace(0, 1, f); x[-g:] *= np.linspace(1, 0, g); x = np.pad(x, (int(.02 * s), int(.06 * s)))
    t = f'{OUT}/_t{os.getpid()}.wav'; sf.write(t, x, s); g = -16 - lufs(t, F); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', t, '-af', f'{F},volume={g:.2f}dB,alimiter=limit=0.84:level=false:attack=3:release=60', '-ar', '48000', '-ac', '1', dst], check=True); os.remove(t)


M = P = None; WH = None
def arabic(y, tts, show):
    global M, P
    import torchaudio
    from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
    if M is None: P = Wav2Vec2Processor.from_pretrained(ear.REPO2); M = Wav2Vec2ForCTC.from_pretrained(ear.REPO2).eval()
    V = P.tokenizer.get_vocab(); blank = V.get('[PAD]', V.get('<pad>')); d = len(y) / 48000; z = librosa.resample(y, orig_sr=48000, target_sr=16000)
    with torch.no_grad(): lp = M(**P(z, sampling_rate=16000, return_tensors='pt')).logits.log_softmax(-1)
    ws = [w for w in ear.g2p_line(tts) if w[1]]; ids, own = [], []
    for k, (_, ph) in enumerate(ws):
        for p in ph:
            p = p if p in V else p[0]
            if p in V: ids.append(V[p]); own.append(k)
    al, sc = torchaudio.functional.forced_align(lp, torch.tensor([ids]), blank=blank); sp = torchaudio.functional.merge_tokens(al[0], sc[0], blank=blank); st = d / lp.shape[1]; n = len(show.split()); assert n == len(ws), (show, [w[0] for w in ws])
    return [[round(max(0, min(c.start for c, o in zip(sp, own) if o == k) * st - .03), 3), round(max(c.end for c, o in zip(sp, own) if o == k) * st + .04, 3)] for k in range(n)]


def english(y, text, i):
    global WH
    from transformers import pipeline
    if WH is None: WH = pipeline('automatic-speech-recognition', 'openai/whisper-small.en', return_timestamps='word')
    d = len(y) / 48000; r = WH(librosa.resample(y, orig_sr=48000, target_sr=16000)); H = [(re.sub(r'[^a-z0-9]', '', c['text'].lower()), *c['timestamp']) for c in r['chunks']]; T = [re.sub(r'[^a-z0-9]', '', w.lower()) for w in text.split()]; print(i, 'EN |', text, '|', r['text'].strip())
    import difflib; W = [None] * len(T)
    for a, b, n in difflib.SequenceMatcher(None, T, [h[0] for h in H], autojunk=False).get_matching_blocks():
        for k in range(n): W[a + k] = [round(H[b + k][1], 3), round(H[b + k][2] or d, 3)]
    for k, w in enumerate(W):                            # a word Whisper wrote differently: share the time between its neighbours
        if w is None:
            p = W[k - 1][1] if k else 0; m = next((j for j in range(k, len(W)) if W[j]), None); q = W[m][0] if m is not None else d; n = (m if m is not None else len(W)) - k; W[k] = [round(p, 3), round(p + (q - p) / n, 3)]
    return W


if __name__ == '__main__':
    for i, who, tts, show, *_ in FULL['lines']:
        k = PICKS.get(str(i)); k = [k, None] if isinstance(k, str) else k
        if k is None: print('no take', i); continue
        if str(i) in R and R[str(i)]['src'] == k and R[str(i)]['show'] == show: continue
        o = f'{OUT}/{i}.wav'; clean(k[0], k[1], o); y, _ = sf.read(o, dtype='float32'); W = english(y, show, i) if re.match('[A-Za-z]', tts) else arabic(y, tts, show)
        y, hums, stray = quiet.clean(y, 48000, W); sf.write(o, y, 48000)       # silence between the words
        for a, b, dB in stray: print(f'stray sound taken out of line {i}: {a:.2f}-{b:.2f} of {len(y) / 48000:.2f}, {dB:.0f} dB | {show}')
        R[str(i)] = {'d': round(len(y) / 48000, 3), 'w': W, 'src': k, 'show': show}
        json.dump(R, open(LJ, 'w'), ensure_ascii=False); q, n = W[-1][1] - W[-1][0], len(re.sub('[^\u0621-\u064aA-Za-z]', '', show.split()[-1]))
        if q > 1.3 and q > .24 * n: print(f'CHECK THE END of line {i}: its last word lasts {q:.1f} s (a stray breath after the words? then give [take, second to cut] in HAND.json)')
    print(len(R), 'lines', round(sum(v['d'] for v in R.values()) / 60, 2), 'min')
