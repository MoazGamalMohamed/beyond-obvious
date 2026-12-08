"""What If Lab long-form — original cinematic score + SFX (numpy only).

100% synthesised from oscillators + shaped noise, so the music is fully
original and royalty-free (no Content-ID claims — important for monetisation).
Mood: slow, minor-key, documentary; a soft swell into each chapter and a warm
major resolution over the final "payoff" section.

    score(total, chapter_times, payoff_t)  -> float32 mono @ SR  (full bed)
    boom(), riser(d), whoosh(), tick(), shimmer(), sub_rumble(d)  -> SFX arrays
"""
import numpy as np
SR = 24000

def _t(n): return np.arange(n) / SR

def _osc(freq, n, kind="sine", detune=0.0):
    ph = 2 * np.pi * freq * _t(n)
    if detune: ph = ph + 2 * np.pi * freq * detune * _t(n)
    if kind == "tri":  return (2 / np.pi * np.arcsin(np.sin(ph))).astype(np.float32)
    if kind == "saw":  return (2 * (freq * _t(n) % 1.0) - 1).astype(np.float32)
    return np.sin(ph).astype(np.float32)

def _adsr(n, a=0.01, d=0.1, s=0.7, r=0.2):
    a, d, r = max(1, int(a * SR)), max(1, int(d * SR)), max(1, int(r * SR))
    sus = max(1, n - a - d - r)
    env = np.concatenate([np.linspace(0, 1, a), np.linspace(1, s, d),
                          np.full(sus, s), np.linspace(s, 0, r)])
    return (env[:n] if len(env) >= n else np.pad(env, (0, n - len(env)))).astype(np.float32)

def _place(buf, x, start):
    i = int(start * SR); j = min(len(buf), i + len(x))
    if i < len(buf): buf[i:j] += x[: j - i]

A4 = 440.0
_N = {"C": -9, "D": -7, "E": -5, "F": -4, "G": -2, "A": 0, "B": 2}
def hz(name, octv=4):
    semi = _N[name[0]] + ("#" in name) - ("b" in name) + 12 * (octv - 4)
    return A4 * 2 ** (semi / 12)

def _pad(freqs, dur, gain=0.2, warm=False):
    n = int(dur * SR)
    e = _adsr(n, a=0.5, d=0.6, s=0.8, r=1.2)
    out = np.zeros(n, np.float32)
    for f in freqs:
        out += _osc(f, n, "sine") * 0.6 + _osc(f, n, "tri", 0.004) * 0.4
        if warm: out += _osc(f * 2, n, "sine") * 0.12
    return (out * e * gain / max(1, len(freqs))).astype(np.float32)

def _bell(freq, dur, gain=0.18):
    n = int(dur * SR)
    e = np.exp(-np.linspace(0, 5, n)).astype(np.float32)
    w = np.sin(2 * np.pi * freq * _t(n)) + 0.4 * np.sin(2 * np.pi * freq * 2.01 * _t(n))
    return (w * e * gain).astype(np.float32)

# minor progression (A natural minor feel) then warm resolve for the payoff
MINOR = [["A", "C", "E"], ["F", "A", "C"], ["C", "E", "G"], ["G", "B", "D"]]
WARM  = [["C", "E", "G"], ["G", "B", "D"], ["A", "C", "E"], ["F", "A", "C"]]
MEL_M = ["E", "G", "A", "D"]
MEL_W = ["G", "C", "E", "D"]

def score(total, chapter_times, payoff_t, bpm=66.0):
    n = int(total * SR)
    out = np.zeros(n + SR, np.float32)
    bar = 4 * 60.0 / bpm
    # NO constant low drone: a 55/110 Hz bed pumping under the voice read as background
    # "noise" (moaz, Dec 8 2026). The bed is pads + bells only, high-passed below.
    chs = sorted(chapter_times)
    t, k = 0.0, 0
    while t < total:
        warm = t >= payoff_t
        prog = WARM if warm else MINOR
        mel = MEL_W if warm else MEL_M
        ch = prog[k % 4]
        base = [hz(x, 3) for x in ch]
        _place(out, _pad(base, bar * 1.02, gain=0.17, warm=warm), t)
        # sparse bell melody, a little denser in the warm/payoff section
        if k % 2 == 0 or warm:
            _place(out, _bell(hz(mel[k % 4], 5), bar * 0.8, gain=0.10 + 0.05 * warm), t + bar * 0.25)
        t += bar; k += 1
    # clean musical turn at each chapter start — a soft tonal shimmer + pad
    # swell (NO noise riser; moaz flagged the old noisy chapter transitions)
    for ct in chs:
        _place(out, shimmer(1.8, gain=0.12), max(0.0, ct - 1.2))
        _place(out, _pad([hz("A", 3), hz("E", 4)], 2.4, gain=0.12), ct)
    # warm shimmer wash over the payoff
    if payoff_t < total:
        _place(out, _pad([hz("C", 3), hz("G", 3), hz("C", 4), hz("E", 4)],
                         min(8.0, total - payoff_t), gain=0.16, warm=True), payoff_t)
    out = out[:n]
    # gentle global fade in/out
    f = int(2.0 * SR)
    out[:f] *= np.linspace(0, 1, f); out[-f:] *= np.linspace(1, 0, f)
    out = band(out, lo=140.0, hi=7000.0)       # keep the bed out of the voice's low end
    peak = np.max(np.abs(out)) + 1e-9
    return (out / peak * 0.5).astype(np.float32)   # mix() sets the real level vs the voice


def band(x, lo=None, hi=None, order=2):
    """Zero-phase Butterworth-shaped band limit done in the frequency domain
    (no scipy on the runner). lo/hi in Hz; either may be None."""
    x = np.asarray(x, np.float32)
    if len(x) == 0 or (lo is None and hi is None):
        return x
    X = np.fft.rfft(x.astype(np.float64))
    f = np.fft.rfftfreq(len(x), 1.0 / SR)
    g = np.ones_like(f)
    if lo:
        r = np.where(f > 0, lo / np.maximum(f, 1e-9), 1e9)
        g *= 1.0 / np.sqrt(1.0 + r ** (2 * order))
    if hi:
        g *= 1.0 / np.sqrt(1.0 + (f / hi) ** (2 * order))
    return np.fft.irfft(X * g, n=len(x)).astype(np.float32)

# ------------------------------------------------------------------ SFX
def boom(dur=1.3, gain=0.9):
    """Deep, soft reveal: a falling tone with a short tonal thump (no noise burst)."""
    n = int(dur * SR)
    f = np.linspace(120, 55, n)
    ph = 2 * np.pi * np.cumsum(f) / SR
    e = np.exp(-np.linspace(0, 6, n))
    att = np.minimum(1.0, np.arange(n) / (0.006 * SR))          # 6 ms attack, no click
    sub = (np.sin(ph) + 0.35 * np.sin(2 * ph)) * e * att
    thump = np.sin(2 * np.pi * 190 * _t(n)) * np.exp(-np.linspace(0, 30, n)) * 0.25 * att
    return ((sub + thump) * gain).astype(np.float32)

def riser(dur=2.0, gain=0.5):
    """Tonal rising sweep (no noise)."""
    n = int(dur * SR)
    env = np.linspace(0, 1, n) ** 2
    sweep = np.cumsum(np.linspace(180, 1600, n)) / SR
    tone = np.sin(2 * np.pi * sweep) + 0.3 * np.sin(4 * np.pi * sweep)
    return (tone / 1.3 * env * gain).astype(np.float32)

def whoosh(dur=0.6, gain=0.5):
    """Soft tonal swoosh (no noise)."""
    n = int(dur * SR)
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    sweep = np.cumsum(np.linspace(300, 1200, n)) / SR
    return (np.sin(2 * np.pi * sweep) * env * gain * 0.6).astype(np.float32)

def tick(gain=0.5):
    n = int(0.06 * SR)
    e = np.exp(-np.linspace(0, 30, n))
    return (np.sin(2 * np.pi * 1500 * _t(n)) * e * gain).astype(np.float32)

def shimmer(dur=1.6, gain=0.4):
    n = int(dur * SR); out = np.zeros(n, np.float32)
    for f in [1320, 1760, 2640, 3520]:
        out += _bell(f, dur, gain=0.25)
    return (out * gain).astype(np.float32)

def sub_rumble(dur=3.0, gain=0.4):
    """Low atmospheric swell for flood/bridge scenes. Tonal (D3 + A3 with a slow
    beat), not filtered noise: the old noise rumble read as hiss/noise."""
    n = int(dur * SR)
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    w = (_osc(hz("D", 3), n, "sine") + 0.6 * _osc(hz("A", 3), n, "sine", detune=0.003)
         + 0.25 * _osc(hz("D", 4), n, "sine"))
    return (w / 1.85 * env * gain * 1.2).astype(np.float32)
