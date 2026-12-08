"""IZ-002 'a piece of cake' — scene pack (bakery).

gag    = Bruno grabs a fork and lunges for a cake, sure dessert is coming
hook   = the idiom; both bounce, cake slices + confetti
explain= a big 'EASY = A+' card; Kiki teaches it means effortless
payoff = Bruno happily eats a slice; celebration + recap card
"""
import math, cairo
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X, KIKI_X, prog, ease, ease_out_back, lerp
import draw as D
import idiomzoo as IZ
from draw import INK, WHITE

PALETTE = {
    "gag":     dict(top=(1.00, 0.89, 0.74), bot=(0.97, 0.74, 0.55), floor=(0.86, 0.66, 0.46), party=0.0),
    "hook":    dict(top=(1.00, 0.82, 0.55), bot=(1.00, 0.63, 0.56), floor=(0.95, 0.70, 0.52), party=1.0),
    "explain": dict(top=(0.80, 0.90, 0.99), bot=(0.62, 0.80, 0.96), floor=(0.74, 0.82, 0.92), party=0.0),
    "payoff":  dict(top=(1.00, 0.86, 0.62), bot=(1.00, 0.72, 0.58), floor=(0.95, 0.74, 0.54), party=1.0),
}
SPONGE = (0.93, 0.74, 0.48)
FROST = (0.99, 0.80, 0.86)
CHERRY = (0.90, 0.22, 0.28)


def _cake(ctx, cx, cy, s=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.save(); ctx.translate(0, 44); ctx.scale(1, 0.3); ctx.arc(0, 0, 128, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, (0.90, 0.91, 0.96), lw=4)
    D.rrect(ctx, -100, -28, 200, 70, 14); D.fill_stroke(ctx, SPONGE, lw=5)
    # frosting drips on lower layer
    ctx.move_to(-100, -22)
    for i in range(9):
        x = -100 + i * 25
        ctx.curve_to(x + 6, -8, x + 18, -8, x + 25, -22)
    ctx.line_to(100, -28); ctx.line_to(-100, -28); ctx.close_path()
    D.fill_stroke(ctx, FROST, lw=4)
    D.rrect(ctx, -70, -88, 140, 64, 12); D.fill_stroke(ctx, (1.0, 0.92, 0.80), lw=5)
    ctx.move_to(-70, -82)
    for i in range(7):
        x = -70 + i * 23
        ctx.curve_to(x + 5, -70, x + 16, -70, x + 23, -82)
    ctx.line_to(70, -88); ctx.line_to(-70, -88); ctx.close_path()
    D.fill_stroke(ctx, FROST, lw=4)
    ctx.arc(0, -94, 13, 0, 2 * math.pi); D.fill_stroke(ctx, CHERRY, lw=3)
    ctx.restore()


def _slice(ctx, cx, cy, s, rot=0.0, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-42, 34); ctx.line_to(42, 34); ctx.line_to(0, -54); ctx.close_path()
    ctx.set_source_rgba(*SPONGE, a); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, 0.9 * a); ctx.set_line_width(4); ctx.stroke()
    for yy, col in ((18, FROST), (-2, (1.0, 0.92, 0.80))):
        w = 36 * (1 - (34 - yy) / 120)
        ctx.move_to(-w, yy); ctx.line_to(w, yy)
        ctx.set_source_rgba(*col, a); ctx.set_line_width(9); ctx.stroke()
    ctx.arc(0, -46, 7, 0, 2 * math.pi); ctx.set_source_rgba(*CHERRY, a); ctx.fill()
    ctx.restore()


def _check(ctx, cx, cy, s, col):
    ctx.move_to(cx - 18 * s, cy)
    ctx.line_to(cx - 4 * s, cy + 16 * s)
    ctx.line_to(cx + 22 * s, cy - 20 * s)
    ctx.set_source_rgb(*col)
    ctx.set_line_width(10 * s)
    ctx.set_line_cap(1)
    ctx.set_line_join(1)
    ctx.stroke()


def _fork(ctx, cx, cy, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    ctx.set_source_rgb(0.80, 0.82, 0.88); ctx.set_line_width(9); ctx.set_line_cap(1)
    ctx.move_to(0, 0); ctx.line_to(0, 70); ctx.stroke()
    for tx in (-12, -4, 4, 12):
        ctx.move_to(tx, -34); ctx.line_to(tx, -2)
        ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(-13, -2); ctx.line_to(13, -2); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgb(*INK); ctx.set_line_width(2)
    ctx.move_to(0, 4); ctx.line_to(0, 68); ctx.stroke()
    ctx.restore()


def _floating_slices(ctx, t, k):
    if k <= 0:
        return
    for bx, ph in ((150, 0.0), (930, 0.45), (250, 0.8), (840, 0.2)):
        cyc = (t * 0.14 + ph) % 1.0
        y = 180 + cyc * (GROUND_Y - 520)
        x = bx + 40 * math.sin(t * 0.7 + ph * 6)
        a = k * (1.0 if cyc < 0.85 else 1 - prog(cyc, 0.85, 1.0))
        _slice(ctx, x, y, 0.8, math.sin(t + ph * 5) * 0.5, a)


def _bakery_back(ctx, t, dim=0.0):
    """Polka-dot wallpaper + a bunting garland — fills the top and sets the bakery."""
    for r in range(8):
        for c in range(8):
            x = 40 + c * 150 + (75 if r % 2 else 0)
            y = 180 + r * 150
            if y > GROUND_Y - 40:
                continue
            ctx.arc(x, y, 9, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.10 * (1 - dim))
            ctx.fill()
    cols = [(1.0, 0.42, 0.42), (1.0, 0.78, 0.25), (0.30, 0.80, 0.70), (0.55, 0.45, 0.85)]
    y0 = 118
    ctx.move_to(-10, y0)
    for x in range(0, W + 60, 60):
        ctx.line_to(x, y0 + 26 * math.sin(x / 120))
    ctx.set_source_rgba(*INK, 0.45 * (1 - dim))
    ctx.set_line_width(3)
    ctx.stroke()
    for i, x in enumerate(range(24, W, 78)):
        yy = y0 + 26 * math.sin(x / 120)
        ctx.move_to(x - 22, yy); ctx.line_to(x + 22, yy); ctx.line_to(x, yy + 46); ctx.close_path()
        ctx.set_source_rgba(*cols[i % 4], 0.9 * (1 - dim))
        ctx.fill_preserve()
        ctx.set_source_rgba(*INK, 0.5 * (1 - dim))
        ctx.set_line_width(2)
        ctx.stroke()


def _confetti(ctx, t, k):
    if k <= 0:
        return
    cols = [(1.0, 0.42, 0.42), (1.0, 0.78, 0.25), (0.30, 0.80, 0.70), (0.55, 0.45, 0.85), (0.98, 0.55, 0.75)]
    for i in range(40):
        ph = (t * 0.5 + i * 0.1) % 1.0
        x = (i * 97 + 30 * math.sin(i + t)) % W
        y = -20 + ph * (H + 40)
        ctx.save(); ctx.translate(x, y); ctx.rotate(i + t * 3)
        ctx.rectangle(-7, -4, 14, 8); ctx.set_source_rgba(*cols[i % 5], 0.85 * k); ctx.fill()
        ctx.restore()


def paint_back(ctx, t, act, P):
    D.vgrad(ctx, P["top"], P["bot"], 0, H)
    _bakery_back(ctx, t, dim=0.45 if act == "explain" else 0.0)
    E.ground(ctx, P["floor"])
    if act == "gag":
        g0 = E._TL.act_start("gag") or 0.0
        _floating_slices(ctx, t, prog(t, g0 + 0.3, g0 + 1.2))
        bob = 8 * math.sin(t * 1.6)
        _cake(ctx, W / 2, 770 + bob, 1.3)          # hero cake Bruno is after
    elif act == "hook":
        _confetti(ctx, t, P["party"])
        _cake(ctx, W / 2, 740 + 8 * math.sin(t * 1.6), 1.0)
    elif act == "explain":
        h0 = E._TL.act_start("explain") or t
        a = ease_out_back(prog(t, h0 - 0.1, h0 + 0.9))
        E.signboard(ctx, W / 2, 740, [("SO EASY!", 84, (0.20, 0.62, 0.30)),
                                      ("GRADE:  A+", 60, INK)], a=a, w=560, bg=(1.0, 0.99, 0.94))
        if a > 0.6:
            ctx.save(); ctx.translate(W / 2 + 196, 772); ctx.scale(a, a)
            ctx.arc(0, 0, 40, 0, 2 * math.pi); D.fill_stroke(ctx, (0.84, 0.96, 0.82), lw=4)
            _check(ctx, 0, 2, 1.5, (0.18, 0.64, 0.28)); ctx.restore()
    else:  # payoff
        _confetti(ctx, t, 0.7 * P["party"])


def stage_duo(ctx, t, act, beat):
    bounce = -abs(math.sin((t / beat) % 1.0 * math.pi))
    if act == "gag":
        E.bruno(ctx, t, "excited", "up", (0.15, -0.6), dx=-10)
        _fork(ctx, BRUNO_X - 150, GROUND_Y - 560, 1.05, -0.25)   # raised in a paw, in front
        E.kiki(ctx, t, "happy", "chin", (-0.4, -0.2))
    elif act == "hook":
        sway = 14 * math.sin(t * 2.0)
        E.bruno(ctx, t, "excited", "up", (0, 0), dy=bounce * 16, dx=-sway)
        E.kiki(ctx, t, "excited", "wave", (0, 0), dy=bounce * 16, dx=sway)
    elif act == "explain":
        E.bruno(ctx, t, "happy", "chin", (0.3, -0.1), scale=0.92, dx=-150, dy=12)
        E.kiki(ctx, t, "wise", "point", (0.4, -0.1), scale=0.92, dx=150, dy=12)
    else:  # payoff
        sway = 9 * math.sin(t * 1.3)
        E.bruno(ctx, t, "happy", "present", (0.3, 0.1), dy=bounce * 10, dx=-sway)
        E.kiki(ctx, t, "happy", "up", (0, 0), dy=bounce * 12, dx=sway)
        _slice(ctx, BRUNO_X - 118, GROUND_Y - 250 + bounce * 10, 0.85, 0.15)  # in front, visible
