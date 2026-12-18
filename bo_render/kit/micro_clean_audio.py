"""Clean audio for the ultra-shorts (BO, WL, IZ) from February 2027.

A port of the long-form clean mix (Dec 9, lf_core.duck_gain / lf_score.band and
tonal SFX) to the 6-7 s micros. moaz heard background "noise" in the ultra-shorts;
the measured causes were:
  * SFX built from white noise (whoosh, riser, swish, impact, boom, drumroll):
    every cut carried a short hiss burst;
  * a fast (90-120 ms) ducking envelope that rippled with each syllable, so the
    bed "pumped" and smeared into hiss;
  * a bed normalised to its own peak, only a few dB under the voice, with a
    45-120 Hz kick (rumble) and a noise riser baked into it.

The clean mix sets every layer RELATIVE to the narration's own RMS:
  bed in pauses          BED_GAP_DB  = -15 dB re voice
  bed under the voice    BED_GAP_DB + BED_DUCK_DB = -24 dB re voice
  bed in the music-only tail (follow nudge)  lifted by TAIL_LIFT_DB to -9 dB
(broadcast practice keeps music 20-25 dB under a voice-over), uses a slow
side-chain duck (look-ahead 0.12 s, hold 0.45 s, attack 0.12 s, release 0.6 s,
no pumping), band-limits the bed to 140 Hz - 7 kHz (4th order: no rumble, no hiss band),
fades every TTS line (6 ms in / 40 ms out, no clicks) and uses TONAL SFX only.
Checked by audio_qa_micro.py on the final mp4.
"""
import numpy as np

BED_GAP_DB = -15.0
BED_DUCK_DB = -9.0
TAIL_LIFT_DB = 6.0
BED_BAND = (140.0, 7000.0)
SFX_GAIN = 0.14           # SFX bus (long-form 0.5): micro accents sit in the short gaps, >= 6 dB under the voice


# ------------------------------------------------------------------ filters / envelopes
def band(x, sr, lo=None, hi=None, order=2):
    """Zero-phase Butterworth-shaped band limit in the frequency domain."""
    x = np.asarray(x, np.float32)
    if len(x) == 0 or (lo is None and hi is None):
        return x
    X = np.fft.rfft(x.astype(np.float64))
    f = np.fft.rfftfreq(len(x), 1.0 / sr)
    g = np.ones_like(f)
    if lo:
        r = np.where(f > 0, lo / np.maximum(f, 1e-9), 1e9)
        g *= 1.0 / np.sqrt(1.0 + r ** (2 * order))
    if hi:
        g *= 1.0 / np.sqrt(1.0 + (f / hi) ** (2 * order))
    return np.fft.irfft(X * g, n=len(x)).astype(np.float32)


def edge_fade(a, sr, fin=0.006, fout=0.04):
    """Short fades on a TTS line so it never starts or stops with a click."""
    a = np.array(a, np.float32, copy=True)
    i, o = min(len(a), int(fin * sr)), min(len(a), int(fout * sr))
    if i > 1:
        a[:i] *= np.linspace(0, 1, i, dtype=np.float32)
    if o > 1:
        a[-o:] *= np.linspace(1, 0, o, dtype=np.float32)
    return a


def duck_gain(dia, sr, duck_db=BED_DUCK_DB, hop=0.01, hold=0.45, look=0.12,
              attack=0.12, release=0.60):
    """Side-chain gain for the bed (same as lf_core.duck_gain): down while the voice
    speaks, with look-ahead, hold and slow attack/release. Returns (gain, voice_rms)."""
    h = max(1, int(hop * sr)); m = len(dia) // h
    fr = np.sqrt(np.mean(dia[: m * h].reshape(m, h).astype(np.float64) ** 2, axis=1) + 1e-12)
    ref = np.sqrt(np.mean(fr[fr > 1e-4] ** 2)) if np.any(fr > 1e-4) else 1.0
    act = fr > ref * 10 ** (-30 / 20)
    hk, lk = int(hold / hop), int(look / hop)
    idx = np.where(act)[0]
    on = np.zeros(m + 1, np.int32)
    if len(idx):
        np.add.at(on, np.clip(idx - lk, 0, m), 1)
        np.add.at(on, np.clip(idx + hk + 1, 0, m), -1)
    act = np.cumsum(on)[:m] > 0
    tgt = np.where(act, 10 ** (duck_db / 20), 1.0)
    g = np.empty(m); cur = float(tgt[0]) if m else 1.0
    ka, kr = 1 - np.exp(-hop / attack), 1 - np.exp(-hop / release)
    for i in range(m):
        cur += (tgt[i] - cur) * (ka if tgt[i] < cur else kr)
        g[i] = cur
    x = (np.arange(len(dia)) + 0.5) / h - 0.5
    return (np.interp(x, np.arange(m), g, left=g[0] if m else 1.0,
                      right=g[-1] if m else 1.0).astype(np.float32), float(ref))


def tail_lift(n, sr, t0, lift_db=TAIL_LIFT_DB, ramp=0.5):
    """Gain that rises from 1 to +lift_db over `ramp` s from t0 (music-only tail)."""
    t = np.arange(n) / sr
    k = np.clip((t - t0) / ramp, 0, 1)
    k = k * k * (3 - 2 * k)
    return (10 ** (lift_db * k / 20)).astype(np.float32)


# ------------------------------------------------------------------ tonal SFX (no noise)
def _t(n, sr):
    return np.arange(n) / sr


def _att(n, sr, a=0.006):
    return np.minimum(1.0, np.arange(n) / max(1, a * sr))


def whoosh(sr, dur=0.45, gain=0.5, f0=300, f1=1200):
    n = int(dur * sr)
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    ph = 2 * np.pi * np.cumsum(np.linspace(f0, f1, n)) / sr
    return ((np.sin(ph) + 0.25 * np.sin(2 * ph)) / 1.25 * env * gain * 0.6).astype(np.float32)


def rewind(sr, dur=0.4, gain=0.5):
    n = int(dur * sr)
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    f = np.linspace(1400, 300, n) * (1 + 0.06 * np.sin(2 * np.pi * 18 * _t(n, sr)))
    return (np.sin(2 * np.pi * np.cumsum(f) / sr) * env * gain * 0.6).astype(np.float32)


def swish(sr, dur=0.16, gain=0.5):
    n = int(dur * sr)
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    return (np.sin(2 * np.pi * np.cumsum(np.linspace(700, 1800, n)) / sr) * env * gain * 0.5).astype(np.float32)


def riser(sr, dur=1.4, gain=0.5):
    n = int(dur * sr)
    env = np.linspace(0, 1, n) ** 2
    ph = 2 * np.pi * np.cumsum(np.geomspace(180, 1400, n)) / sr
    return ((np.sin(ph) + 0.3 * np.sin(2 * ph)) / 1.3 * env * gain).astype(np.float32)


def impact(sr, dur=0.6, gain=0.9):
    """Tonal thump: a falling 220 -> 110 Hz tone plus a short 260 Hz body (no noise,
    nothing below ~110 Hz so it does not read as rumble)."""
    n = int(dur * sr)
    ph = 2 * np.pi * np.cumsum(np.linspace(220, 110, n)) / sr
    e = np.exp(-np.linspace(0, 7, n)) * _att(n, sr)
    body = np.sin(2 * np.pi * 260 * _t(n, sr)) * np.exp(-np.linspace(0, 28, n)) * 0.35 * _att(n, sr)
    return (((np.sin(ph) + 0.4 * np.sin(2 * ph)) * e + body) * gain * 0.7).astype(np.float32)


def boom(sr, dur=1.2, gain=0.9):
    a = impact(sr, 0.6, gain)
    n = int(dur * sr)
    tail = (np.sin(2 * np.pi * 147 * _t(n, sr)) + 0.5 * np.sin(2 * np.pi * 220 * _t(n, sr)))
    tail = tail * np.exp(-np.linspace(0, 5, n)) * _att(n, sr, 0.02) * 0.18 * gain
    out = tail.astype(np.float32); out[:len(a)] += a
    return out


def pop(sr, freq=660.0, dur=0.12, gain=0.5):
    n = int(dur * sr)
    f = np.linspace(freq * 1.6, freq, n)
    return (np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-np.linspace(0, 10, n)) * _att(n, sr, 0.002)
            * gain).astype(np.float32)


def ding(sr, freq=1320.0, dur=0.6, gain=0.5):
    n = int(dur * sr); t = _t(n, sr)
    w = np.sin(2 * np.pi * freq * t) + 0.5 * np.sin(2 * np.pi * 2 * freq * t)
    return (w * np.exp(-np.linspace(0, 7, n)) * _att(n, sr, 0.002) * gain).astype(np.float32)


def drumroll(sr, dur=1.2, gain=0.55):
    """Tonal tom roll (accelerating, crescendo), no snare noise."""
    n = int(dur * sr); out = np.zeros(n + int(0.1 * sr), np.float32)
    hl = int(0.06 * sr); e = np.exp(-np.arange(hl) / (0.014 * sr)) * _att(hl, sr, 0.002)
    t = 0.0; k = 0
    while t < dur:
        rate = 13 + 11 * (t / dur); amp = 0.25 + 0.75 * (t / dur) ** 1.6
        f = 196 if k % 2 == 0 else 233
        hit = (np.sin(2 * np.pi * f * _t(hl, sr)) + 0.3 * np.sin(2 * np.pi * 2.7 * f * _t(hl, sr))) * e * amp
        i = int(t * sr); out[i:i + hl] += hit[: len(out) - i]
        t += 1.0 / rate; k += 1
    return out * gain


def kick(sr, dur=0.18, gain=0.9):
    """Softer bed kick (150 -> 75 Hz); the bed band-limit takes the rest."""
    n = int(dur * sr)
    ph = 2 * np.pi * np.cumsum(np.linspace(150, 75, n)) / sr
    return (np.sin(ph) * np.exp(-np.linspace(0, 9, n)) * _att(n, sr, 0.003) * gain).astype(np.float32)


def sfx(name, sr):
    """Tonal replacement for any SFX name the micro engines use; None if unknown."""
    if name is None or name == "none":
        return np.zeros(10, np.float32)
    if name.startswith("drumroll"):
        d = float(name.split(":")[1]) if ":" in name else 1.2
        return drumroll(sr, max(0.3, d))
    table = {
        "whoosh": lambda: whoosh(sr), "rewind": lambda: rewind(sr), "swish": lambda: swish(sr),
        "riser": lambda: riser(sr, 1.4), "impact": lambda: impact(sr), "boom": lambda: boom(sr),
        "pop": lambda: pop(sr), "ding": lambda: ding(sr), "ding_hi": lambda: ding(sr, 1760.0),
    }
    f = table.get(name)
    return f() if f else None


def assert_tonal(fx, sr, limit=0.2, what="SFX bus"):
    """Build-time guard: the SFX layer must be tonal (no white-noise whooshes/risers).
    Median spectral flatness (1-12 kHz) over its active 85 ms windows must stay < limit
    (white noise ~0.56 at this resolution, a sine sweep < 0.05)."""
    nw = int(0.085 * sr); win = np.hanning(nw)
    f = np.fft.rfftfreq(nw, 1 / sr); sel = (f >= 1000) & (f < min(12000, sr / 2))
    pk = float(np.max(np.abs(fx))) if len(fx) else 0.0
    fl = []
    for i in range(0, len(fx) - nw + 1, nw // 2):
        c = fx[i:i + nw]
        if np.max(np.abs(c)) < pk * 0.05:
            continue
        b = np.abs(np.fft.rfft(c * win))[sel] ** 2 + 1e-20
        fl.append(np.exp(np.mean(np.log(b))) / np.mean(b))
    med = float(np.median(fl)) if fl else 0.0
    if med >= limit:
        raise SystemExit(f"{what} is noise-like (flatness {med:.2f} >= {limit}): use tonal SFX only")
    return med


# ------------------------------------------------------------------ the mix
def clean_mix(dia, fx, bed, sr, tail_t=None):
    """dia: narration (already placed, edge-faded). fx: SFX bus (tonal). bed: music.
    All arrays the same length. Returns the float32 mix (peak <= 0.98)."""
    n = len(dia)
    assert_tonal(fx, sr)
    g, vref = duck_gain(dia, sr)
    if tail_t is not None:
        g = g * tail_lift(n, sr, tail_t)
    b = band(bed[:n], sr, *BED_BAND, order=4) if bed is not None else np.zeros(n, np.float32)
    on = b[np.abs(b) > 1e-4]
    brms = float(np.sqrt(np.mean(on.astype(np.float64) ** 2))) if len(on) else 1.0
    out = dia + SFX_GAIN * fx + b / brms * vref * 10 ** (BED_GAP_DB / 20) * g
    m = float(np.max(np.abs(out))) + 1e-9
    if m > 0.98:
        out = out / m * 0.98
    return out.astype(np.float32)


def active_span(audio, sr, start, floor_db=-40.0):
    """(t0, t1) of the audible part of one TTS line placed at `start` (leading and
    trailing silence trimmed at floor_db re the line's peak)."""
    a = np.abs(np.asarray(audio, np.float32))
    if not len(a):
        return start, start
    idx = np.where(a > a.max() * 10 ** (floor_db / 20))[0]
    return start + idx[0] / sr, start + (idx[-1] + 1) / sr


def fix_loudness(mp4, target=-14.0, tol=0.5, ceiling=0.84):
    """core.encode's one-shot loudnorm lands 1-2 LU low on 6-7 s clips (short gated window).
    Measure the final file (EBU R128) and, if it is off by more than `tol`, apply one linear gain
    (limited to `ceiling` = -1.5 dBFS sample peak) to the audio track only; the video is copied."""
    import os, re, subprocess
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", mp4, "-vn", "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = re.search(r"I:\s+(-?[\d.]+) LUFS", r[r.rfind("Summary:"):])
    if not m:
        return None
    lufs = float(m.group(1))
    if abs(lufs - target) <= tol:
        return lufs
    tmp = mp4 + ".lufs.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", mp4, "-c:v", "copy",
                    "-af", f"volume={target - lufs:.2f}dB,alimiter=limit={ceiling}:level=disabled",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, mp4)
    print(f"   loudness {lufs:.1f} -> {target:.1f} LUFS (gain {target - lufs:+.1f} dB)", flush=True)
    return target


def gate(mp4, lines=None, warn_only=False):
    """Bring the final file to -14 LUFS if needed, then run audio_qa_micro.py on it in its own
    process; raise on a fail."""
    import os, subprocess, sys
    fix_loudness(mp4)
    here = os.path.dirname(os.path.abspath(__file__))
    cmd = [sys.executable, os.path.join(here, "audio_qa_micro.py"), mp4]
    if lines:
        cmd += ["--lines", lines]
    js = os.path.splitext(mp4)[0] + ".audioqa.json"
    r = subprocess.run(cmd + ["--json", js], capture_output=True, text=True)
    print(r.stdout.rstrip(), flush=True)
    if r.returncode != 0 and not warn_only:
        raise SystemExit(f"AUDIO QA FAILED: {mp4} (see {js}); not ready for hand-off")
    return r.returncode == 0


def write_lines(path, spans, accents=()):
    """Sidecar for audio_qa_micro.py --lines: narration spans and tonal accent spans."""
    import json
    r = lambda ab: [round(ab[0], 3), round(ab[1], 3)]
    json.dump({"lines": [r(s) for s in spans], "accents": [r(a) for a in accents]}, open(path, "w"))


def accent_span(t0, arr, sr, floor_db=-30.0):
    """(t0, t1) of an accent until it has decayed floor_db under its peak."""
    a = np.abs(np.asarray(arr, np.float32))
    if not len(a) or a.max() <= 0:
        return t0, t0
    idx = np.where(a > a.max() * 10 ** (floor_db / 20))[0]
    return t0 + idx[0] / sr, t0 + (idx[-1] + 1) / sr
