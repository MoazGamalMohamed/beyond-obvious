# -*- coding: utf-8 -*-
"""فى سبيل العلم — long-form FILM renderer (16:9, 1920x1080).

SOUND FIRST: a film is rendered only from chapter chunks (FS-F<film><chapter>, films/chunks.py) whose every line
passes the same gate as the shorts (vo_gate: listener, vowels, pauses, voice drift, moaz's reading). Nothing here
voices or edits audio.

Picture: each line gets a scene from the film module's VIS table, keyed (chapter, line index):
  dict(kind="photo", photo="File:....jpg", move="in"|"out"|"left"|"right", focus=(fx, fy))   real image, slow camera
  dict(kind="number", text="٤٥٠٠ سنة", on="وخمسميت", photo=...)   big number slams in on a word (photo = blurred bg)
  dict(kind="duo", set="desert"|"night", mood_E=..., mood_P=..., props=[(emoji, word, x, y, size)])
  a line with no entry is a duo shot of the cast. Photos are Wikimedia Commons files under PD / CC0 / CC BY only
  (films/fetch_media.py checks the licence and writes films/media/credits.json for the description).
Cold open -> title card -> chapter cards (CHAPTERS) -> lines -> after the last line the follow NUDGE, then the NEXT
card (open loop). Karaoke captions with the word being spoken in gold, the cast talks on the voice envelope, music
ducked under the voice, -14 LUFS.

  python films/fs_film.py F01 render out.mp4 [FS-F0100 ...]   # whole film, or only the named chunks (look-test)
  python films/fs_film.py F01 frame <t> out.png [chunks...]
  python films/fs_film.py F01 sheet out.png [chunks...]       # 2 frames per line
  python films/fs_film.py F01 qa out.mp4|- [chunks...]        # pauses between/inside lines + loudness (exit 1 on a weird pause)
"""
import os, sys, re, json, math, importlib, subprocess
import numpy as np, cairo, soundfile as sf
from PIL import Image, ImageFilter

FILMS = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(FILMS)
sys.path[:0] = [HERE, FILMS]
import fs_cartoon as C
from fs_cartoon import (INK, WHITE, GOLD, GOLD_D, GOLD_L, CYAN, CYAN_D, NAVY, NAVY_D, RED, SAND, SAND_D,
                        prog, ease, ease_out, back, mix, rrect, fill_ink, ellipse)
from fs_shots import char, glow, cloud
import fs_auto as A
from fs_story import turn_gap, _finish, _music, MUSIC_DIR, SR
from chunks import chunks
import fisabil_tts as FT
from fisabil_eps import VOICE
import fisabil_masri as MS
from fetch_media import MEDIA, slug

W, H = 1920, 1080
FPS = int(os.environ.get("FILM_FPS", "30"))
CARD_TITLE, CARD_CH, END_NUDGE, END_NEXT = 3.6, 2.3, 2.6, 4.0
GROUND = 905                 # duo shots: feet line (captions sit in the band below)
CAP_Y, CAP_PX = H - 92, 60
XFADE = 0.28


# ============================================================ timeline
def _wav(path):
    p = path if os.path.exists(path) else os.path.join(HERE, "vo", os.path.basename(path))
    a, sr = sf.read(p)
    return (a.mean(1) if a.ndim > 1 else a).astype(np.float32), sr


def build(fid, only=None):
    mod = importlib.import_module("FS_" + fid)
    ch = chunks()
    vis = getattr(mod, "VIS", {})
    segs, t = [], 0.35
    for k, (chap, title) in enumerate(mod.CHAPTERS):
        code = f"FS-{fid}{k:02d}"
        if only and code not in only:
            continue
        ep = ch[code].EP
        meta = json.load(open(os.path.join(HERE, "vo", code + ".json"), encoding="utf-8"))
        bad = FT.vo_gate(ep, meta, VOICE)
        if bad:
            raise SystemExit(f"[{code}] REFUSING TO RENDER, voice not verified:\n  " +
                             "\n  ".join(f"line {i}: {r}" for i, r in sorted(bad.items())))
        words = json.load(open(os.path.join(HERE, "vo", code + "_words.json"), encoding="utf-8"))
        if title:
            segs.append(dict(kind="chapter", n=k, title=title, start=t, end=t + CARD_CH)); t += CARD_CH
        for i, ((who, text, o), m, ws) in enumerate(zip(ep["lines"], meta, words)):
            a, sr = _wav(m["wav"])
            n = max(1, int(sr * 0.03)); pad = (-len(a)) % n
            env = np.pad(np.abs(a), (0, pad)).reshape(-1, n).mean(1); env = env / (env.max() + 1e-6)
            spec = vis.get((chap, i)) or dict(kind="duo")
            segs.append(dict(kind="line", who=who, text=text, start=t, end=t + m["dur"], audio=a, sr=sr, env=env,
                             step=n / sr, words=[(w, t + x, t + y) for w, x, y in ws], chap=chap, title=title,
                             spec=spec, key=(chap, i)))
            t += m["dur"] + turn_gap(text, 0.16)
        if chap == "cold":
            segs.append(dict(kind="title", title=mod.TITLE, start=t, end=t + CARD_TITLE)); t += CARD_TITLE
    last = max(s["end"] for s in segs if s["kind"] == "line")
    if not only or f"FS-{fid}{len(mod.CHAPTERS) - 1:02d}" in only:
        segs.append(dict(kind="nudge", text=mod.NUDGE, start=last + 0.15, end=last + 0.15 + END_NUDGE))
        segs.append(dict(kind="next", text=mod.NEXT, start=last + 0.15 + END_NUDGE, end=last + 0.15 + END_NUDGE + END_NEXT))
        t = last + 0.15 + END_NUDGE + END_NEXT
    lint(mod, segs)
    cr = json.load(open(os.path.join(MEDIA, "credits.json"), encoding="utf-8"))
    miss = sorted({sp["photo"] for sp in mod.VIS.values() if sp.get("photo")} - set(cr))
    if miss:                                                         # every photo must be fetched + licence-checked
        raise SystemExit("photos not fetched yet (films/media_request.json film mode):\n  " + "\n  ".join(miss))
    return mod, segs, t


ANCHOR_KEYS = ("on", "water")


def _nomarks(w):
    return re.sub("[\u064b-\u0652\u0670]", "", w)


def anchor_problems(mod):
    """every word a picture waits for must still be in its line: after a reword a lost anchor silently falls back
    to the line start and the picture lands out of sync with the voice."""
    lines, n = {}, {}
    for row in mod.SCRIPT:
        chap, text = row[0], row[2]
        lines[(chap, n.get(chap, 0))] = text; n[chap] = n.get(chap, 0) + 1
    out = []
    for key, sp in getattr(mod, "VIS", {}).items():
        if key not in lines:
            out.append(f"{key}: no such line"); continue
        toks = lines[key].split()
        want = [v for k, v in sp.items() if (k in ANCHOR_KEYS or k.endswith("_on")) and isinstance(v, str)]
        want += [p[1] for p in sp.get("labels", []) + sp.get("props", []) if isinstance(p[1], str)]
        out += [f"{key} «{lines[key]}»: anchor '{w}' not in the line" for w in want if not any(_nomarks(w) in _nomarks(x) for x in toks)]
    return out


def lint(mod, segs):
    """every word on screen is clean Egyptian (same lint as the shorts), and every picture's anchor word is spoken."""
    ap = anchor_problems(mod)
    if ap:
        raise SystemExit("picture anchors lost after a reword:\n  " + "\n  ".join(ap))
    txt = [mod.TITLE, mod.NUDGE, mod.NEXT] + [s["title"] for s in segs if s["kind"] == "chapter"]
    for s in segs:
        if s["kind"] == "line":
            txt.append(s["spec"].get("text", "")); txt += [p[0] for p in s["spec"].get("labels", [])]
    probs = [f"'{x}': {p}" for x in txt if x for p in MS.lint(x)]
    if probs:
        raise SystemExit("on-screen text not clean masri:\n  " + "\n  ".join(probs))


class F:
    """the film being rendered (module-level so forked workers share it)."""
    mod = segs = None; dur = 0.0


def mouth(who, t):
    for s in F.segs:
        if s["kind"] == "line" and s["who"] == who and s["start"] <= t < s["end"]:
            i = int((t - s["start"]) / s["step"])
            return min(1.0, s["env"][i] * 1.4) if 0 <= i < len(s["env"]) else 0.0
    return 0.0


def seg_at(t):
    cur = F.segs[0]
    for s in F.segs:
        if s["kind"] in ("nudge",):
            continue
        if t >= s["start"] - 1e-4:
            cur = s
    return cur


def span(s):
    """a line's scene lasts until the next segment starts."""
    later = [x["start"] for x in F.segs if x["start"] > s["start"] + 1e-4 and x["kind"] != "nudge"]
    return (min(later) if later else F.dur) - s["start"]


def word_t(s, w):
    """absolute time of the first word of line s that contains w (a word index works too)."""
    if isinstance(w, int):
        return s["words"][min(w, len(s["words"]) - 1)][1]
    for x, a, _b in s["words"]:
        if w in x:
            return a
    for x, a, _b in s["words"]:                        # the script may spell a vowel the anchor leaves out (إيدِك / إيدك)
        if _nomarks(w) in _nomarks(x):
            return a
    return s["start"] + 0.2


# ============================================================ painters
_IMG = {}
def photo_surf(title, blur=0):
    key = (title, blur)
    if key not in _IMG:
        p = os.path.join(MEDIA, slug(title) + ".jpg")
        im = Image.open(p).convert("RGB")
        if blur:
            im = im.resize((im.width // 4, im.height // 4)).filter(ImageFilter.GaussianBlur(blur)).resize(im.size)
        a = np.asarray(im.convert("RGBA"))[..., [2, 1, 0, 3]].copy()
        s = cairo.ImageSurface.create_for_data(memoryview(a), cairo.FORMAT_ARGB32, im.width, im.height, im.width * 4)
        _IMG[key] = (s, a, im.width, im.height)
    return _IMG[key]


def paint_photo(ctx, title, k, move="in", focus=(0.5, 0.5), blur=0, dark=0.0):
    s, _a, iw, ih = photo_surf(title, blur)
    z = {"in": 1.0 + 0.09 * k, "out": 1.09 - 0.09 * k}.get(move, 1.05)
    sc = max(W / iw, H / ih) * z
    dx = {"left": 1, "right": -1}.get(move, 0) * (k - 0.5) * (iw * sc - W) * 0.8
    cx = W / 2 + (0.5 - focus[0]) * (iw * sc - W) * 0.5 + dx
    cy = H / 2 + (0.5 - focus[1]) * (ih * sc - H) * 0.5
    ctx.save(); ctx.translate(cx, cy); ctx.scale(sc, sc)
    ctx.set_source_surface(s, -iw / 2, -ih / 2); ctx.get_source().set_filter(cairo.FILTER_GOOD); ctx.paint(); ctx.restore()
    g = cairo.LinearGradient(0, H * 0.55, 0, H)                     # caption band stays readable on any photo
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    if dark:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.03, 0.08, dark); ctx.fill()


def bg_desert(ctx, t, night=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *mix((0.98, 0.58, 0.32), (0.08, 0.1, 0.28), night))
    g.add_color_stop_rgb(0.6, *mix((1.0, 0.86, 0.52), (0.2, 0.2, 0.42), night)); g.add_color_stop_rgb(1, *SAND)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    if night < 0.5:
        glow(ctx, 1560, 230, 260, (1, 0.95, 0.7), 0.55); C.cartoon_sun(ctx, 1560, 230, 85, t, 1.0, "happy")
    for i in range(4):
        x = (300 + i * 520 + t * (12 + 4 * i)) % (W + 400) - 200
        cloud(ctx, x, 150 + 70 * (i % 2), 1.1, 0.7 * (1 - night))
    for px, base, hgt, col, side in ((420, 700, 400, (0.9, 0.66, 0.38), (0.78, 0.52, 0.3)),
                                     (960, 980, 560, (0.95, 0.73, 0.43), (0.8, 0.55, 0.3)),
                                     (1460, 560, 300, (0.88, 0.64, 0.36), (0.75, 0.5, 0.28))):
        gy = 760
        ctx.move_to(px - base / 2, gy); ctx.line_to(px, gy - hgt); ctx.line_to(px + base / 2, gy); ctx.close_path()
        ctx.set_source_rgb(*mix(col, (0.35, 0.32, 0.5), night * 0.6)); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.move_to(px, gy - hgt); ctx.line_to(px + base / 2, gy); ctx.line_to(px + base * 0.12, gy); ctx.close_path()
        ctx.set_source_rgba(*mix(side, (0.2, 0.2, 0.35), night * 0.6), 0.9); ctx.fill()
    for i in range(3):
        yb = 760 + i * 90
        ctx.move_to(-50, H); ctx.line_to(-50, yb)
        for xx in range(-50, W + 100, 60):
            ctx.line_to(xx, yb + 22 * math.sin(xx * 0.004 + i * 2 + 0.05 * t))
        ctx.line_to(W + 100, H); ctx.close_path(); ctx.set_source_rgb(*mix(SAND, SAND_D, i * 0.3)); ctx.fill()


def bg_bedroom(ctx, t):
    """night bedroom: moonlit window, bed, lamp glow (film 2, sleep)."""
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.12, 0.13, 0.32); g.add_color_stop_rgb(1, 0.2, 0.2, 0.42)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    ctx.rectangle(0, 860, W, H - 860); ctx.set_source_rgb(0.33, 0.22, 0.2); ctx.fill()                  # wooden floor
    for x in range(0, W, 160):
        ctx.move_to(x, 860); ctx.line_to(x - 60, H); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(3); ctx.stroke()
    rrect(ctx, 150, 120, 380, 330, 26); ctx.set_source_rgb(0.05, 0.07, 0.2); ctx.fill_preserve()       # window
    ctx.set_source_rgb(0.85, 0.8, 0.7); ctx.set_line_width(16); ctx.stroke()
    for j in range(12):
        x = 180 + (j * 83) % 320; y = 150 + (j * 47) % 260
        ctx.arc(x, y, 3 + (j % 2), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 0.85, 0.5 + 0.5 * math.sin(t * 3 + j)); ctx.fill()
    glow(ctx, 430, 210, 120, (1, 0.95, 0.7), 0.35); A.emoji(ctx, "1f319", 430, 210, 110, t)
    ctx.move_to(340, 120); ctx.line_to(340, 450); ctx.move_to(150, 285); ctx.line_to(530, 285)
    ctx.set_source_rgb(0.85, 0.8, 0.7); ctx.set_line_width(10); ctx.stroke()
    rrect(ctx, 1480, 640, 460, 230, 30); ctx.set_source_rgb(0.55, 0.38, 0.3); ctx.fill()                # bed
    rrect(ctx, 1500, 600, 440, 120, 40); ctx.set_source_rgb(0.4, 0.55, 0.95); ctx.fill()                 # blanket
    rrect(ctx, 1520, 560, 150, 70, 30); ctx.set_source_rgb(0.95, 0.95, 1.0); ctx.fill()                  # pillow
    glow(ctx, 1380, 560, 160, (1, 0.85, 0.5), 0.3)                                                       # lamp
    ctx.move_to(1340, 860); ctx.line_to(1420, 860); ctx.line_to(1395, 700); ctx.line_to(1365, 700); ctx.close_path()
    ctx.set_source_rgb(0.3, 0.25, 0.3); ctx.fill()
    ctx.move_to(1320, 600); ctx.line_to(1440, 600); ctx.line_to(1410, 520); ctx.line_to(1350, 520); ctx.close_path()
    ctx.set_source_rgb(1.0, 0.85, 0.55); ctx.fill()


def bg_studio(ctx, t, c1=NAVY, c2=NAVY_D):
    g = cairo.RadialGradient(W / 2, H * 0.42, 50, W / 2, H * 0.42, W * 0.75)
    g.add_color_stop_rgb(0, *mix(c1, (0.2, 0.3, 0.6), 0.5)); g.add_color_stop_rgb(1, *c2)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.translate(W / 2, H * 0.42); ctx.rotate(0.05 * t)
    for i in range(24):
        a0 = i * 2 * math.pi / 24
        ctx.move_to(0, 0); ctx.arc(0, 0, W, a0, a0 + math.pi / 48); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.035); ctx.fill()
    ctx.restore()


def _pyr_xy(h):
    """big side-view pyramid: base 560..1360 at y=840, apex y=260; h = 0..1 fraction built (truncated top)."""
    top = 840 - 580 * h
    half = 400 * (1 - h)
    return 960 - half, 960 + half, top


def _block(ctx, x, y, w=70, hh=46, col=(0.92, 0.82, 0.62)):
    ctx.rectangle(x - w / 2, y - hh, w, hh); ctx.set_source_rgb(*col); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()


def paint_ramp(ctx, s, t, sp):
    """drawn diagrams for how the blocks went up (straight / spiral / internal ramp, the Hatnub quarry ramp,
    setting a block in place, levers). The drawing grows from the line's first word; a block keeps moving."""
    v = sp.get("ramp", "straight")
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.55, 0.78, 0.98); g.add_color_stop_rgb(0.75, 1.0, 0.9, 0.7)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    ctx.rectangle(0, 840, W, H - 840); ctx.set_source_rgb(*SAND); ctx.fill()
    k = 1.0 if sp.get("cont") else ease(prog(t, s["start"] + 0.1, s["start"] + 1.6))
    loop = (t % 3.0) / 3.0                                          # absolute time: a block keeps moving across lines
    stone, mud = (0.93, 0.76, 0.48), (0.62, 0.42, 0.25)
    if v in ("straight", "spiral", "internal", "place"):
        hb = sp.get("built", 0.62 if v != "place" else 0.97)
        xl, xr, top = _pyr_xy(hb)
        ctx.move_to(560, 840); ctx.line_to(xl, top); ctx.line_to(xr, top); ctx.line_to(1360, 840); ctx.close_path()
        ctx.set_source_rgba(*stone, 0.45 if v == "internal" else 1.0); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        for r in range(1, 12):                                       # courses of blocks
            y = 840 - r * (840 - top) / 12
            if y > top:
                a = (840 - y) / 580
                ctx.move_to(560 + 400 * a, y); ctx.line_to(1360 - 400 * a, y)
                ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(2); ctx.stroke()
        if v == "straight":
            x0 = 330                                                 # foot clear of the speaker badge
            ctx.move_to(x0, 840); ctx.line_to(x0 + (xl - x0) * k, 840 - (840 - top) * k)
            ctx.line_to(x0 + (xl - x0) * k + 70 * k, 840 - (840 - top) * k); ctx.line_to(x0 + 200, 840); ctx.close_path()
            ctx.set_source_rgb(*mud); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            q = loop * k; ang = math.atan2(840 - top, xl - x0)
            ctx.save(); ctx.translate(x0 + (xl - x0) * q + 30, 840 - (840 - top) * q); ctx.rotate(-ang)
            _block(ctx, 0, -2, 64, 42); ctx.restore()
        elif v == "spiral":
            pts, n = [], 4
            for j in range(n + 1):
                y = 840 - j * (840 - top) / n; a = (840 - y) / 580
                x = (560 + 400 * a) if j % 2 == 0 else (1360 - 400 * a)
                pts.append((x, y))
            tot = k * n
            ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for j in range(n):
                f = min(1.0, max(0.0, tot - j))
                if f <= 0:
                    break
                (x0, y0), (x1, y1) = pts[j], pts[j + 1]
                ctx.move_to(x0, y0); ctx.line_to(x0 + (x1 - x0) * f, y0 + (y1 - y0) * f)
                ctx.set_source_rgb(*mud); ctx.stroke_preserve(); ctx.set_source_rgba(*INK, 0.0); ctx.stroke()
            j = int(loop * n); f = loop * n - j
            (x0, y0), (x1, y1) = pts[j], pts[j + 1]
            if k > 0.95:
                _block(ctx, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f - 10)
        elif v == "internal":
            ctx.set_dash([18, 12]); ctx.set_line_width(14)
            pts = [(700, 800), (1200, 760), (1120, 640), (800, 600), (870, 480), (1050, 450)]
            n = len(pts) - 1; tot = k * n
            ctx.move_to(*pts[0])
            for j in range(n):
                f = min(1.0, max(0.0, tot - j))
                if f <= 0:
                    break
                (x0, y0), (x1, y1) = pts[j], pts[j + 1]
                ctx.line_to(x0 + (x1 - x0) * f, y0 + (y1 - y0) * f)
            ctx.set_source_rgb(*RED); ctx.stroke(); ctx.set_dash([])
        else:                                                        # place: the last block lowered into its slot
            y = lerp_(300, top + 40, ease(prog(t, s["start"] + 0.6, s["start"] + 2.2)))
            _block(ctx, 960, y, 90, 56, (0.98, 0.9, 0.7))
            ctx.rectangle(915, top - 2, 90, 6); ctx.set_source_rgba(*GOLD, 0.8); ctx.fill()
    elif v == "hatnub":                                              # steep quarry ramp, stairs, post holes
        ctx.move_to(0, 840); ctx.line_to(700, 840); ctx.line_to(1300, 220); ctx.line_to(W, 220); ctx.line_to(W, H); ctx.line_to(0, H)
        ctx.close_path(); ctx.set_source_rgb(0.86, 0.78, 0.64); ctx.fill()
        ctx.move_to(700, 840); ctx.line_to(1300, 220); ctx.line_to(1380, 220); ctx.line_to(800, 840); ctx.close_path()
        ctx.set_source_rgb(*mud); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        for j in range(14):                                          # stairs on both sides
            f = j / 14
            for dx in (-46, 126):
                x = 700 + dx + 600 * f; y = 840 - 620 * f
                ctx.move_to(x, y); ctx.line_to(x + 34, y); ctx.set_source_rgba(*INK, 0.7); ctx.set_line_width(4); ctx.stroke()
        ho = sp.get("holes_on")
        hk = 0.0 if ho is None else ease(prog(t, word_t(s, ho) - 0.05, word_t(s, ho) + 0.5))
        for j in range(5):
            f = 0.12 + j * 0.19; x = 700 + 210 + 600 * f; y = 840 - 620 * f - 20
            ctx.arc(x, y, 14 + 6 * hk, 0, 2 * math.pi); ctx.set_source_rgb(0.25, 0.18, 0.12); ctx.fill()
            if hk > 0.05:
                ctx.arc(x, y, 30 * hk, 0, 2 * math.pi); ctx.set_source_rgba(*GOLD, 0.8 * hk); ctx.set_line_width(5); ctx.stroke()
        q = loop * k; bx, by = 740 + 560 * q, 840 - 580 * q
        ctx.move_to(bx + 30, by - 30); ctx.line_to(1330, 200); ctx.set_source_rgb(0.45, 0.3, 0.15); ctx.set_line_width(5); ctx.stroke()
        ctx.save(); ctx.translate(bx, by); ctx.rotate(-math.atan2(620, 600)); _block(ctx, 0, -6, 80, 52); ctx.restore()
    elif v == "lever":                                               # a wooden lever on a stone fulcrum lifts one edge
        ph = (math.sin((t - s["start"]) * 2.4) + 1) / 2              # 0 rest .. 1 handle pushed down
        a = 0.26 - 0.32 * ph
        lift = 26 * ph
        ctx.save(); ctx.translate(1020, 840); ctx.rotate(-0.05 * ph)   # the block tips up on its right corner
        _block(ctx, 0, -lift * 0.6, 300, 190); ctx.restore()
        ctx.move_to(800, 842); ctx.line_to(838, 800); ctx.line_to(876, 842); ctx.close_path()
        ctx.set_source_rgb(0.5, 0.5, 0.55); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.save(); ctx.translate(838, 800); ctx.rotate(a)
        ctx.rectangle(-380, -11, 470, 22); ctx.set_source_rgb(0.55, 0.36, 0.18); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke(); ctx.restore()
        hx, hy = 838 - 380 * math.cos(a), 800 - 380 * math.sin(a)   # push arrow on the handle
        ctx.set_source_rgba(*RED, 0.9); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(hx, hy - 120); ctx.line_to(hx, hy - 40); ctx.stroke()
        ctx.move_to(hx - 22, hy - 66); ctx.line_to(hx, hy - 40); ctx.line_to(hx + 22, hy - 66); ctx.stroke()
    elif v == "sledge":                                              # block / statue on a wooden sledge, crews on ropes
        wall = sp.get("style") == "wall"                             # the tomb painting: flat ochre figures on a plaster wall
        if wall:
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgb(0.93, 0.85, 0.68); ctx.fill()
            for yb in (70, 905):
                ctx.rectangle(0, yb, W, 16); ctx.set_source_rgb(0.72, 0.33, 0.2); ctx.fill()
                ctx.rectangle(0, yb + 22, W, 8); ctx.set_source_rgb(0.2, 0.45, 0.55); ctx.fill()
        wk = 1.0 if sp.get("water") is True else (0.0 if not sp.get("water") else
                                                   ease(prog(t, word_t(s, sp["water"]) - 0.1, word_t(s, sp["water"]) + 0.5)))
        gy, sx = 840, 720
        fig = (0.72, 0.33, 0.2) if wall else INK
        speed = 40 + 50 * wk                                         # wet sand: the crew walks faster
        if not wall:                                                 # pebbles slide past = the sledge is moving
            for j in range(26):
                x = (j * 97 + 37 * (j % 3) - speed * (t - s["start"])) % (W + 100) - 50
                ctx.arc(x, gy + 18 + 26 * (j % 4), 4 + j % 3, 0, 2 * math.pi); ctx.set_source_rgba(*SAND_D, 0.9); ctx.fill()
            if wk > 0:                                               # dark wet strip in front of the runners
                ctx.rectangle(sx + 230, gy, 420 * wk, 14); ctx.set_source_rgba(0.55, 0.42, 0.25, 0.75 * wk); ctx.fill()
        ctx.set_source_rgb(0.55, 0.36, 0.18)                         # the sledge: two runners with curled fronts
        ctx.move_to(sx - 250, gy - 6); ctx.line_to(sx + 200, gy - 6); ctx.curve_to(sx + 250, gy - 6, sx + 260, gy - 40, sx + 230, gy - 52)
        ctx.line_to(sx + 214, gy - 40); ctx.line_to(sx - 250, gy - 40); ctx.close_path(); ctx.fill_preserve()
        ctx.set_source_rgb(*fig); ctx.set_line_width(4); ctx.stroke()
        if sp.get("statue"):                                         # seated colossus in profile, facing the crew
            col = (0.82, 0.74, 0.6) if not wall else (0.86, 0.6, 0.35)
            bx, by = sx - 230, gy - 40
            pts = [(0, 0), (0, -250), (30, -250), (30, -470), (55, -480), (45, -560), (70, -600), (150, -600), (165, -560),
                   (150, -500), (140, -470), (160, -300), (310, -270), (320, -240), (300, -20), (340, -10), (340, 0)]
            ctx.move_to(bx + pts[0][0], by + pts[0][1])
            for x_, y_ in pts[1:]:
                ctx.line_to(bx + x_, by + y_)
            ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill_preserve(); ctx.set_source_rgb(*fig); ctx.set_line_width(5); ctx.stroke()
            ctx.arc(bx + 112, by - 528, 40, 0, 2 * math.pi); ctx.set_source_rgb(*mix(col, WHITE, 0.25)); ctx.fill_preserve()
            ctx.set_source_rgb(*fig); ctx.set_line_width(4); ctx.stroke()
            ctx.arc(bx + 130, by - 535, 6, 0, 2 * math.pi); ctx.fill()                      # eye
            for k_ in range(4):                                       # stripes of the headdress
                ctx.move_to(bx + 62 + 6 * k_, by - 590 + 30 * k_); ctx.line_to(bx + 76, by - 590 + 30 * k_ + 12); ctx.stroke()
        else:
            _block(ctx, sx - 20, gy - 40, 380, 230, (0.93, 0.76, 0.48))
        n = sp.get("crew", 6)
        rows = 2 if n > 8 else 1
        per = (n + rows - 1) // rows
        for r in range(rows):                                        # ropes from the sledge nose to the crew
            ry = gy - 70 - 46 * r
            ctx.move_to(sx + 230, gy - 46); ctx.line_to(sx + 330, ry); ctx.line_to(W - 60, ry - 20)
            ctx.set_source_rgb(0.5, 0.36, 0.2); ctx.set_line_width(5); ctx.stroke()
            for j in range(per):
                x = sx + 380 + j * (W - 60 - sx - 420) / max(1, per - 1)
                ph = (t - s["start"]) * (3.0 + 2.0 * wk) + j * 0.9 + r * 0.5
                _puller(ctx, x, gy - 4 - 30 * r, 150 - 16 * r, ph, fig)
        if wk > 0.02:                                                # the water man pours from a jar on the sledge nose
            px, py = sx + 200, gy - 52
            _puller(ctx, px, py, 140, 0.0, fig, lean=-0.15, pour=True)
            ctx.set_source_rgba(0.25, 0.55, 0.95, 0.9 * wk)
            for j in range(9):
                f = ((t * 1.6 + j / 9.0) % 1.0)
                ctx.arc(px + 70 + 60 * f, py - 120 + (gy - py + 120) * f * f, 6, 0, 2 * math.pi); ctx.fill()
    elif v == "bars":                                                # pull force: dry vs wet sand
        ctx.rectangle(0, 0, W, H); bg_studio(ctx, t)
        vals = sp.get("bars", [("ناشف", 1.0, RED), ("مبلول", 0.5, (0.2, 0.75, 0.45))])
        for j, (lb, val, col) in enumerate(vals):
            y = 330 + j * 230
            kk = ease(prog(t, s["start"] + 0.3 + 0.5 * j, s["start"] + 1.3 + 0.5 * j))
            C.ar_draw(ctx, lb, 1650, y + 50, 72, WHITE, 8, INK)
            ctx.rectangle(1440 - 1060 * val * kk, y, 1060 * val * kk, 100); ctx.set_source_rgb(*col); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    elif v == "compass":                                             # the base seen from above, sides facing N/S/E/W
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgb(*SAND); ctx.fill()
        cx, cy, a = 960, 470, 250
        rot = 0.25 * (1 - ease(prog(t, s["start"], s["start"] + 1.4))) if not sp.get("cont") else 0.0
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
        for q, colr in enumerate([(0.95, 0.82, 0.55), (0.88, 0.72, 0.45), (0.8, 0.64, 0.38), (0.9, 0.77, 0.5)]):
            ctx.move_to(0, 0); ang = q * math.pi / 2
            ctx.line_to(a * math.cos(ang + math.pi / 4) * 1.414, a * math.sin(ang + math.pi / 4) * 1.414)
            ctx.line_to(a * math.cos(ang + 3 * math.pi / 4) * 1.414, a * math.sin(ang + 3 * math.pi / 4) * 1.414)
            ctx.close_path(); ctx.set_source_rgb(*colr); ctx.fill()
        ctx.rectangle(-a, -a, 2 * a, 2 * a); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.restore()
        if sp.get("cont"):                                           # the sides sit on the true lines: glow them
            ctx.rectangle(cx - a, cy - a, 2 * a, 2 * a); ctx.set_source_rgba(*GOLD, 0.5 + 0.4 * math.sin(t * 5))
            ctx.set_line_width(14); ctx.stroke()
        ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(*RED)
        for dx, dy in ((0, -1), (0, 1), (1, 0), (-1, 0)):            # dashed cardinal lines
            ctx.set_dash([20, 14]); ctx.move_to(cx + dx * (a + 20), cy + dy * (a + 20)); ctx.line_to(cx + dx * (a + 150), cy + dy * (a + 150))
            ctx.stroke()
        ctx.set_dash([])
    elif v == "hypno":                                               # one night of sleep: 5 cycles (hypnogram)
        bg_studio(ctx, t, (0.12, 0.14, 0.32), (0.03, 0.04, 0.12))
        L1, YD, YR, x0, x1 = 450, 720, 270, 300, 1440
        ctx.set_source_rgba(1, 1, 1, 0.12); ctx.set_line_width(2)
        for y in (YR, L1, YD):
            ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.stroke()
        A.emoji(ctx, "1f319", x0 + 20, 150, 110, t); A.emoji(ctx, "1f305", x1 - 20, 150, 110, t)
        Lc = (x1 - x0) / 5.0
        segs_ = []                                                   # (xa, ya, xb, yb, kind)
        for c in range(5):
            d = [1.0, 0.8, 0.4, 0.15, 0.0][c]; wr = [0.1, 0.18, 0.26, 0.34, 0.42][c]
            yd = L1 + (YD - L1) * d; b = 0.2; c_ = b + 0.4 * d; e = c_ + 0.1; r0 = 1 - wr
            pts = [(0, L1, "l"), (0.1, L1, "l"), (b, yd, "d"), (c_, yd, "d"), (e, L1, "l"), (r0 - 0.02, L1, "l"), (r0, YR, "r"), (1.0, YR, "r")]
            for (fa, ya, _), (fb, yb, kb) in zip(pts, pts[1:]):
                segs_.append((x0 + (c + fa) * Lc, ya, x0 + (c + fb) * Lc, yb, kb if ya == yb else "l"))
        kk = ease(prog(t, s["start"] + 0.2, s["start"] + 2.2)) if not sp.get("cont") else 1.0
        xe = x0 + (x1 - x0) * kk
        cols = {"l": (0.85, 0.88, 0.95), "d": (0.3, 0.6, 1.0), "r": (1.0, 0.35, 0.4)}
        hi = sp.get("hi")
        for xa, ya, xb, yb, kd in segs_:
            if xa >= xe:
                break
            f = min(1.0, (xe - xa) / max(1e-6, xb - xa))
            ctx.move_to(xa, ya); ctx.line_to(xa + (xb - xa) * f, ya + (yb - ya) * f)
            lw = 10 if kd == "l" else 16
            if hi and ((hi == "deep" and kd == "d" and xa < x0 + 2 * Lc) or (hi == "rem" and kd == "r" and xa > x0 + 3 * Lc)):
                lw = 26 + 6 * math.sin(t * 6)
            ctx.set_source_rgb(*cols[kd]); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    elif v == "brain":                                               # cartoon brain: wash / trash / half / emo / replay / space
        mode = sp.get("mode", "wash")
        bg_studio(ctx, t, (0.12, 0.14, 0.32), (0.03, 0.04, 0.12))
        kk = ease(prog(t, s["start"] + 0.1, s["start"] + 1.8)) if not sp.get("cont") else 1.0
        pink, pink_d = (0.98, 0.62, 0.68), (0.85, 0.42, 0.5)
        if mode == "half":                                           # seen from above: two halves, one keeps watch
            for side in (-1, 1):
                awake = side == -1
                ellipse(ctx, 960 + side * 175, 480, 165, 260)
                col = pink if awake else mix(pink_d, (0.2, 0.2, 0.35), 0.55 * kk)
                fill_ink(ctx, col, lw=7)
                for j in range(5):
                    ctx.move_to(960 + side * 60, 300 + j * 75)
                    ctx.curve_to(960 + side * 140, 280 + j * 75, 960 + side * 200, 350 + j * 75, 960 + side * 290, 320 + j * 75)
                    ctx.set_source_rgba(*INK, 0.45); ctx.set_line_width(5); ctx.stroke()
                if awake:
                    glow(ctx, 960 + side * 175, 480, 300, GOLD, 0.25 + 0.1 * math.sin(t * 4))
            A.emoji(ctx, "1f441", 785, 230, 110, t)
        elif mode != "space":                                        # side view
            ctx.save(); ctx.translate(960, 470)
            for ex, ey, rx, ry in ((-120, -40, 260, 200), (120, -60, 240, 190), (0, -120, 260, 150), (60, 90, 230, 120)):
                ellipse(ctx, ex, ey, rx, ry); ctx.set_source_rgb(*pink); ctx.fill()
            ctx.restore()
            ellipse(ctx, 1050, 640, 120, 70); ctx.set_source_rgb(*pink_d); ctx.fill()                       # cerebellum
            ctx.move_to(930, 600); ctx.curve_to(940, 700, 960, 760, 950, 820); ctx.set_source_rgb(*pink_d); ctx.set_line_width(60); ctx.stroke()
            for j in range(9):                                       # folds
                a0 = j * 0.7
                ctx.move_to(700 + 70 * j, 330 + 60 * math.sin(a0)); ctx.curve_to(740 + 70 * j, 400, 680 + 70 * j, 470, 730 + 70 * j, 560 + 40 * math.cos(a0))
                ctx.set_source_rgba(*pink_d, 0.9); ctx.set_line_width(6); ctx.stroke()
            if mode in ("wash", "trash"):
                rnd = [((j * 137) % 560 + 680, (j * 89) % 300 + 330) for j in range(28)]
                wave = (t % 3.0) / 3.0 if mode == "wash" else -1.0
                for j, (x, y) in enumerate(rnd):
                    clean = mode == "wash" and x < 640 + 720 * wave
                    a_ = (0.0 if clean else 0.9) * (kk if mode == "trash" else 1.0)
                    ctx.arc(x, y, 9, 0, 2 * math.pi); ctx.set_source_rgba(0.42, 0.33, 0.2, a_); ctx.fill()
                if mode == "wash":
                    xw = 640 + 720 * wave
                    g = cairo.LinearGradient(xw - 160, 0, xw + 40, 0)
                    g.add_color_stop_rgba(0, 0.3, 0.65, 1.0, 0); g.add_color_stop_rgba(0.8, 0.4, 0.75, 1.0, 0.55); g.add_color_stop_rgba(1, 0.4, 0.75, 1.0, 0)
                    ctx.rectangle(xw - 160, 250, 200, 450); ctx.set_source(g); ctx.fill()
            elif mode == "emo":                                      # feelings loud, logic quiet
                ek = ease(prog(t, word_t(s, sp.get("emo_on", 0)) - 0.05, word_t(s, sp.get("emo_on", 0)) + 0.4))
                glow(ctx, 1000, 520, 170, RED, 0.6 * ek * (0.8 + 0.2 * math.sin(t * 7)))
                lk = ease(prog(t, word_t(s, sp.get("logic_on", 0)) - 0.05, word_t(s, sp.get("logic_on", 0)) + 0.4)) if sp.get("logic_on") else 0.0
                ellipse(ctx, 760, 400, 130, 110); ctx.set_source_rgba(0.1, 0.12, 0.3, 0.55 * lk); ctx.fill()
            elif mode == "glow":                                     # a scan: every part of it is working
                for j in range(14):
                    x = 720 + (j * 151) % 480; y = 330 + (j * 97) % 300
                    glow(ctx, x, y, 90, [GOLD, RED, (0.4, 0.8, 1.0)][j % 3], 0.35 + 0.3 * math.sin(t * 3 + j * 1.3))
            elif mode == "replay":                                   # the same cells fire again in the same order
                pts = [(700 + 75 * j, 470 + 70 * math.sin(j * 0.9)) for j in range(8)]
                ph = ((t - s["start"]) % 1.6) / 1.6
                for j, (x, y) in enumerate(pts):
                    on = abs(ph * 8 - j) < 0.8
                    if j:
                        ctx.move_to(*pts[j - 1]); ctx.line_to(x, y); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(4); ctx.stroke()
                    if on:
                        glow(ctx, x, y, 60, GOLD, 0.8)
                    ctx.arc(x, y, 20, 0, 2 * math.pi); ctx.set_source_rgb(*(GOLD if on else WHITE)); ctx.fill_preserve()
                    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        if mode == "space":                                          # close-up: the gaps between cells open up (~60%)
            gap = 14 + 22 * kk
            for r in range(3):
                for c in range(5):
                    x = 960 + (c - 2) * (90 + gap); y = 470 + (r - 1) * (90 + gap)
                    ctx.arc(x, y, 42, 0, 2 * math.pi); ctx.set_source_rgb(*mix(pink, WHITE, 0.3)); ctx.fill_preserve()
                    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            if kk > 0.5:
                ctx.set_source_rgba(0.35, 0.7, 1.0, 0.35 * kk)
                for r in range(3):
                    ctx.rectangle(960 - 2.5 * (90 + gap), 470 + (r - 1) * (90 + gap) + 45, 5 * (90 + gap), gap - 6); ctx.fill()
    elif v == "tongue":                                              # the tongue-map myth, then taste buds everywhere
        bg_studio(ctx, t, (0.5, 0.2, 0.35), (0.18, 0.05, 0.14))
        def tongue_path():
            ctx.move_to(700, 180); ctx.curve_to(690, 520, 760, 860, 960, 880); ctx.curve_to(1160, 860, 1230, 520, 1220, 180)
            ctx.curve_to(1100, 140, 820, 140, 700, 180); ctx.close_path()
        tongue_path(); ctx.set_source_rgb(0.95, 0.5, 0.55); ctx.fill()
        mode = sp.get("mode", "map")
        if mode == "map":
            ctx.save(); tongue_path(); ctx.clip()
            for (x, y, w_, h_, col) in ((960, 790, 300, 180, (1.0, 0.85, 0.3)), (960, 240, 520, 170, (0.4, 0.75, 0.4)),
                                        (760, 520, 130, 300, (0.4, 0.6, 1.0)), (1160, 520, 130, 300, (1.0, 0.6, 0.3))):
                ellipse(ctx, x, y, w_ / 2, h_ / 2); ctx.set_source_rgba(*col, 0.85); ctx.fill()
            ctx.restore()
            xk = ease(prog(t, word_t(s, sp["x_on"]) - 0.05, word_t(s, sp["x_on"]) + 0.3)) if sp.get("x_on") else 0.0
            if xk > 0:
                ctx.set_source_rgba(*RED, 0.95); ctx.set_line_width(40 * xk); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.move_to(720, 220); ctx.line_to(720 + 480 * xk, 220 + 620 * xk); ctx.stroke()
                ctx.move_to(1200, 220); ctx.line_to(1200 - 480 * xk, 220 + 620 * xk); ctx.stroke()
        else:                                                        # buds: little dots light up all over
            n = int(120 * (ease(prog(t, s["start"] + 0.1, s["start"] + 1.8)) if not sp.get("cont") else 1.0))
            for j in range(n):
                x = 730 + (j * 61) % 460; y = 210 + (j * 37) % 620
                if abs(x - 960) > 230 - 0.12 * max(0, y - 600):
                    continue
                tw = 0.6 + 0.4 * math.sin(t * 4 + j)
                ctx.arc(x, y, 9, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.9, 0.92, tw); ctx.fill()
        ctx.move_to(960, 230); ctx.curve_to(950, 450, 970, 600, 960, 760); ctx.set_source_rgba(0.7, 0.25, 0.32, 0.8); ctx.set_line_width(8); ctx.stroke()
        tongue_path(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    elif v == "skin":                                                # why veins look blue: red goes deep, blue bounces back
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgb(0.08, 0.1, 0.2); ctx.fill()
        ctx.rectangle(0, 420, W, 520); ctx.set_source_rgb(0.95, 0.78, 0.66); ctx.fill()           # skin
        ctx.rectangle(0, 420, W, 26); ctx.set_source_rgb(0.85, 0.62, 0.5); ctx.fill()
        ellipse(ctx, 1000, 760, 420, 70); ctx.set_source_rgb(0.45, 0.05, 0.12); ctx.fill()       # the vein, dark red inside
        A.emoji(ctx, "1f441", 300, 220, 150, t)
        kk = ease(prog(t, s["start"] + 0.2, s["start"] + 1.6)) if not sp.get("cont") else 1.0
        rk = ease(prog(t, word_t(s, sp.get("red_on", 0)) - 0.05, word_t(s, sp.get("red_on", 0)) + 0.6)) if sp.get("red_on") else kk
        bk = ease(prog(t, word_t(s, sp.get("blue_on", 0)) - 0.05, word_t(s, sp.get("blue_on", 0)) + 0.6)) if sp.get("blue_on") else kk
        ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(1500, 120); ctx.line_to(1500 - 420 * rk, 120 + 600 * rk); ctx.set_source_rgb(1.0, 0.25, 0.25); ctx.stroke()
        if bk > 0:                                                   # blue in, bounces near the surface back to the eye
            ctx.move_to(1300, 120); ctx.line_to(1300 - 300 * min(1, 2 * bk), 120 + 380 * min(1, 2 * bk))
            ctx.set_source_rgb(0.3, 0.6, 1.0); ctx.stroke()
            if bk > 0.5:
                f = (bk - 0.5) * 2
                ctx.move_to(1000, 500); ctx.line_to(1000 - 620 * f, 500 - 240 * f); ctx.stroke()
    for lb, w, x, y in sp.get("labels", []):                       # w None: already on screen (carried over)
        kk = 1.0 if w is None else back(prog(t, word_t(s, w) - 0.04, word_t(s, w) + 0.25))
        if kk > 0.03:
            C.ar_draw(ctx, lb, x, y, 70, WHITE, 8, INK, scale=kk)
    badge(ctx, s, t)


def _puller(ctx, x, y, h, ph, col, lean=0.35, pour=False):
    """a flat side-view worker (feet at y, height h) leaning into a rope; ph = walk phase."""
    hx, hy = x + lean * h * 0.5, y - h
    ctx.arc(hx, hy + h * 0.11, h * 0.11, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill()
    sx_, sy_ = hx - lean * h * 0.05, hy + h * 0.24
    hip = (x, y - h * 0.45)
    ctx.set_source_rgb(*col); ctx.set_line_width(max(4, h * 0.06)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(sx_, sy_); ctx.line_to(*hip); ctx.stroke()
    sw = 0.35 * math.sin(ph * 2)
    for sg in (1, -1):
        ctx.move_to(*hip); ctx.line_to(hip[0] + sg * sw * h * 0.4, y); ctx.stroke()
    if pour:
        ctx.move_to(sx_, sy_ + 6); ctx.line_to(sx_ + h * 0.35, sy_ - h * 0.12); ctx.stroke()
        ctx.arc(sx_ + h * 0.42, sy_ - h * 0.16, h * 0.1, 0, 2 * math.pi); ctx.set_source_rgb(0.7, 0.4, 0.22); ctx.fill()
    else:
        ctx.move_to(sx_, sy_ + 6); ctx.line_to(sx_ - h * 0.3, sy_ + h * 0.12); ctx.stroke()


def lerp_(a, b, k):
    return a + (b - a) * k


def badge(ctx, s, t):
    """the speaking character, small, in a lower corner over photos/numbers (P left, E right)."""
    who = s["who"]
    if who == "P":
        char(ctx, "P", 190, H - 18, s=0.92, t=t, mood="smug", talk=mouth("P", t), arms="point", look=(0.6, -0.4))
    else:
        char(ctx, "E", W - 190, H - 18, s=1.0, t=t, mood="shock", talk=mouth("E", t), arms="up", flip=True, look=(-0.5, -0.4))


def paint_line(ctx, s, t):
    sp, k = s["spec"], ease(prog(t, s["start"], s["start"] + span(s)))
    kind = sp.get("kind", "duo")
    if kind == "ramp":
        paint_ramp(ctx, s, t, sp)
    elif kind == "photo":
        paint_photo(ctx, sp["photo"], k, sp.get("move", "in"), sp.get("focus", (0.5, 0.5)))
        badge(ctx, s, t)
    elif kind == "number":
        if sp.get("photo"):
            paint_photo(ctx, sp["photo"], k, "in", sp.get("focus", (0.5, 0.5)), blur=sp.get("blur", 6),
                        dark=0.45 if sp.get("blur", 6) else 0.25)
        else:
            bg_studio(ctx, t)
        t0 = word_t(s, sp.get("on", 0))
        q = prog(t, t0 - 0.05, t0 + 0.3)
        if q > 0:
            sc = 1.0 + 1.3 * (1 - back(q)) if q < 1 else 1.0 + 0.025 * math.sin(t * 5)
            glow(ctx, W / 2, H * 0.42, 420, GOLD, 0.35 * q)
            C.ar_draw(ctx, sp["text"], W / 2, H * 0.42, 190, GOLD, 12, INK, scale=max(0.05, sc), rot=-0.03)
        for lb, w, x, y in sp.get("labels", []):
            kk = back(prog(t, word_t(s, w) - 0.04, word_t(s, w) + 0.25))
            if kk > 0.03:
                C.ar_draw(ctx, lb, x, y, 70, WHITE, 8, INK, scale=kk)
        badge(ctx, s, t)
    else:                                                            # duo: the cast in the set
        z = 1.0 + 0.04 * k
        ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-W / 2, -H / 2)
        st = sp.get("set")
        if st == "studio":
            bg_studio(ctx, t)
        elif st == "bedroom":
            bg_bedroom(ctx, t)
        else:
            bg_desert(ctx, t, **({"night": 1.0} if st == "night" else {}))
        for code, w, x, y, size in sp.get("props", []):
            q = prog(t, word_t(s, w) - 0.05, word_t(s, w) + 0.3)
            if q > 0:                       # loop the first half of the animation (some emoji fly out of frame later)
                tot = A._frames(code)[2] / 1000.0
                A.emoji(ctx, code, x, y + 8 * math.sin(t * 3), size * back(q), (t - word_t(s, w)) % (0.45 * tot))
        e_talk, p_talk = mouth("E", t), mouth("P", t)
        char(ctx, "E", 640, GROUND, s=1.25, t=t, mood=sp.get("mood_E", "shock" if s["who"] == "E" else "neutral"),
             talk=e_talk, arms=sp.get("arms_E", "up" if s["who"] == "E" else None), look=(0.5, -0.1))
        char(ctx, "P", 1290, GROUND, s=1.25, t=t, mood=sp.get("mood_P", "smug" if s["who"] == "P" else "deadpan"),
             talk=p_talk, arms=sp.get("arms_P", "point" if s["who"] == "P" else "hold"),
             item={"tea": C.tea_glass, None: None}[sp.get("item_P", "tea" if s["who"] != "P" else None)],
             flip=True, look=(-0.5, -0.1))
        ctx.restore()


def paint_title(ctx, s, t, photo):
    k = prog(t, s["start"], s["end"])
    if photo:
        paint_photo(ctx, photo, k, "in", dark=0.12)
    else:
        bg_studio(ctx, t)
    q = back(prog(t, s["start"] + 0.1, s["start"] + 0.6))
    C.ar_draw(ctx, "فيلم", W / 2, H * 0.2, 54, CYAN, 6, INK, scale=max(0.05, q))
    fit = min(1.0, (W - 160) / C.ar_surf(s["title"], 120, GOLD, 12, INK)[1])
    C.ar_draw(ctx, s["title"], W / 2, H * 0.36, 120, GOLD, 12, INK, scale=max(0.05, q * fit))
    if t < s["start"] + 0.15:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - prog(t, s["start"], s["start"] + 0.15))); ctx.fill()


AR_DIG = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
def paint_chapter(ctx, s, t):
    bg_studio(ctx, t, (0.12, 0.2, 0.45))
    q = back(prog(t, s["start"] + 0.05, s["start"] + 0.5))
    ctx.save(); ctx.translate(W / 2, H * 0.36); ctx.scale(max(0.05, q), max(0.05, q))
    ctx.arc(0, 0, 110, 0, 2 * math.pi); fill_ink(ctx, GOLD, lw=10)
    C.ar_draw(ctx, str(s["n"]).translate(AR_DIG), 0, 6, 120, INK)
    ctx.restore()
    q2 = back(prog(t, s["start"] + 0.25, s["start"] + 0.7))
    C.ar_draw(ctx, s["title"], W / 2, H * 0.62, 104, WHITE, 10, INK, scale=max(0.05, q2))


def paint_next(ctx, s, t):
    bg_studio(ctx, t, (0.1, 0.16, 0.38))
    q = back(prog(t, s["start"] + 0.05, s["start"] + 0.5))
    fit = min(1.0, (W - 160) / C.ar_surf(s["text"], 88, GOLD, 10, INK)[1])
    C.ar_draw(ctx, s["text"], W / 2, H * 0.45, 88, GOLD, 10, INK, scale=max(0.05, q * fit))
    char(ctx, "E", 560, H - 40, s=0.9, t=t, mood="happy", talk=0, arms="cheer")
    char(ctx, "P", 1360, H - 40, s=0.9, t=t, mood="smug", talk=0, arms="point", flip=True)


def paint(ctx, t):
    s = seg_at(t)
    title_photo = getattr(F.mod, "TITLE_PHOTO", None)
    if s["kind"] == "line":
        prev = [x for x in F.segs if x["kind"] == "line" and x["end"] <= s["start"] + 1e-4]
        if prev and prev[-1]["spec"] is not s["spec"] and t < s["start"] + XFADE and seg_at(prev[-1]["start"]) is prev[-1] \
                and abs(prev[-1]["start"] + span(prev[-1]) - s["start"]) < 1e-3:
            paint_line(ctx, prev[-1], t)                            # cross-fade from the previous scene
            ctx.push_group(); paint_line(ctx, s, t); ctx.pop_group_to_source()
            ctx.paint_with_alpha(ease(prog(t, s["start"], s["start"] + XFADE)))
        else:
            paint_line(ctx, s, t)
    elif s["kind"] == "title":
        paint_title(ctx, s, t, title_photo)
    elif s["kind"] == "chapter":
        paint_chapter(ctx, s, t)
    elif s["kind"] == "next":
        paint_next(ctx, s, t)


# ============================================================ HUD (crisp, after the grade)
def caption(ctx, words, active, k_in):
    surfs = [C.ar_surf(C.cap_text(w), CAP_PX, GOLD if i == active else WHITE, 7, INK) for i, w in enumerate(words)]
    space = CAP_PX * 0.3
    tw = sum(x[1] for x in surfs) + space * (len(surfs) - 1)
    x = W / 2 + tw / 2
    sc = back(k_in, 2.0)
    for i, (srf, w, h) in enumerate(surfs):
        ctx.save(); ctx.translate(W / 2, CAP_Y); ctx.scale(sc, sc); ctx.translate(-W / 2, -CAP_Y)
        ctx.translate(x - w / 2, CAP_Y - (6 if i == active else 0))
        if i == active:
            ctx.scale(1.12, 1.12)
        ctx.set_source_surface(srf, -w / 2, -h / 2); ctx.paint(); ctx.restore()
        x -= w + space


_CH = {}
def chunks_of(ws):
    key = tuple(w for w, _, _ in ws)
    if key not in _CH:
        out, cur, wsum = [], [], 0.0
        for k, (w, a, b) in enumerate(ws):
            ww = C.ar_surf(C.cap_text(w), CAP_PX, WHITE, 7, INK)[1] + CAP_PX * 0.3
            pause = cur and a - ws[cur[-1]][2] > 0.28            # a breath in the voice starts a new caption
            if cur and (len(cur) >= 6 or wsum + ww > 1250 or pause or ws[cur[-1]][0].endswith(("…", "،", ".", "؟", "!"))):
                out.append(cur); cur, wsum = [], 0.0
            cur.append(k); wsum += ww
        if cur:
            out.append(cur)
        _CH[key] = out
    return _CH[key]


def hud(ctx, t):
    for s in F.segs:
        if s["kind"] == "line" and s["start"] - 0.05 <= t < s["end"] + 0.3:
            ws = s["words"]; chs = chunks_of(ws)
            for j, ch in enumerate(chs):
                a = ws[ch[0]][1]; b = ws[chs[j + 1][0]][1] if j + 1 < len(chs) else s["end"] + 0.3
                if a - 0.06 <= t < b or (j == 0 and t < a):
                    active = max([k for k in ch if ws[k][1] <= t + 0.02] or [ch[0]])
                    caption(ctx, [ws[k][0] for k in ch], ch.index(active), max(0.05, prog(t, a - 0.06, a + 0.1)))
                    break
            if s["title"] and s["chap"] not in ("cold", "end"):
                C.ar_draw(ctx, s["title"], W - 40 - C.ar_surf(s["title"], 34, GOLD_L, 4, INK)[1] / 2, 50, 34, GOLD_L, 4, INK, alpha=0.85)
            break
    for s in F.segs:
        if s["kind"] == "nudge" and s["start"] <= t < s["end"]:
            k = prog(t, s["start"], s["start"] + 0.3) * (1 - prog(t, s["end"] - 0.25, s["end"]))
            srf, w, h = C.ar_surf(s["text"], 64, WHITE, 6, INK)
            bw, bh = w + 80, h + 34
            ctx.save(); ctx.translate(W / 2, H * 0.2); ctx.scale(back(min(1, k)) if k < 1 else 1, back(min(1, k)) if k < 1 else 1)
            rrect(ctx, -bw / 2, -bh / 2, bw, bh, 32); fill_ink(ctx, CYAN, lw=8)
            ctx.set_source_surface(srf, -w / 2, -h / 2); ctx.paint(); ctx.restore()
    srf, w, h = C.ar_surf("فى سبيل العلم", 30, GOLD_L, 4, INK)
    ctx.arc(46, 50, 10, 0, 2 * math.pi); ctx.set_source_rgba(*GOLD, 0.9); ctx.fill()     # top-left: the lower corners
    ctx.set_source_surface(srf, 64, 50 - h / 2); ctx.paint_with_alpha(0.8)                 # belong to the speaking badge


# ============================================================ frames, audio, encode
def frame(i):
    t = i / FPS
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    paint(ctx, t); surf.flush()
    a = np.ascontiguousarray(np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4))
    g = _finish(a)
    surf2 = cairo.ImageSurface.create_for_data(memoryview(g), cairo.FORMAT_ARGB32, W, H, W * 4)
    ctx2 = cairo.Context(surf2); hud(ctx2, t); surf2.flush()
    return g.tobytes()


def audio(out_wav):
    n = int(F.dur * SR) + SR // 2; mix_ = np.zeros(n, np.float32)
    tracks = getattr(F.mod, "MUSIC", ["Investigations"])
    trk = _music(os.path.join(MUSIC_DIR, tracks[0] + ".mp3"), n)
    voice = np.zeros(n, np.float32)
    for s in F.segs:
        if s["kind"] == "line":
            voice[int(s["start"] * SR): min(n, int((s["end"] + 0.15) * SR))] = 1.0
    k = int(0.25 * SR); voice = np.convolve(voice, np.ones(k, np.float32) / k, mode="same")
    g = 0.16 * (1.0 - 0.75 * np.clip(voice, 0, 1))
    fi, fo = int(1.0 * SR), int(2.5 * SR); g[:fi] *= np.linspace(0.2, 1, fi); g[-fo:] *= np.linspace(1, 0, fo)
    mix_ += trk * g
    for s in F.segs:
        if s["kind"] == "line":
            a = s["audio"]
            if s["sr"] != SR:
                x = np.arange(0, len(a), s["sr"] / SR); a = np.interp(x, np.arange(len(a)), a).astype(np.float32)
            st = int(s["start"] * SR); e = min(n, st + len(a)); mix_[st:e] += a[:e - st]
        elif s["kind"] in ("chapter", "title", "next"):
            fx = C.sfx_whoosh() if s["kind"] != "title" else C.sfx_thud()
            st = int(s["start"] * SR); e = min(n, st + len(fx)); mix_[st:e] += 0.35 * fx[:e - st]
    mix_ = mix_ / max(1e-3, np.abs(mix_).max()) * 0.95
    sf.write(out_wav, mix_, SR)
    return out_wav


def encode(frames, wav, out_mp4):
    tmp_v = out_mp4 + ".v.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                          "-profile:v", "high", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp_v], stdin=subprocess.PIPE)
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


def setup(fid, only=None):
    F.mod, F.segs, F.dur = build(fid, only)


def qa(mp4=None):
    """the film's sound as a listener meets it: pauses between lines inside a chapter, the longest silence inside
    any line, and the loudness of the finished file. Exits non-zero on anything a listener would call a weird pause."""
    probs, gaps, inner = [], [], []
    lines = [s for s in F.segs if s["kind"] == "line"]
    for a, b in zip(lines, lines[1:]):
        if a["chap"] == b["chap"]:
            gaps.append((round(b["start"] - a["end"], 2), a["key"], a["text"][-24:]))
    for s in lines:
        a = np.abs(s["audio"]); n = max(1, int(s["sr"] * 0.01))
        e = np.pad(a, (0, (-len(a)) % n)).reshape(-1, n).max(1)
        loud = e > 0.04 * (e.max() + 1e-6)
        idx = np.flatnonzero(loud)
        if len(idx) < 2:
            probs.append(f"{s['key']}: no voice"); continue
        q = loud[idx[0]:idx[-1] + 1]; run = best = 0
        for v in q:
            run = 0 if v else run + 1; best = max(best, run)
        inner.append((round(best * 0.01, 2), s["key"], s["text"][:40]))
    gaps.sort(reverse=True); inner.sort(reverse=True)
    print(f"[qa] {len(lines)} lines, {F.dur / 60:.1f} min")
    print("[qa] longest pauses BETWEEN lines (same chapter):", *[f"{g:.2f}s after {k} «…{t}»" for g, k, t in gaps[:5]], sep="\n    ")
    print("[qa] longest silence INSIDE a line:", *[f"{g:.2f}s in {k} «{t}…»" for g, k, t in inner[:5]], sep="\n    ")
    probs += [f"pause {g:.2f}s after {k}" for g, k, _t in gaps if g > 1.0 or g < 0.05]
    probs += [f"silence {g:.2f}s inside {k}" for g, k, _t in inner if g > 0.8]
    if mp4:
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", mp4, "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                           capture_output=True, text=True).stderr
        m = json.loads(r[r.rindex("{"): r.rindex("}") + 1])
        print(f"[qa] loudness {float(m['input_i']):.1f} LUFS, true peak {float(m['input_tp']):.1f} dBTP")
        if abs(float(m["input_i"]) + 14) > 1.5 or float(m["input_tp"]) > -0.5:
            probs.append(f"loudness {m['input_i']} LUFS / peak {m['input_tp']} dBTP (want -14 / <= -1)")
    if probs:
        raise SystemExit("[qa] FAIL:\n  " + "\n  ".join(probs))
    print("[qa] OK")


def png(i, out):
    Image.fromarray(np.frombuffer(frame(i), np.uint8).reshape(H, W, 4)[..., [2, 1, 0]], "RGB").save(out)


if __name__ == "__main__":
    fid, mode = sys.argv[1], sys.argv[2]
    if mode == "render":
        out, only = sys.argv[3], sys.argv[4:] or None
        setup(fid, only)
        import multiprocessing as mp
        wav = audio(out + ".mix.wav"); n = int(F.dur * FPS)
        print(f"[film {fid}] {F.dur:.1f}s {n} frames @{FPS}", flush=True)
        with mp.get_context("fork").Pool(int(os.environ.get("WK", "4"))) as pool:
            encode(pool.imap(frame, range(n), chunksize=4), wav, out)
        os.remove(wav); print("OK ->", out)
    elif mode == "qa":
        setup(fid, sys.argv[4:] or None); qa(sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != "-" else None)
    elif mode == "frame":
        setup(fid, sys.argv[5:] or None); png(int(float(sys.argv[3]) * FPS), sys.argv[4])
    elif mode == "sheet":
        setup(fid, sys.argv[4:] or None)
        ims = []
        for s in F.segs:
            for f in ((0.15, 0.85) if s["kind"] == "line" else (0.6,)):
                i = int((s["start"] + f * (s["end"] - s["start"])) * FPS)
                ims.append(Image.fromarray(np.frombuffer(frame(i), np.uint8).reshape(H, W, 4)[..., [2, 1, 0]], "RGB").resize((480, 270)))
        cols = 4; S = Image.new("RGB", (cols * 480, ((len(ims) + cols - 1) // cols) * 270), "white")
        for k, im in enumerate(ims):
            S.paste(im, ((k % cols) * 480, (k // cols) * 270))
        S.save(sys.argv[3]); print("dur", round(F.dur, 1))
