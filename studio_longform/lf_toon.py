# -*- coding: utf-8 -*-
"""What If Lab long-form — flat-design CARTOON layer.

A hand-animated, Kurzgesagt-style world with a recurring character:
**Watt**, the last little machine still running after everyone vanishes — a
small hovering observer robot who floats through the post-human timeline,
reacts, and points things out (WALL-E-as-narrator). Everything moves every
frame (bob, parallax, drifting light); motion follows the 12 animation
principles (squash/stretch, anticipation, arcs, slow-in/out, secondary action).

All vector, all free. Drawn on the same 1920x1080 cairo context as build.py;
real photos are used by build.py as cutaway punctuation around these scenes.
"""
import math, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, ease_in, ease_out_back, lerp

TAU = 2 * math.pi

# ---------------------------------------------------------------- flat palette
def _rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))

# warm "lights-on" world -> cool "abandoned" world -> deep space
SKY = {
    "night":  (_rgb("12204a"), _rgb("0a1230")),   # glowing-city night
    "dusk":   (_rgb("3a2a5e"), _rgb("171033")),
    "cold":   (_rgb("1b2b3a"), _rgb("0c1622")),   # abandoned, overcast
    "green":  (_rgb("213a34"), _rgb("0e2019")),   # nature reclaims
    "space":  (_rgb("0a0a1e"), _rgb("02030a")),   # deep space
    "gold":   (_rgb("2a2140"), _rgb("0c0a1a")),   # payoff
}
INK   = _rgb("F4F7FB")
WATT_BODY = _rgb("EFF3F8")
WATT_PANEL = _rgb("9fb4c9")
WATT_EYE  = _rgb("12202e")
WATT_IRIS = _rgb("5fd0ff")
SPARK = _rgb("FFD24B")

# ---------------------------------------------------------------- primitives
def rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()

def circle(c, x, y, r):
    c.new_sub_path(); c.arc(x, y, r, 0, TAU)

def fill(c, col, a=1.0):
    c.set_source_rgba(col[0], col[1], col[2], a); c.fill()

def soft_shadow(c, x, y, rx, ry, a=0.28):
    rg = cairo.RadialGradient(x, y, 0, x, y, max(rx, ry))
    rg.add_color_stop_rgba(0, 0, 0, 0, a)
    rg.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.save(); c.translate(x, y); c.scale(rx / max(rx, ry), ry / max(rx, ry))
    c.set_source(rg); c.arc(0, 0, max(rx, ry), 0, TAU); c.fill(); c.restore()

# ---------------------------------------------------------------- sky + ground
def sky(c, key, t, parallax=True):
    top, bot = SKY.get(key, SKY["night"])
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    c.set_source(g); c.paint()
    # soft moon/sun glow drifting
    gx = W * (0.78 + 0.03 * math.sin(t * 0.08))
    gy = H * (0.26 + 0.02 * math.cos(t * 0.07))
    rg = cairo.RadialGradient(gx, gy, 0, gx, gy, W * 0.5)
    glow = SPARK if key in ("gold", "night") else (0.7, 0.8, 0.95)
    rg.add_color_stop_rgba(0, glow[0], glow[1], glow[2], 0.14)
    rg.add_color_stop_rgba(1, glow[0], glow[1], glow[2], 0.0)
    c.set_source(rg); c.paint()

def stars(c, t, n=90, speed=1.0, seed=7):
    import numpy as np
    r = np.random.default_rng(seed)
    xs, ys, ph = r.random(n), r.random(n), r.random(n)
    for i in range(n):
        x = (xs[i] * W + t * 6 * speed * (0.3 + ph[i])) % W
        y = ys[i] * H * 0.9
        tw = 0.5 + 0.5 * math.sin(t * (0.6 + ph[i]) + ph[i] * 6)
        rr = (0.8 + 1.8 * ph[i])
        c.set_source_rgba(1, 1, 1, (0.35 + 0.5 * ph[i]) * tw)
        c.arc(x, y, rr, 0, TAU); c.fill()

# ---------------------------------------------------------------- Watt (the robot)
def watt(c, x, y, t, mood="curious", look=(0.0, 0.0), point=None, scale=1.0, glow=True):
    """Draw Watt the observer-bot at (x,y). Hovers, blinks, emotes, can point.

    mood: curious | awe | sad | alert | happy
    look: (-1..1, -1..1) pupil offset; point: (px,py) world target for the arm.
    """
    bob = math.sin(t * 1.8) * 7 * scale                 # hover bob (arc)
    tilt = math.sin(t * 1.1) * 0.05
    sq = 1.0 + 0.03 * math.sin(t * 1.8 + 1.2)           # subtle squash/stretch
    cx, cy = x, y + bob
    c.save(); c.translate(cx, cy); c.rotate(tilt); c.scale(scale, scale)

    # hover glow + ground-less shadow halo
    if glow:
        rg = cairo.RadialGradient(0, 0, 0, 0, 0, 150)
        rg.add_color_stop_rgba(0, WATT_IRIS[0], WATT_IRIS[1], WATT_IRIS[2], 0.18)
        rg.add_color_stop_rgba(1, WATT_IRIS[0], WATT_IRIS[1], WATT_IRIS[2], 0.0)
        c.set_source(rg); c.arc(0, 0, 150, 0, TAU); c.fill()

    # hover jet (secondary action) beneath
    for k in range(3):
        a = 0.22 - k * 0.06
        yy = 58 + k * 10 + 4 * math.sin(t * 6 + k)
        c.set_source_rgba(WATT_IRIS[0], WATT_IRIS[1], WATT_IRIS[2], max(a, 0))
        circle(c, (k - 1) * 6, yy, 4 - k); c.fill()

    # antenna + spark (pulsing)
    c.set_source_rgba(*WATT_PANEL, 1); c.set_line_width(4)
    c.move_to(0, -46); c.line_to(0, -66); c.stroke()
    sp = 0.6 + 0.4 * math.sin(t * 4)
    rg = cairo.RadialGradient(0, -70, 0, 0, -70, 16)
    rg.add_color_stop_rgba(0, SPARK[0], SPARK[1], SPARK[2], 0.9 * sp)
    rg.add_color_stop_rgba(1, SPARK[0], SPARK[1], SPARK[2], 0.0)
    c.set_source(rg); c.arc(0, -70, 16, 0, TAU); c.fill()
    fill_src = (SPARK, 1.0)
    c.set_source_rgba(*SPARK, 1); circle(c, 0, -70, 5); c.fill()

    # body (rounded capsule, flat with a soft top light)
    bw, bh = 96, 84 * sq
    rrect(c, -bw / 2, -bh / 2, bw, bh, 34)
    bg = cairo.LinearGradient(0, -bh / 2, 0, bh / 2)
    bg.add_color_stop_rgb(0, min(WATT_BODY[0] + .04, 1), min(WATT_BODY[1] + .04, 1), 1)
    bg.add_color_stop_rgb(1, WATT_PANEL[0], WATT_PANEL[1], WATT_PANEL[2])
    c.set_source(bg); c.fill()

    # little stub arms
    arm_sw = math.sin(t * 1.8 + 0.6) * 6
    c.set_source_rgba(*WATT_PANEL, 1)
    rrect(c, -bw / 2 - 12, 6 + arm_sw, 16, 30, 8); c.fill()
    if point is not None:
        # pointing arm reaches toward target (anticipation then extend)
        px, py = point
        ang = math.atan2(py - cy, px - cx)
        c.save(); c.rotate(0)  # arm drawn in world-ish direction
        c.set_source_rgba(*WATT_PANEL, 1); c.set_line_width(14)
        ex, ey = math.cos(ang) * 70, math.sin(ang) * 70
        c.move_to(bw / 2 - 6, 8); c.line_to(ex, ey); c.stroke()
        c.set_source_rgba(*WATT_BODY, 1); circle(c, ex, ey, 11); c.fill()
        c.restore()
    else:
        rrect(c, bw / 2 - 4, 6 - arm_sw, 16, 30, 8); c.fill()

    # face plate (big single lens)
    fr = 40
    circle(c, 0, -4, fr); fill(c, WATT_EYE, 1)
    c.set_source_rgba(*WATT_PANEL, 0.6); c.set_line_width(3); circle(c, 0, -4, fr); c.stroke()
    # iris + pupil look
    lx, ly = clamp(look[0], -1, 1) * 12, clamp(look[1], -1, 1) * 10
    circle(c, lx, -4 + ly, 20); fill(c, WATT_IRIS, 0.95)
    circle(c, lx, -4 + ly, 10); fill(c, WATT_EYE, 1)
    # highlight
    c.set_source_rgba(1, 1, 1, 0.9); circle(c, lx - 7, -12 + ly, 5); c.fill()
    circle(c, lx + 8, 2 + ly, 3); c.set_source_rgba(1, 1, 1, 0.6); c.fill()

    # expression: eyelids (clipped to the lens so they never spill past it)
    blink = 0.0                                         # 0 = open, 1 = shut
    ph = (t * 0.9) % 5.5
    if ph > 5.3:
        half = 0.1
        blink = 1 - abs(ph - 5.4) / half               # quick down-up
    cover_top = {"sad": 0.42, "alert": 0.22}.get(mood, 0.0)
    cover_top = clamp(max(cover_top, blink), 0, 1)
    cover_bot = 0.26 if mood == "happy" else 0.0        # happy = squint from below
    if cover_top > 0.01 or cover_bot > 0.01:
        c.save(); circle(c, 0, -4, fr); c.clip()
        c.set_source_rgba(*WATT_PANEL, 1)
        if cover_top > 0.01:
            c.rectangle(-fr, -4 - fr, fr * 2, 2 * fr * cover_top); c.fill()
        if cover_bot > 0.01:
            c.rectangle(-fr, -4 + fr - 2 * fr * cover_bot, fr * 2, 2 * fr * cover_bot); c.fill()
        c.restore()
    # brows sit above the lens
    if mood == "sad":
        c.set_source_rgba(*WATT_PANEL, 0.95); c.set_line_width(5)
        c.move_to(-30, -48); c.line_to(-10, -42); c.stroke()
        c.move_to(30, -48); c.line_to(10, -42); c.stroke()
    elif mood in ("awe", "happy", "alert"):
        c.set_source_rgba(*WATT_PANEL, 0.95); c.set_line_width(5)
        c.move_to(-28, -52); c.line_to(-8, -56); c.stroke()
        c.move_to(28, -52); c.line_to(8, -56); c.stroke()
    c.restore()


def speech(c, x, y, text, t, appear=0.0, font="Oswald"):
    """A cartoon speech bubble that pops (anticipation overshoot)."""
    a = ease_out_back(clamp(appear / 0.4, 0, 1))
    if a <= 0.01:
        return
    c.save(); c.translate(x, y); c.scale(a, a)
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(40)
    tw = sum(c.text_extents(ch)[4] for ch in text)
    pad = 26; w = tw + pad * 2; h = 72
    rrect(c, -w / 2, -h, w, h, 22); c.set_source_rgba(1, 1, 1, 0.96); c.fill()
    c.move_to(-14, 0); c.line_to(14, 0); c.line_to(2, 22); c.close_path()
    c.set_source_rgba(1, 1, 1, 0.96); c.fill()
    c.set_source_rgba(0.08, 0.12, 0.2, 1)
    c.move_to(-tw / 2, -h / 2 + 14); c.show_text(text)
    c.restore()


# ================================================================ CARTOON WORLD
# Flat-design environments that ACT OUT each narration beat. Parallax layers,
# constant motion; Watt is composited on top by build.py.
import numpy as _np

_CITY = {}
def _city_layout(seed, n, wmin, wmax, hmin, hmax):
    if seed in _CITY:
        return _CITY[seed]
    r = _np.random.default_rng(seed)
    xs, ws, hs = [], [], []
    x = -40
    while x < W + 40:
        w = r.integers(wmin, wmax); h = r.integers(hmin, hmax)
        xs.append(x); ws.append(w); hs.append(h)
        x += w + r.integers(10, 34)
    _CITY[seed] = (xs, ws, hs)
    return _CITY[seed]

def _window_glow(c, x, y, w, h, a):
    c.set_source_rgba(1.0, 0.82, 0.42, a); c.rectangle(x, y, w, h); c.fill()

def _building(c, bx, base, w, h, body, top, t, lit, decay, phase):
    y = base - h
    # body (flat, rounded top)
    rrect(c, bx, y, w, h, 10); fill(c, body, 1)
    c.set_source_rgba(top[0], top[1], top[2], 1); c.rectangle(bx, y, w, 10); c.fill()
    # windows grid
    mx, my = 12, 16
    cols = max(1, int((w - mx) / 22)); rows = max(1, int((h - 26) / 26))
    ww = (w - mx * 2) / cols * 0.6; wh = 12
    for i in range(cols):
        for j in range(rows):
            wx = bx + mx + i * (w - mx * 2) / cols
            wy = y + 18 + j * 26
            flick = 0.5 + 0.5 * math.sin(t * 3 + (i * 7 + j * 3 + phase))
            on = lit > ((i * 13 + j * 7 + phase * 3) % 100) / 100.0
            if decay > 0.3 and ((i * 5 + j * 11 + phase) % 7) < decay * 5:
                continue                               # broken/missing window
            if on:
                _window_glow(c, wx, wy, ww, wh, 0.85 * (0.7 + 0.3 * flick))
            else:
                c.set_source_rgba(0.05, 0.07, 0.12, 0.6); c.rectangle(wx, wy, ww, wh); c.fill()
    # decay cracks
    if decay > 0.35:
        c.set_source_rgba(0.04, 0.05, 0.09, 0.6 * decay); c.set_line_width(3)
        c.move_to(bx + w * 0.4, y); c.line_to(bx + w * 0.5, y + h * 0.4)
        c.line_to(bx + w * 0.42, base); c.stroke()

def city(c, t, lit=1.0, decay=0.0, green=0.0, water=0.0, key="night"):
    sky(c, key, t)
    base = H * 0.80
    layers = [(101, (0.10, 0.13, 0.22), (0.14, 0.17, 0.28), 0.5, 120, 170, 60, 150),
              (102, (0.13, 0.17, 0.30), (0.18, 0.22, 0.38), 1.0, 150, 230, 120, 300),
              (103, (0.16, 0.20, 0.36), (0.22, 0.27, 0.46), 1.7, 170, 260, 200, 430)]
    for li, (seed, body, top, spd, wmn, wmx, hmn, hmx) in enumerate(layers):
        dx = (t * spd * 3) % 60 - 30                   # slow parallax drift
        xs, ws, hs = _city_layout(seed, 0, wmn, wmx, hmn, hmx)
        depth = 0.6 + 0.2 * li
        llit = clamp(lit * (1.0 if li == 2 else 0.9), 0, 1)
        for k in range(len(xs)):
            bx = xs[k] + dx * (0.4 + 0.3 * li)
            _building(c, bx, base + li * 10, ws[k], hs[k],
                      tuple(min(1, v * depth) for v in body),
                      tuple(min(1, v * depth) for v in top), t, llit, decay, k + li * 3)
    # nature reclaim: bushes/trees creeping up from the base
    if green > 0.01:
        r = _np.random.default_rng(55)
        for i in range(26):
            gx = (i / 26) * W + 20 * math.sin(t * 0.3 + i)
            gh = (40 + 70 * ((i * 37) % 10) / 10.0) * ease(green)
            gw = 46 + ((i * 53) % 40)
            col = (0.22 + 0.1 * ((i * 7) % 3), 0.55 + 0.08 * ((i * 5) % 3), 0.30)
            c.set_source_rgba(col[0], col[1], col[2], 0.95)
            circle(c, gx, base + 6 - gh * 0.3, gw * 0.5 * ease(green)); c.fill()
            circle(c, gx + gw * 0.3, base + 10 - gh * 0.2, gw * 0.36 * ease(green)); c.fill()
            circle(c, gx - gw * 0.3, base + 10, gw * 0.32 * ease(green)); c.fill()
    # ground
    c.set_source_rgba(0.08, 0.10, 0.14, 1); c.rectangle(0, base, W, H - base); c.fill()
    if green > 0.2:
        c.set_source_rgba(0.16, 0.42, 0.24, ease(green)); c.rectangle(0, base, W, H - base); c.fill()
    # flood water plane
    if water > 0.01:
        wy = base - (base * 0.0) - (H * 0.0) - water * 1.0
        top_y = base - water
        c.set_source_rgba(0.20, 0.55, 0.72, 0.5)
        c.rectangle(0, top_y, W, H - top_y); c.fill()
        c.set_source_rgba(0.6, 0.85, 0.95, 0.5); c.set_line_width(4)
        c.move_to(0, top_y)
        for x in range(0, W + 20, 20):
            c.line_to(x, top_y + 6 * math.sin(t * 2 + x * 0.01))
        c.stroke()

def people_dots(c, t, vanish=0.0, key="night"):
    """Little people on the ground that pop out of existence as vanish 0->1."""
    base = H * 0.82
    r = _np.random.default_rng(9)
    n = 22
    for i in range(n):
        px = (i + 0.5) / n * W + 12 * math.sin(t * 0.6 + i)
        thr = i / n
        g = clamp((vanish - thr) / 0.12, 0, 1)         # this one's vanish progress
        s = (1 - ease(g))                               # shrink to 0
        if s <= 0.02:
            continue
        bob = math.sin(t * 2.4 + i) * 4 * s
        col = (0.86, 0.9, 0.96) if (i % 3) else (0.75, 0.82, 0.92)
        c.save(); c.translate(px, base + bob); c.scale(s, s)
        c.set_source_rgba(*col, 0.95)
        rrect(c, -13, -50, 26, 50, 12); c.fill()        # body
        circle(c, 0, -62, 14); c.fill()                 # head
        c.restore()
        if 0.0 < (vanish - thr) < 0.12:                 # sparkle at the moment of vanish
            c.set_source_rgba(*SPARK, 0.8 * (1 - g))
            for k in range(6):
                aa = k / 6 * TAU
                circle(c, px + math.cos(aa) * 18 * g, base - 20 + math.sin(aa) * 18 * g, 3); c.fill()

def _rock_band(c, y, h, col):
    """A flat, clearly geological rock layer with faint striations + a separator."""
    c.set_source_rgba(*col, 1); c.rectangle(0, y, W, h + 1); c.fill()
    c.set_source_rgba(0, 0, 0, 0.06); c.set_line_width(2)
    for s in (1, 2):
        c.move_to(0, y + h * s / 3); c.line_to(W, y + h * s / 3); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.16); c.rectangle(0, y, W, 2); c.fill()   # layer line


def _artifact(c, kind, cx, base, s):
    """A clear dark silhouette of a human-made object, standing on y=base."""
    c.save(); c.translate(cx, base); c.set_source_rgba(*INK, 1)
    if kind == "city":
        for dx, hh, ww in ((-s * 0.55, s * 0.72, s * 0.3),
                           (-s * 0.12, s, s * 0.34), (s * 0.34, s * 0.58, s * 0.28)):
            rrect(c, dx, -hh, ww, hh, 2); c.fill()
    elif kind == "car":
        rrect(c, -s * 0.58, -s * 0.44, s * 1.16, s * 0.34, s * 0.12); c.fill()   # body
        rrect(c, -s * 0.30, -s * 0.66, s * 0.60, s * 0.26, s * 0.08); c.fill()   # cabin
        circle(c, -s * 0.34, -s * 0.06, s * 0.14); c.fill()
        circle(c, s * 0.34, -s * 0.06, s * 0.14); c.fill()
    elif kind == "house":
        rrect(c, -s * 0.4, -s * 0.52, s * 0.8, s * 0.52, 2); c.fill()            # body
        c.move_to(-s * 0.5, -s * 0.48); c.line_to(0, -s * 0.95)
        c.line_to(s * 0.5, -s * 0.48); c.close_path(); c.fill()                  # roof
    elif kind == "phone":
        rrect(c, -s * 0.22, -s * 0.9, s * 0.44, s * 0.9, s * 0.09); c.fill()
    elif kind == "bottle":
        rrect(c, -s * 0.17, -s * 0.6, s * 0.34, s * 0.6, s * 0.06); c.fill()     # body
        rrect(c, -s * 0.07, -s * 0.86, s * 0.14, s * 0.3, 2); c.fill()           # neck
    elif kind == "tower":
        c.set_line_width(max(2.0, s * 0.07))
        c.move_to(-s * 0.3, 0); c.line_to(0, -s); c.line_to(s * 0.3, 0); c.stroke()
        c.move_to(0, 0); c.line_to(0, -s); c.stroke()
        for yy in (0.35, 0.6, 0.82):
            c.move_to(-s * 0.3 * (1 - yy), -s * yy); c.line_to(s * 0.3 * (1 - yy), -s * yy); c.stroke()
    c.restore()


_STRATA_ICONS = ["city", "car", "house", "phone", "bottle", "tower"]


def strata(c, t, point_line=False, key="green"):
    """Cross-section of ground: flat rock layers + ONE bright thin line that
    holds recognizable human-made objects (city, car, house, phone, bottle,
    tower) — so 'everything we built = this single thin layer' reads at a glance."""
    sky(c, key, t)
    top = H * 0.26
    span = H - top
    upper = [((0.80, 0.72, 0.54), 0.14), ((0.66, 0.54, 0.39), 0.12),
             ((0.74, 0.60, 0.43), 0.10)]
    y = top
    for col, frac in upper:
        h = span * frac; _rock_band(c, y, h, col); y += h
    # the Anthropocene line — deliberately thin and bright
    bh = 26
    anth_top, anth_y = y, y + bh / 2
    glow = 0.55 + 0.45 * math.sin(t * 2.2)
    c.set_source_rgba(1.0, 0.72, 0.42, 0.55 * glow)                # halo
    c.rectangle(0, y - 6, W, bh + 12); c.fill()
    c.set_source_rgba(1.0, 0.46, 0.26, 1.0)                        # the bright layer
    c.rectangle(0, y, W, bh); c.fill()
    for k, kind in enumerate(_STRATA_ICONS):                      # our stuff, pressed in
        ax = (k + 0.5) / len(_STRATA_ICONS) * W
        _artifact(c, kind, ax, anth_top + 1.5 * math.sin(t * 1.5 + k), 48)
    y += bh
    for col, frac in [((0.40, 0.33, 0.27), 0.16), ((0.30, 0.25, 0.22), 0.18),
                      ((0.22, 0.19, 0.18), 0.24)]:
        h = span * frac; _rock_band(c, y, h, col); y += h
    rg = cairo.RadialGradient(W / 2, H / 2, H * 0.30, W / 2, H / 2, W * 0.75)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0.0); rg.add_color_stop_rgba(1, 0, 0, 0, 0.34)
    c.set_source(rg); c.paint()
    return anth_y

def space(c, t, planet=True, voyager=True, key="space"):
    sky(c, key, t)
    stars(c, t, n=70, speed=0.4, seed=3)
    stars(c, t, n=40, speed=1.1, seed=12)               # parallax second layer
    if planet:
        px, py, pr = W * 0.22, H * 0.66, 150
        circle(c, px, py, pr)
        g = cairo.RadialGradient(px - 50, py - 50, 20, px, py, pr)
        g.add_color_stop_rgb(0, 0.30, 0.55, 0.85); g.add_color_stop_rgb(1, 0.06, 0.16, 0.34)
        c.set_source(g); c.fill()
        c.set_source_rgba(0.25, 0.6, 0.45, 0.7)         # a landmass blob
        circle(c, px - 30, py + 10, 46); c.fill()
        circle(c, px + 40, py - 30, 30); c.fill()
    if voyager:
        vx = W * (0.30 + 0.5 * ((t * 0.02) % 1.0)); vy = H * 0.34 + 10 * math.sin(t * 0.3)
        _voyager(c, vx, vy, t)

def _voyager(c, x, y, t):
    c.save(); c.translate(x, y); c.rotate(-0.25)
    # golden dish
    c.set_source_rgba(0.95, 0.82, 0.45, 1)
    c.save(); c.scale(1.0, 0.42); circle(c, 0, 0, 52); c.fill(); c.restore()
    c.set_source_rgba(0.75, 0.62, 0.32, 1)
    c.save(); c.scale(1.0, 0.42); circle(c, 0, 0, 52); c.set_line_width(5); c.stroke(); c.restore()
    glint = 0.5 + 0.5 * math.sin(t * 3)
    c.set_source_rgba(1, 1, 0.9, 0.8 * glint); circle(c, -14, -4, 7); c.fill()
    # bus + boom
    c.set_source_rgba(0.8, 0.82, 0.86, 1); rrect(c, -16, 20, 32, 26, 6); c.fill()
    c.set_source_rgba(0.7, 0.72, 0.78, 1); c.set_line_width(5)
    c.move_to(16, 30); c.line_to(120, 54); c.stroke()
    c.restore()


# ---------------------------------------------------------------- demo motifs (no character)
def _gear(c, cx, cy, r, teeth, ang, col):
    c.save(); c.translate(cx, cy); c.rotate(ang)
    c.set_source_rgba(*col, 1)
    for i in range(teeth):
        c.save(); c.rotate(i / teeth * TAU); rrect(c, r - 7, -8, 18, 16, 4); c.fill(); c.restore()
    circle(c, 0, 0, r); c.fill()
    c.set_source_rgba(0.10, 0.12, 0.18, 1); circle(c, 0, 0, r * 0.34); c.fill()   # hub hole
    c.set_source_rgba(*col, 1); circle(c, 0, 0, r * 0.16); c.fill()
    c.restore()

def gears(c, cx, cy, t, r=74, running=1.0, col=(0.74, 0.80, 0.90)):
    """Interlocking gears turning — a literal 'the machines keep running' demo."""
    soft_shadow(c, cx + r * 0.7, cy + r * 0.9, r * 1.6, r * 0.7, 0.22)
    _gear(c, cx, cy, r, 12, t * running * 1.1, col)
    _gear(c, cx + r * 1.55, cy + r * 0.25, r * 0.66, 9, -t * running * 1.7 + 0.26,
          tuple(v * 0.85 for v in col))
    _gear(c, cx - r * 0.3, cy + r * 1.5, r * 0.5, 8, -t * running * 1.4 + 0.1,
          tuple(v * 0.7 for v in col))

def power_pulse(c, y, t, alive=1.0):
    """A line of light sweeping along the horizon then dying — 'the grids give out'."""
    if alive <= 0.01:
        return
    x = (t * 320) % (W + 400) - 200
    g = cairo.LinearGradient(x - 160, 0, x + 160, 0)
    g.add_color_stop_rgba(0, 1.0, 0.9, 0.5, 0.0)
    g.add_color_stop_rgba(0.5, 1.0, 0.86, 0.45, 0.7 * alive)
    g.add_color_stop_rgba(1, 1.0, 0.9, 0.5, 0.0)
    c.set_source(g); c.rectangle(x - 160, y - 4, 320, 8); c.fill()
