"""What If Lab long-form — MELODIC score + clean musical transitions (numpy only).

100% synthesised (oscillators + shaped envelopes), fully original and
royalty-free -> no Content-ID risk. Written to be CATCHY and WARM, not droney:
a gentle plucked arpeggio + soft pad + light bass pulse over emotional pop
progressions (Am-F-C-G in the minor sections, C-G-Am-F warm for the payoff).
Chapter changes use a clean musical LIFT (rising arpeggio + swell + a soft
sine landing), never a noise riser/boom.

    score(total, chapter_times, payoff_t, bpm) -> float32 mono @ SR (full bed)
    lift(dur), chime(), pop(), swell(dur)                       -> accent arrays
"""
import numpy as np
SR = 24000
RNG = np.random.default_rng(7)

def _t(n): return np.arange(n) / SR
A4 = 440.0
_N = {"C": -9, "D": -7, "E": -5, "F": -4, "G": -2, "A": 0, "B": 2}
def hz(name, octv=4):
    semi = _N[name[0]] + ("#" in name) - ("b" in name) + 12 * (octv - 4)
    return A4 * 2 ** (semi / 12)

def _place(buf, x, start):
    i = int(start * SR); j = min(len(buf), i + len(x))
    if 0 <= i < len(buf): buf[i:j] += x[: j - i]

# ---------------------------------------------------------------- instruments
def pluck(freq, dur, gain=0.5, bright=1.0):
    """Marimba/harp-ish: sine + a couple of harmonics, quick exp decay."""
    n = max(1, int(dur * SR))
    e = np.exp(-np.linspace(0, 6, n)).astype(np.float32)
    w = (np.sin(2 * np.pi * freq * _t(n))
         + 0.35 * bright * np.sin(2 * np.pi * freq * 2 * _t(n))
         + 0.16 * bright * np.sin(2 * np.pi * freq * 3 * _t(n)))
    # soft attack so it never clicks
    a = max(1, int(0.004 * SR)); e[:a] *= np.linspace(0, 1, a)
    return (w * e * gain).astype(np.float32)

def pad(freqs, dur, gain=0.3):
    n = max(1, int(dur * SR))
    atk, rel = int(0.5 * SR), int(0.9 * SR)
    env = np.ones(n, np.float32)
    env[:atk] = np.linspace(0, 1, atk)
    if rel < n: env[-rel:] = np.linspace(1, 0, rel)
    out = np.zeros(n, np.float32)
    for f in freqs:
        out += np.sin(2 * np.pi * f * _t(n)) * 0.6
        out += np.sin(2 * np.pi * f * 1.004 * _t(n)) * 0.4   # gentle detune width
    return (out * env * gain / max(1, len(freqs))).astype(np.float32)

def bass(freq, dur, gain=0.5):
    n = max(1, int(dur * SR))
    e = np.exp(-np.linspace(0, 3.2, n)).astype(np.float32)
    a = int(0.006 * SR); e[:a] *= np.linspace(0, 1, a)
    w = np.sin(2 * np.pi * freq * _t(n)) + 0.3 * np.sin(2 * np.pi * freq * 2 * _t(n))
    return (w * e * gain).astype(np.float32)

def _pulse(freq, dur, gain=0.3):
    """Soft heartbeat/kick (sine thump, not noise)."""
    n = max(1, int(dur * SR))
    f = np.linspace(freq, freq * 0.5, n)
    ph = 2 * np.pi * np.cumsum(f) / SR
    e = np.exp(-np.linspace(0, 9, n)).astype(np.float32)
    return (np.sin(ph) * e * gain).astype(np.float32)

# ---------------------------------------------------------------- progressions
MINOR = [["A", "C", "E"], ["F", "A", "C"], ["C", "E", "G"], ["G", "B", "D"]]   # Am-F-C-G
WARM  = [["C", "E", "G"], ["G", "B", "D"], ["A", "C", "E"], ["F", "A", "C"]]   # C-G-Am-F
# a singable lead line (scale degrees of the chord), per bar
LEAD_M = [["E5", "A5", "C6", "A5"], ["F5", "A5", "C6", "A5"],
          ["G5", "C6", "E6", "C6"], ["D5", "G5", "B5", "G5"]]
LEAD_W = [["G5", "C6", "E6", "G6"], ["D5", "G5", "B5", "D6"],
          ["E5", "A5", "C6", "E6"], ["C5", "F5", "A5", "C6"]]

def _note(spec):
    return hz(spec[:-1], int(spec[-1]))

def score(total, chapter_times, payoff_t, bpm=72.0):
    n = int(total * SR)
    out = np.zeros(n + SR, np.float32)
    beat = 60.0 / bpm
    bar = 4 * beat
    chs = sorted(chapter_times)
    t, k = 0.0, 0
    while t < total:
        warm = t >= payoff_t
        prog = WARM if warm else MINOR
        lead = LEAD_W if warm else LEAD_M
        ch = prog[k % 4]
        root = hz(ch[0], 2)
        # warm pad bed under the bar
        _place(out, pad([hz(x, 3) for x in ch], bar * 1.02, gain=0.16), t)
        # soft bass on beats 1 and 3
        _place(out, bass(root, beat * 1.6, gain=0.26), t)
        _place(out, bass(hz(ch[2], 2), beat * 1.4, gain=0.18), t + 2 * beat)
        # gentle pulse on every beat (momentum, very soft)
        for b in range(4):
            _place(out, _pulse(70, 0.16, gain=0.10), t + b * beat)
        # arpeggio / lead melody — the catchy top line (8th notes)
        line = lead[k % 4]
        for i in range(8):
            spec = line[i % 4]
            g = 0.16 if (i % 2 == 0) else 0.10
            _place(out, pluck(_note(spec), beat * 0.9, gain=g + 0.04 * warm), t + i * (beat / 2))
        t += bar; k += 1
    # clean musical lift into each chapter (no noise), kept gentle
    for ct in chs:
        warm = ct >= payoff_t
        ch = (WARM if warm else MINOR)[0]
        _place(out, lift(1.8, chord=ch, gain=0.34), max(0.0, ct - 1.4))
    out = out[:n]
    f = int(1.6 * SR)
    out[:f] *= np.linspace(0, 1, f); out[-f:] *= np.linspace(1, 0, f)
    peak = np.max(np.abs(out)) + 1e-9
    # kept deliberately low — the bed sits under the narration; swells are
    # added per-cue (payoff) so the music only rises when it needs to.
    return (out / peak * 0.32).astype(np.float32)

# ---------------------------------------------------------------- transitions / SFX
def lift(dur=1.8, chord=("C", "E", "G"), gain=0.34):
    """A rising arpeggio + swelling pad + a soft sine landing: the chapter turn."""
    n = int(dur * SR)
    out = np.zeros(n, np.float32)
    # swell pad underneath
    out += pad([hz(chord[0], 3), hz(chord[1], 3), hz(chord[2], 3)], dur, gain=0.5)[:n]
    # ascending harp run up two octaves, landing on the downbeat
    notes = []
    for octv in (4, 5):
        for name in chord:
            notes.append(hz(name, octv))
    notes.append(hz(chord[0], 6))
    span = dur * 0.72
    for i, fnote in enumerate(notes):
        st = span * (i / len(notes)) ** 1.1
        _place(out, pluck(fnote, 0.6, gain=0.22 * (0.7 + 0.3 * i / len(notes))), st)
    # soft sine "landing" at the end (a warm dum, not a boom)
    _place(out, bass(hz(chord[0], 2), 1.0, gain=0.5), dur * 0.72)
    # a bright bell to mark the turn
    _place(out, pluck(hz(chord[0], 6), 1.2, gain=0.18, bright=1.4), dur * 0.72)
    return (out * gain).astype(np.float32)

def swell(dur=1.4, gain=0.4, chord=("A", "C", "E")):
    return (pad([hz(chord[0], 3), hz(chord[1], 3), hz(chord[2], 4)], dur, gain=1.0) * gain).astype(np.float32)

def chime(gain=0.4, note=("C", 6)):
    """A clean reveal bell (two struck partials)."""
    n = int(1.1 * SR)
    f = hz(note[0], note[1])
    e = np.exp(-np.linspace(0, 5, n)).astype(np.float32)
    w = np.sin(2 * np.pi * f * _t(n)) + 0.4 * np.sin(2 * np.pi * f * 2.01 * _t(n))
    return (w * e * gain).astype(np.float32)

def pop(gain=0.35):
    """A soft, cute 'boing' for a Watt reaction (pitch blip up)."""
    n = int(0.18 * SR)
    f = np.linspace(380, 760, n)
    ph = 2 * np.pi * np.cumsum(f) / SR
    e = np.sin(np.linspace(0, np.pi, n)) ** 2
    return (np.sin(ph) * e * gain).astype(np.float32)
