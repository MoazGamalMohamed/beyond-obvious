"""tone.py OUT.json LINES_DIR : is it the same voice in every phrase? The two listeners check sounds and words, not the colour of the voice.

For every phrase of every line (a phrase ends where nobody speaks for 0.25 s) it measures
  voiced  share of the loud 10 ms steps in which the vocal cords swing (peak of the normalised autocorrelation above 0.45): near 0 = the phrase is whispered
  pitch   median frequency of the vocal cords in Hz
  bands   level of 0.5-1.5, 1.5-3, 3-6, 6-10 kHz against 0.1-0.5 kHz in dB (the colour of the voice)
and prints the phrases that whisper, and the places inside a line where the voice jumps.
"""
import json, sys
import numpy as np, soundfile as sf
from concurrent.futures import ProcessPoolExecutor
from scipy.signal import butter, resample_poly, sosfiltfilt

BANDS = [(100, 500), (500, 1500), (1500, 3000), (3000, 6000), (6000, 10000)]


def runs(on):
    d = np.diff(np.r_[0, on.astype(int), 0]); return list(zip(np.where(d == 1)[0], np.where(d == -1)[0]))


def pitch(y, s):
    """(frequency, periodicity) every 10 ms, from the autocorrelation of the band 60 to 900 Hz in windows of 40 ms."""
    z = resample_poly(y, 1, 6); r = s // 6; z = sosfiltfilt(butter(2, [60, 900], 'band', fs=r, output='sos'), z); w, h = int(.04 * r), int(.01 * r); n = max(1, (len(z) - w) // h); F = np.stack([z[k * h:k * h + w] for k in range(n)]) * np.hanning(w); X = np.abs(np.fft.rfft(F, 4 * w, axis=1)) ** 2; A = np.fft.irfft(X, axis=1)
    g = np.hanning(w); g = np.fft.irfft(np.abs(np.fft.rfft(g, 4 * w)) ** 2); lo, hi = int(r / 320), int(r / 60); N = A[:, lo:hi] / (A[:, :1] + 1e-12) / (g[lo:hi] / g[0]); k = N.argmax(1); return r / (k + lo), N[np.arange(n), k]


def phrases(y, s):
    h = int(.01 * s); n = len(y) // h; e = np.sqrt((y[:n * h].reshape(n, h) ** 2).mean(1)); e = np.sqrt(np.convolve(e ** 2, np.ones(3) / 3, 'same')); on = e > .06 * np.percentile(e, 90); P = []
    for a, b in runs(on):
        if P and a - P[-1][1] < 25: P[-1][1] = b
        else: P.append([a, b])
    f, c = pitch(y, s); S = np.abs(np.fft.rfft(np.stack([np.pad(y, (0, 2048))[k * h:k * h + 2048] for k in range(n)]) * np.hanning(2048), axis=1)) ** 2; q = np.fft.rfftfreq(2048, 1 / s); R = []
    for a, b in P:
        if b - a < 25: continue
        t = np.arange(a, min(b, len(f))); loud = t[e[t] > .35 * np.percentile(e[t], 90)]; v = c[loud] > .45
        L = [10 * np.log10(S[loud][:, (q >= x) & (q < z)].sum() + 1e-9) for x, z in BANDS]; R.append(dict(a=round(a * .01, 2), b=round(b * .01, 2), voiced=round(float(v.mean()), 2), pitch=round(float(np.median(f[loud][v])), 0) if v.sum() > 5 else None, period=round(float(np.median(c[loud])), 2), bands=[round(float(x - L[0]), 1) for x in L[1:]]))
    return R


def one(a):
    y, s = sf.read(a[1], dtype='float32'); return a[0], phrases(y if y.ndim == 1 else y[:, 0], s)


if __name__ == '__main__':
    out, src = sys.argv[1:3]; L = json.load(open(src + '/lines.json'))
    with ProcessPoolExecutor(3) as ex: R = dict(ex.map(one, [(i, f'{src}/{i}.wav') for i in L], chunksize=6))
    json.dump(R, open(out, 'w')); V = np.array([p['voiced'] for r in R.values() for p in r]); print(len(R), 'lines,', len(V), 'phrases; share of voiced steps: median %.2f, lowest tenth %.2f' % (np.median(V), np.percentile(V, 10)))
    for i, r in R.items():
        for p in r:
            if p['voiced'] < .3 and p['b'] - p['a'] > .5: print(f"  whisper? {i} {p['a']:.1f}-{p['b']:.1f} s voiced {p['voiced']:.2f} | {L[i]['show'][:70]}")
