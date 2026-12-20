# -*- coding: utf-8 -*-
"""Sound for every 3D what-if episode: an original marimba/pluck/bell score + a synthesised ambience.
No pads, no voices, no risers (moaz Dec 20). Shaped by the episode meta (written by render.js next to the video):
hook, tape-rewind, build, a breath of silence before the reveal stage, bright bell on it, gentle outro.
  python audio.py META.json OUT.wav
"""
import os, sys
import numpy as np
SR = 44100


def write_wav(path, x):
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


def finish_mix(x, dur, fade_out=0.8):
    n = int(dur * SR)
    out = x[:n].copy()
    k = np.arange(len(out)) / SR
    out *= (np.clip(k / 0.03, 0, 1) * np.clip((dur - k) / fade_out, 0, 1))[:, None]
    return np.tanh(out * 1.1) / 1.1
import json
BEAT = 0.5                      # 120 BPM
KEYS = {"coins": 3, "birds": 0, "bees": 2, "wind": -3, "crowd": 5, "rain": -5, "water": 7, "space": -2}


def note(f, dur, kind):
    n = int(dur * SR)
    t = np.arange(n) / SR
    if kind == "marimba":
        y = np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + 0.25 * np.sin(2 * np.pi * f * 3.9 * t) * np.exp(-t * 30)
    elif kind == "pluck":
        y = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 11)
    elif kind == "bass":
        y = np.sin(2 * np.pi * f * t) * np.exp(-t * 3.5) + 0.2 * np.sin(4 * np.pi * f * t) * np.exp(-t * 6)
    else:  # bell
        y = sum(w * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, w, d in ((1, 1, 2.5), (2.76, 0.4, 5), (5.4, 0.2, 9)))
    return (y * np.minimum(1, t / 0.004)).astype(np.float32)


def bird(seed):
    """Short two-note chirp (sine with fast pitch wobble)."""
    r = np.random.default_rng(seed)
    out = []
    for _ in range(r.integers(2, 5)):
        d = r.uniform(0.05, 0.11)
        n = int(d * SR)
        t = np.arange(n) / SR
        f0 = r.uniform(2800, 4200)
        f = f0 + 900 * np.sin(2 * np.pi * r.uniform(18, 30) * t) - 1200 * t / d
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2
        out += [y, np.zeros(int(r.uniform(0.03, 0.08) * SR))]
    return (np.concatenate(out) * 0.05).astype(np.float32)


def rustle(dur, seed):
    from scipy.signal import butter, sosfilt
    n = int(dur * SR)
    x = np.random.default_rng(seed).standard_normal(n)
    x = sosfilt(butter(2, [1500, 6000], "bandpass", fs=SR, output="sos"), x)
    env = 0.5 + 0.5 * np.sin(2 * np.pi * np.arange(n) / SR * 0.35) ** 2
    return (x * env * 0.012).astype(np.float32)


def buzz(dur, seed):
    """Soft bee hum swarm: a few detuned saw-ish tones, slowly wobbling."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    r = np.random.default_rng(seed)
    y = np.zeros(n)
    for _ in range(5):
        f = r.uniform(200, 260) * (1 + 0.02 * np.sin(2 * np.pi * r.uniform(0.3, 1.2) * t + r.uniform(0, 6)))
        ph = 2 * np.pi * np.cumsum(f) / SR
        y += np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)
    return (y * 0.0025).astype(np.float32)


def noise_bed(dur, seed, lo, hi, vol, rate=0.35):
    from scipy.signal import butter, sosfilt
    n = int(dur * SR)
    x = np.random.default_rng(seed).standard_normal(n)
    x = sosfilt(butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), x)
    env = 0.5 + 0.5 * np.sin(2 * np.pi * np.arange(n) / SR * rate) ** 2
    return (x * env * vol).astype(np.float32)


def main(meta_path, path):
    M = json.load(open(meta_path))
    global DUR, REW0, REW1, START, REVEAL, ASK
    DUR = M["dur"]
    REW0, REW1 = M["rew"]
    START = REW1
    REVEAL = M.get("reveal") or (DUR - 11.5)
    ASK = M["ask"]
    amb = M.get("sound", "birds")
    tr = KEYS.get(amb, 0)
    n = int((DUR + 1) * SR)
    out = np.zeros((n, 2), np.float32)

    def add(t0, y, pan=0.0, g=1.0):
        i = int(t0 * SR)
        y = y[:max(0, n - i)] * g
        out[i:i + len(y), 0] += y * (1 - pan) * 0.7
        out[i:i + len(y), 1] += y * (1 + pan) * 0.7

    hz = lambda m: 440 * 2 ** ((m + tr - 69) / 12)
    chords = [(60, 64, 67), (55, 59, 62), (57, 60, 64), (53, 57, 60)]        # C G Am F
    arp = [0, 1, 2, 1, 2, 0, 1, 2]
    mel = [72, 74, 76, None, 79, 76, 74, None, 72, 74, 76, 79, 81, None, 79, None]
    k, t = 0, 0.0
    while t < DUR:
        e = k % 8
        ch = chords[int(t / (4 * BEAT)) % 4]
        rew = REW0 <= t < REW1
        hush = REVEAL - 0.5 <= t < REVEAL
        if not rew and not hush:
            build = 0 if t < 8 else 1 if t < 18.5 else 2
            add(t, note(hz(ch[arp[e]] + 12), 0.6, "marimba"), pan=0.25 * (1 if e % 2 else -1), g=0.2)
            if t >= START and e in (0, 4):
                add(t, note(hz(ch[0] - 24), 0.9, "bass"), g=0.28)
            if build >= 1 and e in (0, 3, 6):
                add(t, note(hz(ch[0] + 24), 0.3, "pluck"), pan=-0.3, g=0.09)
            if (t < REW0 or t >= REVEAL) and k % 2 == 0:
                m = mel[(k // 2) % 16]
                if m is not None:
                    add(t, note(hz(m), 0.8, "bell"), pan=0.1, g=0.08 if t < REVEAL else 0.11)
        t += BEAT / 2
        k += 1
    # tape rewind: fast descending plucks
    for j in range(16):
        add(REW0 + j * 0.075, note(hz(96 - j * 2), 0.12, "pluck"), pan=0.3 * np.sin(j), g=0.08)
    add(REVEAL, note(hz(84), 2.0, "bell"), g=0.16)
    add(REVEAL, note(hz(88), 2.0, "bell"), g=0.10)
    add(ASK, note(hz(79), 1.5, "bell"), g=0.10)
    # ambience
    rng = np.random.default_rng(3)
    if amb in ("birds", "bees"):
        out[:, 0] += rustle(DUR + 1, 1)
        out[:, 1] += rustle(DUR + 1, 2)
        for j in range(30 if amb == "birds" else 10):
            tb = rng.uniform(0.2, DUR - 1)
            if REW0 <= tb < REW1 + 0.5:
                continue
            add(tb, bird(j), pan=rng.uniform(-0.8, 0.8), g=0.6 + (tb > 18) * 0.6)
    if amb == "bees":
        b = buzz(DUR + 1, 4)
        k = np.clip((np.arange(len(b)) / SR - 14) / 6, 0, 1)
        out[:, 0] += b * k
        out[:, 1] += buzz(DUR + 1, 5) * k
    if amb == "wind":
        out[:, 0] += noise_bed(DUR + 1, 1, 200, 900, 0.02, 0.15)
        out[:, 1] += noise_bed(DUR + 1, 2, 200, 900, 0.02, 0.12)
    if amb == "rain":
        out[:, 0] += noise_bed(DUR + 1, 1, 2000, 9000, 0.012, 0.2)
        out[:, 1] += noise_bed(DUR + 1, 2, 2000, 9000, 0.012, 0.2)
    if amb == "water":
        out[:, 0] += noise_bed(DUR + 1, 1, 150, 700, 0.018, 0.25)
        out[:, 1] += noise_bed(DUR + 1, 2, 150, 700, 0.018, 0.22)
    if amb == "coins":
        for j in range(140):
            tb = rng.uniform(8.0, DUR - 1)
            if REVEAL - 0.5 <= tb < REVEAL:
                continue
            f = rng.uniform(2600, 5200)
            nn = int(0.12 * SR)
            tt = np.arange(nn) / SR
            y = (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.76 * tt)) * np.exp(-tt * 40)
            add(tb, y.astype(np.float32), pan=rng.uniform(-0.9, 0.9), g=0.025)
    if amb == "rumble":                                   # deep ground rumble that grows with the story
        k = np.clip((np.arange(int((DUR + 1) * SR)) / SR - 8) / 14, 0, 1).astype(np.float32) ** 1.5
        out[:, 0] += noise_bed(DUR + 1, 1, 30, 160, 0.09, 1.3) * k
        out[:, 1] += noise_bed(DUR + 1, 2, 30, 160, 0.09, 1.1) * k
    if amb == "crowd":
        out[:, 0] += noise_bed(DUR + 1, 1, 300, 2500, 0.012, 0.5)
        out[:, 1] += noise_bed(DUR + 1, 2, 300, 2500, 0.012, 0.45)
    write_wav(path, finish_mix(out, DUR))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
