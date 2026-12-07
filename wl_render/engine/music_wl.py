"""What If Lab — original, royalty-free procedural score + SFX (numpy only).

Everything here is synthesised from scratch (sine/triangle oscillators, noise,
simple envelopes), so the music is 100% original and free to use. The bed is
written to RISE into a named "peak" moment (the reveal), then resolve warm.

    bed(duration, peak_t, bpm=100)      -> float32 mono @ SR (a music bed)
    whoosh(), ding(f), pop(), riser(d)  -> short SFX arrays

All arrays are mono float32 at core.SR so they drop straight into core.mix_audio
(which side-chain-ducks the bed under Watt's narration automatically).
"""
import numpy as np
from core import SR

RNG = np.random.default_rng(7)


# ------------------------------------------------------------------ oscillators
def _t(n):
    return np.arange(n) / SR


def osc(freq, dur, kind="sine", detune=0.0):
    n = int(dur * SR)
    ph = 2 * np.pi * freq * _t(n)
    if detune:
        ph = ph + 2 * np.pi * (freq * detune) * _t(n)
    if kind == "sine":
        w = np.sin(ph)
    elif kind == "tri":
        w = 2 / np.pi * np.arcsin(np.sin(ph))
    elif kind == "saw":
        w = 2 * (freq * _t(n) % 1.0) - 1
    else:
        w = np.sin(ph)
    return w.astype(np.float32)


def adsr(n, a=0.01, d=0.1, s=0.7, r=0.2):
    a, d, r = int(a * SR), int(d * SR), int(r * SR)
    a, d, r = max(1, a), max(1, d), max(1, r)
    sus = max(1, n - a - d - r)
    env = np.concatenate([
        np.linspace(0, 1, a),
        np.linspace(1, s, d),
        np.full(sus, s),
        np.linspace(s, 0, r),
    ])
    return env[:n] if len(env) >= n else np.pad(env, (0, n - len(env)))


def _place(buf, x, start):
    i = int(start * SR)
    j = min(len(buf), i + len(x))
    if i < len(buf):
        buf[i:j] += x[: j - i]


# ------------------------------------------------------------------ note helper
A4 = 440.0
# semitone offsets from A4 for a handful of note names we use
_NAMES = {"C": -9, "D": -7, "E": -5, "F": -4, "G": -2, "A": 0, "B": 2}


def hz(name, octave=4):
    semi = _NAMES[name[0]] + ("#" in name) - ("b" in name) + 12 * (octave - 4)
    return A4 * 2 ** (semi / 12)


def pad_chord(freqs, dur, gain=0.2):
    n = int(dur * SR)
    out = np.zeros(n, np.float32)
    e = adsr(n, a=0.08, d=0.3, s=0.75, r=0.5)
    for f in freqs:
        out += osc(f, dur, "sine") * 0.6
        out += osc(f, dur, "tri", detune=0.004) * 0.4   # gentle width
    return (out * e * gain / len(freqs)).astype(np.float32)


def pluck(freq, dur, gain=0.35):
    n = int(dur * SR)
    e = adsr(n, a=0.002, d=0.12, s=0.25, r=0.25)
    w = osc(freq, dur, "tri") * 0.7 + osc(freq * 2, dur, "sine") * 0.3
    return (w * e * gain).astype(np.float32)


def kick(dur=0.22, gain=0.9):
    n = int(dur * SR)
    f = np.linspace(120, 45, n)                         # pitch drop
    ph = 2 * np.pi * np.cumsum(f) / SR
    e = np.exp(-np.linspace(0, 9, n))
    return (np.sin(ph) * e * gain).astype(np.float32)


# ------------------------------------------------------------------ SFX
def whoosh(dur=0.5, gain=0.5):
    n = int(dur * SR)
    noise = RNG.standard_normal(n).astype(np.float32)
    # sweep a resonant-ish band up then fade
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    sweep = np.cumsum(np.linspace(400, 2600, n)) / SR
    tone = np.sin(2 * np.pi * sweep)
    return ((0.6 * noise + 0.4 * tone) * env * gain).astype(np.float32)


def ding(freq=1320.0, dur=0.6, gain=0.5):
    n = int(dur * SR)
    e = np.exp(-np.linspace(0, 7, n))
    w = np.sin(2 * np.pi * freq * _t(n)) + 0.5 * np.sin(2 * np.pi * freq * 2 * _t(n))
    return (w * e * gain).astype(np.float32)


def pop(freq=660.0, dur=0.12, gain=0.5):
    n = int(dur * SR)
    e = np.exp(-np.linspace(0, 10, n))
    f = np.linspace(freq * 1.6, freq, n)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * e * gain).astype(np.float32)


def riser(dur=2.0, gain=0.5):
    n = int(dur * SR)
    noise = RNG.standard_normal(n).astype(np.float32)
    env = np.linspace(0, 1, n) ** 2
    sweep = np.cumsum(np.linspace(200, 4000, n)) / SR
    tone = np.sin(2 * np.pi * sweep)
    return ((0.5 * noise + 0.5 * tone) * env * gain).astype(np.float32)


# ------------------------------------------------------------------ the bed
# A bright, hopeful C-major loop: C - G - Am - F, with a build into `peak_t`.
PROG = [
    [hz("C", 4), hz("E", 4), hz("G", 4)],
    [hz("G", 3), hz("B", 3), hz("D", 4)],
    [hz("A", 3), hz("C", 4), hz("E", 4)],
    [hz("F", 3), hz("A", 3), hz("C", 4)],
]
MELODY = ["E", "G", "C", "D"]   # top-note hint per bar (octave 5)


def bed(duration, peak_t, bpm=100.0):
    """A music bed that rises into peak_t (the reveal) and resolves warm."""
    n = int(duration * SR)
    out = np.zeros(n + SR, np.float32)
    bar = 4 * 60.0 / bpm                       # one chord per bar (4 beats)
    beat = 60.0 / bpm

    t = 0.0
    k = 0
    while t < duration + bar:
        ch = PROG[k % len(PROG)]
        _place(out, pad_chord(ch, bar * 0.98, gain=0.22), t)
        # light plucked arpeggio, denser as we approach the peak
        dense = 0.4 + 0.6 * min(1.0, t / max(1e-3, peak_t))
        steps = 8
        for s in range(steps):
            if (s % 2 == 0) or RNG.random() < dense:
                note = ch[s % len(ch)] * (2 if s % 4 == 3 else 1)
                _place(out, pluck(note, beat * 0.5, gain=0.12 + 0.10 * dense),
                       t + s * beat / 2)
        # melody top note each bar, louder near peak
        mel = hz(MELODY[k % len(MELODY)], 5)
        _place(out, pluck(mel, beat * 1.2, gain=0.10 + 0.14 * dense), t + beat * 0.0)
        # kick enters in the second half / into the peak
        if t > peak_t * 0.45:
            for b in range(4):
                _place(out, kick(gain=0.5 + 0.3 * dense), t + b * beat)
        t += bar
        k += 1

    out = out[:n]
    # global build envelope: swell up to the peak, then settle (never silent)
    env = np.ones(n, np.float32)
    pk = int(peak_t * SR)
    if 0 < pk < n:
        env[:pk] = np.linspace(0.45, 1.0, pk) ** 1.3
        env[pk:] = np.linspace(1.0, 0.7, n - pk)
    out *= env
    # a riser + a sustained chord swell exactly into the reveal
    _place(out, riser(dur=min(2.2, peak_t * 0.5), gain=0.35), max(0.0, peak_t - 2.0))
    _place(out, pad_chord(PROG[0] + [hz("C", 5)], 3.0, gain=0.30), peak_t)
    # gentle master limiter
    peak = np.max(np.abs(out)) + 1e-9
    out = (out / peak) * 0.6
    return out.astype(np.float32)
