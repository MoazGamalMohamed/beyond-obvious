"""Small synthesized sound effects (no samples, no licences): cartoon whoosh / pop / clang / splash ...

Every function returns a mono float32 array at SR, peak about 1.0. mix.py scales them.
Kept soft and short on purpose: the voice must always sit on top.
"""
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
_rng = np.random.default_rng(7)


def _t(d):
    return np.arange(int(d * SR)) / SR


def _env(n, a=0.005, r=None, shape=4.0):
    """attack a seconds, then exponential decay (shape = decays per clip)."""
    t = np.arange(n) / SR
    e = np.exp(-shape * t / (n / SR))
    na = max(1, int(a * SR))
    e[:na] *= np.linspace(0, 1, na)
    return e


def _bp(x, lo, hi, order=2):
    sos = butter(order, [lo, hi], btype="band", fs=SR, output="sos")
    return sosfilt(sos, x)


def _lp(x, f, order=2):
    return sosfilt(butter(order, f, btype="low", fs=SR, output="sos"), x)


def _hp(x, f, order=2):
    return sosfilt(butter(order, f, btype="high", fs=SR, output="sos"), x)


def _norm(x, peak=1.0):
    m = np.max(np.abs(x)) + 1e-9
    return (x / m * peak).astype(np.float32)


def _sweep_noise(d, f0, f1, q=0.6):
    """noise through a band-pass whose centre glides f0 -> f1 (block-wise)."""
    n = int(d * SR)
    x = _rng.standard_normal(n)
    out = np.zeros(n)
    blk = 1024
    for i in range(0, n, blk):
        u = i / n
        fc = f0 * (f1 / f0) ** u
        lo, hi = fc * (1 - q / 2), min(fc * (1 + q / 2), SR / 2 - 100)
        seg = x[max(0, i - 2048): i + blk]
        y = _bp(seg, lo, hi)
        out[i: i + blk] = y[-len(out[i: i + blk]):]
    return out


def whoosh(d=0.38):
    n = int(d * SR)
    x = _sweep_noise(d, 500, 2600, 0.9)
    e = np.sin(np.pi * np.linspace(0, 1, n)) ** 1.6
    return _norm(x * e)


def pop(d=0.12):
    t = _t(d)
    f = 900 * np.exp(-t * 30) + 280
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(len(t), 0.002, shape=6)
    return _norm(x)


def boing(d=0.55):
    t = _t(d)
    f = 180 + 220 * np.exp(-t * 4) + 40 * np.sin(2 * np.pi * 14 * t) * np.exp(-t * 3)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(len(t), 0.003, shape=4)
    return _norm(x)


def clang(d=0.6):
    t = _t(d)
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * k)
            for f, a, k in ((523, 1.0, 9), (1311, 0.5, 13), (2093, 0.35, 18), (2950, 0.2, 24)))
    hit = _hp(_rng.standard_normal(len(t)), 2000) * np.exp(-t * 90) * 0.4
    return _norm(x + hit)


def ding(d=1.2):
    t = _t(d)
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * k)
            for f, a, k in ((1568, 1.0, 3.5), (3136, 0.35, 6), (2350, 0.25, 5)))
    return _norm(x * _env(len(t), 0.002, shape=1))


def tick(d=0.06):
    t = _t(d)
    x = np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 120)
    return _norm(x)


def thud(d=0.45):
    t = _t(d)
    f = 95 * np.exp(-t * 6) + 45
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
    x += _lp(_rng.standard_normal(len(t)), 400) * np.exp(-t * 40) * 0.5
    return _norm(x)


def boom(d=1.4):
    t = _t(d)
    f = 70 * np.exp(-t * 2) + 32
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3)
    x += _lp(_rng.standard_normal(len(t)), 300) * np.exp(-t * 5) * 0.6
    return _norm(x)


def rumble(d=1.6):
    n = int(d * SR)
    x = _lp(_rng.standard_normal(n), 160, 3)
    e = np.sin(np.pi * np.linspace(0, 1, n)) ** 0.8
    return _norm(x * e)


def splash(d=0.9):
    t = _t(d)
    x = _bp(_rng.standard_normal(len(t)), 600, 6000) * np.exp(-t * 6)
    for k in range(9):                      # droplets
        t0 = 0.08 + 0.07 * k + 0.03 * _rng.random()
        m = t >= t0
        tt = t[m] - t0
        x[m] += 0.25 * np.sin(2 * np.pi * (700 + 900 * _rng.random()) * tt * (1 + 6 * tt)) * np.exp(-tt * 40)
    return _norm(x * _env(len(t), 0.004, shape=1.5))


def bubble(d=0.7, n=6):
    t = _t(d)
    x = np.zeros(len(t))
    for k in range(n):
        t0 = k * d / (n + 1) + 0.02 * _rng.random()
        m = t >= t0
        tt = t[m] - t0
        f0 = 350 + 400 * _rng.random()
        x[m] += np.sin(2 * np.pi * f0 * tt * (1 + 18 * tt)) * np.exp(-tt * 35)
    return _norm(x)


def fizz(d=1.4):
    n = int(d * SR)
    x = _hp(_rng.standard_normal(n), 3500) * (_rng.random(n) > 0.985)
    x = _lp(x, 9000) + 0.15 * _hp(_rng.standard_normal(n), 5000)
    e = np.exp(-np.linspace(0, 2.2, n))
    e[:200] *= np.linspace(0, 1, 200)
    return _norm(x * e)


def air(d=1.2):
    n = int(d * SR)
    x = _bp(_rng.standard_normal(n), 900, 5000)
    e = np.sin(np.pi * np.linspace(0, 1, n)) ** 0.7
    return _norm(x * e)


def leak(d=1.6):
    n = int(d * SR)
    x = _bp(_rng.standard_normal(n), 2500, 7000) * (0.7 + 0.3 * np.sin(np.linspace(0, 40, n)))
    e = np.minimum(1, np.linspace(0, 6, n)) * np.minimum(1, np.linspace(6, 0, n))
    return _norm(x * e)


def pump(d=1.6, beats=4):
    out = np.zeros(int(d * SR))
    for k in range(beats):
        s = thud(0.3) * 0.8 + air(0.3) * 0.25
        i = int(k * d / beats * SR)
        out[i: i + len(s)] += s[: len(out) - i]
    return _norm(out)


def dig(d=0.35):
    t = _t(d)
    x = _bp(_rng.standard_normal(len(t)), 200, 2500) * np.exp(-t * 14)
    x += np.sin(2 * np.pi * 140 * t) * np.exp(-t * 25) * 0.6
    return _norm(x)


def pour(d=1.6):
    n = int(d * SR)
    x = _bp(_rng.standard_normal(n), 150, 900)
    g = 0.6 + 0.4 * np.sin(2 * np.pi * 7 * np.arange(n) / SR + 2 * np.sin(np.arange(n) / SR * 3))
    e = np.minimum(1, np.linspace(0, 5, n)) * np.minimum(1, np.linspace(5, 0, n))
    return _norm(x * g * e)


def sting(d=1.6):
    """a short dramatic minor chord stab (soft attack, long tail)."""
    t = _t(d)
    x = np.zeros(len(t))
    for f in (196.0, 233.1, 293.7, 392.0):          # G minor
        for h, a in ((1, 1.0), (2, 0.35), (3, 0.18)):
            x += a * np.sin(2 * np.pi * f * h * t + 0.3 * np.sin(2 * np.pi * 5 * t))
    e = np.minimum(1, t / 0.02) * np.exp(-t * 2.2)
    return _norm(_lp(x, 3000) * e)


def groan(d=0.9):
    t = _t(d)
    f = 210 - 90 * t / d
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)
    e = np.sin(np.pi * np.linspace(0, 1, len(t))) ** 0.6
    return _norm(_lp(x, 1500) * e)


def buzz(d=0.45):
    """wrong-answer buzzer: two short low square-ish pulses."""
    t = _t(d)
    x = np.tanh(3.0 * np.sin(2 * np.pi * 150 * t)) + 0.5 * np.tanh(3.0 * np.sin(2 * np.pi * 225 * t))
    e = ((t % 0.22) < 0.17).astype(float) * np.exp(-1.5 * t / d)
    return _norm(_lp(x, 2200) * e)


def riser(d=1.8):
    n = int(d * SR)
    x = _sweep_noise(d, 300, 5000, 0.7)
    t = _t(d)
    f = 220 * (4 ** (t / d))
    x = x * 0.7 + 0.35 * np.sin(2 * np.pi * np.cumsum(f) / SR)
    e = (np.arange(n) / n) ** 2
    e[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))
    return _norm(x * e)


def laugh(d=1.0, n=5):
    """cartoon crowd 'ha-ha' made of short vowel-ish formant pulses."""
    out = np.zeros(int(d * SR))
    for k in range(n):
        s = _t(0.13)
        f0 = 200 + 30 * _rng.random() - 8 * k
        src = np.sign(np.sin(2 * np.pi * f0 * s)) * 0.5
        v = _bp(src, 600, 1400) + 0.5 * _bp(src, 1000, 2500)
        v *= np.sin(np.pi * np.linspace(0, 1, len(s))) ** 0.5
        i = int(k * d / n * SR)
        out[i: i + len(v)] += v[: len(out) - i]
    return _norm(out)


def camel(d=0.9):
    """a low grumbly camel 'hurr' (pitch wobble through a nasal band)."""
    t = _t(d)
    f = 110 + 25 * np.sin(2 * np.pi * 9 * t) - 30 * t
    ph = 2 * np.pi * np.cumsum(f) / SR
    src = np.sign(np.sin(ph)) * 0.6 + 0.3 * _rng.standard_normal(len(t)) * 0.2
    x = _bp(src, 250, 900) + 0.4 * _bp(src, 1200, 2200)
    e = np.sin(np.pi * np.linspace(0, 1, len(t))) ** 0.5
    return _norm(x * e)


def coins(d=0.8, n=7):
    out = np.zeros(int(d * SR))
    for k in range(n):
        s = ding(0.25) * 0.6
        s[:1920] += tick(0.04) * 0.3
        i = int((k * d / (n + 1) + 0.02 * _rng.random()) * SR)
        out[i: i + len(s)] += s[: len(out) - i]
    return _norm(out)


def stamp(d=0.5):
    x = thud(0.35) * 0.8
    x[:2880] += tick(0.06) * 0.4
    return _norm(x)


def countdown(d=0.25):
    t = _t(d)
    return _norm(np.sin(2 * np.pi * 880 * t) * np.exp(-t * 14))


FX = {name: fn for name, fn in globals().items()
      if callable(fn) and not name.startswith("_") and name not in ("butter", "sosfilt")}


def make(name):
    return FX[name]()


if __name__ == "__main__":     # write every effect to a folder to audition
    import os
    import sys
    import wave
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/sfx"
    os.makedirs(out, exist_ok=True)
    for k in FX:
        x = (make(k) * 0.8 * 32767).astype(np.int16)
        with wave.open(os.path.join(out, k + ".wav"), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes(x.tobytes())
    print(sorted(FX))
