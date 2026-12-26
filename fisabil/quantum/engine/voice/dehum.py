"""dehum.py IN.wav OUT.wav : takes the steady tone of the voice model out from under the words.

The recorder leaves a bed from 0.7 to 2.5 kHz with narrow lines on multiples of 200 Hz (1200, 1605, 2004 Hz ...), weaker up to 5.5 kHz. It is
steady, so its spectrum can be measured where nobody speaks, sentence by sentence, and subtracted where somebody does: a Wiener filter,
gain = voice / (voice + tone), with the power of the voice estimated from what stands above the tone, smoothed over 16 ms and 14 Hz.
Score on clean sentences with a real tone added (tone 18 dB / 8 dB under the voice): ESTOI 0.901 -> 0.914 / 0.800 -> 0.843, PESQ 2.15 -> 2.65 /
1.36 -> 1.70. DeepFilterNet3 took the tone out completely but also the soft ends of the words (ESTOI 0.757 / 0.711), so it is not used.
Run it on the raw take, before any equaliser or compressor: the compressor lifts the tone by 5 dB.
"""
import sys
import numpy as np, soundfile as sf
from scipy.ndimage import gaussian_filter
from scipy.signal import butter, sosfiltfilt

N, H, MS = 2048, 512, 480                                                      # window and step at 48 kHz; 480 samples = 10 ms
W = np.hanning(N + 1)[:N].astype('float32')


def stft(y):
    n = -(-len(y) // H) + N // H; x = np.zeros((n + 1) * H + N, 'float32'); x[N - H:N - H + len(y)] = y
    return np.fft.rfft(np.stack([x[k * H:k * H + N] for k in range(n)]) * W, axis=1)


def istft(X, L):
    f = np.fft.irfft(X, N, axis=1) * W; x = np.zeros((len(X) + 1) * H + N); z = np.zeros_like(x)
    for k in range(len(X)): x[k * H:k * H + N] += f[k]; z[k * H:k * H + N] += W * W
    return (x / np.maximum(z, 1e-6))[N - H:N - H + L].astype('float32')


def runs(on):
    d = np.diff(np.r_[0, on.astype(int), 0]); return list(zip(np.where(d == 1)[0], np.where(d == -1)[0]))


def pauses(y):
    """(true for every 10 ms in which nobody speaks, level of the tone there against the voice in dB or None)."""
    n = len(y) // MS
    def level(lo, hi): z = sosfiltfilt(butter(4, [lo, hi], 'band', fs=48000, output='sos'), y)[:n * MS].reshape(n, MS); return 10 * np.log10(np.convolve((z ** 2).mean(1), np.ones(4) / 4, 'same') + 1e-10)
    low, mid, high = level(90, 600), level(900, 3800), level(4200, 9000); top = np.percentile(mid, 85); m = np.zeros(n, bool)
    for a, b in runs((low < np.percentile(low, 85) - 24) & (high < mid + 3)):
        if b < n - 8 and (b - a >= 30 or (b - a >= 16 and np.median(mid[a:b]) < top - 20)): m[a + 4:b - 5] = True      # a short loud stretch is an sh, a whispered last letter is no pause
    return m, float(np.median(mid[m]) - top) if m.sum() > 8 else None


def tone(P, m):
    """Power of the tone in every window: measured in the pauses and interpolated between them; without a pause, from the quietest moments."""
    T = len(P); c = (np.arange(T) * H - (N - H) + N / 2) / MS; r = .7 * N / 2 / MS
    g = np.array([0 <= k < len(m) and m[int(max(0, k - r)):int(k + r)].all() for k in c]); i = np.where(g)[0]
    if len(i) < 4: return np.repeat(1.6 * np.percentile(gaussian_filter(P, (2, .6)), 8, axis=0)[None], T, 0)
    G = [q for q in np.split(i, np.where(np.diff(i) > 2)[0] + 1) if len(q) >= 3] or [i]
    lg = np.log(np.stack([P[q].mean(0) for q in G]) + 1e-14); at = np.array([q.mean() for q in G])
    return np.exp(np.stack([np.interp(np.arange(T), at, lg[:, f]) for f in range(lg.shape[1])], 1))


def dehum(y, over=1.5, floor=-15., quiet=-38.):
    """Returns (sound of the same length, level of the tone before). A sentence whose tone is below `quiet` stays as it is; without a pause to
    measure the tone in, less is taken out."""
    m, lev = pauses(y)
    if lev is not None and lev < quiet: return y, lev
    if lev is None: over, floor = min(over, 1.2), max(floor, -8.)
    X = stft(y); P = np.abs(X) ** 2; Z = over * tone(P, m); S = gaussian_filter(np.maximum(P - Z, 0), (1.5, .6))
    return istft(X * np.maximum(S / (S + Z + 1e-14), 10 ** (floor / 20)), len(y)), lev


if __name__ == '__main__':
    y, s = sf.read(sys.argv[1], dtype='float32'); assert s == 48000, 'the sound must have 48 kHz'; y = y if y.ndim == 1 else y.mean(1)
    z, lev = dehum(y); sf.write(sys.argv[2], z, s); print('tone before', lev, 'dB, after', pauses(z)[1])
