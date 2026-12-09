# -*- coding: utf-8 -*-
"""Procedural SUSPENSE score for the «فيزياء الخطر» tension edit — free, synthesised with numpy, written as a WAV.
It is timed to the edit: a low drone swells, a riser sweeps up into the lightning STRIKE, a boom/impact lands on the
strike, then a warm pad resolves (relief) under rain hiss. build(duration, strike_time, out) writes the WAV.

    python fisabil/cine/tension_score.py OUT.wav DURATION STRIKE_TIME
"""
import sys, wave
import numpy as np

SR = 44100


def _norm(x, peak=0.89):
    m = np.max(np.abs(x)) + 1e-9
    return x / m * peak


def _sweep(t, f0, f1, t0, t1):
    """phase-continuous sine sweep f0->f1 over [t0,t1], silent outside."""
    out = np.zeros_like(t)
    m = (t >= t0) & (t < t1)
    if not m.any():
        return out
    tt = t[m]; u = (tt - t0) / (t1 - t0)
    freq = f0 * (f1 / f0) ** u
    dt = 1.0 / SR
    phase = 2 * np.pi * np.cumsum(freq) * dt
    out[m] = np.sin(phase)
    return out


def build(duration, strike, out):
    N = int(duration * SR); t = np.arange(N) / SR
    mix = np.zeros(N)

    # 1) low detuned drone, swelling toward the strike, then pulled down after it
    swell = np.clip(t / max(0.1, strike), 0, 1) ** 1.6
    after = np.clip(1 - (t - strike) / 1.2, 0.25, 1); after[t < strike] = 1
    drone = (np.sin(2 * np.pi * 55.0 * t) + np.sin(2 * np.pi * 55.4 * t) + 0.5 * np.sin(2 * np.pi * 110.0 * t))
    mix += drone * (0.07 + 0.20 * swell) * after

    # 2) a soft ticking pulse that accelerates toward the strike (unease)
    pulse = np.zeros(N); b = strike
    while b > 0.3:
        i = int(b * SR); L = int(0.05 * SR)
        if 0 <= i < N:
            seg = np.exp(-np.arange(min(L, N - i)) / (0.012 * SR)) * np.sin(2 * np.pi * 150 * np.arange(min(L, N - i)) / SR)
            mix[i:i + len(seg)] += 0.18 * seg
        b -= max(0.22, (b / strike) * 0.7)   # intervals shorten as we approach

    # 3) riser sweep into the strike (200 Hz -> 2.2 kHz over 2.4 s), volume rising
    r0 = max(0.0, strike - 2.4)
    riser = _sweep(t, 200, 2200, r0, strike)
    renv = np.clip((t - r0) / max(0.1, strike - r0), 0, 1) ** 2; renv[t >= strike] = 0
    mix += riser * renv * 0.22

    # 4) IMPACT on the strike: sub boom + bright noise crack + tail
    si = int(strike * SR)
    if si < N:
        L = N - si; k = np.arange(L)
        boom = np.exp(-k / (0.25 * SR)) * np.sin(2 * np.pi * 42 * k / SR)                 # sub thud
        crack = np.exp(-k / (0.03 * SR)) * np.random.uniform(-1, 1, L)                     # transient crack
        tail = np.exp(-k / (0.9 * SR)) * np.sin(2 * np.pi * 70 * k / SR)                    # low tail
        mix[si:] += 0.6 * boom + 0.33 * crack + 0.2 * tail

    # 5) relief pad after the strike: warm major triad fading in, gentle
    p0 = strike + 0.25
    penv = np.clip((t - p0) / 1.4, 0, 1) * np.clip(1 - (t - (duration - 1.6)) / 1.6, 0, 1)
    pad = sum(np.sin(2 * np.pi * f * t) for f in (196.0, 246.9, 293.7))                    # G major-ish
    mix += pad * penv * 0.07

    # 6) rain hiss bed (band-limited noise), quiet, present throughout
    noise = np.random.uniform(-1, 1, N)
    kern = np.ones(40) / 40
    hiss = np.convolve(noise, kern, "same") - np.convolve(noise, np.ones(400) / 400, "same")
    mix += hiss * 0.05

    # gentle global fade in/out
    fin = np.clip(t / 0.6, 0, 1); fout = np.clip((duration - t) / 1.2, 0, 1)
    mix = _norm(mix * fin * fout)

    pcm = (mix * 32767).astype(np.int16)
    with wave.open(out, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print("[score] wrote %s  dur=%.1fs strike=%.2fs" % (out, duration, strike))


if __name__ == "__main__":
    build(float(sys.argv[2]), float(sys.argv[3]), sys.argv[1])
