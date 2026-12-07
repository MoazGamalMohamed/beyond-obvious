"""Idiom Zoo - brand kit: funny animals who teach one real English idiom per episode.

The payoff is learning: each story takes an idiom literally (the joke), then the
teacher explains what it really means, with an example and a recap card you can
screenshot. KIKI, a bright parrot, teaches; BRUNO, an earnest dog, takes everything
literally. Shares the render/caption/music engine; voices live in core.CAST.
"""
import math
import cairo
from core import W, H, prog, ease, ease_out_back, lerp, clamp
import draw as D
from draw import INK, WHITE, rrect, fill_stroke, text

# --- palette ---
TEAL = (0.14, 0.72, 0.66)       # Kiki body
TEAL_HI = (0.26, 0.84, 0.76)
BELLY = (1.00, 0.86, 0.38)
BEAK = (1.00, 0.62, 0.18)
CREST = (0.98, 0.33, 0.33)
TAN = (0.88, 0.70, 0.47)        # Bruno body
TAN_HI = (0.95, 0.80, 0.58)
BROWN = (0.55, 0.40, 0.28)
NOSE = (0.22, 0.17, 0.18)
CREAM = (1.00, 0.95, 0.86)
LEAF = (0.40, 0.72, 0.42)

INTRO = 1.2

ARMS = {
    "rest": ((-26, 52), (26, 52)),
    "up": ((-60, -56), (60, -56)),
    "point": ((-26, 52), (84, -12)),
    "present": ((-26, 52), (96, 20)),
    "both_up": ((-70, -60), (70, -60)),
    "chin": ((-26, 52), (8, -40)),
    "wave": ((-26, 52), (76, -72)),
}


def _limb(ctx, x0, y0, x1, y1, col, lw=22, hand=14):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgb(*col); ctx.set_line_width(lw * 0.5); ctx.stroke()
    ctx.arc(x1, y1, hand, 0, 2 * math.pi); fill_stroke(ctx, col, lw=4)


def _eyes(ctx, ex, ey, er, look, mood, t, seed):
    blink = 0.12 if ((t + seed) % 3.6) / 3.6 < 0.045 else 1.0
    big = 1.3 if mood in ("panic", "shock", "excited") else 1.0
    for side in (-1, 1):
        cx = ex * side
        rx, ry = er * big, er * big * blink
        ctx.save(); ctx.translate(cx, ey); ctx.scale(rx, max(0.4, ry)); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        if blink > 0.5:
            pr = er * 0.46
            px = cx + look[0] * er * 0.42; py = ey + look[1] * er * 0.42
            ctx.arc(px, py, pr, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
            ctx.arc(px - pr * 0.35, py - pr * 0.4, pr * 0.34, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    if mood in ("wise", "sly", "panic", "sad"):
        ctx.set_line_cap(1); ctx.set_source_rgb(*INK); ctx.set_line_width(7)
        for side in (-1, 1):
            cx = ex * side
            if mood in ("wise", "sly"):
                ctx.move_to(cx - er * 0.8, ey - er - 6); ctx.line_to(cx + er * 0.8, ey - er - 14)
            elif mood == "sad":
                ctx.move_to(cx - er * 0.7, ey - er - 4 + 0.3 * side * 12); ctx.line_to(cx + er * 0.7, ey - er - 4 - 0.3 * side * 12)
            else:
                ctx.move_to(cx - er * 0.7, ey - er - 18); ctx.line_to(cx + er * 0.7, ey - er - 20)
            ctx.stroke()


def parrot(ctx, x, y, s=1.0, t=0.0, mouth=0.0, mood="happy", look=(0, 0), pose="rest", flip=False):
    """KIKI - a bright teal parrot (the teacher)."""
    bob = 5 * math.sin(t * 2 * math.pi * 0.8)
    ctx.save(); ctx.translate(x, y - 4 * mouth * s + bob * s); ctx.scale(s * (-1 if flip else 1), s)
    # feet
    for fx in (-30, 30):
        ctx.move_to(fx, -8); ctx.line_to(fx - 10, 4); ctx.move_to(fx, -8); ctx.line_to(fx + 10, 4); ctx.move_to(fx, -8); ctx.line_to(fx, 6)
        ctx.set_source_rgb(*BEAK); ctx.set_line_width(6); ctx.set_line_cap(1); ctx.stroke()
    # wing-arms
    la, ra = ARMS.get(pose, ARMS["rest"])
    for (sx0, sy0), (dx, dy) in zip(((-86, -150), (86, -150)), (la, ra)):
        wig = 6 * math.sin(t * 6 + sx0) if pose in ("up", "both_up", "wave") else 0
        _limb(ctx, sx0, sy0, sx0 + dx, sy0 + dy + wig, TEAL)
    # body (egg)
    ctx.move_to(-104, -18); ctx.curve_to(-128, -150, -80, -300, 0, -300)
    ctx.curve_to(80, -300, 128, -150, 104, -18); ctx.curve_to(78, 2, -78, 2, -104, -18); ctx.close_path()
    g = cairo.LinearGradient(0, -300, 0, 0); g.add_color_stop_rgb(0, *TEAL_HI); g.add_color_stop_rgb(1, *[c * 0.9 for c in TEAL])
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    # belly patch
    ctx.move_to(-56, -20); ctx.curve_to(-70, -120, -40, -190, 0, -190); ctx.curve_to(40, -190, 70, -120, 56, -20)
    ctx.curve_to(36, -2, -36, -2, -56, -20); ctx.close_path(); fill_stroke(ctx, BELLY, lw=5)
    # crest feathers
    for k, (dx, col) in enumerate(((-30, CREST), (0, BELLY), (30, CREST))):
        ctx.save(); ctx.translate(dx, -300); ctx.rotate(dx * 0.004)
        ctx.move_to(0, 0); ctx.curve_to(-10, -46, 10, -58, 4, -2); ctx.close_path(); fill_stroke(ctx, col, lw=4); ctx.restore()
    # eyes
    lk = (-look[0], look[1]) if flip else look
    _eyes(ctx, 40, -210, 32, lk, mood, t, 0.4)
    # beak (hooked), opens with mouth
    op = 10 * max(mouth, 0.4 if mood in ("shock", "panic") else mouth)
    ctx.move_to(-34, -150); ctx.line_to(34, -150); ctx.line_to(6, -120 + op); ctx.curve_to(0, -112 + op, -6, -118 + op, -10, -126 + op); ctx.close_path()
    fill_stroke(ctx, BEAK, lw=5)
    if op > 4:
        ctx.move_to(-30, -148); ctx.line_to(30, -148); ctx.line_to(8, -150 + op * 0.7); ctx.curve_to(0, -146 + op * 0.7, -4, -148 + op * 0.7, -24, -150 + op * 0.6); ctx.close_path()
        ctx.set_source_rgb(0.5, 0.18, 0.2); ctx.fill()
    ctx.restore()


def dog(ctx, x, y, s=1.0, t=0.0, mouth=0.0, mood="happy", look=(0, 0), pose="rest", flip=False):
    """BRUNO - an earnest tan dog (the literal learner)."""
    bob = 5 * math.sin(t * 2 * math.pi * 0.7 + 1)
    ctx.save(); ctx.translate(x, y - 4 * mouth * s + bob * s); ctx.scale(s * (-1 if flip else 1), s)
    # tail (wags when happy/excited)
    wag = 0.5 * math.sin(t * 12) if mood in ("happy", "excited") else 0.1
    ctx.save(); ctx.translate(96, -120); ctx.rotate(-0.6 + wag)
    ctx.move_to(0, 0); ctx.curve_to(40, -10, 70, -30, 86, -20); ctx.curve_to(72, 4, 36, 18, 0, 18); ctx.close_path(); fill_stroke(ctx, TAN, lw=6); ctx.restore()
    # feet
    for fx in (-40, 40):
        ctx.save(); ctx.translate(fx, -6); ctx.scale(30, 15); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); fill_stroke(ctx, TAN_HI, lw=4)
    # paw-arms
    la, ra = ARMS.get(pose, ARMS["rest"])
    for (sx0, sy0), (dx, dy) in zip(((-92, -150), (92, -150)), (la, ra)):
        wig = 6 * math.sin(t * 6 + sx0) if pose in ("up", "both_up", "wave") else 0
        _limb(ctx, sx0, sy0, sx0 + dx, sy0 + dy + wig, TAN)
    # body
    ctx.move_to(-108, -16); ctx.curve_to(-132, -160, -82, -280, 0, -280)
    ctx.curve_to(82, -280, 132, -160, 108, -16); ctx.curve_to(80, 2, -80, 2, -108, -16); ctx.close_path()
    g = cairo.LinearGradient(0, -280, 0, 0); g.add_color_stop_rgb(0, *TAN_HI); g.add_color_stop_rgb(1, *[c * 0.9 for c in TAN])
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    # cream belly
    ctx.move_to(-52, -18); ctx.curve_to(-62, -120, -36, -175, 0, -175); ctx.curve_to(36, -175, 62, -120, 52, -18)
    ctx.curve_to(34, -2, -34, -2, -52, -18); ctx.close_path(); fill_stroke(ctx, CREAM, lw=5)
    # floppy ears (behind head)
    for sgn in (-1, 1):
        ctx.save(); ctx.translate(sgn * 86, -236)
        ctx.move_to(0, -24); ctx.curve_to(sgn * 54, -20, sgn * 60, 70, sgn * 20, 92); ctx.curve_to(sgn * -6, 60, sgn * -8, 10, 0, -24); ctx.close_path()
        fill_stroke(ctx, BROWN, lw=5); ctx.restore()
    # head
    ctx.arc(0, -232, 92, 0, 2 * math.pi)
    gg = cairo.LinearGradient(0, -324, 0, -140); gg.add_color_stop_rgb(0, *TAN_HI); gg.add_color_stop_rgb(1, *[c * 0.92 for c in TAN])
    ctx.set_source(gg); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    # brown eye patch
    ctx.save(); ctx.translate(32, -250); ctx.scale(1, 1.1); ctx.arc(0, 0, 30, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*BROWN, 0.55); ctx.fill()
    lk = (-look[0], look[1]) if flip else look
    _eyes(ctx, 34, -250, 26, lk, mood, t, 1.3)
    # snout + nose + mouth
    ctx.save(); ctx.translate(0, -188); ctx.scale(1.25, 1.0); ctx.arc(0, 0, 44, 0, 2 * math.pi); ctx.restore(); fill_stroke(ctx, CREAM, lw=5)
    ctx.save(); ctx.translate(0, -214); ctx.scale(1.2, 1.0); ctx.arc(0, 0, 16, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(*NOSE); ctx.fill()
    mx, my = 0, -176
    ctx.set_line_cap(1)
    if mouth > 0.08 or mood in ("shock", "panic"):
        m = max(mouth, 0.5 if mood in ("shock", "panic") else mouth); h = 8 + 34 * m
        ctx.move_to(0, -198); ctx.line_to(0, my)
        ctx.arc(0, my, 22 * (0.8 + 0.5 * m), 0, math.pi); ctx.set_source_rgb(0.42, 0.12, 0.16)
        ctx.close_path(); ctx.fill()
        ctx.move_to(-22, my); ctx.curve_to(-10, my + h, 10, my + h, 22, my); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    else:
        ctx.move_to(0, -198); ctx.line_to(0, my)
        if mood in ("happy", "excited"):
            ctx.move_to(-24, my); ctx.curve_to(-10, my + 14, 10, my + 14, 24, my)
        elif mood in ("sad",):
            ctx.move_to(-22, my + 8); ctx.curve_to(-8, my - 4, 8, my - 4, 22, my + 8)
        else:
            ctx.move_to(-20, my + 4); ctx.line_to(20, my + 4)
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        # little tongue when happy
        if mood in ("happy", "excited"):
            ctx.arc(0, my + 10, 9, 0, math.pi); ctx.set_source_rgb(1.0, 0.5, 0.52); ctx.fill()
    ctx.restore()


def _fit(ctx, s, base, maxw, bold=True):
    """Return a font size <= base that keeps string s within maxw px (auto-shrink)."""
    D.font(ctx, base, bold)
    w = D.text_w(ctx, s)
    return base if w <= maxw else base * maxw / w


def recap_card(ctx, t, t0, idiom, meaning, example, label="IDIOM", joiner="means"):
    """The learning payoff: a screenshot-able card with the idiom, meaning, example."""
    a = ease_out_back(prog(t, t0, t0 + 0.4))
    if a < 0.03:  # scale(0) guard
        return
    ctx.save(); ctx.translate(W / 2, 560); ctx.scale(a, a)
    rrect(ctx, -470, -250, 940, 500, 48); ctx.set_source_rgba(0, 0, 0, 0.16); ctx.fill()
    rrect(ctx, -480, -262, 940, 500, 48); fill_stroke(ctx, CREAM, lw=9)
    text(ctx, label, 0, -190, 34, TEAL, INK, sw=3)
    text(ctx, idiom, 0, -108, _fit(ctx, idiom, 62, 824), INK, WHITE, sw=0)
    ctx.move_to(-410, -40); ctx.line_to(410, -40); ctx.set_source_rgb(*TEAL); ctx.set_line_width(5); ctx.stroke()
    text(ctx, joiner, 0, 6, 34, (0.5, 0.5, 0.55), WHITE)
    text(ctx, meaning, 0, 78, _fit(ctx, meaning, 46, 824), INK, WHITE, sw=0)
    text(ctx, example, 0, 180, _fit(ctx, example, 30, 864), (0.42, 0.44, 0.5), WHITE)
    ctx.restore()


def _check(ctx, cx, cy, s, col):
    ctx.move_to(cx - 18 * s, cy); ctx.line_to(cx - 4 * s, cy + 16 * s); ctx.line_to(cx + 20 * s, cy - 18 * s)
    ctx.set_source_rgb(*col); ctx.set_line_width(9 * s); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke()


def _cross(ctx, cx, cy, s, col):
    for dx in (-1, 1):
        ctx.move_to(cx - 16 * s * dx, cy - 16 * s); ctx.line_to(cx + 16 * s * dx, cy + 16 * s)
        ctx.set_source_rgb(*col); ctx.set_line_width(9 * s); ctx.set_line_cap(1); ctx.stroke()


def quiz_card(ctx, t, t0, question, options, correct, wrong, t_wrong, t_right):
    """A catchy 3-option quiz (echoes the reference reel): the wrong pick buzzes red,
    then the correct answer glows green with a check. options: 3 short strings."""
    a = ease_out_back(prog(t, t0, t0 + 0.35))
    if a <= 0:
        return
    ctx.save(); ctx.translate(W / 2, 430 - 430 * (1 - a))
    rrect(ctx, -430, -200, 860, 92, 44); fill_stroke(ctx, CREST, lw=7)
    text(ctx, question, 0, -154, 40, WHITE, INK, sw=3)
    for i, opt in enumerate(options):
        cx = (i - 1) * 300; cy = 20
        is_right = t >= t_right and i == correct
        is_wrong = t_wrong <= t < t_right and i == wrong
        shake = (5 * math.sin(t * 55)) if is_wrong else 0
        ctx.save(); ctx.translate(cx + shake, cy)
        fill = (0.70, 0.90, 0.64) if is_right else ((1.0, 0.72, 0.70) if is_wrong else CREAM)
        edge = (0.20, 0.62, 0.26) if is_right else ((0.80, 0.26, 0.24) if is_wrong else INK)
        rrect(ctx, -140, -96, 280, 210, 28); ctx.set_source_rgb(*fill); ctx.fill()
        rrect(ctx, -140, -96, 280, 210, 28); ctx.set_source_rgb(*edge); ctx.set_line_width(8); ctx.stroke()
        text(ctx, opt, 0, -4, 32, INK, WHITE, sw=0)
        if is_right: _check(ctx, 0, 72, 1.4, (0.16, 0.56, 0.22))
        elif is_wrong: _cross(ctx, 0, 72, 1.3, (0.78, 0.22, 0.2))
        ctx.restore()
    ctx.restore()


def iz_logo(ctx, cx, cy, r):
    rrect(ctx, cx - r, cy - r * 0.8, 2 * r, 1.6 * r, r * 0.4); fill_stroke(ctx, TEAL, lw=max(3, r * 0.1))
    ctx.move_to(cx - r * 0.3, cy + r * 0.7); ctx.line_to(cx - r * 0.1, cy + r * 1.15); ctx.line_to(cx + r * 0.15, cy + r * 0.7); ctx.close_path(); ctx.set_source_rgb(*TEAL); ctx.fill()
    text(ctx, "A!", cx, cy, r * 0.9, WHITE, INK, sw=max(2, r * 0.06))


def iz_intro(ctx, t):
    a = 1.0 if t < INTRO - 0.25 else 1.0 - prog(t, INTRO - 0.25, INTRO)
    ctx.push_group()
    D.vgrad(ctx, (0.16, 0.72, 0.66), (0.10, 0.52, 0.56), 0, H)
    pop = max(0.02, ease(prog(t, 0.0, 0.4)))
    ctx.save(); ctx.translate(W / 2, 720); ctx.scale(pop, pop); iz_logo(ctx, 0, 0, 120); ctx.restore()
    text(ctx, "IDIOM ZOO", W / 2, 1000, 96, WHITE, INK, sw=5, alpha=ease(prog(t, 0.3, 0.7)))
    text(ctx, "learn English, laugh more", W / 2, 1095, 42, BELLY, INK, sw=3, alpha=ease(prog(t, 0.45, 0.85)))
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)


def iz_tag(ctx):
    iz_logo(ctx, 62, 84, 28)
    text(ctx, "IDIOM ZOO", 110, 70, 30, WHITE, INK, sw=3, align="left")
