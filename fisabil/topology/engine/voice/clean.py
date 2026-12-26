"""clean.py LINES_DIR OUT_DIR [id:seconds ...] : the pauses of the narrator become silent.

LINES_DIR holds ID.wav and lines.json {id: {d, w: [[start, end] of each word], show}} as engine/lines.py writes them. The voice model
sometimes leaves a steady hum (1 to 4 kHz, nothing below 600 Hz) that swells in the pauses, and now and then a syllable that belongs to no
word. Both listeners miss these sounds. The tool silences them and prints every stray sound it removes, so that each cut can be looked at.
"id:seconds" ends a line by hand at that time. The length of a line never changes: pictures and captions stay in step.
"""
import json, os, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt

STEP = .01                                                                     # one measurement every 10 ms


def level(y, s, h, n, lo, hi):
    """Loudness in dB of the band lo..hi (Hz), every 10 ms, smoothed over 40 ms."""
    z = sosfiltfilt(butter(4, [lo, hi], 'band', fs=s, output='sos'), y)[:n * h].reshape(n, h)
    return 10 * np.log10(np.convolve((z ** 2).mean(1), np.ones(4) / 4, 'same') + 1e-10)


def runs(on):
    """[start, end) of every stretch where the array is true."""
    d = np.diff(np.r_[0, on.astype(int), 0])
    return list(zip(np.where(d == 1)[0], np.where(d == -1)[0]))


def clean(y, s, words, end=None):
    """Returns the cleaned sound, the hums [(dB against speech, start, end)] and the stray sounds [(start, end, dB)]."""
    h = int(STEP * s); n = len(y) // h
    low, mid, high = level(y, s, h, n, 90, 600), level(y, s, h, n, 900, 3800), level(y, s, h, n, 4200, 9000)
    speech_low, speech_mid = np.percentile(low, 85), np.percentile(mid, 85)
    hum = (low < speech_low - 24) & (high < mid + 3)                           # no voice below, and not an s or sh
    gain = np.ones(n); hums = []
    for a, b in runs(hum):
        if b - a < 16: continue
        a2, b2 = a + ((12 if b >= n - 2 else 4) if a else 0), b - (5 if b < n else 0)      # a short natural decay stays, and the breath before the next word
        top = np.maximum(mid, high); rest = np.median(top[(a2 + b2) // 2:b2]) if b2 - a2 > 8 else 99.
        while a2 < b2 and top[a2] > rest + 4: a2 += 1                          # the breath that closes a word (h, t, k) stays: silence begins where the level has come down to the tone
        if b2 - a2 < 8 or (b2 - a2 < 20 and np.median(mid[a2:b2]) > speech_mid - 20): continue   # short and not quiet: it may be the middle of a long sh
        off = np.zeros(n, bool); off[a2:b2] = True
        for p, q in words:                                                     # a word stays whole: its last k or t must not be lost
            u, v = max(0, int((p - .03) / STEP)), min(n, int((q + .02) / STEP))
            if off[u:v].sum() < 30: off[u:v] = False
        if off.any(): gain[off] = 0; hums.append((float(np.median(mid[a2:b2]) - speech_mid), a2 * STEP, b2 * STEP))
    if end is not None: gain[int(end / STEP):] = 0
    e = np.sqrt((y[:n * h].reshape(n, h) ** 2).mean(1)) * gain; e = np.sqrt(np.convolve(e ** 2, np.ones(2) / 2, 'same')); ref = np.percentile(e, 85)
    parts = []
    for a, b in runs(e > .05 * ref):
        if parts and (a - parts[-1][1]) * STEP < .18: parts[-1][1] = b
        else: parts.append([a, b])
    stray = []
    for k, (a, b) in enumerate(parts):                                         # a sound that stands alone where no word belongs goes too
        inside = [i for i, (p, q) in enumerate(words) if min(b * STEP, q) - max(a * STEP, p) > .06]
        tail = k == len(parts) - 1 and k and len(inside) == 1 and words[inside[0]][0] < parts[k - 1][1] * STEP - .12 and (a - parts[k - 1][1]) * STEP > .38
        if not inside and any(p < a * STEP < q + (.22 if b - a < 13 else .05) for p, q in words): continue   # the d, t or k that closes a word
        if (not inside or tail) and b - a < 100: gain[max(0, a - 3):b + 6] = 0; stray.append((a * STEP, b * STEP, float(20 * np.log10(e[a:b].max() / ref))))
    g = np.repeat(gain, h); g = np.pad(g, (0, len(y) - len(g)), mode='edge'); w = np.hanning(int(.05 * s))
    return y * np.clip(np.convolve(g, w / w.sum(), 'same'), 0, 1).astype('float32'), hums, stray


if __name__ == '__main__':
    src, out = sys.argv[1:3]; cut = {k: float(v) for k, v in (a.split(':') for a in sys.argv[3:])}
    L = json.load(open(f'{src}/lines.json')); os.makedirs(out, exist_ok=True); H, quiet, N = [], 0., 0
    for i, o in L.items():
        y, s = sf.read(f'{src}/{i}.wav', dtype='float32'); z, hums, stray = clean(y, s, o['w'], cut.get(i))
        sf.write(f'{out}/{i}.wav', z, s); H += [(round(d, 1), i, round(a, 2), round(b, 2)) for d, a, b in hums]; quiet += sum(b - a for _, a, b in hums)
        for a, b, d in stray: N += 1; print(f"stray {i} {a:.2f}-{b:.2f} of {len(y) / s:.2f}  {d:.0f} dB | {o['show']}")
    json.dump(L, open(f'{out}/lines.json', 'w'), ensure_ascii=False)
    H.sort(reverse=True); print(f'{len(L)} lines, {quiet:.0f} s of pauses made silent, {N} stray sounds'); print('loudest hums (dB against speech, line, from, to):', H[:12])
