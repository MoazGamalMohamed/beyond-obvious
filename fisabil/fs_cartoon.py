# -*- coding: utf-8 -*-
"""Fi Sabil CARTOON kit — full-body acting characters, props, backgrounds, FX, karaoke captions, transitions, SFX.
Pure cairo (free). Brand look: navy/gold/cyan, cast Proton (gold, deadpan) + Electron (cyan, over-reacts)."""
import math, random, io, os
import numpy as np, cairo
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
INK = (0.075, 0.075, 0.12)
WHITE = (1, 1, 1)
GOLD = (1.0, 0.769, 0.302); GOLD_D = (0.93, 0.6, 0.15); GOLD_L = (1.0, 0.88, 0.55)
CYAN = (0.29, 0.86, 0.84); CYAN_D = (0.12, 0.6, 0.62); CYAN_L = (0.65, 0.98, 0.95)
NAVY = (0.05, 0.09, 0.21); NAVY_D = (0.02, 0.04, 0.10)
RED = (0.93, 0.3, 0.3); PINK = (1.0, 0.55, 0.65); MOUTH = (0.45, 0.08, 0.12); TONGUE = (0.98, 0.45, 0.5)
SAND = (0.95, 0.78, 0.45); SAND_D = (0.85, 0.62, 0.3); SKY_T = (0.98, 0.55, 0.32); SKY_B = (1.0, 0.85, 0.5)
GREEN_T = (0.55, 0.8, 0.35); BLUE_T = (0.45, 0.55, 0.95)


def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def lerp(a, b, k): return a + (b - a) * k
def prog(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= b)
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in(x): x = clamp(x); return x ** 3
def back(x, s=1.9): x = clamp(x); x -= 1; return x * x * ((s + 1) * x + s) + 1
def elastic(x):
    x = clamp(x)
    return 1 if x >= 1 else (2 ** (-9 * x)) * math.sin((x * 10 - 0.75) * (2 * math.pi) / 3) + 1
def mix(c1, c2, k): return tuple(lerp(a, b, k) for a, b in zip(c1, c2))


def fill_ink(ctx, col, lw=7, a=1.0):
    ctx.set_source_rgba(*col, a); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()


def ellipse(ctx, x, y, rx, ry):
    ctx.new_sub_path(); ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


# ============================================================ Arabic text
_FONT_DIRS = [os.environ.get("FS_FONTS", ""), os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "fonts"),
              "/mnt/project-files/studio/fisabil_samples/code/assets/fonts", "/tmp/arfonts"]
TAJ = next((os.path.join(d, "Tajawal-Black.ttf") for d in _FONT_DIRS
            if d and os.path.exists(os.path.join(d, "Tajawal-Black.ttf"))), "/tmp/arfonts/Tajawal-Black.ttf")
_ARC = {}
_DOT_ABOVE = set("نتثخذزشضظغفقج")
def cap_text(w):
    """caption display form: a shadda (+ its vowel) on a letter with dots above hides the dots in Tajawal
    (النَّفَس read as اللفس), so drop the stacked marks there; every other mark is kept."""
    out, i = [], 0
    while i < len(w):
        c = w[i]; out.append(c); i += 1
        if c in _DOT_ABOVE:
            marks = []
            while i < len(w) and "\u064b" <= w[i] <= "\u0652":
                marks.append(w[i]); i += 1
            out.extend(marks if "\u0651" not in marks else [])
    return "".join(out)


def ar_surf(text, px, fill, sw=0, stroke=INK, font=TAJ):
    key = (text, px, fill, sw, stroke, font)
    if key not in _ARC:
        f = ImageFont.truetype(font, px, layout_engine=ImageFont.Layout.RAQM)
        l, t, r, b = ImageDraw.Draw(Image.new("RGBA", (4, 4))).textbbox((0, 0), text, font=f, direction="rtl", stroke_width=sw)
        w, h = (r - l) + 2 * sw + 12, (b - t) + 2 * sw + 12
        img = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))
        ImageDraw.Draw(img).text((-l + sw + 6, -t + sw + 6), text, font=f, direction="rtl",
                                 fill=tuple(int(c * 255) for c in fill) + (255,), stroke_width=sw,
                                 stroke_fill=tuple(int(c * 255) for c in stroke) + (255,))
        buf = io.BytesIO(); img.save(buf, "PNG"); buf.seek(0)
        s = cairo.ImageSurface.create_from_png(buf)
        _ARC[key] = (s, s.get_width(), s.get_height())
    return _ARC[key]


def ar_draw(ctx, text, cx, cy, px, fill, sw=0, stroke=INK, scale=1.0, alpha=1.0, rot=0.0):
    if scale < 0.03 or alpha <= 0.01:
        return 0, 0
    xx, yx, xy, yy, _x0, _y0 = ctx.get_matrix()
    if abs(xx * yy - xy * yx) < 1e-3:                # parent transform squashed to ~0 (a pop-in's first frame)
        return 0, 0
    s, w, h = ar_surf(text, px, fill, sw, stroke)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(scale, scale)
    ctx.set_source_surface(s, -w / 2, -h / 2); ctx.paint_with_alpha(alpha); ctx.restore()
    return w * scale, h * scale


# ============================================================ CHARACTER RIG
SPEC = {
    "P": dict(R=120, body=GOLD, body_d=GOLD_D, body_l=GOLD_L, eye_rx=0.25, eye_ry=0.31, eye_dx=0.34),
    "E": dict(R=104, body=CYAN, body_d=CYAN_D, body_l=CYAN_L, eye_rx=0.27, eye_ry=0.34, eye_dx=0.35),
}
MOODS = {  # brow tilt(+inner up), brow lift, lid(0..1), mouth shape, eye scale, pupil scale
    "neutral": (0.0, 0.0, 0.0, "smile", 1.0, 1.0), "happy": (0.15, 0.08, 0.0, "grin", 1.0, 1.0),
    "shock": (0.35, 0.28, 0.0, "o", 1.25, 0.55), "panic": (0.45, 0.22, 0.0, "scream", 1.3, 0.45),
    "deadpan": (-0.05, -0.04, 0.48, "flat", 1.0, 0.9), "smug": (-0.2, 0.0, 0.35, "smirk", 1.0, 0.95),
    "disgust": (-0.35, -0.06, 0.4, "wavy", 0.95, 0.8), "cry": (0.5, 0.15, 0.15, "frown", 1.05, 1.0),
    "hold": (0.25, 0.1, 0.25, "pressed", 1.1, 0.8), "inhale": (0.3, 0.2, 0.0, "o", 1.15, 0.8),
    "angry": (-0.5, -0.05, 0.2, "frown", 1.0, 0.8), "dizzy": (0.2, 0.1, 0.0, "wavy", 1.0, 1.0),
}


def _limb(ctx, x0, y0, x1, y1, bend, width, col=INK):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) + 1e-6
    nx, ny = -dy / L, dx / L
    cx, cy = mx + nx * bend, my + ny * bend
    ctx.move_to(x0, y0); ctx.curve_to(cx, cy, cx, cy, x1, y1)
    ctx.set_source_rgb(*col); ctx.set_line_width(width); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def _glove(ctx, x, y, r, ang=0.0, fist=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ellipse(ctx, 0, 0, r * 1.05, r * 0.92); fill_ink(ctx, WHITE, lw=r * 0.22)
    if not fist:
        ellipse(ctx, -r * 0.75, -r * 0.45, r * 0.38, r * 0.3); fill_ink(ctx, WHITE, lw=r * 0.2)   # thumb
    ctx.move_to(-r * 0.2, -r * 0.5); ctx.line_to(-r * 0.2, r * 0.1)
    ctx.move_to(r * 0.25, -r * 0.5); ctx.line_to(r * 0.25, r * 0.1)
    ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(r * 0.12); ctx.stroke()
    ctx.restore()


def _shoe(ctx, x, y, r, facing=1, lift=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(facing, 1); ctx.rotate(-0.25 * lift)
    ctx.move_to(-r * 0.9, 0); ctx.curve_to(-r * 0.95, -r * 0.9, r * 0.2, -r * 1.0, r * 0.55, -r * 0.55)
    ctx.curve_to(r * 1.4, -r * 0.45, r * 1.55, 0.05 * r, r * 1.3, r * 0.2)
    ctx.line_to(-r * 0.8, r * 0.2); ctx.close_path(); fill_ink(ctx, WHITE, lw=r * 0.22)
    ctx.rectangle(-r * 0.85, r * 0.0, r * 2.2, r * 0.2); ctx.set_source_rgb(*RED); ctx.fill()
    ctx.restore()


def character(ctx, who, x, y, s=1.0, t=0.0, mood="neutral", talk=0.0, look=(0.0, 0.0), facing=1,
              lean=0.0, squash=0.0, arms=None, run=None, hop=0.0, item=None, tint=None, tint_k=0.0,
              inflate=0.0, sweat=0.0, tears=0.0, blush=0.0, shades=0.0, eyes_only=False, blink_seed=0.0):
    """(x,y) = point between the feet on the ground. arms = ((lx,ly),(rx,ry)) hand offsets in body radii
    relative to the shoulder, or a preset name. run = phase (radians) for a run cycle, or None."""
    sp = SPEC[who]; R = sp["R"] * (1 + 0.55 * inflate)
    leg = 0.95 * sp["R"]
    breathe = 0.018 * math.sin(t * 2.4 + (1.3 if who == "E" else 0))
    sy = 1 + breathe + squash; sx = 1 - 0.55 * (breathe + squash)
    bob = 0.0
    if run is not None:
        bob = -abs(math.sin(run)) * 0.22 * sp["R"]
    ctx.save(); ctx.translate(x, y - hop * sp["R"]); ctx.scale(s, s)
    body_cy = -leg - R * 0.86 + bob
    # ---------------- legs (behind body)
    if not eyes_only:
        hips = (-0.36 * sp["R"], 0.36 * sp["R"])
        for k, hx in enumerate(hips):
            if run is not None:
                ph = run + (math.pi if k else 0)
                fx = hx * 0.6 + math.sin(ph) * 0.75 * sp["R"] * facing
                fy = -max(0, math.cos(ph)) * 0.45 * sp["R"]
                lift = max(0, math.cos(ph))
            else:
                fx = hx * 1.25; fy = 0; lift = 0
            _limb(ctx, hx, body_cy + R * 0.7, fx, fy - 0.12 * sp["R"], 0.18 * sp["R"] * (1 if k else -1), 0.13 * sp["R"])
            _shoe(ctx, fx, fy, 0.26 * sp["R"], facing, lift)
    ctx.save(); ctx.translate(0, body_cy); ctx.rotate(lean); ctx.scale(sx, sy)
    # ---------------- arms presets
    P = {"rest": ((-0.25, 0.85), (0.25, 0.85)), "up": ((-0.75, -1.05), (0.75, -1.05)), "hips": ((0.15, 0.35), (-0.15, 0.35)),
         "point": ((-0.25, 0.85), (1.25, -0.35)), "shrug": ((-0.7, -0.35), (0.7, -0.35)), "face": ((0.55, -0.25), (-0.55, -0.25)),
         "nose": ((-0.25, 0.85), (-0.62, 0.0)), "hold": ((-0.25, 0.85), (0.55, 0.15)), "wave": ((-0.25, 0.85), (0.9, -1.0)),
         "cheer": ((-0.95, -0.85), (0.95, -0.85)), "run": ((-0.9, 0.25), (0.9, -0.35)), "phone": ((-0.25, 0.85), (0.15, 0.05))}
    a = P.get(arms, P["rest"]) if (arms is None or isinstance(arms, str)) else arms
    if run is not None and (arms in (None, "run")):
        sw = math.sin(run) * 0.6
        a = ((-0.85, 0.2 + sw), (0.85, 0.2 - sw))
    shoulders = ((-0.86 * R, 0.05 * R), (0.86 * R, 0.05 * R))
    hands = []
    for (hx, hy), (sxh, syh) in zip(a, shoulders):
        hands.append((sxh + hx * sp["R"], syh + hy * sp["R"]))
    if not eyes_only:
        for (sxh, syh), (hx, hy), k in zip(shoulders, hands, (0, 1)):
            _limb(ctx, sxh * 0.92, syh, hx, hy, 0.22 * sp["R"] * (1 if k else -1), 0.12 * sp["R"])
    # ---------------- body
    if not eyes_only:
        if who == "E":                                              # lightning hair spike
            ctx.move_to(-0.22 * R, -0.95 * R); ctx.line_to(0.05 * R, -1.38 * R); ctx.line_to(-0.04 * R, -1.12 * R)
            ctx.line_to(0.26 * R, -1.5 * R); ctx.line_to(0.18 * R, -0.95 * R); ctx.close_path(); fill_ink(ctx, GOLD, lw=6)
            ctx.move_to(-0.5 * R, -0.8 * R); ctx.line_to(-0.62 * R, -1.18 * R); ctx.line_to(-0.48 * R, -1.04 * R)
            ctx.line_to(-0.46 * R, -1.3 * R); ctx.line_to(-0.25 * R, -0.93 * R); ctx.close_path(); fill_ink(ctx, GOLD, lw=6)
        g = cairo.RadialGradient(-0.32 * R, -0.42 * R, 0.1 * R, 0, 0, 1.15 * R)
        body = sp["body"]; body_d = sp["body_d"]
        if tint is not None and tint_k > 0:
            body = mix(body, tint, tint_k); body_d = mix(body_d, tuple(c * 0.75 for c in tint), tint_k)
        g.add_color_stop_rgb(0, *mix(body, WHITE, 0.35)); g.add_color_stop_rgb(0.55, *body); g.add_color_stop_rgb(1, *body_d)
        ctx.arc(0, 0, R, 0, 2 * math.pi); ctx.set_source(g); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        ellipse(ctx, -0.42 * R, -0.5 * R, 0.22 * R, 0.13 * R); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()  # specular
        if who == "P":                                              # orbit belt (brand)
            oy = 0.62 * R                                           # belt sits low, under the mouth
            ctx.save(); ctx.translate(0, oy); ctx.rotate(-0.12); ctx.scale(1, 0.22)
            ctx.arc(0, 0, R * 0.98, 0.08 * math.pi, 0.92 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(20); ctx.stroke()
            ctx.arc(0, 0, R * 0.98, 0.08 * math.pi, 0.92 * math.pi); ctx.set_source_rgb(*CYAN_D); ctx.set_line_width(11); ctx.stroke()
            ctx.restore()
            ang = t * 2.6
            if math.sin(ang) > -0.2:                                # electron dot only on the front half
                ex, ey = R * 0.98 * math.cos(ang), R * 0.98 * 0.22 * math.sin(ang)
                ex, ey = ex * math.cos(-0.12) - ey * math.sin(-0.12), ex * math.sin(-0.12) + ey * math.cos(-0.12) + oy
                ctx.arc(ex, ey, 0.1 * R, 0, 2 * math.pi); fill_ink(ctx, CYAN, lw=4)
    # ---------------- face
    br_tilt, br_lift, lid, mshape, escale, pscale = MOODS.get(mood, MOODS["neutral"])
    blink = 1.0 if 1.6 < ((t + blink_seed) % 3.7) < 1.71 else 0.0          # never on the first frame
    lid = max(lid, blink)
    erx, ery, edx = sp["eye_rx"] * R * escale, sp["eye_ry"] * R * escale, sp["eye_dx"] * R
    ey0 = -0.2 * R
    for side in (-1, 1):
        ex = side * edx
        ellipse(ctx, ex, ey0, erx, ery); fill_ink(ctx, WHITE, lw=6)
        ctx.save(); ellipse(ctx, ex, ey0, erx, ery); ctx.clip()
        px = ex + look[0] * erx * 0.45 * facing; py = ey0 + look[1] * ery * 0.45
        if mood == "dizzy":
            for k in range(3):
                ctx.arc(ex, ey0, erx * (0.25 + 0.22 * k), t * 6 + k, t * 6 + k + 4.5)
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        else:
            ellipse(ctx, px, py, erx * 0.5 * pscale, ery * 0.5 * pscale); ctx.set_source_rgb(*INK); ctx.fill()
            ellipse(ctx, px - erx * 0.15, py - ery * 0.18, erx * 0.14, ery * 0.12); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        if lid > 0.01:                                              # eyelid (skin colour) from the top
            ctx.rectangle(ex - erx * 1.2, ey0 - ery * 1.2, erx * 2.4, ery * 2.4 * lid)
            ctx.set_source_rgb(*mix(sp["body"], (0, 0, 0), 0.08)); ctx.fill()
            ctx.move_to(ex - erx * 1.1, ey0 - ery + ery * 2.4 * lid * 0.83); ctx.line_to(ex + erx * 1.1, ey0 - ery + ery * 2.4 * lid * 0.83)
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.restore()
        ellipse(ctx, ex, ey0, erx, ery); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        # brow
        if not eyes_only:
            bx, by = ex, ey0 - ery - 0.14 * R - br_lift * R
            tilt = br_tilt * side
            if mood == "smug" and side == 1:
                tilt = 0.35; by -= 0.12 * R
            ctx.save(); ctx.translate(bx, by); ctx.rotate(tilt)
            ctx.move_to(-erx * 0.85, 0); ctx.curve_to(-erx * 0.3, -0.08 * R, erx * 0.3, -0.08 * R, erx * 0.85, 0)
            ctx.set_source_rgb(*INK); ctx.set_line_width(0.09 * R); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); ctx.restore()
    if eyes_only:
        ctx.restore(); ctx.restore(); return
    if shades > 0.01:                                               # sunglasses
        ctx.save(); ctx.translate(0, -(1 - shades) * 1.4 * R)
        for side in (-1, 1):
            rrect(ctx, side * edx - erx * 1.15, ey0 - ery * 0.75, erx * 2.3, ery * 1.4, 0.12 * R); fill_ink(ctx, INK, lw=5)
            ellipse(ctx, side * edx - erx * 0.4, ey0 - ery * 0.25, erx * 0.35, ery * 0.18); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
        ctx.move_to(-edx + erx, ey0 - ery * 0.4); ctx.line_to(edx - erx, ey0 - ery * 0.4); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        ctx.restore()
    if blush > 0:
        for side in (-1, 1):
            ellipse(ctx, side * 0.58 * R, 0.18 * R, 0.17 * R, 0.09 * R); ctx.set_source_rgba(*PINK, 0.55 * blush); ctx.fill()
    # ---------------- mouth (talk = 0..1 from the voice envelope)
    my = 0.36 * R; mw = 0.34 * R
    op = clamp(talk) * 0.32 * R
    if inflate > 0.25 and mshape == "pressed":                      # puffed cheeks holding breath
        for side in (-1, 1):
            ellipse(ctx, side * 0.5 * R, 0.25 * R, 0.3 * R, 0.24 * R); ctx.set_source_rgba(*mix(body, WHITE, 0.15), 1); ctx.fill()
    if mshape in ("o", "scream") or op > 0.03:
        oh = max(op, {"o": 0.22, "scream": 0.36}.get(mshape, 0.0) * R)
        ow = mw * (0.55 if mshape == "o" else 1.0) * (1.25 if mshape == "scream" else 1)
        ellipse(ctx, 0, my + oh * 0.3, ow, max(oh, 4)); fill_ink(ctx, MOUTH, lw=6)
        if oh > 0.12 * R:
            ctx.save(); ellipse(ctx, 0, my + oh * 0.3, ow, oh); ctx.clip()
            ellipse(ctx, 0, my + oh * 0.3 + oh * 0.75, ow * 0.7, oh * 0.5); ctx.set_source_rgb(*TONGUE); ctx.fill()
            if mshape == "scream":
                ctx.rectangle(-ow, my + oh * 0.3 - oh, ow * 2, oh * 0.28); ctx.set_source_rgb(1, 1, 1); ctx.fill()
            ctx.restore()
            ellipse(ctx, 0, my + oh * 0.3, ow, oh); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    else:
        ctx.set_source_rgb(*INK); ctx.set_line_width(0.065 * R); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        if mshape in ("smile", "grin"):
            ctx.arc(0, my - 0.12 * R, mw * (1.1 if mshape == "grin" else 0.85), 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()
            if mshape == "grin":
                ctx.arc(0, my - 0.12 * R, mw * 1.1, 0.2 * math.pi, 0.8 * math.pi); ctx.close_path(); ctx.set_source_rgb(*MOUTH); ctx.fill()
        elif mshape == "flat":
            ctx.move_to(-mw * 0.6, my); ctx.line_to(mw * 0.6, my); ctx.stroke()
        elif mshape == "smirk":
            ctx.move_to(-mw * 0.6, my + 0.02 * R); ctx.curve_to(0, my + 0.06 * R, mw * 0.5, my, mw * 0.8, my - 0.1 * R); ctx.stroke()
        elif mshape == "frown":
            ctx.arc(0, my + 0.22 * R, mw * 0.75, 1.2 * math.pi, 1.8 * math.pi); ctx.stroke()
        elif mshape == "wavy":
            ctx.move_to(-mw * 0.8, my)
            for k in range(1, 9):
                ctx.line_to(-mw * 0.8 + k * mw * 0.2, my + (0.06 * R if k % 2 else -0.04 * R))
            ctx.stroke()
        elif mshape == "pressed":
            ctx.move_to(-mw * 0.35, my); ctx.line_to(mw * 0.35, my); ctx.stroke()
    # tears / sweat
    if tears > 0:
        for side in (-1, 1):
            for k in range(3):
                ph = (t * 2.2 + k / 3) % 1
                tx = side * (edx + erx * 0.2) + side * ph * 0.5 * R; ty = ey0 + ery * 0.6 + ph * ph * 1.4 * R
                ellipse(ctx, tx, ty, 0.07 * R, 0.1 * R); ctx.set_source_rgba(0.55, 0.85, 1.0, 0.9 * tears); ctx.fill()
    if sweat > 0:
        ph = (t * 1.3) % 1
        sx_, sy_ = 0.82 * R, -0.55 * R + ph * 0.5 * R
        ctx.move_to(sx_, sy_ - 0.14 * R); ctx.curve_to(sx_ + 0.12 * R, sy_, sx_ + 0.08 * R, sy_ + 0.1 * R, sx_, sy_ + 0.1 * R)
        ctx.curve_to(sx_ - 0.08 * R, sy_ + 0.1 * R, sx_ - 0.12 * R, sy_, sx_, sy_ - 0.14 * R)
        fill_ink(ctx, (0.6, 0.88, 1.0), lw=3, a=sweat)
    # hands + item
    for k, (hx, hy) in enumerate(hands):
        _glove(ctx, hx, hy, 0.2 * sp["R"], ang=(0.4 if k else -0.4))
    if item:
        hx, hy = hands[1]
        item(ctx, hx, hy, sp["R"], t)
    ctx.restore()
    ctx.restore()


# ============================================================ PROPS
def tea_glass(ctx, x, y, R, t):
    ctx.save(); ctx.translate(x + 0.05 * R, y - 0.35 * R); ctx.scale(R / 100, R / 100)
    ctx.move_to(-26, -50); ctx.line_to(26, -50); ctx.line_to(20, 40); ctx.line_to(-20, 40); ctx.close_path()
    ctx.set_source_rgba(0.75, 0.3, 0.12, 0.9); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(-26, -50, 52, 14); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    ctx.move_to(-4, -50); ctx.curve_to(10, -80, -10, -95, 6, -120)                     # steam
    ctx.move_to(14, -50); ctx.curve_to(26, -78, 6, -92, 20, -112)
    ctx.set_source_rgba(1, 1, 1, 0.55 + 0.2 * math.sin(t * 5)); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def phone(ctx, x, y, R, t, flash=0.0):
    ctx.save(); ctx.translate(x, y - 0.25 * R); ctx.rotate(-0.15); ctx.scale(R / 100, R / 100)
    rrect(ctx, -32, -60, 64, 110, 12); fill_ink(ctx, (0.15, 0.15, 0.22), lw=5)
    rrect(ctx, -25, -50, 50, 86, 6); ctx.set_source_rgb(0.4, 0.75, 1.0); ctx.fill()
    ctx.arc(0, -2, 12, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(4); ctx.stroke()
    if flash > 0:
        ctx.move_to(0, -60); ctx.line_to(-160, -420); ctx.line_to(160, -420); ctx.close_path()
        g = cairo.LinearGradient(0, -60, 0, -420); g.add_color_stop_rgba(0, 1, 1, 0.85, 0.8 * flash); g.add_color_stop_rgba(1, 1, 1, 0.85, 0)
        ctx.set_source(g); ctx.fill()
    ctx.restore()


def cartoon_sun(ctx, x, y, r, t, lit=1.0, mood="happy", rays=True):
    ctx.save(); ctx.translate(x, y)
    if rays and lit > 0.02:
        ctx.save(); ctx.rotate(t * 0.4)
        for i in range(14):
            a = i / 14 * 2 * math.pi
            ctx.save(); ctx.rotate(a)
            L = r * (1.45 + 0.1 * math.sin(t * 4 + i))
            ctx.move_to(r * 1.08, -r * 0.13); ctx.line_to(L, 0); ctx.line_to(r * 1.08, r * 0.13); ctx.close_path()
            ctx.set_source_rgba(*GOLD, lit); ctx.fill_preserve(); ctx.set_source_rgba(*INK, lit); ctx.set_line_width(5); ctx.stroke()
            ctx.restore()
        ctx.restore()
        ctx.arc(0, 0, r * 1.9, 0, 2 * math.pi)
        g = cairo.RadialGradient(0, 0, r * 0.8, 0, 0, r * 1.9); g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.45 * lit); g.add_color_stop_rgba(1, 1, 0.8, 0.3, 0)
        ctx.set_source(g); ctx.fill()
    body = mix((0.22, 0.12, 0.12), (1.0, 0.84, 0.3), lit)
    g = cairo.RadialGradient(-0.3 * r, -0.35 * r, 0.1 * r, 0, 0, 1.1 * r)
    g.add_color_stop_rgb(0, *mix(body, WHITE, 0.3 * lit)); g.add_color_stop_rgb(1, *mix(body, (0.9, 0.45, 0.1), 0.5 * lit))
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    # face
    ctx.set_source_rgb(*INK); ctx.set_line_width(r * 0.06); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for side in (-1, 1):
        if mood == "sleep" or lit < 0.5:
            ctx.arc(side * 0.33 * r, -0.12 * r, 0.13 * r, 0.1 * math.pi, 0.9 * math.pi); ctx.stroke()
        else:
            ellipse(ctx, side * 0.33 * r, -0.15 * r, 0.1 * r, 0.14 * r); ctx.fill()
    if lit >= 0.5:
        ctx.arc(0, 0.12 * r, 0.38 * r, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
        for side in (-1, 1):
            ellipse(ctx, side * 0.58 * r, 0.15 * r, 0.12 * r, 0.07 * r); ctx.set_source_rgba(*PINK, 0.6); ctx.fill()
    else:
        ctx.move_to(-0.15 * r, 0.3 * r); ctx.line_to(0.15 * r, 0.3 * r); ctx.stroke()
    ctx.restore()


def cartoon_earth(ctx, x, y, r, t, mood="happy", spin=0.0):
    ctx.save(); ctx.translate(x, y)
    ctx.arc(0, 0, r, 0, 2 * math.pi)
    g = cairo.RadialGradient(-0.35 * r, -0.4 * r, 0.1 * r, 0, 0, 1.1 * r)
    g.add_color_stop_rgb(0, 0.55, 0.8, 1.0); g.add_color_stop_rgb(1, 0.15, 0.4, 0.85)
    ctx.set_source(g); ctx.fill_preserve(); ctx.save(); ctx.clip()
    rnd = random.Random(5)
    for i in range(6):
        a = rnd.uniform(0, 6.28) + spin; rr = rnd.uniform(0.15, 0.75) * r
        ellipse(ctx, rr * math.cos(a), rr * math.sin(a) * 0.7, rnd.uniform(0.2, 0.36) * r, rnd.uniform(0.14, 0.26) * r)
        ctx.set_source_rgb(0.35, 0.75, 0.42); ctx.fill()
    ctx.restore()
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.set_source_rgb(*INK)
    if mood == "shock":
        for side in (-1, 1):
            ellipse(ctx, side * 0.3 * r, -0.12 * r, 0.16 * r, 0.2 * r); fill_ink(ctx, WHITE, lw=4)
            ellipse(ctx, side * 0.3 * r, -0.1 * r, 0.06 * r, 0.07 * r); ctx.set_source_rgb(*INK); ctx.fill()
        ellipse(ctx, 0, 0.35 * r, 0.14 * r, 0.16 * r); fill_ink(ctx, MOUTH, lw=4)
    else:
        for side in (-1, 1):
            ellipse(ctx, side * 0.3 * r, -0.1 * r, 0.07 * r, 0.1 * r); ctx.fill()
        ctx.arc(0, 0.1 * r, 0.3 * r, 0.2 * math.pi, 0.8 * math.pi); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def pharaoh(ctx, x, y, r, t, mouth=0.0, exhale=0.0):
    """cartoon pharaoh head (nemes + gold face) that breathes out."""
    ctx.save(); ctx.translate(x, y); ctx.scale(r / 100, r / 100)
    ctx.move_to(-110, -30); ctx.curve_to(-110, -165, 110, -165, 110, -30); ctx.line_to(92, 140); ctx.line_to(-92, 140); ctx.close_path()
    ctx.set_source_rgb(*GOLD); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    for i in range(-6, 7):
        if abs(i) >= 2:
            ctx.rectangle(i * 18 - 6, -170, 9, 330); ctx.set_source_rgb(0.15, 0.3, 0.65); ctx.fill()
    ctx.restore()
    ctx.move_to(-110, -30); ctx.curve_to(-110, -165, 110, -165, 110, -30); ctx.line_to(92, 140); ctx.line_to(-92, 140); ctx.close_path()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ellipse(ctx, 0, 10, 66, 76); fill_ink(ctx, (0.9, 0.68, 0.38), lw=6)
    for side in (-1, 1):
        ellipse(ctx, side * 26, -8, 16, 11); fill_ink(ctx, WHITE, lw=4)
        ctx.arc(side * 26, -8, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.move_to(side * 10, -8); ctx.line_to(side * 48, -6); ctx.line_to(side * 52, 2)       # kohl wing
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ellipse(ctx, 0, 48, 16 + 8 * mouth, 5 + 16 * mouth); fill_ink(ctx, MOUTH, lw=4)
    rrect(ctx, -11, 84, 22, 56, 7); fill_ink(ctx, GOLD_D, lw=4)
    ctx.arc(0, -98, 13, 0, 2 * math.pi); fill_ink(ctx, CYAN_D, lw=4)
    ctx.restore()


def molecule(ctx, x, y, r, t, face=True, col=(0.95, 0.35, 0.35), wave=0.0):
    """cartoon O2 (dumbbell) with a face."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.3 * math.sin(t * 2 + x * 0.01))
    for side in (-1, 1):
        ctx.arc(side * r * 0.7, 0, r, 0, 2 * math.pi); fill_ink(ctx, col, lw=4)
    if face:
        for side in (-1, 1):
            ellipse(ctx, side * 0.7 * r - 0.25 * r, -0.15 * r, 0.12 * r, 0.16 * r); ctx.set_source_rgb(*INK); ctx.fill()
            ellipse(ctx, side * 0.7 * r + 0.25 * r, -0.15 * r, 0.12 * r, 0.16 * r); ctx.fill()
            ctx.arc(side * 0.7 * r, 0.25 * r, 0.3 * r, 0.2 * math.pi, 0.8 * math.pi); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def atom_dot(ctx, x, y, r, col=GOLD, a=1.0):
    ctx.arc(x, y, r * 2.2, 0, 2 * math.pi); ctx.set_source_rgba(*col, 0.18 * a); ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*col, a); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(2.5); ctx.stroke()


def photon_runner(ctx, x, y, r, t, ph):
    """tiny glowing light particle with legs running along the road (نور الشمس في السكة)."""
    ctx.save(); ctx.translate(x, y)
    for k in (0, 1):
        a = ph + k * math.pi
        ctx.move_to(0, r * 0.6); ctx.line_to(math.sin(a) * r * 0.8, r * 1.5 - max(0, math.cos(a)) * r * 0.4)
        ctx.set_source_rgb(*INK); ctx.set_line_width(r * 0.22); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(0, 0, r * 1.9, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.9, 0.4, 0.25); ctx.fill()
    ctx.arc(0, 0, r, 0, 2 * math.pi); fill_ink(ctx, (1, 0.93, 0.5), lw=r * 0.18)
    for side in (-1, 1):
        ellipse(ctx, side * r * 0.32 + r * 0.15, -r * 0.1, r * 0.12, r * 0.2); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(-r * 0.6, 0); ctx.line_to(-r * 2.2, -r * 0.3); ctx.move_to(-r * 0.6, r * 0.35); ctx.line_to(-r * 2.0, r * 0.4)
    ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(r * 0.15); ctx.stroke()
    ctx.restore()


def stopwatch(ctx, x, y, r, t, label="٨:٢٠", spin=0.0):
    ctx.save(); ctx.translate(x, y)
    rrect(ctx, -0.18 * r, -1.32 * r, 0.36 * r, 0.3 * r, 6); fill_ink(ctx, GOLD_D, lw=5)
    ctx.arc(0, 0, r, 0, 2 * math.pi); fill_ink(ctx, WHITE, lw=9)
    ctx.arc(0, 0, r * 0.86, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.set_line_width(6); ctx.stroke()
    for i in range(12):
        a = i / 12 * 2 * math.pi
        ctx.move_to(0.72 * r * math.cos(a), 0.72 * r * math.sin(a)); ctx.line_to(0.82 * r * math.cos(a), 0.82 * r * math.sin(a))
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    a = spin - math.pi / 2
    ctx.move_to(0, 0); ctx.line_to(0.62 * r * math.cos(a), 0.62 * r * math.sin(a)); ctx.set_line_width(8); ctx.set_source_rgb(*RED); ctx.stroke()
    ctx.arc(0, 0, 0.07 * r, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    if label:
        ar_draw(ctx, label, 0, 0.42 * r, int(0.42 * r), INK)
    ctx.restore()


def price_tag(ctx, x, y, s, text="مستعمل", rot=0.2):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-150, -55); ctx.line_to(110, -55); ctx.line_to(160, 0); ctx.line_to(110, 55); ctx.line_to(-150, 55); ctx.close_path()
    fill_ink(ctx, (1.0, 0.92, 0.6), lw=7)
    ctx.arc(115, 0, 12, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(127, 0); ctx.curve_to(200, -40, 230, -90, 250, -140); ctx.set_line_width(4); ctx.stroke()
    ar_draw(ctx, text, -20, 0, 70, RED, 0)
    ctx.restore()


def light_switch(ctx, x, y, s, on=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -60, -95, 120, 190, 22); fill_ink(ctx, (0.97, 0.95, 0.9), lw=7)
    rrect(ctx, -28, -55, 56, 110, 12); fill_ink(ctx, (0.85, 0.83, 0.8), lw=5)
    ty = lerp(28, -28, on)
    rrect(ctx, -22, ty - 26, 44, 52, 10); fill_ink(ctx, GOLD if on > 0.5 else (0.6, 0.6, 0.6), lw=5)
    ctx.restore()


# ============================================================ BACKGROUNDS
def bg_burst(ctx, t, c1, c2, cx=W / 2, cy=H * 0.42, rays=18, spin=0.15, dots=True):
    g = cairo.RadialGradient(cx, cy, 50, cx, cy, H * 0.9); g.add_color_stop_rgb(0, *mix(c1, WHITE, 0.25)); g.add_color_stop_rgb(1, *c1)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(t * spin)
    for i in range(rays):
        a0 = i / rays * 2 * math.pi; a1 = a0 + math.pi / rays
        ctx.move_to(0, 0); ctx.arc(0, 0, H * 1.3, a0, a1); ctx.close_path()
    ctx.set_source_rgba(*c2, 0.35); ctx.fill(); ctx.restore()
    if dots:                                                        # comic halftone at the edges
        for yy in range(0, H + 60, 46):
            for xx in range(0, W + 60, 46):
                d = math.hypot(xx - cx, yy - cy) / (H * 0.65)
                rr = clamp((d - 0.55) * 14, 0, 9)
                if rr > 0.5:
                    ctx.arc(xx + (23 if (yy // 46) % 2 else 0), yy, rr, 0, 2 * math.pi)
        ctx.set_source_rgba(*mix(c1, INK, 0.35), 0.35); ctx.fill()


def bg_desert(ctx, t, cam_x=0.0, sun=None, dusk=0.0):
    top = mix(SKY_T, (0.25, 0.2, 0.45), dusk); bot = mix(SKY_B, (0.95, 0.5, 0.4), dusk)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(0.62, *bot); g.add_color_stop_rgb(1, *SAND)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    if sun:
        sun(ctx)
    rnd = random.Random(2)
    for i in range(5):                                              # clouds drifting
        cx_ = (rnd.uniform(0, W) + t * rnd.uniform(8, 20) - cam_x * 0.1) % (W + 400) - 200; cy_ = rnd.uniform(200, 650)
        for k in range(4):
            ellipse(ctx, cx_ + k * 45 - 70, cy_ - (20 if k % 2 else 0), 70, 42)
        ctx.set_source_rgba(1, 0.97, 0.9, 0.75); ctx.fill()
    def pyr(px, base, hgt, col, side):
        ctx.move_to(px - base / 2, 1180); ctx.line_to(px, 1180 - hgt); ctx.line_to(px + base / 2, 1180); ctx.close_path()
        ctx.set_source_rgb(*col); ctx.fill()
        ctx.move_to(px, 1180 - hgt); ctx.line_to(px + base / 2, 1180); ctx.line_to(px + base * 0.12, 1180); ctx.close_path()
        ctx.set_source_rgb(*side); ctx.fill()
    off = -cam_x * 0.25
    pyr(250 + off, 560, 360, (0.9, 0.66, 0.38), (0.78, 0.52, 0.3))
    pyr(640 + off, 760, 470, (0.94, 0.72, 0.42), (0.8, 0.55, 0.3))
    pyr(960 + off, 420, 260, (0.88, 0.64, 0.36), (0.75, 0.5, 0.28))
    for i in range(3):                                              # dune layers (parallax)
        yb = 1150 + i * 110; off2 = -cam_x * (0.4 + 0.3 * i)
        ctx.move_to(-50, H); ctx.line_to(-50, yb)
        for xx in range(-50, W + 100, 60):
            ctx.line_to(xx, yb + 30 * math.sin((xx + off2) * 0.006 + i * 2))
        ctx.line_to(W + 100, H); ctx.close_path()
        ctx.set_source_rgb(*mix(SAND, SAND_D, i * 0.3)); ctx.fill()
    def palm(px, py, s):
        ctx.save(); ctx.translate(px, py); ctx.scale(s, s)
        ctx.move_to(0, 0); ctx.curve_to(10, -120, -10, -240, 15, -330); ctx.set_source_rgb(0.5, 0.33, 0.18); ctx.set_line_width(22); ctx.stroke()
        for k in range(6):
            a = -math.pi / 2 + (k - 2.5) * 0.55 + 0.05 * math.sin(t * 1.5 + k)
            ctx.move_to(15, -330); ctx.curve_to(15 + 90 * math.cos(a), -330 + 90 * math.sin(a) - 30, 15 + 170 * math.cos(a), -330 + 170 * math.sin(a), 15 + 190 * math.cos(a), -300 + 190 * math.sin(a))
            ctx.set_source_rgb(0.2, 0.55, 0.3); ctx.set_line_width(26); ctx.stroke()
        ctx.restore()
    palm(80 - cam_x * 0.9, 1440, 1.0); palm(1010 - cam_x * 0.9, 1400, 0.85)


def bg_space(ctx, t, cam_x=0.0, dark=0.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *NAVY); g.add_color_stop_rgb(1, *NAVY_D)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    for (nx, ny, nr, col) in ((250, 500, 520, (0.35, 0.2, 0.6)), (850, 1300, 600, (0.1, 0.45, 0.6))):
        gg = cairo.RadialGradient(nx, ny, 10, nx, ny, nr); gg.add_color_stop_rgba(0, *col, 0.35 * (1 - dark)); gg.add_color_stop_rgba(1, *col, 0)
        ctx.arc(nx, ny, nr, 0, 2 * math.pi); ctx.set_source(gg); ctx.fill()
    rnd = random.Random(9)
    for i in range(140):
        x = (rnd.uniform(0, W) - cam_x * rnd.uniform(0.05, 0.3)) % W; y = rnd.uniform(0, H); r = rnd.uniform(1, 3.4)
        tw = 0.5 + 0.5 * math.sin(t * rnd.uniform(1, 4) + i)
        ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, (0.3 + 0.6 * tw) * (1 - 0.6 * dark)); ctx.fill()


def bg_ancient(ctx, t, cam_x=0.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.45, 0.75, 0.98); g.add_color_stop_rgb(0.6, 0.98, 0.9, 0.7)
    g.add_color_stop_rgb(1, *SAND); ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    cartoon_sun(ctx, 880, 330, 90, t, 1.0, "happy")
    bg_desert_layers(ctx, t, cam_x)


def bg_desert_layers(ctx, t, cam_x):
    off = -cam_x * 0.25
    for px, base, hgt in ((180, 520, 340), (560, 820, 520), (930, 460, 300)):
        ctx.move_to(px + off - base / 2, 1200); ctx.line_to(px + off, 1200 - hgt); ctx.line_to(px + off + base / 2, 1200); ctx.close_path()
        ctx.set_source_rgb(0.93, 0.74, 0.44); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.move_to(px + off, 1200 - hgt); ctx.line_to(px + off + base / 2, 1200); ctx.line_to(px + off + base * 0.1, 1200); ctx.close_path()
        ctx.set_source_rgba(0.6, 0.38, 0.18, 0.35); ctx.fill()
    ctx.rectangle(0, 1200, W, H - 1200); ctx.set_source_rgb(*SAND); ctx.fill()
    ctx.rectangle(0, 1330, W, 60); ctx.set_source_rgb(0.3, 0.6, 0.9); ctx.fill()                # Nile strip
    for k in range(8):
        xx = (k * 150 + t * 40) % (W + 100) - 50
        ctx.move_to(xx, 1350); ctx.line_to(xx + 50, 1350); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(4); ctx.stroke()


def bg_dark(ctx, t, k=1.0):
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.01, 0.01, 0.03, k); ctx.fill()


# ============================================================ FX
def speed_lines(ctx, cx, cy, t, a=1.0, n=28, r0=330, col=WHITE):
    rnd = random.Random(int(t * 20))
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        ang = rnd.uniform(0, 2 * math.pi); r1 = r0 + rnd.uniform(0, 120); r2 = r1 + rnd.uniform(250, 650)
        ctx.move_to(cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)); ctx.line_to(cx + r2 * math.cos(ang), cy + r2 * math.sin(ang))
        ctx.set_source_rgba(*col, 0.55 * a); ctx.set_line_width(rnd.uniform(4, 12)); ctx.stroke()
    ctx.restore()


def motion_streaks(ctx, x, y, dirx, t, n=6, L=220, a=0.8):
    for k in range(n):
        yy = y + (k - n / 2) * 26 + 8 * math.sin(t * 20 + k)
        ctx.move_to(x - dirx * 40, yy); ctx.line_to(x - dirx * (40 + L * (0.5 + 0.5 * ((k * 37) % 10) / 10)), yy)
    ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()


def dust(ctx, x, y, t, t0, n=7, s=1.0):
    d = t - t0
    if d < 0 or d > 0.9:
        return
    for k in range(n):
        a = math.pi + (k / (n - 1)) * math.pi * 0.9 - math.pi * 0.45
        rr = 30 + 160 * ease_out(d / 0.9)
        ctx.arc(x + rr * math.cos(a) * s, y - abs(rr * math.sin(a)) * 0.4 * s, (36 - 26 * d) * s, 0, 2 * math.pi)
        ctx.set_source_rgba(0.95, 0.9, 0.8, 0.8 * (1 - d / 0.9)); ctx.fill()


def confetti(ctx, t, t0, cx, cy, n=40, dur=1.8, spread=1.0, seed=7):
    d = t - t0
    if d < 0 or d > dur:
        return
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi); sp = rnd.uniform(200, 700) * spread
        x = cx + math.cos(a) * sp * min(1, d * 1.7); y = cy + math.sin(a) * sp * 0.6 * min(1, d * 1.7) + 520 * d * d
        ctx.save(); ctx.translate(x, y); ctx.rotate(t * 7 + i)
        ctx.rectangle(-11, -6, 22, 12); ctx.set_source_rgba(*[GOLD, CYAN, WHITE, PINK, (0.5, 0.9, 0.4)][i % 5], 1 - d / dur); ctx.fill()
        ctx.restore()


def impact_star(ctx, x, y, r, t, t0, col=GOLD, text=None, rot=-0.08, dur=1.2):
    d = t - t0
    if d < 0 or d > dur:
        return
    s = max(1e-3, back(d / 0.22) * (1 - 0.15 * prog(d, dur - 0.25, dur)))
    a = 1 - prog(d, dur - 0.2, dur)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot + 0.05 * math.sin(d * 18)); ctx.scale(s, s)
    # long text: widen the star (up to 1.75x) and, past that, shrink the text, so it always sits inside the burst
    tw = ar_surf(text, int(r * 0.42), INK)[1] if text else 0
    sx = clamp(tw / (1.3 * r), 1.0, 1.75) if text else 1.0
    n = 12
    ctx.move_to(r * sx, 0)
    for k in range(1, 2 * n + 1):
        ang = k * math.pi / n; rr = r if k % 2 == 0 else r * 0.72
        ctx.line_to(rr * math.cos(ang) * sx, rr * math.sin(ang) * 0.62)
    ctx.close_path(); fill_ink(ctx, col, lw=8, a=a)
    if text:
        ar_draw(ctx, text, 0, 0, int(r * 0.42), INK, alpha=a, scale=min(1.0, 1.3 * r * sx / max(tw, 1)))
    ctx.restore()


def swipe(ctx, k, col1=GOLD, col2=CYAN):
    """shot transition: two diagonal brand-colour bands sweep across (k: 0..1)."""
    if k <= 0 or k >= 1:
        return
    for j, col in enumerate((col1, col2)):
        kk = clamp(k * 1.25 - j * 0.18)
        x = lerp(-W * 1.6, W * 1.6, ease(kk))
        ctx.save(); ctx.translate(x, 0)
        ctx.move_to(-200, 0); ctx.line_to(700, 0); ctx.line_to(200, H); ctx.line_to(-700, H); ctx.close_path()
        ctx.set_source_rgb(*col); ctx.fill(); ctx.restore()


def thought_bubble(ctx, x, y, w, h, k, painter):
    if k <= 0.02:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(max(1e-3, back(k)), max(1e-3, back(k)))
    for i, (dx, dy, r) in enumerate(((-w * 0.38, h * 0.62, 18), (-w * 0.3, h * 0.5 + 10, 28))):
        ctx.arc(dx, dy + 40, r, 0, 2 * math.pi); fill_ink(ctx, WHITE, lw=6)
    ctx.save(); ctx.scale(w / 2, h / 2)
    for k2 in range(10):
        a = k2 / 10 * 2 * math.pi
        ctx.arc(0.82 * math.cos(a), 0.78 * math.sin(a), 0.32, 0, 2 * math.pi)
    ctx.restore(); fill_ink(ctx, WHITE, lw=7)
    ctx.save(); ctx.scale(w / 2, h / 2); ctx.arc(0, 0, 0.98, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(1, 1, 1); ctx.fill()
    painter(ctx)
    ctx.restore()


# ============================================================ KARAOKE CAPTIONS (crisp HUD)
def caption_words(ctx, words, active, y, k_in, px=74, max_w=930):
    """words: list of Arabic words of the line (in reading order); active = index of the word being spoken."""
    if k_in <= 0.02:
        return
    surfs = []
    for i, w in enumerate(words):
        on = i == active
        surfs.append(ar_surf(w, px, GOLD if on else WHITE, 7, INK))
    space = px * 0.28
    rows, cur, cw = [], [], 0
    for i, (s, w, h) in enumerate(surfs):
        if cur and cw + w + space > max_w:
            rows.append(cur); cur, cw = [], 0
        cur.append(i); cw += w + space
    rows.append(cur)
    lh = px * 1.25
    y0 = y - (len(rows) - 1) * lh / 2
    sc = back(k_in, 2.2)
    for r, row in enumerate(rows):
        tw = sum(surfs[i][1] for i in row) + space * (len(row) - 1)
        x = W / 2 + tw / 2                                          # RTL: start at the right
        for i in row:
            s, w, h = surfs[i]
            cx = x - w / 2; cy = y0 + r * lh
            pop = 1.0
            if i == active:
                pop = 1.16
            ctx.save(); ctx.translate(W / 2, y); ctx.scale(sc, sc); ctx.translate(-W / 2, -y)
            ctx.translate(cx, cy - (8 if i == active else 0)); ctx.scale(pop, pop)
            ctx.set_source_surface(s, -w / 2, -h / 2); ctx.paint(); ctx.restore()
            x -= w + space


def header(ctx, text, t, y=250, px=78):
    """persistent curiosity header at the top (the hook question), pops in then breathes."""
    k = 1.0 + 0.06 * math.sin(math.pi * prog(t, 0.0, 0.35))          # visible from frame 0 (it is the cover line)
    s, w, h = ar_surf(text, px, INK, 0, INK)
    bw = w + 90; bh = h + 40
    fit = min(1.0, (W - 80) / (bw * 1.075))          # Dec 7 QA: long hooks ran off both edges of the frame
    ctx.save(); ctx.translate(W / 2, y); ctx.scale(fit * k * (1 + 0.012 * math.sin(t * 3)), fit * k); ctx.rotate(-0.02)
    rrect(ctx, -bw / 2 + 10, -bh / 2 + 12, bw, bh, 30); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    rrect(ctx, -bw / 2, -bh / 2, bw, bh, 30); fill_ink(ctx, GOLD, lw=8)
    ctx.set_source_surface(s, -w / 2, -h / 2); ctx.paint()
    ctx.restore()


def nudge(ctx, text, k, y=None):
    """ultra-shorts: the follow nudge after the payoff (growth rules, Dec 8): a cyan pill that pops in (k: 0 -> 1)."""
    if k <= 0:
        return
    y = H * 0.79 if y is None else y      # the caption band: empty after the last line, keeps the faces clear
    s, w, h = ar_surf(text, 70, WHITE, 6, INK)
    bw = w + 80; bh = h + 36
    fit = min(1.0, (W - 80) / bw)
    pop = back(min(1.0, k)) if k < 1 else 1.0
    ctx.save(); ctx.translate(W / 2, y); ctx.scale(fit * pop, fit * pop); ctx.rotate(0.02)
    rrect(ctx, -bw / 2 + 10, -bh / 2 + 12, bw, bh, 34); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    rrect(ctx, -bw / 2, -bh / 2, bw, bh, 34); fill_ink(ctx, CYAN, lw=8)
    ctx.set_source_surface(s, -w / 2, -h / 2); ctx.paint()
    ctx.restore()


def brand_tag(ctx):
    s, w, h = ar_surf("فى سبيل العلم", 34, GOLD_L, 4, INK)
    ctx.arc(62, H - 62, 12, 0, 2 * math.pi); ctx.set_source_rgba(*GOLD, 0.9); ctx.fill()
    ctx.set_source_surface(s, 86, H - 62 - h / 2); ctx.paint_with_alpha(0.85)


# ============================================================ SFX (synthesised, free)
SR = 24000
def _t(d): return np.arange(int(SR * d)) / SR
def sfx_boing(d=0.45):
    t = _t(d); f = 180 + 120 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 5); ph = np.cumsum(2 * np.pi * f / SR)
    return (np.sin(ph) * np.exp(-t * 6) * 0.7).astype(np.float32)
def sfx_slide(d=0.5, up=True):
    t = _t(d); f = (500 + 900 * t / d) if up else (1400 - 900 * t / d); ph = np.cumsum(2 * np.pi * f / SR)
    return (np.sin(ph) * np.minimum(1, t * 30) * np.exp(-t * 1.5) * 0.4).astype(np.float32)
def sfx_whoosh(d=0.4):
    t = _t(d); n = np.random.default_rng(1).standard_normal(len(t))
    env = np.sin(np.pi * t / d) ** 2; k = np.exp(-((np.arange(64) - 32) / 10) ** 2); k /= k.sum()
    return (np.convolve(n, k, "same") * env * 0.9).astype(np.float32)
def sfx_pop(d=0.12):
    t = _t(d); f = 900 * np.exp(-t * 30) + 300; ph = np.cumsum(2 * np.pi * f / SR)
    return (np.sin(ph) * np.exp(-t * 40) * 0.8).astype(np.float32)
def sfx_click(d=0.08):
    t = _t(d); n = np.random.default_rng(2).standard_normal(len(t))
    return (n * np.exp(-t * 120) * 0.6 + np.sin(2 * np.pi * 2200 * t) * np.exp(-t * 90) * 0.4).astype(np.float32)
def sfx_patter(d=1.0, rate=14):
    out = np.zeros(int(SR * d), np.float32); p = sfx_pop(0.05) * 0.5
    for k in range(int(d * rate)):
        st = int(k / rate * SR); out[st:st + len(p)] += p[:len(out) - st]
    return out
def sfx_thud(d=0.5):
    t = _t(d); return (np.sin(2 * np.pi * (70 - 35 * t / d) * t) * np.exp(-t * 9) * 0.9).astype(np.float32)
def sfx_ding(d=0.7):
    t = _t(d); return ((np.sin(2 * np.pi * 1320 * t) + 0.5 * np.sin(2 * np.pi * 1980 * t)) * np.exp(-t * 4) * 0.35).astype(np.float32)
def sfx_gasp(d=0.6):
    t = _t(d); n = np.random.default_rng(3).standard_normal(len(t)); k = np.ones(40) / 40
    return (np.convolve(n, k, "same") * np.sin(np.pi * t / d) * 1.2).astype(np.float32)
def sfx_scratch(d=0.35):
    t = _t(d); f = 300 + 1200 * np.abs(np.sin(2 * np.pi * 6 * t)); ph = np.cumsum(2 * np.pi * f / SR)
    n = np.random.default_rng(4).standard_normal(len(t)) * 0.3
    return ((np.sign(np.sin(ph)) * 0.3 + n) * np.exp(-t * 4) * 0.5).astype(np.float32)
SFX = {"boing": sfx_boing, "slide_up": lambda: sfx_slide(up=True), "slide_down": lambda: sfx_slide(up=False),
       "whoosh": sfx_whoosh, "pop": sfx_pop, "click": sfx_click, "patter": sfx_patter, "thud": sfx_thud,
       "ding": sfx_ding, "gasp": sfx_gasp, "scratch": sfx_scratch}


def sfx_wahwah(d=1.5):
    """sad-trombone 'wah wah wah waaah' (comic fail), synthesised."""
    out = np.zeros(int(SR * d), np.float32)
    notes = [(0.0, 0.3, 233), (0.32, 0.3, 220), (0.64, 0.3, 208), (0.96, 0.54, 196)]
    for t0, L, f in notes:
        t = _t(L); vib = 1 + (0.012 * np.sin(2 * np.pi * 6 * t) if L > 0.4 else 0)
        ph = np.cumsum(2 * np.pi * f * vib / SR)
        tone = sum(np.sin(k * ph) / k for k in range(1, 7))
        env = np.minimum(1, t / 0.03) * np.minimum(1, (L - t) / 0.08) * (1 - 0.3 * np.cos(2 * np.pi * 3 * t) ** 2)
        a = int(t0 * SR); out[a:a + len(t)] += (tone * env * 0.28).astype(np.float32)
    return out


def sfx_sparkle(d=0.8):
    t = _t(d); out = np.zeros_like(t)
    for k, f in enumerate((1568, 2093, 2637, 3136, 2637)):
        a = int(k * 0.07 * SR); tt = t[: len(t) - a]
        out[a:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 9) * 0.22
    return out.astype(np.float32)


def sfx_tick(d=0.05):
    t = _t(d); return (np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 120) * 0.5).astype(np.float32)


def sfx_inflate(d=1.6):
    t = _t(d); n = np.random.default_rng(4).standard_normal(len(t))
    f = 300 + 900 * t / d; ph = np.cumsum(2 * np.pi * f / SR)
    return ((0.15 * n * (0.4 + 0.6 * np.sin(ph) ** 2) + 0.12 * np.sin(ph)) * np.minimum(1, t / 0.1) *
            np.minimum(1, (d - t) / 0.1)).astype(np.float32)


SFX.update({"wahwah": sfx_wahwah, "sparkle": sfx_sparkle, "tick": sfx_tick, "inflate": sfx_inflate})
