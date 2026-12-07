# -*- coding: utf-8 -*-
"""What If Lab long-form — CARTOON prototype builder.

Renders a ~2-minute proof-of-direction of the new animated-cartoon style:
Watt (the last machine still running) floats through the post-human timeline,
reacting and pointing, over flat-design animated environments that act out the
narration, with a melodic score + clean musical chapter lifts and a real-photo
cutaway at the payoff. Same free stack (Kokoro TTS + cairo + ffmpeg).

    python build_toon.py            # -> out/WhatIfLab_Cartoon_Prototype.mp4 (+srt)
"""
import os, math, cairo, numpy as np
import lf_core as core
import lf_scenes as sc
import lf_toon as tn
import lf_score as mus          # the original warm score (moaz preferred it)
import lf_media as med
from lf_core import W, H, FPS, SR, clamp, prog, ease, ease_out, lerp

VOICE = os.environ.get("LF_VOICE", "bm_george")
SPEED = float(os.environ.get("LF_SPEED", "0.95"))
# snappy, viral-style pacing: short gaps + a fast cut with a quick scale-punch
GAP, CH_GAP, XFADE, PUNCH = 0.22, 0.75, 0.16, 0.22
OUT = os.path.join(core.ROOT, "out")
SLUG = "WhatIfLab_Cartoon_Prototype"

# prototype "chapters" (for the progress bar + musical lifts)
CHAPTERS = [("cold", "Tonight"), ("week", "The Lights Go Out"),
            ("year", "Nature Takes Over"), ("deep", "Deep Time"),
            ("payoff", "What Outlives Us")]
CH_INDEX = {k: i for i, (k, _) in enumerate(CHAPTERS)}

def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration); return d

# accent per chapter (reuse the film palette)
def acc(key): return sc.pal(key)[1] if key in sc.PAL else sc.pal("hour")[1]

SCRIPT = [
    S("cold", "t_title", "", card="WHAT IF LAB", sub="If Every Human Vanished Tonight", hold=3.0),

    S("cold", "t_city", "Right now, as you watch this, eight billion people are alive.",
      sky="night", lit=1.0, photo="city skyline at night glowing lights", src="stock",
      title="8 BILLION", label="TONIGHT"),

    S("cold", "t_city", "And our cities blaze across the whole planet, lit up all night long.",
      sky="night", lit=1.0, photo="earth at night city lights from space", src="nasa",
      title="CITIES GLOW"),

    S("cold", "t_vanish", "Now imagine that, in a single instant, every last one of them simply vanishes. No bodies, no warning. Just gone.",
      sky="dusk", anim={"vanish": (0.0, 1.0)}, title="EVERYONE VANISHES", title_top=True),

    S("cold", "t_city", "The lights stay on. The machines keep running. There is just no one left to run them.",
      sky="dusk", lit=0.95, motif="gears", title="MACHINES KEEP RUNNING"),

    S("week", "t_city", "Within days, the power grids give out, and city by city, the lights go dark for good.",
      sky="cold", anim={"lit": (0.9, 0.05), "alive": (1.0, 0.0)}, motif="power",
      title="THE LIGHTS GO OUT", label="WEEK ONE"),

    S("year", "t_city", "But nature does not wait. Vines swallow the empty streets.",
      sky="green", lit=0.0, anim={"green": (0.0, 0.95), "decay": (0.2, 0.55)},
      photo="street overgrown with plants abandoned", src="stock",
      title="NATURE MOVES IN", label="YEARS LATER"),

    S("year", "t_city", "And forests push up through the cracking concrete.",
      sky="green", lit=0.0, anim={"green": (0.4, 0.95), "decay": (0.4, 0.6)},
      photo="abandoned building overgrown with plants", src="stock",
      title="FORESTS RETURN"),

    S("deep", "t_strata", "Fast forward a million years. Almost everything we ever built has been crushed into a single, thin layer in the rock.",
      sky="green", title="ONE THIN LINE", sub="everything we made", arrow_anth=True),

    S("payoff", "t_space", "And yet one thing outlives it all. Out in the dark, the Voyager probes drift on, carrying a golden record of who we were.",
      photo="Voyager space probe spacecraft", src="nasa", title="LONGER THAN THE SUN"),

    S("payoff", "t_space", "Long after the Sun itself has burned out, that quiet little record will still be the last proof that we were ever here.",
      photo="voyager golden record", title="WE WERE HERE", chime=True),

    S("payoff", "t_title", "", card="WHAT IF LAB", sub="the full film, animated — coming on your word", hold=3.0),
]

# ---------------------------------------------------------------- layout
def layout(script):
    segs, t, prev = [], 0.5, None
    for i, d in enumerate(script):
        ch = d["chapter"]; t += (CH_GAP if ch != prev else GAP)
        if d["text"]:
            audio = core.tts(d["text"], VOICE, SPEED); dur = len(audio) / SR
        else:
            audio = None; dur = float(d.get("hold", 3.0))
        segs.append(dict(i=i, d=d, start=t, dur=dur, audio=audio, ch=ch))
        t = segs[-1]["start"] + dur; prev = ch
    return segs, t + 1.4

def chapter_starts(segs):
    cs, seen = {}, set()
    for s in segs:
        if s["ch"] not in seen: seen.add(s["ch"]); cs[s["ch"]] = s["start"]
    return cs

# ---------------------------------------------------------------- overlays
def scrim(c, y0=0.62):
    g = cairo.LinearGradient(0, H * y0, 0, H)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.0); g.add_color_stop_rgba(1, 0, 0, 0, 0.66)
    c.set_source(g); c.rectangle(0, H * y0, W, H * (1 - y0)); c.fill()

def label_chip(c, s, key, lt):
    if not s: return
    a = ease_out(prog(lt, 0, 0.5)); ac = acc(key)
    w = sc.tw(c, s, 26, sc.HEAD, track=3) + 44
    c.set_source_rgba(ac[0], ac[1], ac[2], 0.18 * a); c.rectangle(60, 86, w, 50); c.fill()
    c.set_source_rgba(ac[0], ac[1], ac[2], 0.95 * a); c.rectangle(60, 86, 6, 50); c.fill()
    sc.text(c, s, 84, 120, 26, sc.HEAD, (*sc.INK, a), track=3)

def lower_text(c, d, key, lt):
    ac = acc(key); fy = math.sin(lt * 0.9) * 5
    ty = H * 0.15 if d.get("title_top") else H * 0.80
    if d.get("title"):
        sc.kinetic(c, d["title"].upper(), W / 2, ty + fy, 104, lt, ac, sc.DISP, maxw=1640)
    if d.get("sub"):
        a = ease_out(prog(lt, 0.35, 0.95))
        sc.block(c, d["sub"], W / 2, ty + 92 + fy, 44, sc.BODY, (*sc.INK, 0.92 * a),
                 maxw=1400, align="c", bold=True)

def draw_title_card(c, d, lt):
    key = d["chapter"]; ac = acc(key); bg = sc.pal(key)[0]
    c.set_source_rgb(bg[0] * 1.25, bg[1] * 1.25, bg[2] * 1.35); c.paint()
    tn.stars(c, lt, n=60, speed=0.3, seed=5)
    rg = cairo.RadialGradient(W / 2, H / 2, 40, W / 2, H / 2, W * 0.55)
    rg.add_color_stop_rgba(0, ac[0], ac[1], ac[2], 0.14); rg.add_color_stop_rgba(1, *ac, 0.0)
    c.set_source(rg); c.paint()
    a = ease_out(prog(lt, 0.2, 0.9))
    sc.text(c, d["card"], W / 2, H / 2 + 70, 140, sc.DISP, (*sc.INK, a), align="c", track=6)
    lw = 520 * a; c.set_source_rgba(*ac, a); c.rectangle(W / 2 - lw / 2, H / 2 + 120, lw, 5); c.fill()
    if d.get("sub"):
        sc.text(c, d["sub"], W / 2, H / 2 + 190, 44, sc.BODY, (*sc.SUB, a), align="c")

# ---------------------------------------------------------------- scene draw
def draw_scene(c, seg, lt):
    d, dur, key, scene = seg["d"], seg["dur"], seg["ch"], seg["d"]["scene"]
    sd = seg["i"] * 5 + 1
    gt = seg["start"] + lt
    p = ease(clamp(lt / dur, 0, 1))

    def av(name, default):
        a = d.get("anim", {}).get(name)
        return lerp(a[0], a[1], p) if a is not None else d.get(name, default)

    if scene == "t_title":
        draw_title_card(c, d, lt); return

    photo = bool(d.get("photo")) and med.has(d["photo"])
    if photo:
        med.draw_photo(c, d["photo"], lt, dur, seed=sd); med.grade(c, key)
    elif scene == "t_city":
        tn.city(c, gt, lit=av("lit", 1.0), decay=av("decay", 0.0),
                green=av("green", 0.0), water=av("water", 0.0), key=d.get("sky", "night"))
    elif scene == "t_vanish":
        tn.city(c, gt, lit=av("lit", 0.9), key=d.get("sky", "dusk"))
        tn.people_dots(c, gt, vanish=av("vanish", 0.0), key=d.get("sky", "dusk"))
    elif scene == "t_strata":
        d["_anth"] = tn.strata(c, gt, key=d.get("sky", "green"))
    elif scene == "t_space":
        tn.space(c, gt)

    # literal demo motifs (the scene itself demonstrates the line)
    if not photo:
        motif = d.get("motif")
        if motif == "gears":
            tn.gears(c, W * 0.5, H * 0.42, gt, r=78, running=av("run", 1.0))
        elif motif == "power":
            tn.power_pulse(c, H * 0.60, gt, alive=av("alive", 1.0))
        if d.get("arrow_anth") and d.get("_anth"):
            ay = d["_anth"]; bob = math.sin(gt * 3) * 6; cx = W * 0.5
            c.set_source_rgba(1.0, 0.86, 0.35, 0.95)
            c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(cx - 24, ay - 76 - bob); c.line_to(cx, ay - 46 - bob)
            c.line_to(cx + 24, ay - 76 - bob); c.stroke()

    # overlays
    if d.get("title_top"):
        g = cairo.LinearGradient(0, 0, 0, H * 0.34)     # scrim behind a top title
        g.add_color_stop_rgba(0, 0, 0, 0, 0.6); g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
        c.set_source(g); c.rectangle(0, 0, W, H * 0.34); c.fill()
    else:
        scrim(c)
    lower_text(c, d, key, lt)
    label_chip(c, d.get("label", ""), key, lt)

# ---------------------------------------------------------------- frames (crossfade)
def frames(segs, total, nframes):
    main = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); mc = cairo.Context(main)
    scn = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); sx = cairo.Context(scn)
    prv = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); pc = cairo.Context(prv)
    si, prev_si, have = 0, -1, False
    for f in range(nframes):
        t = f / FPS
        while si + 1 < len(segs) and t >= segs[si + 1]["start"]: si += 1
        seg = segs[si]; lt = t - seg["start"]
        if si != prev_si:
            if prev_si >= 0:
                pc.set_operator(cairo.OPERATOR_SOURCE); pc.set_source_surface(scn, 0, 0); pc.paint()
                pc.set_operator(cairo.OPERATOR_OVER); have = True
            prev_si = si
        sx.set_operator(cairo.OPERATOR_SOURCE); sx.set_source_rgb(0, 0, 0); sx.paint()
        sx.set_operator(cairo.OPERATOR_OVER)
        draw_scene(sx, seg, lt); scn.flush()
        mc.set_source_rgb(0, 0, 0); mc.paint()
        # fast cut: the outgoing scene stays underneath for a brief dissolve while
        # the incoming scene drops in with a quick scale-punch (viral-style snap).
        dissolving = have and lt < XFADE
        if dissolving:
            mc.set_source_surface(prv, 0, 0); mc.paint()
        alpha = ease(clamp(lt / XFADE, 0, 1)) if dissolving else 1.0
        s = lerp(1.05, 1.0, ease(clamp(lt / PUNCH, 0, 1)))   # settle 1.05x -> 1.0x
        mc.save()
        mc.translate(W / 2, H / 2); mc.scale(s, s); mc.translate(-W / 2, -H / 2)
        mc.set_source_surface(scn, 0, 0); mc.paint_with_alpha(alpha)
        mc.restore()
        sc.progressbar(mc, t / total, CHAPTERS, CH_INDEX[seg["ch"]])
        sc.watermark(mc)
        main.flush(); yield bytes(main.get_data())

# ---------------------------------------------------------------- audio
def build_audio(segs, total, path):
    dia, sfx = [], []
    cs = chapter_starts(segs); payoff_t = cs.get("payoff", total)
    for s in segs:
        if s["audio"] is not None: dia.append((s["start"], s["audio"]))
        d = s["d"]
        # clean tonal accents only (no noisy SFX): a soft shimmer on the vanish
        # and a brighter shimmer at the payoff. The score's own warm wash lifts
        # the payoff, so no extra swell is needed.
        if d["scene"] == "t_vanish": sfx.append((s["start"] + 0.35, mus.shimmer(1.2, gain=0.22), 0.5))
        if d.get("chime"): sfx.append((s["start"] + 0.2, mus.shimmer(1.6, gain=0.30), 0.7))
    bed = mus.score(total, list(cs.values()), payoff_t)
    return core.mix(dia, sfx, bed, total, path)

# ---------------------------------------------------------------- srt
def write_srt(segs, path):
    def f(t):
        h = int(t // 3600); m = int(t % 3600 // 60); s = int(t % 60); ms = int((t - int(t)) * 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
    n, lines = 1, []
    for s in segs:
        if not s["d"]["text"]: continue
        lines.append(f"{n}\n{f(s['start'])} --> {f(s['start']+s['dur'])}\n{s['d']['text']}\n"); n += 1
    open(path, "w").write("\n".join(lines))

# ---------------------------------------------------------------- main
def main():
    os.makedirs(OUT, exist_ok=True)
    print("TTS + layout...", flush=True)
    segs, total = layout(SCRIPT)
    nframes = int(total * FPS)
    print(f"beats={len(segs)} total={total:.1f}s ({total/60:.2f} min) frames={nframes}", flush=True)
    out_mp4 = os.path.join(OUT, SLUG + ".mp4")
    print("audio...", flush=True)
    wav = build_audio(segs, total, os.path.join(OUT, "toon_mix.wav"))
    print("render + encode...", flush=True)
    core.encode(frames(segs, total, nframes), wav, out_mp4)
    write_srt(segs, os.path.join(OUT, SLUG + ".en.srt"))
    print(f"DONE {out_mp4} ({os.path.getsize(out_mp4)/1e6:.1f} MB)", flush=True)

if __name__ == "__main__":
    main()
