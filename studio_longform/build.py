# -*- coding: utf-8 -*-
"""What If Lab long-form — builder.

    python build.py                 # full render -> out/<slug>.mp4 (+ thumb, srt, txt)
    LF_PREVIEW_BEATS=8 python build.py   # quick local test (first N beats)
    LF_FAST=1 ...                   # veryfast/crf23 (test); LF_CRF / LF_PRESET override

Outputs land in studio_longform/out/.
"""
import os, sys, math, cairo, numpy as np
import lf_core as core
import lf_scenes as sc
import lf_score as mus
from lf_core import W, H, FPS, SR, clamp, prog, ease, ease_out, ease_in, lerp
from lf_script import SCRIPT, CHAPTERS, TITLE

VOICE = os.environ.get("LF_VOICE", "bm_george")
SPEED = float(os.environ.get("LF_SPEED", "0.90"))
GAP = 0.5
CH_GAP = 1.4
OUT = os.path.join(core.ROOT, "out")
SLUG = "WhatIfLab_If_Every_Human_Vanished"
CH_INDEX = {k: i for i, (k, _) in enumerate(CHAPTERS)}

# ---------------------------------------------------------------- layout
def layout(script):
    segs, t, prev_ch = [], 0.6, None
    for i, d in enumerate(script):
        ch = d["chapter"]
        t += (CH_GAP if (ch != prev_ch) else GAP)
        if d["text"]:
            audio = core.tts(d["text"], VOICE, SPEED)
            dur = len(audio) / SR
        else:
            audio = None
            dur = float(d.get("hold", 2.5))
        segs.append(dict(i=i, d=d, start=t, dur=dur, audio=audio, ch=ch))
        t = segs[-1]["start"] + dur
        prev_ch = ch
    total = t + 1.4
    return segs, total

def chapter_starts(segs):
    cs, seen = {}, set()
    for s in segs:
        if s["ch"] not in seen:
            seen.add(s["ch"]); cs[s["ch"]] = s["start"]
    return cs

# ---------------------------------------------------------------- text helpers
def scrim(c, y0=620):
    g = cairo.LinearGradient(0, y0, 0, H)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.0)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.72)
    c.set_source(g); c.rectangle(0, y0, W, H - y0); c.fill()

def label_chip(c, s, key, lt):
    if not s: return
    a = ease_out(prog(lt, 0, 0.5))
    acc = sc.pal(key)[1]
    w = sc.tw(c, s, 26, sc.HEAD, track=3) + 44
    x, y = 60, 120
    c.set_source_rgba(acc[0], acc[1], acc[2], 0.16 * a)
    c.rectangle(x, y - 34, w, 50); c.fill()
    c.set_source_rgba(acc[0], acc[1], acc[2], 0.9 * a)
    c.rectangle(x, y - 34, 6, 50); c.fill()
    sc.text(c, s, x + 24, y, 26, sc.HEAD, (*sc.INK, a), track=3)

def lower_text(c, d, key, lt, y=812):
    acc = sc.pal(key)[1]
    fy = math.sin(lt * 0.9) * 5           # gentle continuous float so held text breathes
    if d.get("title"):
        sc.kinetic(c, d["title"].upper(), W / 2, y + fy, 112, lt, acc, sc.DISP, maxw=1640)
    if d.get("sub"):
        a = ease_out(prog(lt, 0.35, 0.95))
        sc.block(c, d["sub"], W / 2, y + 112 + fy, 46, sc.BODY, (*sc.INK, 0.92 * a),
                 maxw=1400, align="c", bold=True)

# ---------------------------------------------------------------- scene dispatch
def draw_scene(c, seg, lt):
    d, dur, key = seg["d"], seg["dur"], seg["ch"]
    scene = d["scene"]
    seed = seg["i"] * 7 + 3
    space = scene in ("voyager", "radio", "earth", "moon")
    gt = seg["start"] + lt            # global time -> continuous backdrop drift

    if scene == "chapter":
        draw_chapter_card(c, d, lt, key); return

    # backdrop + illustration get a gentle ken-burns zoom; text stays crisp
    z = 1.0 + 0.045 * ease(prog(lt, 0, dur))
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    sc.backdrop(c, key, gt, seed=seed, space=space)
    acc = sc.pal(key)[1]
    base = H * 0.52
    if scene == "earth":
        sc.earth(c, W / 2, H * 0.42, 230, lt, lights=d.get("lights", False))
    elif scene == "skyline":
        sc.skyline(c, base + 120, acc, lt, decay=d.get("decay", 0.0), grow=d.get("grow", 0.0))
    elif scene == "flood":
        sc.skyline(c, base + 120, acc, lt, decay=0.1)
        lvl = lerp(20, d.get("level", 200), ease(prog(lt, 0.2, dur)))
        sc.flood(c, base + 120, lvl, lt, acc)
    elif scene == "reactor":
        sc.skyline(c, base + 150, (0.3, 0.33, 0.38), lt, decay=0.3)
        sc.reactor(c, W / 2, base + 150, lt, melt=d.get("melt", 0.0))
    elif scene == "bridge":
        sc.bridge(c, base + 120, lt, collapse=ease(prog(lt, 0.2, dur)) * d.get("collapse", 0.0))
        sc.flood(c, base + 120, 200, lt, acc)
    elif scene == "strata":
        sc.strata(c, lt, highlight=d.get("highlight", 0.0))
    elif scene == "nature":
        sc.skyline(c, base + 120, acc, lt, decay=0.5, grow=d.get("grow", 0.0))
        g = cairo.LinearGradient(0, 0, 0, H)
        g.add_color_stop_rgba(0, 0.1, 0.4, 0.2, 0.0)
        g.add_color_stop_rgba(1, 0.1, 0.45, 0.22, 0.25 * d.get("grow", 0.0))
        c.set_source(g); c.paint()
    elif scene == "fire":
        sc.skyline(c, base + 120, (0.25, 0.2, 0.18), lt, decay=0.3)
        sc.fire_glow(c, lt, strength=ease_out(prog(lt, 0, 1.0)))
    elif scene == "voyager":
        sc.voyager(c, W / 2, H * 0.40, lt)
    elif scene == "radio":
        sc.radio_bubble(c, W / 2, H * 0.40, lt, frac=ease(prog(lt, 0.1, dur)) * d.get("frac", 1.0))
    elif scene == "moon":
        sc.moon(c, lt)
    c.restore()

    # ---- text layer (no zoom) ----
    if scene == "statement":
        if d.get("title") or d.get("sub"):
            sc.vignette(c, 0.22)
            lower_text(c, d, key, lt, y=H * 0.44)
    elif scene == "stat":
        # big animated number, centered
        if "num" in d and d["num"]:
            scrim(c, 300)
            sc.counter(c, d["num"], W / 2, H * 0.47, 240, lt, dur,
                       kind=d.get("numfmt", "comma"), suffix=d.get("suffix", ""), rgba=acc)
        if d.get("title"):
            sc.text(c, d["title"].upper(), W / 2, H * 0.47 + 150, 70, sc.HEAD, sc.INK, align="c")
        if d.get("sub"):
            a = ease_out(prog(lt, 0.4, 1.0))
            sc.text(c, d["sub"], W / 2, H * 0.47 + 215, 42, sc.BODY, (*sc.SUB, a), align="c")
    else:
        scrim(c, 600)
        lower_text(c, d, key, lt, y=812)

    if d.get("arrow"):
        aw = d["arrow"]
        ang = math.radians(aw[2]) if len(aw) > 2 else math.radians(35)
        sc.red_arrow(c, aw[0] * W, aw[1] * H, ang, lt)
    label_chip(c, d.get("label", ""), key, lt)

def _has_illu(scene):
    return scene not in ("statement", "stat")

def draw_chapter_card(c, d, lt, key):
    acc = sc.pal(key)[1]
    bg = sc.pal(key)[0]
    c.set_source_rgb(bg[0] * 1.2, bg[1] * 1.2, bg[2] * 1.3); c.paint()
    sc.vignette(c, 0.6)
    rg = cairo.RadialGradient(W / 2, H / 2, 40, W / 2, H / 2, W * 0.5)
    rg.add_color_stop_rgba(0, acc[0], acc[1], acc[2], 0.12)
    rg.add_color_stop_rgba(1, acc[0], acc[1], acc[2], 0.0); c.set_source(rg); c.paint()
    a = ease_out(prog(lt, 0.1, 0.8))
    if d.get("card"):   # cold-open / outro branded card
        sc.text(c, d["card"], W / 2, H / 2 - 20, 150, sc.DISP, (*sc.INK, a), align="c", track=6)
        line_w = 520 * a
        c.set_source_rgba(*acc, a); c.rectangle(W / 2 - line_w / 2, H / 2 + 30, line_w, 5); c.fill()
        if d.get("sub"):
            sc.text(c, d["sub"], W / 2, H / 2 + 110, 46, sc.BODY, (*sc.SUB, a), align="c")
    else:               # numbered chapter card
        idx = d.get("idx", 1)
        title = CHAPTERS[CH_INDEX[key]][1]
        sc.text(c, f"CHAPTER {idx}", W / 2, H / 2 - 120, 40, sc.HEAD, (*acc, a), align="c", track=8)
        sc.kinetic(c, title.upper(), W / 2, H / 2 + 20, 130, lt, sc.INK, sc.DISP, maxw=1500)

# ---------------------------------------------------------------- frames
def frames(segs, total, nframes):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    assert surf.get_stride() == W * 4
    c = cairo.Context(surf)
    si = 0
    for f in range(nframes):
        t = f / FPS
        while si + 1 < len(segs) and t >= segs[si + 1]["start"]:
            si += 1
        seg = segs[si]
        lt = t - seg["start"]
        c.set_source_rgb(0, 0, 0); c.paint()
        draw_scene(c, seg, lt)
        # global overlays (not on branded cards)
        if seg["d"]["scene"] != "chapter":
            ci = CH_INDEX[seg["ch"]]
            sc.progressbar(c, t / total, CHAPTERS, ci)
            sc.watermark(c)
        surf.flush()
        yield bytes(surf.get_data())

# ---------------------------------------------------------------- audio
def build_audio(segs, total, path):
    dia, sfx = [], []
    for s in segs:
        if s["audio"] is not None:
            dia.append((s["start"], s["audio"]))
        d = s["d"]
        # stingers: boom on chapter cards + key reveals, whoosh on scene entry
        if d["scene"] == "chapter" and not d.get("card"):
            sfx.append((s["start"], mus.boom(gain=0.8), 0.9))
            sfx.append((s["start"], mus.riser(1.4, 0.5), 0.6))
        elif d.get("title") in ("MELTDOWN", "WE WERE HERE", "LONGER THAN THE SUN",
                                 "FROZEN FOREVER", "A BILLION YEARS"):
            sfx.append((s["start"] + 0.2, mus.boom(gain=0.6), 0.7))
        if d["scene"] in ("flood", "bridge"):
            sfx.append((s["start"], mus.sub_rumble(2.4, 0.4), 0.6))
        if d["scene"] in ("voyager", "radio", "strata"):
            sfx.append((s["start"] + 0.3, mus.shimmer(1.6, 0.35), 0.5))
    cs = chapter_starts(segs)
    payoff_t = cs.get("payoff", total)
    bed = mus.score(total, list(cs.values()), payoff_t)
    return core.mix(dia, sfx, bed, total, path)

# ---------------------------------------------------------------- deliverables
def ts(sec):
    m, s = divmod(int(round(sec)), 60); h, m = divmod(m, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"

def write_srt(segs, path):
    def f(t):
        h = int(t // 3600); m = int(t % 3600 // 60); s = int(t % 60); ms = int((t - int(t)) * 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
    n = 1; lines = []
    for s in segs:
        if not s["d"]["text"]: continue
        txt = s["d"]["text"]
        # wrap to <=2 lines ~42 chars
        words, out, cur = txt.split(), [], ""
        for w in words:
            if len(cur) + len(w) + 1 > 42 and cur: out.append(cur); cur = w
            else: cur = (cur + " " + w).strip()
        if cur: out.append(cur)
        out = out[:2] if len(out) <= 2 else [" ".join(out[:len(out)//2]), " ".join(out[len(out)//2:])]
        lines.append(f"{n}\n{f(s['start'])} --> {f(s['start']+s['dur'])}\n" + "\n".join(out) + "\n")
        n += 1
    open(path, "w").write("\n".join(lines))

def write_upload(segs, total, path):
    cs = chapter_starts(segs)
    chap_lines = []
    for k, title in CHAPTERS:
        if k in cs: chap_lines.append(f"{ts(cs[k])} {title}")
    desc = f"""{TITLE} | What If Lab

Every human being vanishes in an instant. No apocalypse, no bodies — just gone. This is what happens to Earth next, from the first hour to a billion years later, and the one thing we made that outlives the planet itself.

A What If Lab thought experiment. Everything here is grounded in real science — power grids, nuclear safety, corrosion, ecology, geology and the Voyager probes — dramatised as a "what if".

CHAPTERS
{chr(10).join(chap_lines)}

Music: original score, composed and synthesised for this film (royalty-free).
#whatif #science #voyager #future #documentary
"""
    open(path, "w").write(desc)

def make_thumb(path):
    TW, TH = 1280, 720
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, TW, TH)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, TW, TH)
    g.add_color_stop_rgb(0, 0.05, 0.08, 0.14); g.add_color_stop_rgb(1, 0.01, 0.02, 0.05)
    c.set_source(g); c.paint()
    sc.earth(c, 1010, 540, 250, 0.0, lights=True)       # dim earth, lower-right
    rg = cairo.RadialGradient(1010, 540, 20, 1010, 540, 340)
    rg.add_color_stop_rgba(0, 1.0, 0.8, 0.4, 0.22); rg.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
    c.set_source(rg); c.paint()
    c.set_source_rgba(0, 0, 0, 0.28); c.rectangle(0, 0, TW, TH); c.fill()
    for i, (ln, col) in enumerate([("IF EVERY HUMAN", (0.96, 0.97, 1.0)),
                                   ("VANISHED", (1.0, 0.77, 0.30)),
                                   ("TONIGHT", (0.96, 0.97, 1.0))]):
        sc.text(c, ln, 70, 230 + i * 150, 132, sc.DISP, col, align="l")
    sc.text(c, "a What If Lab thought experiment", 74, 665, 40, sc.BODY, (0.6, 0.67, 0.78), align="l")
    s.write_to_png(path)

# ---------------------------------------------------------------- main
def main():
    os.makedirs(OUT, exist_ok=True)
    script = SCRIPT
    pv = int(os.environ.get("LF_PREVIEW_BEATS", "0"))
    if pv: script = SCRIPT[:pv]
    if os.environ.get("LF_FAST"):
        os.environ.setdefault("LF_CRF", "23"); os.environ.setdefault("LF_PRESET", "veryfast")
    print("TTS + layout...", flush=True)
    segs, total = layout(script)
    nframes = int(total * FPS)
    print(f"beats={len(segs)} total={total:.1f}s ({total/60:.1f} min) frames={nframes}", flush=True)
    out_mp4 = os.path.join(OUT, SLUG + (".preview.mp4" if pv else ".mp4"))
    print("audio...", flush=True)
    wav = build_audio(segs, total, os.path.join(OUT, "mix.wav"))
    print("render + encode...", flush=True)
    core.encode(frames(segs, total, nframes), wav, out_mp4)
    if not pv:
        write_srt(segs, os.path.join(OUT, SLUG + ".en.srt"))
        write_upload(segs, total, os.path.join(OUT, SLUG + "_upload.txt"))
        make_thumb(os.path.join(OUT, SLUG + "_thumb.png"))
    sz = os.path.getsize(out_mp4) / 1e6
    print(f"DONE {out_mp4} ({sz:.1f} MB)", flush=True)

if __name__ == "__main__":
    main()
