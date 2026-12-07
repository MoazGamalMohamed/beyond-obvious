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
RNG = np.random.default_rng(11)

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
    # low drone throughout (A1/A2)
    drone = (_osc(hz("A", 1), n, "sine") * 0.5 + _osc(hz("A", 2), n, "sine") * 0.3)
    drone *= 0.05
    out[:n] += drone
    chs = sorted(chapter_times)
    t, k = 0.0, 0
    while t < total:
        warm = t >= payoff_t
        prog = WARM if warm else MINOR
        mel = MEL_W if warm else MEL_M
        ch = prog[k % 4]
        base = [hz(x, 3) for x in ch] + [hz(ch[0], 2)]
        _place(out, _pad(base, bar * 1.02, gain=0.17, warm=warm), t)
        # sparse bell melody, a little denser in the warm/payoff section
        if k % 2 == 0 or warm:
            _place(out, _bell(hz(mel[k % 4], 5), bar * 0.8, gain=0.10 + 0.05 * warm), t + bar * 0.25)
        t += bar; k += 1
    # clean musical turn at each chapter start — a soft tonal shimmer + pad
    # swell (NO noise riser; moaz flagged the old noisy chapter transitions)
    for ct in chs:
        _place(out, shimmer(1.8, gain=0.12), max(0.0, ct - 1.2))
        _place(out, _pad([hz("A", 2), hz("E", 3)], 2.4, gain=0.12), ct)
    # warm shimmer wash over the payoff
    if payoff_t < total:
        _place(out, _pad([hz("C", 3), hz("G", 3), hz("C", 4), hz("E", 4)],
                         min(8.0, total - payoff_t), gain=0.16, warm=True), payoff_t)
    out = out[:n]
    # gentle global fade in/out
    f = int(2.0 * SR)
    out[:f] *= np.linspace(0, 1, f); out[-f:] *= np.linspace(1, 0, f)
    peak = np.max(np.abs(out)) + 1e-9
    return (out / peak * 0.5).astype(np.float32)

# ------------------------------------------------------------------ SFX
def boom(dur=1.3, gain=0.9):
    n = int(dur * SR)
    f = np.linspace(90, 32, n)
    ph = 2 * np.pi * np.cumsum(f) / SR
    e = np.exp(-np.linspace(0, 6, n))
    sub = np.sin(ph) * e
    click = (RNG.standard_normal(n) * np.exp(-np.linspace(0, 40, n)) * 0.3)
    return ((sub + click) * gain).astype(np.float32)

def riser(dur=2.0, gain=0.5):
    n = int(dur * SR)
    noise = RNG.standard_normal(n).astype(np.float32)
    env = np.linspace(0, 1, n) ** 2
    sweep = np.cumsum(np.linspace(180, 3200, n)) / SR
    tone = np.sin(2 * np.pi * sweep)
    return ((0.5 * noise + 0.5 * tone) * env * gain).astype(np.float32)

def whoosh(dur=0.6, gain=0.5):
    n = int(dur * SR)
    noise = RNG.standard_normal(n).astype(np.float32)
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    sweep = np.cumsum(np.linspace(500, 2400, n)) / SR
    return ((0.6 * noise + 0.4 * np.sin(2 * np.pi * sweep)) * env * gain).astype(np.float32)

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
    n = int(dur * SR)
    noise = RNG.standard_normal(n).astype(np.float32)
    # lowpass-ish by cumulative smoothing
    k = 400
    noise = np.convolve(noise, np.ones(k) / k, mode="same")
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    return (noise * env * gain * 6).astype(np.float32)
