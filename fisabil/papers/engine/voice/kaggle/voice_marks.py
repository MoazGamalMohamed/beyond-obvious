"""voice_marks.py OUT.json FOLDER : marks every take NNN_k.wav of a folder for the sound of the narrator (same.py) and for the background tone in its pauses.

The narrator is the mean direction of all Arabic-sounding takes of the folder itself, taken twice: the second time only from the takes near the first mean,
so that a few strange takes do not pull it. OUT = {take: {line, low, tone, f0, dur}}; the mean direction is written beside it (OUT.npy)."""
import glob, json, os, sys
import numpy as np, soundfile as sf
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import same, clean as C


def tone(y, s):
    """level of 0.9-3.8 kHz in the pauses against the voice in dB (None = no pause)"""
    h = int(.01 * s); n = len(y) // h; low, mid, high = (C.level(y, s, h, n, *b) for b in ((90, 600), (900, 3800), (4200, 9000)))
    sl, sm = np.percentile(low, 85), np.percentile(mid, 85); m = np.zeros(n, bool)
    for a, b in C.runs((low < sl - 24) & (high < mid + 3)):
        if b < n - 8 and (b - a >= 30 or (b - a >= 16 and np.median(mid[a:b]) < sm - 20)): m[a + 4:b - 5] = True      # a short loud stretch is a sh or a breath, not the tone
    return round(float(np.median(mid[m]) - sm), 1) if m.sum() > 8 else None


def pitch(y, s):
    """median pitch in Hz of the voiced parts (autocorrelation of 40 ms frames, 60-260 Hz)"""
    from scipy.signal import resample_poly
    z = resample_poly(y, 1, max(1, s // 8000)); r = s / max(1, s // 8000); w, h = int(.04 * r), int(.02 * r); n = (len(z) - w) // h
    if n < 5: return None
    f = np.stack([z[k * h:k * h + w] for k in range(n)]) * np.hanning(w); e = (f ** 2).sum(1); f = f[e > .05 * np.percentile(e, 90)]
    a = np.fft.irfft(np.abs(np.fft.rfft(f, 2 * w)) ** 2)[:, :w]; a = a / (a[:, :1] + 1e-12); lo, hi = int(r / 260), int(r / 60); k = a[:, lo:hi].argmax(1) + lo; v = a[np.arange(len(a)), k] > .45
    return round(float(np.median(r / k[v])), 1) if v.sum() > 10 else None


def one(p):
    y, s = sf.read(p, dtype='float32'); y = y if y.ndim == 1 else y[:, 0]
    try: q, e, W = same.one(p)
    except Exception as x: return p, None, [], tone(y, s), None, len(y) / s
    return p, e, W, tone(y, s), pitch(y, s), len(y) / s


if __name__ == '__main__':
    out, D = sys.argv[1:3]; F = sorted(glob.glob(D + '/*_*.wav'))
    with ProcessPoolExecutor(int(os.environ.get('JOBS', 4))) as ex: R = list(ex.map(one, F, chunksize=8))
    E = np.array([e for _, e, *_ in R if e is not None]); c = E.mean(0); c /= np.linalg.norm(c); v = E @ c; c = E[v >= np.percentile(v, 25)].mean(0); c /= np.linalg.norm(c)
    if os.environ.get('NARRATOR') and os.path.exists(os.environ['NARRATOR']): c = np.load(os.environ['NARRATOR'])
    np.save(out + '.npy', c); M = {os.path.basename(p)[:-4]: dict(line=round(float(e @ c), 3) if e is not None else 0., low=round(min((float(w @ c) for *_, w in W), default=1.), 3), tone=t, f0=f, dur=round(d, 2)) for p, e, W, t, f, d in R}
    json.dump(M, open(out, 'w')); L = np.array([m['line'] for m in M.values()]); W = np.array([m['low'] for m in M.values()]); T = np.array([m['tone'] for m in M.values() if m['tone'] is not None]); P = np.array([m['f0'] for m in M.values() if m['f0']])
    q = lambda a: '%.2f (lowest tenth %.2f)' % (np.median(a), np.percentile(a, 10)); print(len(F), 'takes; narrator, line', q(L), '; weakest window', q(W), '; tone median %.0f dB, above -40: %d' % (np.median(T), (T > -40).sum()), '; pitch %.0f Hz (%.0f to %.0f)' % (np.median(P), np.percentile(P, 10), np.percentile(P, 90)))
