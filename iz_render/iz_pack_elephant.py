"""IZ-027 'the elephant in the room' - gag: a giant friendly elephant fills the living room; Bruno pretends not to see it."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.98, 0.92, 0.80), bot=(0.94, 0.84, 0.70), floor=(0.60, 0.44, 0.34), glow=0.0),
    "hook":    dict(top=(1.00, 0.88, 0.80), bot=(0.98, 0.78, 0.70), floor=(0.62, 0.44, 0.36), glow=1.0),
    "explain": dict(top=(0.90, 0.92, 0.98), bot=(0.80, 0.84, 0.96), floor=(0.56, 0.46, 0.44), glow=0.4),
    "payoff":  dict(top=(1.00, 0.94, 0.80), bot=(0.98, 0.86, 0.66), floor=(0.62, 0.46, 0.34), glow=0.9),
}
GREY = (0.66, 0.70, 0.78)


def elephant(ctx, t, x, y, s=1.0, sway=0.0, smile=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(sway); ctx.scale(s, s)
    for lx in (-180, -70, 70, 180):
        D.rrect(ctx, lx - 45, -150, 90, 150, 30); D.fill_stroke(ctx, GREY, lw=7)
    ctx.save(); ctx.scale(1.35, 1.0); ctx.arc(0, -300, 230, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, GREY, lw=8)
    ctx.save(); ctx.translate(-250, -430); ctx.scale(1.0, 1.25); ctx.arc(0, 0, 130, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, (0.74, 0.62, 0.70), lw=7)
    C.disc(ctx, -340, -420, 150, GREY, lw=8)
    ctx.move_to(-440, -360); ctx.curve_to(-520, -260, -500, -140, -440, -100 + 10 * math.sin(t * 2))
    ctx.set_source_rgb(*INK); ctx.set_line_width(64); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(-440, -360); ctx.curve_to(-520, -260, -500, -140, -440, -100 + 10 * math.sin(t * 2))
    ctx.set_source_rgb(*GREY); ctx.set_line_width(50); ctx.stroke()
    ctx.arc(-370, -450, 18, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(-376, -456, 6, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    if smile:
        ctx.move_to(-400, -360); ctx.curve_to(-370, -330, -330, -330, -300, -360); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def _frame(ctx, x, y):
    D.rrect(ctx, x - 90, y - 70, 180, 140, 10); D.fill_stroke(ctx, (0.96, 0.84, 0.50), lw=7)
    D.rrect(ctx, x - 66, y - 48, 132, 96, 6); D.fill_stroke(ctx, (0.62, 0.84, 0.70), lw=4)


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    beat = 60.0 / E._TL.bpm
    if act == "explain":
        C.sign(ctx, t, "THE OBVIOUS THING", (0.50, 0.46, 0.70), w=680)
        if C.pop(t) > 0.05:
            ctx.save(); ctx.translate(W / 2, 860); ctx.scale(C.pop(t), C.pop(t))
            elephant(ctx, t, 140, 0, 0.42); ctx.restore()
            D.text(ctx, "?", W / 2 - 220, 760, 120, (0.50, 0.46, 0.70), INK, sw=6)
        return
    _frame(ctx, 200, 520)
    sway = 0.03 * math.sin(t * 2 * math.pi / (2 * beat)) if act == "hook" else 0.01 * math.sin(t)
    elephant(ctx, t, 760, GROUND_Y - 20, 1.0, sway, smile=(act == "payoff"))


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        bump = max(0.0, math.sin(t * 3)) ** 8
        E.bruno(ctx, t, "happy", "rest", (-0.8, -0.4), dx=-60 - 30 * bump)
        if bump > 0.3:
            C.burst(ctx, BRUNO_X + 70, 1000, 56, "BUMP", 28)
        E.kiki(ctx, t, "shock", "point", (-0.6, -0.6), dx=270, scale=0.82)
    elif act == "payoff":
        C.rest(ctx, t, act, beat)
        for k in range(3):
            ph = (t * 0.6 + k / 3) % 1.0
            C.heart(ctx, 560 + 80 * k, 1000 - 200 * ph, 0.9, a=1 - ph)
    else:
        C.rest(ctx, t, act, beat)
