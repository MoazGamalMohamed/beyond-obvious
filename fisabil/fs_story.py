# -*- coding: utf-8 -*-
"""فى سبيل العلم — CARTOON episode renderer (round 6).
Every line of VO gets its own animated shot; every visual beat is synced to the exact WORD that names it
(word times from fs_words.py). Cast: Proton (deadpan, gold) + Electron (panics, cyan), rubber-hose cartoon rig
from fs_cartoon.py. Persistent hook header, karaoke captions, comic FX + synthesised cartoon SFX, clean CC-BY
music ducked under the voice, premium finish (60 fps, supersample, motion blur, grade/bloom/grain, CRF 18).
Usage:
  python -I fs_story.py FS-A01 frame <t> out.png   # one finished frame (QA)
  python -I fs_story.py FS-A01 sheet out.png       # contact sheet: 3 frames per line (QA)
  python -I fs_story.py FS-A01 render out.mp4      # full episode
Episodes (script + storyboard) live in eps/FS_*.py; shared helpers in fs_shots.py.
"""
import os, sys, math, json, random, subprocess
import numpy as np, cairo, soundfile as sf
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fs_cartoon as C
from fs_cartoon import (W, H, INK, WHITE, GOLD, GOLD_D, GOLD_L, CYAN, CYAN_D, NAVY, RED, PINK, GREEN_T, BLUE_T,
                        clamp, lerp, prog, ease, ease_out, ease_in, back, mix, ellipse, rrect, fill_ink)
from fisabil_eps import EPS, MODS
import fisabil_masri as MS
from fs_shots import *                      # camera, char, wipe, flash, GROUND, CAP_Y ...

MUSIC_DIR = os.environ.get("FS_MUSIC", "/mnt/project-files/studio/whatiflab/pipeline/music_v4")
SR = 24000
PRESET = dict(fps=60, ss=1.34, mblur=2, shutter=0.6, crf="18")


# ============================================================ timeline
def turn_gap(text, base=0.12):
    """silence added after a line (on top of its ~0.19 s of trimmed edges). moaz (Dec 7): after a question or a
    finished sentence the listener needs a short, natural pause before the next line; a line that ends on «…»
    hands over mid-thought and stays tight."""
    t = text.strip()
    if t.endswith("؟") or t.endswith("؟!") or t.endswith("!؟"):
        return 0.26
    if t.endswith("!") or t.endswith("."):
        return 0.22
    return base


class TL:
    def __init__(self, ep, meta, words, lead_in=0.12, gap=0.12, tail=1.2):
        self.lines = []; t = lead_in
        for (who, text, o), m, ws in zip(ep["lines"], meta, words):
            wav, sr = sf.read(m["wav"])
            if wav.ndim > 1:
                wav = wav.mean(1)
            n = max(1, int(sr * 0.03)); pad = (-len(wav)) % n
            rms = np.pad(np.abs(wav), (0, pad)).reshape(-1, n).mean(1)
            env = rms / (rms.max() + 1e-6)
            self.lines.append(dict(who=who, id=o["id"], text=text, start=t, end=t + m["dur"], dur=m["dur"], env=env,
                                   step=n / sr, audio=wav.astype(np.float32), sr=sr,
                                   words=[(w, t + a, t + b) for w, a, b in ws]))
            t += m["dur"] + turn_gap(text, gap)
        self.duration = t - turn_gap(ep["lines"][-1][1], gap) + tail

    def mouth(self, who, t):
        for ln in self.lines:
            if ln["who"] == who and ln["start"] <= t < ln["end"]:
                idx = int((t - ln["start"]) / ln["step"])
                if 0 <= idx < len(ln["env"]):
                    return min(1.0, ln["env"][idx] * 1.4)
        return 0.0

    def shot(self, t):
        i = 0
        for k, ln in enumerate(self.lines):
            if t >= ln["start"] - 0.0001:
                i = k
        return i


class Shot:
    """what a shot painter gets: absolute t, local time lt, line i, word-time lookup w(k)."""
    def __init__(self, tl, i, t):
        self.tl, self.i, self.t = tl, i, t
        self.L = tl.lines[i]; self.lt = t - self.L["start"]
        nxt = tl.lines[i + 1]["start"] if i + 1 < len(tl.lines) else tl.duration
        self.span = nxt - self.L["start"]

    def w(self, k):               # local start time of word k of this line
        return self.L["words"][k][1] - self.L["start"]

    def talk(self, who):
        return self.tl.mouth(who, self.t)

    def since(self, k):           # seconds since word k began (negative before)
        return self.lt - self.w(k)



def _sfx(name):
    if isinstance(name, tuple):
        nm, d = name; d = max(0.2, d)
        return {"patter": lambda: C.sfx_patter(d), "inflate": lambda: C.sfx_inflate(d)}[nm]()
    return {"pop": C.sfx_pop, "click": C.sfx_click, "boing": C.sfx_boing, "whoosh": C.sfx_whoosh, "scratch": C.sfx_scratch,
            "thud": C.sfx_thud, "ding": C.sfx_ding, "slide_down": lambda: C.sfx_slide(up=False), "wahwah": C.sfx_wahwah,
            "sparkle": C.sfx_sparkle, "gasp": C.sfx_gasp, "tick": C.sfx_tick}[name]()


# ============================================================ frame + HUD
def draw_world(ctx, t):
    i = _TL.shot(t)
    sh = Shot(_TL, i, t)
    _MOD.SHOTS[i](ctx, sh)
    # transitions around each cut
    for j in range(1, len(_TL.lines)):
        ts = _TL.lines[j]["start"]; tr = _MOD.TRANS[j]
        if tr == "wipe" and ts - 0.3 <= t <= ts + 0.3:
            wipe(ctx, (t - (ts - 0.3)) / 0.6, d=1 if j % 2 else -1)
        elif tr == "flash" and ts <= t <= ts + 0.15:
            flash(ctx, 0.75 * (1 - (t - ts) / 0.15))
    if t > _TL.duration - 0.12:                                     # last frames: flash so the loop restart pops
        flash(ctx, 0.85 * prog(t, _TL.duration - 0.12, _TL.duration))


CAP_PX = 86
_CH = {}
def _chunks(words):
    """karaoke chunks: at most 3 words AND one row wide (measured with the real font)."""
    key = tuple(w for w, _, _ in words)
    if key in _CH:
        return _CH[key]
    out, cur, wsum = [], [], 0.0
    for k, (w, a, b) in enumerate(words):
        ww = C.ar_surf(C.cap_text(w), CAP_PX, WHITE, 7, INK)[1] * 1.16 + CAP_PX * 0.28
        if cur and (len(cur) >= 3 or wsum + ww > 900):
            out.append(cur); cur, wsum = [], 0.0
        cur.append(k); wsum += ww
    if cur:
        out.append(cur)
    _CH[key] = out
    return out


def draw_hud(ctx, t):
    C.header(ctx, _MOD.HEADER, t, y=245, px=74)
    ln = None
    for L in _TL.lines:
        if L["start"] - 0.05 <= t < L["end"] + 0.35:
            ln = L
    if ln is None and t < _TL.lines[0]["start"]:
        ln = _TL.lines[0]                                           # frame 0 already carries the first words
    if ln is not None:
        ws = ln["words"]
        for ch in _chunks(ws):
            a = ws[ch[0]][1]
            nxt = [c for c in _chunks(ws) if ws[c[0]][1] > a]
            b = ws[nxt[0][0]][1] if nxt else ln["end"] + 0.35
            if a - 0.06 <= t < b or (ch is _chunks(ws)[0] and t < a):
                active = max([k for k in ch if ws[k][1] <= t + 0.02] or [ch[0]])
                k_in = 1.0 if ln is _TL.lines[0] and ch == _chunks(ws)[0] else prog(t, a - 0.06, a + 0.1)
                C.caption_words(ctx, [C.cap_text(ws[k][0]) for k in ch], ch.index(active), CAP_Y, max(0.05, k_in), px=CAP_PX, max_w=980)
                break
    if getattr(_MOD, "ULTRA", False) or getattr(_MOD, "NUDGE", None):   # follow nudge right after the payoff (all lanes,
        t0 = _TL.lines[-1]["end"] + 0.15                                # moaz CTA rule); only modules that set NUDGE
        C.nudge(ctx, getattr(_MOD, "NUDGE", "تابعنا… معلومة غريبة كل يوم"), prog(t, t0, t0 + 0.3) if t >= t0 else 0)
    C.brand_tag(ctx)


# ============================================================ audio
def _music(path, n):
    tmp = "/tmp/_fs_music.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-ar", str(SR), "-ac", "1", tmp], check=True)
    y, _ = sf.read(tmp); y = np.asarray(y, np.float32)
    skip = int(4.0 * SR)
    if len(y) > skip + n:
        y = y[skip:]
    if len(y) < n:
        y = np.tile(y, n // max(1, len(y)) + 1)
    return y[:n]


def build_audio(out_wav):
    n = int(_TL.duration * SR) + SR // 2; mix_ = np.zeros(n, np.float32)
    mp = os.path.join(MUSIC_DIR, _EP["music"])
    if os.path.exists(mp):
        trk = _music(mp, n); voice = np.zeros(n, np.float32)
        for ln in _TL.lines:
            voice[int(ln["start"] * SR): min(n, int((ln["end"] + 0.12) * SR))] = 1.0
        k = int(0.18 * SR); voice = np.convolve(voice, np.ones(k, np.float32) / k, mode="same")
        g = 0.18 * (1.0 - 0.72 * np.clip(voice, 0, 1))
        fi, fo = int(0.3 * SR), int(0.5 * SR); g[:fi] *= np.linspace(0.3, 1, fi); g[-fo:] *= np.linspace(1, 0.2, fo)
        mix_ += trk * g
    else:
        print("WARNING: music not found", mp)
    for ln in _TL.lines:
        a = ln["audio"]
        if ln["sr"] != SR:
            x = np.arange(0, len(a), ln["sr"] / SR); a = np.interp(x, np.arange(len(a)), a).astype(np.float32)
        st = int(ln["start"] * SR); e = min(n, st + len(a)); mix_[st:e] += a[:e - st]
    for t0, nm, gain in _MOD.SFX(_TL):
        g = _sfx(nm); st = max(0, int(t0 * SR)); e = min(n, st + len(g)); mix_[st:e] += gain * g[:e - st]
    mix_ = mix_ / max(1e-3, np.abs(mix_).max()) * 0.95
    sf.write(out_wav, mix_, SR)
    return out_wav


# ============================================================ finish + render
_VIG = {}
def _vig(h, w):
    if (h, w) not in _VIG:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h * 0.46) / (h * 0.62)) ** 2)
        _VIG[(h, w)] = (1.0 - 0.22 * np.clip((d - 0.6) / 0.7, 0, 1) ** 2)[..., None]
    return _VIG[(h, w)]


def _finish(bgra):
    x = np.clip(bgra[..., [2, 1, 0]].astype(np.float32) / 255.0, 0, 1)            # -> RGB
    x = x + (x * x * (3.0 - 2.0 * x) - x) * 0.22                                   # gentle S-curve (cartoon colours stay clean)
    luma = (0.2126 * x[..., 0] + 0.7152 * x[..., 1] + 0.0722 * x[..., 2])[..., None]
    sat = x.max(-1, keepdims=True) - x.min(-1, keepdims=True)
    x = np.clip(x + (x - luma) * (0.18 * (1.0 - sat)), 0, 1)                       # vibrance
    l2 = luma[..., 0]
    thr = np.clip((l2 - 0.78) / 0.22, 0, 1)[..., None] * x
    bl = np.asarray(Image.fromarray((thr * 255).astype(np.uint8), "RGB").filter(ImageFilter.GaussianBlur(16))).astype(np.float32) / 255
    x = 1.0 - (1.0 - x) * (1.0 - 0.35 * bl)                                        # bloom
    x = x + np.random.default_rng().normal(0, 0.0035, x.shape).astype(np.float32)  # fine grain
    x = np.clip(x * _vig(*x.shape[:2]), 0, 1)
    out = np.empty(bgra.shape, np.uint8); out[..., :3] = (x[..., [2, 1, 0]] * 255).astype(np.uint8); out[..., 3] = 255
    return out


def _np(surf, w, h):
    return np.ascontiguousarray(np.frombuffer(surf.get_data(), np.uint8).reshape(h, surf.get_stride() // 4, 4)[:, :w, :])


def _world(t):
    ss = _CFG["ss"]; Ws, Hs = int(round(W * ss)), int(round(H * ss))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, Ws, Hs); ctx = cairo.Context(surf); ctx.scale(ss, ss)
    draw_world(ctx, t); surf.flush()
    return _np(surf, Ws, Hs)


def _frame(i):
    fps, mb = _CFG["fps"], _CFG["mblur"]; t0 = i / fps; acc = None
    for j in range(mb):
        tt = t0 + (j / mb) * (_CFG["shutter"] / fps) if mb > 1 else t0
        a = _world(tt).astype(np.float32); acc = a if acc is None else acc + a
    acc /= mb
    img = Image.fromarray(acc.astype(np.uint8), "RGBA").resize((W, H), Image.LANCZOS)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    buf = np.frombuffer(surf.get_data(), np.uint8).reshape(H, surf.get_stride() // 4, 4)
    buf[:, :W, :] = np.asarray(img); buf[:, :W, 3] = 255; surf.mark_dirty()
    ctx = cairo.Context(surf); draw_hud(ctx, t0); surf.flush()                    # crisp HUD after the downscale
    return _finish(_np(surf, W, H)).tobytes()


def encode(frames, wav, out_mp4, fps):
    tmp_v = out_mp4 + ".v.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-tune", "animation",
                          "-crf", _CFG["crf"], "-profile:v", "high", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp_v],
                         stdin=subprocess.PIPE)
    for fr in frames:
        p.stdin.write(fr)
    p.stdin.close(); assert p.wait() == 0
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", wav, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"): r.rindex("}") + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp_v, "-i", wav, "-af", ln + ",aresample=48000", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart", out_mp4],
                   check=True)
    os.remove(tmp_v)


def lint_screen(mod):
    ep = mod.EP
    txt = [mod.HEADER, ep["hook"]] + [w for _, t, _ in ep["lines"] for w in t.split()] + list(mod.SCREEN_TEXT)
    txt += [o.get("cap", "") for _, _, o in ep["lines"]]
    probs = [f"'{x}': {p}" for x in txt for p in MS.lint(x)]
    if probs:
        raise SystemExit("on-screen text not clean masri:\n  " + "\n  ".join(probs))


def setup(key):
    global _KEY, _EP, _TL, _CFG, _MOD
    _KEY, _EP, _MOD, _CFG = key, EPS[key], MODS[key], PRESET
    lint_screen(_MOD)
    meta = json.load(open(os.path.join(HERE, "vo", _EP["code"] + ".json")))
    import fisabil_tts as FT
    from fisabil_eps import VOICE
    bad = FT.vo_gate(_EP, meta, VOICE)                               # HARD gate: no unverified harakat on screen/air
    if bad:
        raise SystemExit(f"[{_EP['code']}] REFUSING TO RENDER, voice not verified:\n  " +
                         "\n  ".join(f"line {i}: {r}" for i, r in sorted(bad.items())) +
                         f"\n  fix: python -I fs_make.py {_EP['code']} fix")
    words = json.load(open(os.path.join(HERE, "vo", _EP["code"] + "_words.json")))
    _TL = TL(_EP, meta, words, tail=_MOD.TAIL)


def render(key, out_mp4):
    import multiprocessing as mp
    setup(key)
    wav = build_audio(out_mp4 + ".mix.wav")
    n = int(_TL.duration * _CFG["fps"])
    print(f"[FS/{key}] {_TL.duration:.2f}s {n} frames @{_CFG['fps']}", flush=True)
    with mp.get_context("fork").Pool(int(os.environ.get("WK", "4"))) as pool:
        encode(pool.imap(_frame, range(n), chunksize=2), wav, out_mp4, _CFG["fps"])
    os.remove(wav); print("OK ->", out_mp4, flush=True)


def frame_png(t, out):
    b = _frame(int(round(t * _CFG["fps"])))
    Image.fromarray(np.frombuffer(b, np.uint8).reshape(H, W, 4)[..., [2, 1, 0]], "RGB").save(out)


def sheet(out):
    ims = []
    for ln in _TL.lines:
        nxt = ln["start"] + max(ln["dur"], 0.5)
        for f in (0.12, 0.5, 0.92):
            t = ln["start"] + f * (nxt - ln["start"])
            b = _frame(int(round(t * _CFG["fps"])))
            ims.append(Image.fromarray(np.frombuffer(b, np.uint8).reshape(H, W, 4)[..., [2, 1, 0]], "RGB").resize((270, 480)))
    cols = 6; rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * 270, rows * 480), "white")
    for k, im in enumerate(ims):
        S.paste(im, ((k % cols) * 270, (k // cols) * 480))
    S.save(out)


if __name__ == "__main__":
    key, mode = sys.argv[1], sys.argv[2]
    if mode == "render":
        render(key, sys.argv[3])
    else:
        setup(key)
        if os.environ.get("FAST"):
            _CFG = dict(PRESET, ss=1.0, mblur=1)
        if mode == "frame":
            frame_png(float(sys.argv[3]), sys.argv[4])
        else:
            sheet(sys.argv[3])
        print("dur", round(_TL.duration, 2))
