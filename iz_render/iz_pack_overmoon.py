"""IZ-039 'over the moon' - gag: Bruno bounces off a trampoline and sails right over the moon."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.08, 0.10, 0.30), bot=(0.22, 0.20, 0.50), floor=(0.20, 0.34, 0.30), glow=0.0),
    "hook":    dict(top=(0.20, 0.14, 0.44), bot=(0.44, 0.26, 0.60), floor=(0.24, 0.30, 0.36), glow=1.0),
    "explain": dict(top=(0.98, 0.92, 0.70), bot=(0.98, 0.82, 0.58), floor=(0.60, 0.52, 0.38), glow=0.4),
    "payoff":  dict(top=(0.10, 0.12, 0.36), bot=(0.30, 0.24, 0.56), floor=(0.24, 0.40, 0.32), glow=0.9),
}
MOON = (1.0, 0.93, 0.62)


def moon(ctx, x, y, r, t, smile=False, bg=(0.10, 0.12, 0.34)):
    ctx.arc(x, y, r * 1.35, 0, 2 * math.pi); ctx.set_source_rgba(*MOON, 0.12); ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi); D.fill_stroke(ctx, MOON, lw=7)
    for dx, dy, rr in ((-0.35, -0.2, 0.16), (0.25, 0.3, 0.12), (0.3, -0.35, 0.09)):
        ctx.arc(x + dx * r, y + dy * r, rr * r, 0, 2 * math.pi); ctx.set_source_rgba(0.85, 0.76, 0.46, 0.8); ctx.fill()
    if smile:
        ctx.arc(x - 0.3 * r, y - 0.15 * r, 0.07 * r, 0, 2 * math.pi); ctx.arc(x + 0.3 * r, y - 0.15 * r, 0.07 * r, 0, 2 * math.pi)
        ctx.set_source_rgb(*INK); ctx.fill()
        ctx.arc(x, y + 0.05 * r, 0.4 * r, 0.2, math.pi - 0.2); ctx.set_line_width(8); ctx.stroke()


def trampoline(ctx, x, y, sag):
    for dx in (-170, 170):
        ctx.move_to(x + dx, y); ctx.line_to(x + dx * 0.8, GROUND_Y); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(x - 190, y); ctx.curve_to(x - 60, y + 40 * sag, x + 60, y + 40 * sag, x + 190, y)
    ctx.set_source_rgb(0.22, 0.24, 0.30); ctx.set_line_width(18); ctx.stroke()
    D.rrect(ctx, x - 200, y - 12, 400, 24, 12); ctx.set_source_rgb(0.30, 0.66, 0.96); ctx.fill()


def meter(ctx, t, a):
    ctx.save(); ctx.translate(W / 2, 800); ctx.scale(a, a)
    D.rrect(ctx, -90, -260, 180, 520, 40); D.fill_stroke(ctx, WHITE, lw=7)
    lvl = min(1.0, 0.25 + 0.5 * ((t * 0.4) % 1.6))
    D.rrect(ctx, -60, 230 - 460 * lvl, 120, 460 * lvl, 30); ctx.set_source_rgb(1.0, 0.70, 0.30); ctx.fill()
    for k in range(4):
        ctx.move_to(-90, 140 - 110 * k); ctx.line_to(-50, 140 - 110 * k)
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.stars(ctx, t, None, n=30, y1=1150)
        moon(ctx, 560, 780, 150, t)
        trampoline(ctx, 330, GROUND_Y - 120, 0.4)
    elif act == "hook":
        C.stars(ctx, t, beat, n=40, y1=1200, seed=7)
        moon(ctx, 820, 380, 110, t)
    elif act == "explain":
        C.sign(ctx, t, "SO HAPPY", (0.90, 0.40, 0.20))
        if C.pop(t) > 0.05:
            meter(ctx, t, C.pop(t))
    else:
        C.stars(ctx, t, beat, n=30, y1=1100, seed=11)
        moon(ctx, 540, 520, 170, t, smile=True)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        g0 = E._TL.act_start("gag") or 0.0
        ph = ((t - g0 + 0.3) / 2.6) % 1.0           # one jump per 2.6 s; apex over the moon 1 s in (= cover frame)
        x = 300 + 520 * ph
        y = GROUND_Y - 150 - 540 * 4 * ph * (1 - ph)
        E.bruno(ctx, t, "excited", "both_up", (0.3, -0.6), dx=x - E.BRUNO_X, dy=y - GROUND_Y, scale=0.62)
        for k in range(4):
            ctx.arc(x - 30 - 40 * k, y - 60 + 30 * k * (1 - 2 * ph), 8 - k, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.6 - 0.12 * k); ctx.fill()
        E.kiki(ctx, t, "shock", "up", (0.4, -0.8), dx=200)
        C.burst(ctx, 880, 560, 90, "WHOA!", 38)
    else:
        C.rest(ctx, t, act, beat)
