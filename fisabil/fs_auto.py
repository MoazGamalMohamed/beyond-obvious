# -*- coding: utf-8 -*-
"""فى سبيل العلم: data-driven storyboards. An episode lists one BEAT per line instead of hand-written shot code:

  BEATS = [
    dict(shot="hook", who="E", mood="panic", bg="burst", sticker=("يا خبر!", 1),
         props=[P("1f30d", w=0, x=760, y=640, size=300, anim="spin")]),
    dict(shot="scene", bg="space", who="P", props=[...], arrow=(3, 760, 640), number=("١٤٥٠ كم/س", 4)),
    dict(shot="duo", bg="sky", mood_E="shock", mood_P="deadpan", props=[...]),
    dict(shot="react", who="E", mood="cry", bg="burst2", sticker=("فاتني!", 2)),
  ]
  SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)

Props are Google Noto Emoji (CC BY 4.0): animated webp when Google ships one, else the static 512 px PNG with
our own motion. Words are indexes into the line (word k of the spoken line) so every beat lands ON the word.
"""
import os, math, urllib.request
import numpy as np, cairo
from PIL import Image, ImageSequence
import fs_cartoon as C
from fs_cartoon import W, H, INK, WHITE, GOLD, CYAN, RED, PINK, prog, ease, ease_out, back
from fs_shots import camera, char, kick, closeup, narrator, glow, bg_sky, GROUND

HERE = os.path.dirname(os.path.abspath(__file__))
EMO = os.path.join(HERE, "assets", "emoji")
EMOJI_CREDIT = "Animated emoji: Noto Emoji by Google, CC BY 4.0"
_FR, _SF = {}, {}


TRACKS = ["Carefree", "Fluffing_a_Duck", "Investigations", "Life_of_Riley", "Monkeys_Spinning_Monkeys",
          "Quirky_Dog", "Sneaky_Snitch", "Wallpaper"]


def music(name):
    """-> (file, credit) for a Kevin MacLeod track in music_v4 (CC BY 4.0, credit goes in the description)."""
    return name + ".mp3", f"{name.replace('_', ' ')} — Kevin MacLeod (incompetech.com), CC BY 4.0"


def lines(*pairs):
    """("E", "text"), ("P", "text"), ... -> engine line tuples with ids."""
    return [(who, text, {"id": f"l{i}"}) for i, (who, text) in enumerate(pairs)]


def P(code, w=0, x=540, y=760, size=320, anim="pop", until=None, rot=0.0):
    """a prop: Noto emoji codepoint(s) like "1f9c5" or "1f469_200d_1f680", pops in on word w."""
    return dict(code=code, w=w, x=x, y=y, size=size, anim=anim, until=until, rot=rot)


def fetch(code):
    """download once into assets/emoji (animated webp, else static png). Returns the local path."""
    os.makedirs(EMO, exist_ok=True)
    for ext, url in (("webp", f"https://fonts.gstatic.com/s/e/notoemoji/latest/{code}/512.webp"),
                     ("png", f"https://fonts.gstatic.com/s/e/notoemoji/latest/{code}/512.png")):
        p = os.path.join(EMO, f"{code}.{ext}")
        if os.path.exists(p) and os.path.getsize(p) > 500:
            return p
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req, timeout=30).read()
            if len(data) > 500:
                open(p, "wb").write(data); return p
        except Exception:
            pass
    raise FileNotFoundError(f"no Noto emoji for {code}")


def _frames(code):
    if code not in _FR:
        im = Image.open(fetch(code))
        fr, du = [], []
        for f in ImageSequence.Iterator(im):
            fr.append(f.convert("RGBA").copy()); du.append(max(20, f.info.get("duration", 40)))
        if len(fr) > 30:                                   # keep memory sane: <= 30 frames per loop
            step = len(fr) / 30.0
            idx = [int(i * step) for i in range(30)]
            du = [sum(du[int(i * step):int((i + 1) * step)]) for i in range(30)]; fr = [fr[i] for i in idx]
        _FR[code] = (fr, du, sum(du))
    return _FR[code]


def _surf(code, i):
    key = (code, i)
    if key not in _SF:
        img = _frames(code)[0][i]
        a = np.asarray(img, dtype=np.float32)
        rgb = a[..., :3] * (a[..., 3:4] / 255.0)
        bgra = np.dstack([rgb[..., 2], rgb[..., 1], rgb[..., 0], a[..., 3]]).astype(np.uint8)
        h, w = bgra.shape[:2]
        stride = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, w)
        buf = np.zeros((h, stride // 4, 4), np.uint8); buf[:, :w] = bgra
        _SF[key] = (cairo.ImageSurface.create_for_data(memoryview(buf).cast("B"), cairo.FORMAT_ARGB32, w, h, stride), buf, w)
    return _SF[key]


def emoji(ctx, code, x, y, size, t, rot=0.0, alpha=1.0, sx=1.0, sy=1.0):
    fr, du, tot = _frames(code)
    ms, i = (t * 1000.0) % tot, 0
    while i < len(du) - 1 and ms >= du[i]:
        ms -= du[i]; i += 1
    s, _buf, w = _surf(code, i)
    k = size / float(w)
    if k * min(sx, sy) < 1e-3 or alpha <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k * sx, k * sy)
    ctx.set_source_surface(s, -w / 2, -w / 2); ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint_with_alpha(alpha); ctx.restore()


def _prop(ctx, s, p):
    t0 = s.w(p["w"]) if p["w"] is not None else 0.0
    lt = s.lt - t0
    if lt < -0.06:
        return
    k = back(prog(lt, -0.06, 0.28)) if p["anim"] != "fly" else 1.0
    a = 1.0
    if p["until"] is not None:
        a = 1 - prog(s.lt, s.w(p["until"]), s.w(p["until"]) + 0.2)
    x, y, rot, sx, sy = p["x"], p["y"], p["rot"], k, k
    an = p["anim"]
    if an not in ("fly", "drop"):
        y = max(y, HUD_FLOOR + 0.5 * p["size"])           # a resting prop never hides behind the header
    if an == "bob":
        y += 18 * math.sin(s.t * 3.2 + p["x"])
    elif an == "spin":
        rot += 0.9 * s.t
    elif an == "shake":
        x += 9 * math.sin(s.t * 47); rot += 0.06 * math.sin(s.t * 31)
    elif an == "pulse":
        sx = sy = k * (1 + 0.07 * math.sin(s.t * 9))
    elif an == "grow":
        sx = sy = k * (0.6 + 0.6 * ease(prog(lt, 0, max(0.5, s.span - t0))))
    elif an == "fly":
        f = ease_out(prog(lt, 0, 0.45)); x = (x + 700) + (x - (x + 700)) * f
    elif an == "stretch":                                  # spaghettified: tall and thin over the line
        f = ease(prog(lt, 0.2, max(0.6, s.span - t0 - 0.2))); sx, sy = k * (1 - 0.7 * f), k * (1 + 1.4 * f)
    elif an == "fade":                                     # slows, shrinks and fades (horizon)
        f = ease(prog(lt, 0.2, max(0.6, s.span - t0))); sx = sy = k * (1 - 0.6 * f); a *= 1 - 0.85 * f
    elif an == "drop":                                     # falls straight down through the scene
        f = ease(prog(lt, 0, max(0.6, s.span - t0))); y = (y - 360) + 720 * f
    elif an == "swing":                                    # up-down oscillation (pendulum / gravity train)
        y += 300 * math.sin(2 * math.pi * lt / 1.6)
    elif an == "squash":
        q = math.sin(min(1.0, prog(lt, 0.2, 0.7)) * math.pi) * 0.18; sx, sy = k * (1 + q), k * (1 - q)
    emoji(ctx, p["code"], x, y, p["size"], s.t, rot, a, sx, sy)


def _bg(ctx, name, t):
    if name == "sky":
        bg_sky(ctx, t)
    elif name == "space":
        C.bg_space(ctx, t)
    elif name == "desert":
        C.bg_desert(ctx, t)
    elif name == "ancient":
        C.bg_ancient(ctx, t)
    elif name == "night":
        C.bg_space(ctx, t, dark=0.5)
    elif name == "burst2":
        C.bg_burst(ctx, t, CYAN, (0.16, 0.45, 0.85), cy=900)
    elif name == "burst3":
        C.bg_burst(ctx, t, PINK, GOLD, cy=900)
    else:
        C.bg_burst(ctx, t, RED, GOLD, cy=900)


def _arrow(ctx, s, spec):
    """red attention arrow (criteria A1/B4): (word, x_tip, y_tip[, from_x, from_y])."""
    w, tx, ty = spec[:3]
    fx, fy = (spec[3], spec[4]) if len(spec) > 4 else (tx - 260, ty + 300)
    k = ease_out(prog(s.lt, s.w(w) - 0.05, s.w(w) + 0.3))
    if k <= 0:
        return
    bx, by = fx + (tx - fx) * k, fy + (ty - fy) * k
    wob = 10 * math.sin(s.t * 10)
    ang = math.atan2(ty - fy, tx - fx); nx, ny = math.cos(ang), math.sin(ang)
    bx += nx * wob; by += ny * wob
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for col, lw in ((INK, 34), (RED, 22)):
        ctx.move_to(fx, fy); ctx.line_to(bx - nx * 40, by - ny * 40); ctx.set_source_rgb(*col); ctx.set_line_width(lw); ctx.stroke()
    for col, grow in ((INK, 12), (RED, 0)):
        ctx.move_to(bx + nx * grow, by + ny * grow)
        for sgn in (1, -1):
            ctx.line_to(bx - nx * (70 + grow) - sgn * ny * (46 + grow), by - ny * (70 + grow) + sgn * nx * (46 + grow))
        ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill()
    ctx.restore()


def _rig(ctx, s, b):
    """draw a thin strand from an anchor point to each prop, so a prop reads as HANGING/attached (e.g. elephants
    on a hair, a weight on a thread). spec rig=(anchor_x, anchor_y, word)."""
    ax, ay, w = b["rig"][:3]
    k = ease_out(prog(s.lt, s.w(w) - 0.02, s.w(w) + 0.35))
    if k <= 0:
        return
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for p in b.get("props", []):
        px = p["x"]
        py = p["y"] if p["anim"] in ("fly", "drop") else max(p["y"], HUD_FLOOR + 0.5 * p["size"])
        ty = py - 0.32 * p["size"]                                     # top of the prop
        ex = px + (ax - px) * (1 - k)                                  # strand grows from the anchor down to the prop
        ey = ty + (ay - ty) * (1 - k)
        for col, lw in ((INK, 12), (GOLD, 6)):
            ctx.move_to(ax, ay)
            ctx.curve_to(ax, (ay + ey) / 2, ex, (ay + ey) / 2, ex, ey)
            ctx.set_source_rgb(*col); ctx.set_line_width(lw); ctx.stroke()
    ctx.restore()


RENDER_VERSION = "hud2"   # bump on any layout change (hud1: text below the header, hud2: long headers fit); fs_release posts only current renders
# NB: the rig/tether (_rig) is ADDITIVE — only episodes that set a "rig" beat use it, so existing hud2 renders are
# unchanged and RENDER_VERSION stays "hud2".
HUD_FLOOR = 340   # the hook header (fs_story.draw_hud: y=245, px=74) ends at ~325 px; text and props stay below it


def _below_hud(txt, y, px, fill, sw):
    """Dec 7 QA: numbers/labels placed at y=300-380 were half hidden behind the header in every December render."""
    return max(y, HUD_FLOOR + C.ar_surf(txt, px, fill, sw, INK)[2] / 2)


def _number(ctx, s, spec):
    """on-screen digits slam in on a word: (text, word[, x, y, px])."""
    txt, w = spec[0], spec[1]
    x, y, px = (spec[2], spec[3], spec[4]) if len(spec) > 4 else (540, 470, 120)
    y = _below_hud(txt, y, px, GOLD, 10)
    tw = C.ar_surf(txt, px, GOLD, 10, INK)[1]                          # keep the slam inside the frame near its edge
    fit = min(1.0, (2 * min(x, W - x) - 40) / max(tw, 1))
    k = prog(s.lt, s.w(w) - 0.04, s.w(w) + 0.25)
    if k <= 0:
        return
    sc = fit * (1.0 + 1.4 * (1 - back(k)) if k < 1 else 1.0 + 0.04 * math.sin(s.t * 7))
    glow(ctx, x, y, 260, GOLD, 0.35 * k)
    C.ar_draw(ctx, txt, x, y, px, GOLD, 10, INK, scale=max(0.05, sc), rot=-0.04)


def _label(ctx, s, spec):
    """small white tag under/over a prop: (text, word, x, y)."""
    txt, w, x, y = spec
    y = _below_hud(txt, y, 64, WHITE, 8)
    k = back(prog(s.lt, s.w(w) - 0.04, s.w(w) + 0.25))
    if k > 0.03:
        C.ar_draw(ctx, txt, x, y, 64, WHITE, 8, INK, scale=k)


def _shot(b):
    kind = b.get("shot", "scene")

    def paint(ctx, s):
        t, lt = s.t, s.lt
        who = b.get("who", "P")
        if kind in ("hook", "react"):
            closeup(ctx, s, who, mood=b.get("mood", "shock"),
                    bg={"burst2": (CYAN, (0.16, 0.45, 0.85)), "burst3": (PINK, GOLD)}.get(b.get("bg"), (RED, GOLD)),
                    arms=b.get("arms", "up"), sticker=b.get("sticker"), size=b.get("size", 2.0),
                    shake=b.get("shake", 0.3), **b.get("char", {}))
            for p in b.get("props", []):
                if b.get("sticker"):          # keep the burst sticker (centre, ±330 px) readable: props go to the edges
                    p = dict(p, x=max(p["x"], 925) if p["x"] >= 540 else min(p["x"], 155), size=min(p["size"], 170))
                _prop(ctx, s, p)
        else:
            z = 1.0 + 0.05 * ease(prog(lt, 0, s.span)) + kick(lt, s.w(b["kick"]), 0.05) if "kick" in b else \
                1.0 + 0.05 * ease(prog(lt, 0, s.span))
            ctx.save(); camera(ctx, t, z, 540, 960, shake=b.get("shake", 0.0) * (1 - prog(lt, 0, 0.6)))
            _bg(ctx, b.get("bg", "sky"), t)
            if b.get("rig"):
                _rig(ctx, s, b)
            for p in b.get("props", []):
                _prop(ctx, s, p)
            if kind == "duo":
                char(ctx, "E", 300, GROUND, s=1.0, t=t, mood=b.get("mood_E", "shock"), talk=s.talk("E"),
                     arms=b.get("arms_E", "up"), look=(0.5, -0.1))
                char(ctx, "P", 790, GROUND, s=1.0, t=t, mood=b.get("mood_P", "deadpan"), talk=s.talk("P"),
                     arms=b.get("arms_P", "hold"), item=b.get("item_P", "tea"), flip=True, look=(-0.5, -0.1))
            ctx.restore()
            if kind != "duo":
                narrator(ctx, s, who, left=b.get("left", True), mood=b.get("mood", "smug" if who == "P" else "shock"))
            if b.get("sticker"):
                st = b["sticker"]
                C.impact_star(ctx, st[2] if len(st) > 2 else 540, st[3] if len(st) > 3 else 560, 200, lt, s.w(st[1]),
                              text=st[0], dur=1.1)
        if b.get("number"):
            _number(ctx, s, b["number"])
        for lb in b.get("labels", []):
            _label(ctx, s, lb)
        if b.get("arrow"):
            _arrow(ctx, s, b["arrow"])
        if b.get("confetti") is not None:
            C.confetti(ctx, lt, s.w(b["confetti"]), 540, 700, n=46)
    return paint


import re
_HAR = re.compile(r"[\u064b-\u0652\u0670\u0640]|[^\u0621-\u064a\u0660-\u0669]")


def _bare(w):
    return _HAR.sub("", w)


def _resolve(text, w):
    """a beat's word: an index, or the word itself (first word of the line that starts with it)."""
    if w is None or isinstance(w, int):
        return w
    toks = [_bare(x) for x in text.split()]
    key = _bare(w)
    for i, tk in enumerate(toks):
        if tk == key or tk.startswith(key):
            return i
    raise ValueError(f"beat word '{w}' not in line: {text}")


def _resolve_beat(text, b):
    b = dict(b)
    b["props"] = [dict(p, w=_resolve(text, p["w"]), until=_resolve(text, p.get("until"))) for p in b.get("props", [])]
    for key, pos in (("sticker", 1), ("number", 1), ("arrow", 0), ("rig", 2)):
        if b.get(key):
            v = list(b[key]); v[pos] = _resolve(text, v[pos]); b[key] = tuple(v)
    b["labels"] = [(lb[0], _resolve(text, lb[1])) + tuple(lb[2:]) for lb in b.get("labels", [])]
    for key in ("kick", "confetti"):
        if key in b and b[key] is not None:
            b[key] = _resolve(text, b[key])
    b["sfx"] = [(_resolve(text, w), n, v) for w, n, v in b.get("sfx", [])]
    return b


def build(ep, beats):
    """-> SHOTS, TRANS, SFX(tl), SCREEN_TEXT for the engine (fs_story)."""
    assert len(beats) == len(ep["lines"]), "one beat per spoken line"
    if any(ch in str(beats) for ch in "\u066b\u066c"):          # Tajawal has no ٫ ٬ : they show as empty boxes (A25, A26, Jan 2)
        raise ValueError("use , for decimals and ، for thousands: the font has no ٫ ٬")
    beats = [_resolve_beat(text, b) for (_who, text, _o), b in zip(ep["lines"], beats)]
    shots = [_shot(b) for b in beats]
    trans = [None] + [b.get("trans", "wipe" if i % 2 else "flash") for i, b in enumerate(beats[1:], 1)]
    screen = []
    for b in beats:
        if b.get("sticker"):
            screen.append(b["sticker"][0])
        if b.get("number"):
            screen.append(b["number"][0])
        screen += [lb[0] for lb in b.get("labels", [])]

    def sfx(tl):
        L, out = tl.lines, []
        for i, b in enumerate(beats):
            st = L[i]["start"]
            def wt(k, i=i): return L[i]["words"][min(k, len(L[i]["words"]) - 1)][1]
            if i and trans[i] == "wipe":
                out.append((st - 0.16, "whoosh", .35))
            if b.get("shot") in ("hook", "react"):
                out.append((st, "boing", .4))
            for p in b.get("props", []):
                out.append((wt(p["w"]) if p["w"] is not None else st, "pop", .38))
            if b.get("sticker"):
                out.append((wt(b["sticker"][1]), "ding", .4))
            if b.get("number"):
                out.append((wt(b["number"][1]), "sparkle", .42))
            if b.get("arrow"):
                out.append((wt(b["arrow"][0]), "slide_down", .3))
            for w, name, vol in b.get("sfx", []):
                out.append((wt(w), name, vol))
        last = len(beats) - 1
        end = L[last]["start"] + L[last]["dur"]
        out.append((end + 0.1, beats[-1].get("end_sfx", "wahwah"), .45))
        return out
    return shots, trans, sfx, screen
