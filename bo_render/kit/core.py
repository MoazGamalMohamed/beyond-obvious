import os
"""Beyond Obvious studio - core: timeline, TTS, captions, audio mix, encode.

An episode is a Python module with:
  META   = dict(id, title, hook, ...)
  SCRIPT = list of beats (see Beat below)
  draw(ctx, t, tl)  -> draws one frame with cairo
"""
import hashlib, json, math, os, re, subprocess
import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "build", "tts_cache")
SR = 24000
FPS = 30
W, H = 1080, 1920

# Cast: one place to change voices. Kokoro-82M (Apache-2.0) voices.
CAST = {
    "noodle": dict(voice="am_puck", speed=1.08, lang="en-us"),
    "pip":    dict(voice="af_heart", speed=1.0, lang="en-us"),
    # What If Lab's single host, Watt - a bright, upbeat voice distinct from both above.
    "watt":   dict(voice="af_bella", speed=1.05, lang="en-us"),
    # Same Here's everyday-life duo: Bop (bright optimist) and Lo (deadpan realist).
    "bop":    dict(voice="af_sky", speed=1.10, lang="en-us"),
    "lo":     dict(voice="am_michael", speed=0.95, lang="en-us"),
    # Kiki the parrot (explainer) and Bruno the dog (believes every myth). They host
    # What If Lab's everyday series (wl_base.py) and the parked Idiom Zoo set (iz_base.py).
    # Kiki moved from af_aoede to af_bella (Kokoro's most natural female voice after
    # af_heart, which is Pip's on Beyond Obvious) when the owner asked for a more natural sound.
    "kiki":   dict(voice="af_bella", speed=1.04, lang="en-us"),
    "bruno":  dict(voice="am_fenrir", speed=1.0, lang="en-us"),
}

_kokoro = None
def kokoro():
    global _kokoro
    if _kokoro is None:
        from kokoro_onnx import Kokoro
        _kokoro = Kokoro(os.path.join(ROOT, "models", "kokoro-v1.0.onnx"),
                         os.path.join(ROOT, "models", "voices-v1.0.bin"))
    return _kokoro


try:
    from speakable import speakable
except ImportError:   # older copies of the pipeline
    def speakable(t, engine="kokoro"):
        return t.replace("\u2014", ", ").replace("\u2026", "...")


def tts(who, text, speed=None):
    """Synthesize one line (cached). Returns float32 mono @ SR, trimmed."""
    c = CAST[who]
    sp = speed or c["speed"]
    say = speakable(text)   # abbreviations, units, emphasis caps said the way a person says them
    key = hashlib.sha1(f"{c['voice']}|{sp}|{say}".encode()).hexdigest()[:16]
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, key + ".wav")
    if not os.path.exists(p):
        a, sr = kokoro().create(say, voice=c["voice"], speed=sp, lang=c["lang"])
        assert sr == SR
        sf.write(p, a, SR)
    a, _ = sf.read(p, dtype="float32")
    # trim leading/trailing silence
    thr = 0.01 * np.max(np.abs(a))
    nz = np.where(np.abs(a) > thr)[0]
    if len(nz):
        a = a[max(0, nz[0] - 240): nz[-1] + 1200]
    return a


def envelope(a, fps=FPS):
    """Mouth-open envelope 0..1 per video frame from the line audio."""
    hop = SR // fps
    n = int(math.ceil(len(a) / hop))
    pad = np.pad(a, (0, n * hop - len(a)))
    rms = np.sqrt((pad.reshape(n, hop) ** 2).mean(1))
    rms = rms / (np.percentile(rms, 95) + 1e-9)
    return np.clip(rms, 0, 1.0) ** 0.7


def _syl(word):
    return max(1, len(re.findall(r"[aeiouy]+", word.lower())))


class Line:
    def __init__(self, idx, who, text, start, audio, opts):
        self.idx, self.who, self.text, self.start, self.audio, self.opts = idx, who, text, start, audio, opts
        self.dur = len(audio) / SR
        self.end = start + self.dur
        self.env = envelope(audio)
        self.words = self._time_words()

    def _time_words(self):
        """Approximate word timings, proportional to syllables (+pauses at punctuation)."""
        toks = self.opts.get("caption", self.text).split()
        weights = []
        for w in toks:
            wt = _syl(w) + 0.35
            if re.search(r"[,.!?;:—]$", w):
                wt += 0.9
            weights.append(wt)
        tot = sum(weights)
        out, t = [], self.start
        for w, wt in zip(toks, weights):
            d = self.dur * wt / tot
            out.append((w, t, t + d))
            t += d
        return out

    def mouth(self, t):
        if t < self.start or t >= self.end:
            return 0.0
        i = int((t - self.start) * FPS)
        return float(self.env[min(i, len(self.env) - 1)])


class Timeline:
    """Lays out SCRIPT beats in time.

    Beat forms:
      ("noodle"|"pip", "text", {opts})   opts: id, gap (pause before, s), speed,
                                         caption (override text shown), at (absolute start)
      ("wait", seconds, {id})            silent beat (for visual gags)
      ("sfx", name, {id, offset, gain})  sound effect at current time (+offset)
      ("mark", id)                       named time marker
      ("song", spec_dict)                rhythmic sung/chanted section (see music.song)
    """
    def __init__(self, script, lead_in=0.35, default_gap=0.22, tail=0.9):
        self.lines, self.sfx, self.marks, self.songs = [], [], {}, []
        t = lead_in
        for b in script:
            kind = b[0]
            opts = b[2] if len(b) > 2 else {}
            if kind in CAST:
                if "at" in opts:
                    t = opts["at"]
                else:
                    t += opts.get("gap", default_gap)
                a = tts(kind, b[1], opts.get("speed"))
                ln = Line(len(self.lines), kind, b[1], t, a, opts)
                self.lines.append(ln)
                if "id" in opts:
                    self.marks[opts["id"]] = (ln.start, ln.end)
                t = ln.end
            elif kind == "wait":
                if "id" in opts:
                    self.marks[opts["id"]] = (t, t + b[1])
                t += b[1]
            elif kind == "sfx":
                self.sfx.append((t + opts.get("offset", 0.0), b[1], opts.get("gain", 1.0)))
                if "id" in opts:
                    self.marks[opts["id"]] = (t, t)
            elif kind == "mark":
                self.marks[b[1]] = (t, t)
            elif kind == "song":
                from music import layout_song
                spec = b[1]
                lines, end = layout_song(spec, t)
                for who, text, st, sp in lines:
                    a = tts(who, text, sp)
                    ln = Line(len(self.lines), who, text, st, a, {"song": True})
                    self.lines.append(ln)
                self.songs.append(dict(spec=spec, start=t, end=end))
                if "id" in spec:
                    self.marks[spec["id"]] = (t, end)
                t = end
            else:
                raise ValueError(kind)
        self.duration = t + tail

    # --- queries used by scene code ---
    def s(self, mark):  # start
        return self.marks[mark][0]

    def e(self, mark):  # end
        return self.marks[mark][1]

    def speaking(self, t):
        for ln in self.lines:
            if ln.start <= t < ln.end:
                return ln
        return None

    def mouth(self, who, t):
        m = 0.0
        for ln in self.lines:
            if ln.who == who:
                m = max(m, ln.mouth(t))
        return m

    def last_line(self, t):
        prev = None
        for ln in self.lines:
            if ln.start <= t:
                prev = ln
        return prev

    def caption_at(self, t):
        """Current caption chunk (list of words) and index of the active word."""
        ln = None
        for l in self.lines:
            if l.start - 0.05 <= t < l.end + 0.25:
                ln = l
        if ln is None or ln.opts.get("nocap"):
            return None
        words = ln.words
        # chunk into groups of <= 3 words / 16 chars
        chunks, cur = [], []
        for w in words:
            if cur and (len(cur) >= 3 or sum(len(x[0]) + 1 for x in cur) + len(w[0]) > 16):
                chunks.append(cur); cur = []
            cur.append(w)
            if re.search(r"[.!?,—]$", w[0]):
                chunks.append(cur); cur = []
        if cur:
            chunks.append(cur)
        for ch in chunks:
            if t < ch[-1][2] or ch is chunks[-1]:
                act = 0
                for i, w in enumerate(ch):
                    if w[1] <= t:
                        act = i
                return ln.who, [w[0] for w in ch], act
        return None


# ---------------- easing ----------------
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x

def prog(t, t0, t1):
    return clamp((t - t0) / max(1e-6, t1 - t0))

def ease(x):  # smoothstep-ish ease in out
    x = clamp(x)
    return x * x * (3 - 2 * x)

def ease_out_back(x, s=1.7):
    x = clamp(x) - 1
    return x * x * ((s + 1) * x + s) + 1

def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3

def lerp(a, b, x):
    return a + (b - a) * x


# ---------------- audio ----------------
def mix_audio(tl, music_bed=None, path="mix.wav"):
    from music import sfx
    n = int(tl.duration * SR) + SR
    dia = np.zeros(n, np.float32)
    for ln in tl.lines:
        i = int(ln.start * SR)
        seg = ln.audio[: n - i]
        dia[i: i + len(seg)] += seg * (0.9 if ln.opts.get("song") else 1.0)
    fx = np.zeros(n, np.float32)
    for t, name, g in tl.sfx:
        s = sfx(name) * g
        i = int(t * SR)
        seg = s[: n - i]
        fx[i: i + len(seg)] += seg
    out = dia + 0.55 * fx
    if music_bed is not None:
        mb = np.zeros(n, np.float32)
        mb[: min(n, len(music_bed))] = music_bed[:n]
        # sidechain duck the music under dialogue (not during songs)
        env = np.abs(dia)
        k = int(0.08 * SR)
        env = np.convolve(env, np.ones(k) / k, mode="same")
        duck = 1.0 - 0.6 * np.clip(env / 0.03, 0, 1)
        out = out + mb * duck
    out = out[: int(tl.duration * SR)]
    sf.write(path, out, SR)
    return path


def encode(frames_iter, wav, out_mp4, w=W, h=H, fps=FPS):
    """Pipe raw BGRA frames to ffmpeg; H.264 High, yuv420p, AAC 48k, loudness -14 LUFS."""
    tmp_v = out_mp4 + ".video.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
           "-s", f"{w}x{h}", "-r", str(fps), "-i", "-",
           "-c:v", "libx264", "-preset", "slow", "-tune", "animation", "-crf", os.environ.get("WL_CRF", "18"), "-profile:v", "high",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp_v]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fr in frames_iter:
        p.stdin.write(fr)
    p.stdin.close()
    assert p.wait() == 0
    # two-pass EBU R128 loudness normalisation to -14 LUFS / -1.5 dBTP (linear gain, no pumping)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", wav, "-af",
                        "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"): r.rindex("}") + 1])
    ln = ("loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:"
          f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", tmp_v, "-i", wav,
           "-af", ln + ",aresample=48000",
           "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
           "-shortest", "-movflags", "+faststart", out_mp4]
    subprocess.run(cmd, check=True)
    os.remove(tmp_v)
