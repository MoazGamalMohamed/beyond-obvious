# -*- coding: utf-8 -*-
"""What If Lab long-form — builder.

    python build.py                 # full render -> out/<slug>.mp4 (+ thumb, srt, txt)
    LF_PREVIEW_BEATS=8 python build.py   # quick local test (first N beats)
    LF_FAST=1 ...                   # veryfast/crf23 (test); LF_CRF / LF_PRESET override

Outputs land in studio_longform/out/.
"""
import os, sys, math, json, cairo, numpy as np
import lf_core as core
import lf_scenes as sc
import lf_toon as tn            # clear flat-design scenes (approved look) — e.g. strata
import lf_score as mus
import lf_media as med
from lf_core import W, H, FPS, SR, clamp, prog, ease, ease_out, ease_in, lerp
from lf_topic import T, shots as beat_shots, queries as topic_queries
import lf_math
SCRIPT, CHAPTERS, TITLE = T.SCRIPT, T.CHAPTERS, T.TITLE
CINE = bool(getattr(T, "CINEMATIC", False))      # depth parallax + multi-shot + grain
sc.BRAND = getattr(T, "BRAND", "WHAT IF LAB")
sc.PAL.update({k: tuple(sc._rgb(x) for x in v) for k, v in getattr(T, "PAL", {}).items()})

VOICE = os.environ.get("LF_VOICE") or getattr(T, "VOICE", "bm_george")
SPEED = float(os.environ.get("LF_SPEED") or getattr(T, "SPEED", 0.90))
GAP = 0.5
CH_GAP = 1.4
XFADE = 0.45                     # smooth cross-dissolve between beats (no sharp cuts)
FADE_IN = 0.6                    # ease up from black at the very start
FADE_OUT = 0.9                   # ease down to black at the very end
OUT = os.path.join(core.ROOT, "out")
SLUG = getattr(T, "SLUG", "WhatIfLab_If_Every_Human_Vanished")
CH_INDEX = {k: i for i, (k, _) in enumerate(CHAPTERS)}

# ---------------------------------------------------------------- layout
def layout(script):
    segs, t, prev_ch = [], 0.3, None     # the first beat starts at once: no near-black lead-in before the hook
    for i, d in enumerate(script):
        ch = d["chapter"]
        if i: t += (CH_GAP if (ch != prev_ch) else GAP)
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

def _center_band(c, y0=0.30, y1=0.62):
    g = cairo.LinearGradient(0, H * y0, 0, H * y1)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.0)
    g.add_color_stop_rgba(0.5, 0, 0, 0, 0.52)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    c.set_source(g); c.rectangle(0, H * y0, W, H * (y1 - y0)); c.fill()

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

def doc_caption(c, s, key, lt):
    """Documentary lower third: small caps fact tag with an accent bar (no slide-style title)."""
    a = ease_out(prog(lt, 0.4, 1.1))
    acc = sc.pal(key)[1]
    x, y = 96, H - 128
    g = cairo.LinearGradient(0, H - 260, 0, H)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.55 * a)
    c.set_source(g); c.rectangle(0, H - 260, W, 260); c.fill()
    c.set_source_rgba(acc[0], acc[1], acc[2], 0.95 * a); c.rectangle(x, y - 40, 6, 52); c.fill()
    sc.text(c, sc.caps(s), x + 24 + 14 * (1 - a), y, 38, sc.HEAD, (*sc.INK, a), track=3)

def lower_text(c, d, key, lt, y=812):
    acc = sc.pal(key)[1]
    fy = math.sin(lt * 0.9) * 5           # gentle continuous float so held text breathes
    # a title that wraps grows upward and pushes the sub down, so the two never overlap
    extra = 0.0
    if d.get("title"):
        nl = len(sc.wrap(c, sc.caps(d["title"]), 112, sc.DISP, 1640, True))
        extra = (nl - 1) * 112 * 1.08
        sc.kinetic(c, sc.caps(d["title"]), W / 2, y - extra / 2 + fy, 112, lt, acc, sc.DISP, maxw=1640)
    if d.get("sub"):
        a = ease_out(prog(lt, 0.35, 0.95))
        sc.block(c, d["sub"], W / 2, y + 112 + extra / 2 + fy, 46, sc.BODY, (*sc.INK, 0.92 * a),
                 maxw=1400, align="c", bold=True)

# ---------------------------------------------------------------- scene dispatch
def draw_scene(c, seg, lt):
    d, dur, key = seg["d"], seg["dur"], seg["ch"]
    scene = d["scene"]
    seed = seg["i"] * 7 + 3

    if scene == "chapter":
        draw_chapter_card(c, d, lt, key); return

    qs = [q for q in beat_shots(d) if med.has(q)]
    photo = bool(qs)
    if photo:
        # real free-licensed image(s) carry the beat; vector scene is the fallback
        if CINE:
            med.draw_shots(c, qs, lt, dur, seed=seed)
        else:
            med.draw_photo(c, qs[0], lt, dur, seed=seed)
        med.grade(c, key)
    else:
        space = scene in ("voyager", "radio", "earth", "moon")
        gt = seg["start"] + lt            # global time -> continuous backdrop drift
        # backdrop + illustration get a gentle ken-burns zoom; text stays crisp
        z = 1.0 + 0.045 * ease(prog(lt, 0, dur))
        c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
        sc.backdrop(c, key, gt, seed=seed, space=space)
        acc0 = sc.pal(key)[1]
        base = H * 0.52
        if scene == "earth":
            sc.earth(c, W / 2, H * 0.42, 230, lt, lights=d.get("lights", False))
        elif scene == "skyline":
            sc.skyline(c, base + 120, acc0, lt, decay=d.get("decay", 0.0), grow=d.get("grow", 0.0))
        elif scene == "flood":
            sc.skyline(c, base + 120, acc0, lt, decay=0.1)
            lvl = lerp(20, d.get("level", 200), ease(prog(lt, 0.2, dur)))
            sc.flood(c, base + 120, lvl, lt, acc0)
        elif scene == "reactor":
            sc.skyline(c, base + 150, (0.3, 0.33, 0.38), lt, decay=0.3)
            sc.reactor(c, W / 2, base + 150, lt, melt=d.get("melt", 0.0))
        elif scene == "bridge":
            sc.bridge(c, base + 120, lt, collapse=ease(prog(lt, 0.2, dur)) * d.get("collapse", 0.0))
            sc.flood(c, base + 120, 200, lt, acc0)
        elif scene == "strata":
            # clear flat-design cross-section: rock layers + ONE bright line
            # holding recognizable human objects, with a pointer to it
            anth = tn.strata(c, gt, key=key)
            bob = math.sin(gt * 3) * 6; cx = W * 0.5
            c.set_source_rgba(1.0, 0.86, 0.35, 0.95)
            c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(cx - 24, anth - 78 - bob); c.line_to(cx, anth - 48 - bob)
            c.line_to(cx + 24, anth - 78 - bob); c.stroke()
        elif scene == "nature":
            sc.skyline(c, base + 120, acc0, lt, decay=0.5, grow=d.get("grow", 0.0))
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
        if d.get("viz"):                     # explainer drawings (atom, repel, foil) -> lf_viz.py
            import lf_viz
            lf_viz.draw(c, d["viz"], lt, dur, key, quiet=scene in ("equation", "statement"), **(d.get("vopt") or {}))
        c.restore()

    acc = sc.pal(key)[1]
    # ---- text layer (no zoom) ----
    if scene == "statement":
        if d.get("title") or d.get("sub"):
            if photo:
                if d.get("dim"):     # bright footage: darken the whole frame first
                    c.set_source_rgba(0, 0, 0, d["dim"]); c.paint()
                _center_band(c)      # legibility band behind centered title on a photo
            else:
                if d.get("viz"):     # a drawing sits behind the title: push it back so text never collides
                    c.set_source_rgba(0, 0, 0, d.get("dim", 0.62)); c.paint()
                sc.vignette(c, 0.22)
            lower_text(c, d, key, lt, y=H * 0.44)
    elif scene == "shot":
        # pure footage / photography: the picture carries the line, no slide text
        if d.get("cap"):
            doc_caption(c, d["cap"], key, lt)
    elif scene == "equation":
        # typeset equation (Computer Modern) on a dimmed frame, eases up into place
        c.set_source_rgba(0, 0, 0, 0.58 if photo else 0.25); c.paint()
        es = lf_math.surface(d["tex"])
        ew, eh = es.get_width(), es.get_height()
        k = min(1.0, d.get("eqw", 1300) / ew, 330 / eh)
        a = ease_out(prog(lt, 0.15, 0.85))
        c.save(); c.translate(W / 2 - ew * k / 2, H * 0.40 - eh * k / 2 + 24 * (1 - a)); c.scale(k, k)
        c.set_source_surface(es, 0, 0); c.paint_with_alpha(a); c.restore()
        if d.get("title") or d.get("sub"):
            lower_text(c, d, key, lt, y=H * 0.40 + eh * k / 2 + 70)
    elif scene == "stat":
        # big animated number, centered
        if "num" in d and d["num"]:
            scrim(c, 300)
            sc.counter(c, d["num"], W / 2, H * 0.47, 240, lt, dur,
                       kind=d.get("numfmt", "comma"), suffix=d.get("suffix", ""), rgba=acc)
        if d.get("title"):
            sc.text(c, sc.caps(d["title"]), W / 2, H * 0.47 + 150, 70, sc.HEAD, sc.INK, align="c")
        if d.get("sub"):
            a = ease_out(prog(lt, 0.4, 1.0))
            sc.text(c, d["sub"], W / 2, H * 0.47 + 215, 42, sc.BODY, (*sc.SUB, a), align="c")
    else:
        scrim(c, 600)
        lower_text(c, d, key, lt, y=812)

    if d.get("arrow") and not (scene == "strata" and not photo):   # cartoon strata has its own pointer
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
        nl = len(sc.wrap(c, title.upper(), 130, sc.DISP, 1500, True))      # a two-line title pushes the label up
        top = H / 2 + 20 - nl * 130 * 1.08 / 2
        sc.text(c, f"CHAPTER {idx}", W / 2, min(H / 2 - 120, top - 56), 40, sc.HEAD, (*acc, a), align="c", track=8)
        sc.kinetic(c, title.upper(), W / 2, H / 2 + 20, 130, lt, sc.INK, sc.DISP, maxw=1500)

# ---------------------------------------------------------------- frames
def frames(segs, total, nframes):
    main = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    assert main.get_stride() == W * 4
    mc = cairo.Context(main)
    scn = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)   # current beat is drawn here
    sc_ = cairo.Context(scn)
    prv = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)   # outgoing beat's last frame
    pc = cairo.Context(prv)
    si, prev_si, have_prev = 0, -1, False
    for f in range(nframes):
        t = f / FPS
        while si + 1 < len(segs) and t >= segs[si + 1]["start"]:
            si += 1
        seg = segs[si]
        lt = t - seg["start"]
        if si != prev_si:
            if prev_si >= 0:                               # snapshot outgoing beat for the dissolve
                pc.set_operator(cairo.OPERATOR_SOURCE)
                pc.set_source_surface(scn, 0, 0); pc.paint()
                pc.set_operator(cairo.OPERATOR_OVER)
                have_prev = True
            prev_si = si
        # draw the current beat onto its own surface
        sc_.set_operator(cairo.OPERATOR_SOURCE); sc_.set_source_rgb(0, 0, 0); sc_.paint()
        sc_.set_operator(cairo.OPERATOR_OVER)
        draw_scene(sc_, seg, lt)
        scn.flush()
        # composite onto the main surface, cross-dissolving at each beat entry
        mc.set_source_rgb(0, 0, 0); mc.paint()
        if have_prev and lt < XFADE:
            mc.set_source_surface(prv, 0, 0); mc.paint()
            mc.set_source_surface(scn, 0, 0); mc.paint_with_alpha(ease(clamp(lt / XFADE, 0, 1)))
        else:
            mc.set_source_surface(scn, 0, 0); mc.paint()
        if CINE:
            med.grain(mc, f)
        # global overlays (not on branded cards)
        if seg["d"]["scene"] != "chapter":
            ci = CH_INDEX[seg["ch"]]
            sc.progressbar(mc, t / total, CHAPTERS, ci)
            sc.watermark(mc)
        # smooth open/close — never a sharp cut to or from black
        if t < FADE_IN:
            mc.set_source_rgba(0, 0, 0, 1 - ease(clamp(t / FADE_IN, 0, 1)))
            mc.rectangle(0, 0, W, H); mc.fill()
        elif t > total - FADE_OUT:
            mc.set_source_rgba(0, 0, 0, ease(clamp((t - (total - FADE_OUT)) / FADE_OUT, 0, 1)))
            mc.rectangle(0, 0, W, H); mc.fill()
        main.flush()
        yield bytes(main.get_data())

# ---------------------------------------------------------------- audio
def build_audio(segs, total, path):
    dia, sfx = [], []
    for s in segs:
        if s["audio"] is not None:
            dia.append((s["start"], s["audio"]))
        d = s["d"]
        # accents only, kept clean (NO noise riser on chapter turns — moaz flagged it):
        # a soft tonal shimmer marks each chapter; the score adds its own pad swell.
        if d["scene"] == "chapter" and not d.get("card"):
            sfx.append((s["start"] + 0.1, mus.shimmer(1.8, 0.16), 0.55))
        elif d.get("title") in ("MELTDOWN", "WE WERE HERE", "LONGER THAN THE SUN",
                                 "FROZEN FOREVER", "A BILLION YEARS"):
            sfx.append((s["start"] + 0.2, mus.boom(gain=0.5), 0.6))   # deep, soft reveal
        if d["scene"] in ("flood", "bridge"):
            sfx.append((s["start"], mus.sub_rumble(2.4, 0.3), 0.5))   # low atmospheric rumble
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
    if chap_lines:                                     # YouTube chapters must start at 0:00
        chap_lines[0] = "0:00 " + chap_lines[0].split(" ", 1)[1]
    if hasattr(T, "DESC"):
        desc = (f"{TITLE} | {getattr(T, 'BRAND_NAME', 'What If Lab')}\n\n{T.DESC.strip()}\n\nCHAPTERS\n"
                + "\n".join(chap_lines)
                + "\n\nMusic: original score, composed and synthesised for this film (royalty-free).\n"
                + image_credits_block() + "\n" + getattr(T, "TAGS", "") + "\n")
        open(path, "w").write(desc); return
    desc = f"""{TITLE} | What If Lab

Every human being vanishes in an instant. No apocalypse, no bodies — just gone. This is what happens to Earth next, from the first hour to a billion years later, and the one thing we made that outlives the planet itself.

A What If Lab thought experiment. Everything here is grounded in real science — power grids, nuclear safety, corrosion, ecology, geology and the Voyager probes — dramatised as a "what if".

CHAPTERS
{chr(10).join(chap_lines)}

Music: original score, composed and synthesised for this film (royalty-free).
{image_credits_block()}
#whatif #science #voyager #future #documentary
"""
    open(path, "w").write(desc)

def image_credits_block(limit=60):
    """Compact attribution for every real image used (CC BY needs it; NASA/CC0 as courtesy)."""
    cfile = os.path.join(med.MEDIA, "credits.json")
    if not os.path.exists(cfile):
        return ""
    try:
        cr = json.load(open(cfile))
    except Exception:
        return ""
    used = {med.slug(q) for q, _ in topic_queries()}
    seen, lines = set(), []
    for k_, v in cr.items():
        if k_ not in used: continue
        a = (v.get("attribution") or "").strip().replace("\n", " ")
        if a and a not in seen:
            seen.add(a); lines.append("• " + a)
    ccf = os.path.join(med.CLIPS, "credits.json")
    if os.path.exists(ccf):
        cc = json.load(open(ccf))
        for q, _ in topic_queries():
            if med.is_clip(q):
                a = cc.get(med.clip_spec(q)[0], "")
                if a and a not in seen:
                    seen.add(a); lines.append("• " + a)
    if not lines:
        return ""
    head = "\nIMAGE CREDITS (all free for commercial use + modification):"
    extra = f"\n…and {len(lines) - limit} more (see CREDITS.txt)." if len(lines) > limit else ""
    return head + "\n" + "\n".join(lines[:limit]) + extra + "\n"

def _thumb_photo(c, query, TW, TH):
    """Draw a cached JPG cover-fit as the thumbnail background; True on success."""
    if not med.has(query):
        return False
    try:
        from PIL import Image
        if med.is_clip(query):
            import subprocess, tempfile
            key, st, _r = med.clip_spec(query)
            tmp = os.path.join(tempfile.gettempdir(), "lf_thumb.png")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(st), "-i", med.clip_path(key),
                            "-frames:v", "1", tmp], check=True)
            im = Image.open(tmp).convert("RGB")
        else:
            im = Image.open(med.path_for(query)).convert("RGB")
        iw, ih = im.size
        scale = max(TW / iw, TH / ih)
        nw, nh = int(iw * scale + 0.5), int(ih * scale + 0.5)
        im = im.resize((nw, nh), Image.LANCZOS).crop(
            ((nw - TW) // 2, (nh - TH) // 2, (nw - TW) // 2 + TW, (nh - TH) // 2 + TH))
        r, g, b = im.split()
        bgra = Image.merge("RGBA", (b, g, r, Image.new("L", im.size, 255)))
        buf = bytearray(bgra.tobytes())
        stride = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, TW)
        ph = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, TW, TH, stride)
        c.set_source_surface(ph, 0, 0); c.paint()
        return True
    except Exception:
        return False

def make_thumb(path):
    TW, TH = 1280, 720
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, TW, TH)
    c = cairo.Context(s)
    th = getattr(T, "THUMB", None)
    if th:
        if th.get("viz"):                                    # drawn scene (e.g. the ring over a dusk sky)
            import lf_viz
            fs = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); fc = cairo.Context(fs)
            name, opts = th["viz"]
            sc.backdrop(fc, "cold", 6.0)                    # drawn scenes are transparent: give them the film's night backdrop
            lf_viz.draw(fc, name, 6.0, 10.0, "cold", quiet=True, **opts)
            c.save(); c.scale(TW / W, TH / H); c.set_source_surface(fs, 0, 0); c.paint(); c.restore()
        elif not _thumb_photo(c, th.get("img", ""), TW, TH):
            c.set_source_rgb(0.04, 0.06, 0.1); c.paint()
        g = cairo.LinearGradient(0, 0, TW * 0.75, 0)          # left-side scrim keeps type readable
        g.add_color_stop_rgba(0, 0, 0, 0, 0.78); g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
        c.set_source(g); c.paint()
        lines = th.get("lines", [])
        y0 = 360 - (len(lines) - 1) * 72
        for i, (ln, col) in enumerate(lines):
            sc.text(c, ln, 70, y0 + i * 150, th.get("size", 128), sc.DISP, sc._rgb(col), align="l")
        if th.get("sub"):
            sc.text(c, th["sub"], 74, 665, 40, sc.BODY, (0.75, 0.8, 0.88), align="l")
        s.write_to_png(path); return
    if _thumb_photo(c, "earth at night city lights from space", TW, TH):
        c.set_source_rgba(0, 0, 0, 0.42); c.rectangle(0, 0, TW, TH); c.fill()   # grade for type
    else:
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
        blk = image_credits_block(limit=10 ** 6)
        if blk:
            open(os.path.join(OUT, SLUG + "_CREDITS.txt"), "w").write(blk.strip() + "\n")
    sz = os.path.getsize(out_mp4) / 1e6
    print(f"DONE {out_mp4} ({sz:.1f} MB)", flush=True)

if __name__ == "__main__":
    main()
