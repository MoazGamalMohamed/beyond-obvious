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
    # two-pass EBU R128 loudness to -14 LUFS (YouTube reference), linear (no pumping)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", wav, "-af",
                        "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    try:
        m = json.loads(r[r.rindex("{"): r.rindex("}") + 1])
        af = ("loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:"
              f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
              f"measured_thresh={m['input_thresh']}:offset={m['target_offset']},aresample=48000")
    except Exception:
        af = "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", wav, "-af", af,
           "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
           "-shortest", "-movflags", "+faststart", out_mp4]
    subprocess.run(cmd, check=True)
    os.remove(tmp)
