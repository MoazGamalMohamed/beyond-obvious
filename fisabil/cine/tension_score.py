# -*- coding: utf-8 -*-
"""Clean, serious, cinematic SUSPENSE cue for «فيزياء الخطر» — free, synthesised with numpy, written as a WAV.
No noise/hiss (the earlier rain-hiss + white-noise crack read as "noisy"): everything here is harmonic.
A low minor-key string drone swells, a tense high line rises into the lightning STRIKE, a clean sub-boom + tonal
stab land on it, then a grave string pad resolves. Timed to the edit via build(duration, strike_time, out).

    python fisabil/cine/tension_score.py OUT.wav DURATION STRIKE_TIME
"""
import sys, wave
import numpy as np

SR = 44100


def _string(f0, t, detune=0.004, nharm=6):
    """A warm string/cello-like tone: a few detuned voices, harmonics rolled off 1/h. Purely harmonic (no noise)."""
    s = np.zeros_like(t)
    for v in (-detune, 0.0, detune):
        f = f0 * (1 + v)
        for h in range(1, nharm + 1):
            s += (1.0 / h) * np.sin(2 * np.pi * f * h * t)
    return s / (3 * nharm)


def _norm(x, peak=0.89):
    return x / (np.max(np.abs(x)) + 1e-9) * peak


def build(duration, strike, out):
    N = int(duration * SR); t = np.arange(N) / SR; mix = np.zeros(N)

    # 1) low minor-key drone (A minor: A1 55, C2 65.4, E2 82.4), swelling toward the strike, cut on it
    swell = np.clip(t / max(0.1, strike), 0, 1) ** 1.8
    # drone dips sharply on the strike but keeps a soft sustain (floor 0.18) so the music never vanishes
    gate = np.where(t < strike, 1.0, 0.18 + 0.82 * np.exp(-(t - strike) / 0.3))
    drone = _string(55.0, t) + 0.6 * _string(82.41, t) + 0.5 * _string(65.41, t)
    mix += drone * (0.06 + 0.30 * swell) * gate

    # 2) a tense high string line rising in the last ~3 s before the strike (dread, musical not noisy)
    r0 = max(0.0, strike - 3.0)
    tense = _string(220.0, t) + 0.7 * _string(233.08, t)       # A3 + a tense minor-2nd Bb3
    tenv = np.clip((t - r0) / max(0.1, strike - r0), 0, 1) ** 2 * (t < strike)
    mix += tense * tenv * 0.10

    # 3) a slow, soft heartbeat pulse accelerating toward the strike (clean sine thuds)
    b = strike
    while b > 0.4:
        i = int(b * SR); L = int(0.14 * SR); k = np.arange(min(L, N - i))
        if 0 <= i < N:
            mix[i:i + len(k)] += 0.14 * np.exp(-k / (0.05 * SR)) * np.sin(2 * np.pi * 60 * k / SR)
        b -= max(0.30, (b / strike) * 0.8)

    # 4) clean IMPACT on the strike: sub-boom + a low tonal brass-like stab (no white noise)
    si = int(strike * SR)
    if si < N:
        k = np.arange(N - si)
        boom = np.exp(-k / (0.38 * SR)) * np.sin(2 * np.pi * 48 * k / SR)
        stab = np.exp(-k / (0.13 * SR)) * (np.sin(2 * np.pi * 110 * k / SR) + 0.5 * np.sin(2 * np.pi * 220 * k / SR))
        mix[si:] += 0.55 * boom + 0.28 * stab

    # 5) grave resolving string pad after the strike (A minor, higher octave), slow and serious, present
    p0 = strike + 0.25
    penv = np.clip((t - p0) / 1.3, 0, 1) * np.clip((duration - t) / 1.6, 0, 1)
    pad = _string(110.0, t) + 0.7 * _string(130.81, t) + 0.6 * _string(164.81, t)
    mix += pad * penv * 0.19

    # 6) light clean reverb (a few decaying taps — space, no hiss)
    rev = np.zeros(N)
    for d_ms, g in [(37, 0.30), (53, 0.24), (79, 0.18), (113, 0.13), (170, 0.09)]:
        d = int(d_ms / 1000 * SR)
        if d < N: rev[d:] += g * mix[:N - d]
    mix = mix + 0.34 * rev

    # gentle global fades, normalise
    fin = np.clip(t / 0.8, 0, 1); fout = np.clip((duration - t) / 1.3, 0, 1)
    mix = _norm(mix * fin * fout)

    pcm = (mix * 32767).astype(np.int16)
    with wave.open(out, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print("[score] wrote %s  dur=%.1fs strike=%.2fs (clean, no-noise)" % (out, duration, strike))


if __name__ == "__main__":
    build(float(sys.argv[2]), float(sys.argv[3]), sys.argv[1])
