"""What If Lab — long-form studio core (self-contained).

Text-to-speech (Kokoro-82M ONNX, Apache-2.0), easing, audio mix and H.264
encode for a 16:9 long-form episode. No external studio modules required.

An episode module provides:
    CHAPTERS      list of (key, title) in order
    SCRIPT        list of Beat (see lf_script.S)
    render(c, t)  draws ONE 1920x1080 cairo frame at time t (seconds)

Everything is driven by build.py, which times the narration, lays out the
chapters, renders every frame and muxes the audio.  All assets are free /
original (Kokoro voices, fonts under the SIL OFL, a fully synthesised score).
"""
import hashlib, json, math, os, subprocess
import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.abspath(__file__))
MODELS = os.environ.get("LF_MODELS", os.path.join(ROOT, "models"))
CACHE = os.environ.get("LF_CACHE", os.path.join(ROOT, "build", "tts"))

SR = 24000                     # Kokoro native sample rate
FPS = int(os.environ.get("LF_FPS", "30"))
W, H = 1920, 1080              # 16:9 long-form (horizontal)

# ------------------------------------------------------------------ TTS
_k = None
def _kokoro():
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"),
                    os.path.join(MODELS, "voices-v1.0.bin"))
    return _k


def tts(text, voice="bm_george", speed=1.0, lang="en-us"):
    """Synthesize one narration line (cached on disk). float32 mono @ SR, trimmed."""
    say = text.replace("—", ", ").replace("…", "...").replace("’", "'")
    key = hashlib.sha1(f"{voice}|{speed}|{lang}|{say}".encode()).hexdigest()[:16]
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, key + ".wav")
    if not os.path.exists(p):
        a, sr = _kokoro().create(say, voice=voice, speed=speed, lang=lang)
        assert sr == SR, sr
        sf.write(p, a, SR)
    a, _ = sf.read(p, dtype="float32")
    thr = 0.008 * (np.max(np.abs(a)) + 1e-9)       # trim silence, keep a short tail
    nz = np.where(np.abs(a) > thr)[0]
    if len(nz):
        a = a[max(0, nz[0] - 240): min(len(a), nz[-1] + 1600)].copy()
    # short fades at the cut points so a line never starts or ends with a click
    fi, fo = min(len(a), int(0.006 * SR)), min(len(a), int(0.040 * SR))
    if fi: a[:fi] *= np.linspace(0, 1, fi, dtype=np.float32)
    if fo: a[-fo:] *= np.linspace(1, 0, fo, dtype=np.float32)
    return a


# ------------------------------------------------------------------ easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x

def prog(t, t0, t1):
    return clamp((t - t0) / max(1e-6, t1 - t0))

def ease(x):                              # smoothstep in/out
    x = clamp(x); return x * x * (3 - 2 * x)

def ease_out(x):                          # decelerate
    x = clamp(x); return 1 - (1 - x) ** 3

def ease_in(x):
    x = clamp(x); return x * x * x

def ease_out_back(x, s=1.70):
    x = clamp(x) - 1; return x * x * ((s + 1) * x + s) + 1

def lerp(a, b, x):
    return a + (b - a) * x


# ------------------------------------------------------------------ audio mix
# Mix targets (dB relative to the narration's own RMS while it speaks). Broadcast
# practice keeps music ~20-25 dB under a voice-over; in pauses it may come up,
# but never close to the voice (moaz heard the old bed swell as "noise").
BED_GAP_DB = float(os.environ.get("LF_BED_GAP_DB", "-15"))     # bed level in pauses
BED_DUCK_DB = float(os.environ.get("LF_BED_DUCK_DB", "-9"))    # extra cut under the voice (-24 total)


def duck_gain(dia, sr=SR, duck_db=BED_DUCK_DB, hop=0.01, hold=0.45, look=0.12,
              attack=0.12, release=0.60):
    """Side-chain gain for the music bed: down while the voice speaks, with a
    look-ahead (duck before the first word), a hold (no swell between words or
    short pauses) and slow attack/release (no audible pumping)."""
    h = max(1, int(hop * sr)); m = len(dia) // h
    fr = np.sqrt(np.mean(dia[: m * h].reshape(m, h) ** 2, axis=1) + 1e-12)
    ref = np.sqrt(np.mean(fr[fr > 1e-4] ** 2)) if np.any(fr > 1e-4) else 1.0
    act = fr > ref * 10 ** (-30 / 20)
    # dilate: hold after speech, look-ahead before it
    hk, lk = int(hold / hop), int(look / hop)
    idx = np.where(act)[0]
    on = np.zeros(m + 1, np.int32)
    if len(idx):
        np.add.at(on, np.clip(idx - lk, 0, m), 1)
        np.add.at(on, np.clip(idx + hk + 1, 0, m), -1)
    act = np.cumsum(on)[:m] > 0
    tgt = np.where(act, 10 ** (duck_db / 20), 1.0)
    g = np.empty(m); cur = 1.0
    ka, kr = 1 - np.exp(-hop / attack), 1 - np.exp(-hop / release)
    for i in range(m):
        cur += (tgt[i] - cur) * (ka if tgt[i] < cur else kr)
        g[i] = cur
    x = (np.arange(len(dia)) + 0.5) / h - 0.5
    return np.interp(x, np.arange(m), g, left=g[0] if m else 1.0,
                     right=g[-1] if m else 1.0).astype(np.float32), ref


def mix(dia_clips, sfx_clips, bed, total, path="mix.wav"):
    """dia_clips: list of (start_s, audio). sfx_clips: list of (start_s, audio, gain).
    bed: full-length music array. The bed and accents are set RELATIVE to the
    narration level (not to their own peak), then side-chain ducked under the voice."""
    n = int(total * SR) + SR
    dia = np.zeros(n, np.float32)
    for st, a in dia_clips:
        i = int(st * SR); seg = a[: n - i]
        dia[i:i + len(seg)] += seg
    dia = np.clip(dia, -1, 1)
    g, vref = duck_gain(dia)
    fx = np.zeros(n, np.float32)
    for st, a, gn in sfx_clips:
        i = int(st * SR); seg = (a * gn)[: n - i]
        fx[i:i + len(seg)] += seg
    out = dia + 0.5 * fx                                 # tonal accents (lf_score), as before
    if bed is not None:
        mb = np.zeros(n, np.float32); mb[: min(n, len(bed))] = bed[:n]
        on = mb[np.abs(mb) > 1e-4]
        brms = np.sqrt(np.mean(on ** 2)) if len(on) else 1.0
        out += mb / brms * vref * 10 ** (BED_GAP_DB / 20) * g
    out = out[: int(total * SR)]
    m = np.max(np.abs(out)) + 1e-9
    if m > 0.98:
        out = out / m * 0.98
    sf.write(path, out, SR)
    return path


# ------------------------------------------------------------------ encode
def lufs(path):
    """Integrated loudness (EBU R128) of an audio/video file, via ffmpeg's ebur128."""
    import re
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", path, "-vn", "-af", "ebur128",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.search(r"I:\s+(-?[\d.]+) LUFS", r[r.rfind("Summary:"):])
    return float(m.group(1)) if m else None


def limit(x, ceil_db=-2.5, win=0.020, sr=SR):
    """Transparent look-ahead peak limiter: gain never above what keeps |x| <= ceiling,
    with symmetric ~win ramps (hold-min then moving average, both centred, at 1 ms
    resolution), so short speech peaks are caught without clicks or pumping."""
    L = 10 ** (ceil_db / 20)
    h = max(1, int(0.001 * sr)); m = -(-len(x) // h)
    xp = np.zeros(m * h, np.float32); xp[:len(x)] = np.abs(x)
    pk = xp.reshape(m, h).max(axis=1)
    r = np.minimum(1.0, L / np.maximum(pk, 1e-9))
    if r.min() >= 1.0:
        return x
    k = max(1, int(win / 0.001))
    from numpy.lib.stride_tricks import sliding_window_view as swv
    rp = np.pad(r, (k + 1, k + 1), constant_values=1.0)
    g1 = swv(rp, 2 * k + 3).min(axis=1)                       # hold-min, +-(k+1) frames
    c = np.concatenate([[0.0], np.cumsum(np.pad(g1, (k, k), constant_values=1.0))])
    g = (c[2 * k + 1:] - c[:-2 * k - 1]) / (2 * k + 1)          # centred mean, +-k frames
    g = np.minimum(g[:m], r)                                   # hard guarantee per frame
    gs = np.repeat(g, h)[:len(x)]
    # smooth the 1 ms steps; the hard clip below only catches tiny residual overs
    kk = h
    cc = np.concatenate([[0.0], np.cumsum(np.pad(gs, (kk, kk), mode="edge"))])
    sm = (cc[2 * kk + 1:] - cc[:-2 * kk - 1]) / (2 * kk + 1)
    gs = sm[:len(x)]
    out = x * gs
    over = np.abs(out) > L
    if np.any(over):
        out[over] = np.sign(out[over]) * L
    return out.astype(np.float32)


def master(wav, target=-14.0, ceil_db=-2.5):
    """Gain to the target loudness, then peak-limit to ceil_db (sample peak; leaves
    ~1 dB for AAC/inter-sample overshoot under the -1 dBTP delivery spec)."""
    x, sr = sf.read(wav, dtype="float32")
    out = os.path.splitext(wav)[0] + "_master.wav"
    for _ in range(3):
        sf.write(out, x, sr, subtype="FLOAT")
        i = lufs(out)
        if i is None or abs(i - target) < 0.15:
            break
        x = limit(x * 10 ** ((target - i) / 20), ceil_db, sr=sr)
    sf.write(out, x, sr, subtype="FLOAT")
    return out


def encode(frames_iter, wav, out_mp4, w=W, h=H, fps=FPS):
    """Pipe raw BGRA frames to ffmpeg; H.264 High + yuv420p, AAC, -14 LUFS."""
    crf = os.environ.get("LF_CRF", "19")
    preset = os.environ.get("LF_PRESET", "slow")
    tmp = out_mp4 + ".v.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
           "-s", f"{w}x{h}", "-r", str(fps), "-i", "-",
           "-c:v", "libx264", "-preset", preset, "-tune", "animation", "-crf", crf,
           "-profile:v", "high", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fr in frames_iter:
        p.stdin.write(fr)
    p.stdin.close()
    assert p.wait() == 0, "video encode failed"
    # -14 LUFS with a true-peak ceiling, done in numpy (master()) so it doesn't depend on
    # the runner's ffmpeg version. Old path: ffmpeg loudnorm silently fell back to its
    # DYNAMIC mode (gain riding + limiter) whenever linear gain would clip; ffmpeg 8 then
    # overshot to +0.8 dBTP (render 48190040019, Dec 9 2026).
    # lowpass: the 24 kHz mix has hard content at 11-12 kHz that the AAC encoder turned into
    # single-sample overshoots past full scale (bo_coin, run 49445013153); nothing useful lives up there.
    mwav = master(wav)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", mwav, "-af", "aresample=48000,lowpass=f=11000:p=2",
           "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
           "-shortest", "-movflags", "+faststart", out_mp4]
    subprocess.run(cmd, check=True)
    os.remove(tmp)
