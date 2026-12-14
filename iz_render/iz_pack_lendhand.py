"""IZ-077 'lend a hand' - gag: on moving day Kiki asks Bruno to lend a hand, so he holds out a giant foam hand on a
stick with a LOAN tag (bring it back by two). Explain: help when a friend needs you (carry a box together).
Payoff: boxes stacked, high five."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.84, 0.92, 0.98), bot=(0.96, 0.98, 1.00), floor=(0.70, 0.60, 0.50), glow=0.0),
    "hook":    dict(top=(0.98, 0.56, 0.46), bot=(1.00, 0.80, 0.62), floor=(0.62, 0.36, 0.32), glow=1.0),
    "explain": dict(top=(0.56, 0.84, 0.66), bot=(0.82, 0.96, 0.86), floor=(0.40, 0.60, 0.46), glow=0.4),
    "payoff":  dict(top=(0.98, 0.84, 0.46), bot=(1.00, 0.95, 0.72), floor=(0.66, 0.56, 0.36), glow=0.9),
}
SKIN = (0.98, 0.80, 0.62)


def clap(ctx, x, y, k, s=1.0):
    for sx in (-1, 1):
        ctx.save(); ctx.translate(x + sx * (14 + 50 * k), y); ctx.scale(-sx * s, s); ctx.rotate(0.15)
        D.rrect(ctx, -40, -60, 80, 110, 34); D.fill_stroke(ctx, SKIN, lw=6)
        D.rrect(ctx, -54, -30, 28, 60, 14); D.fill_stroke(ctx, SKIN, lw=5)
        ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act in ("gag", "payoff"))
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 130, 520, 220, 220)
        for k, (bx, by, w, h) in enumerate(((990, GROUND_Y, 200, 190), (995, GROUND_Y - 190, 170, 160), (1000, GROUND_Y - 350, 140, 130))):
            Q.box(ctx, bx, by, w, h)
        D.label(ctx, "MOVING DAY", 900, 640, 40, INK, (1.0, 0.95, 0.70))
    elif act == "hook":
        for i in range(4):
            k = abs(math.cos((t / beat) * math.pi + i * 0.3))
            clap(ctx, 180 + i * 240, 830, k, 0.9)
    elif act == "explain":
        C.sign(ctx, t, "HELP SOMEONE", (0.20, 0.56, 0.36))
        a = C.pop(t)
        if a > 0.05:
            lift = 30 * abs(math.sin(t * 2))
            ctx.save(); ctx.translate(540, 860 - lift); ctx.scale(a, a)
            Q.box(ctx, 0, 0, 300, 220)
            for sx in (-1, 1):
                ctx.save(); ctx.translate(sx * 160, -80); ctx.scale(sx, 1)
                D.rrect(ctx, -10, -40, 60, 80, 26); D.fill_stroke(ctx, SKIN, lw=6); ctx.restore()
            C.heart(ctx, 0, -280, 1.6)
            P.arrow(ctx, 260, 60, 260, -160, col=(0.20, 0.56, 0.36))
            ctx.restore()
    else:
        for k, (bx, by) in enumerate(((150, 1120), (930, 1120), (150, 960), (930, 960))):
            Q.box(ctx, bx, by, 200, 160)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.kiki(ctx, t, "panic", "both_up", (-0.6, -0.4), dx=90, scale=0.86)
        kx, ky = C.kiki_at(t, 0, -305, dx=90, s=0.86)
        wob = 0.06 * math.sin(t * 5)
        ctx.save(); ctx.translate(kx, ky); ctx.rotate(wob); Q.box(ctx, 0, 0, 220, 160); ctx.restore()
        E.bruno(ctx, t, "happy", "present", (0.8, -0.2), dx=-120)
        px, py = C.bruno_paw(t, "present", 1, dx=-120)
        Q.foam_hand(ctx, px, py + 30, 0.9, 0.25 + 0.05 * math.sin(t * 3))
        Q.tag(ctx, px + 150, py - 330, "LOAN", 40, rot=0.15)
        C.burst(ctx, 220, 700, 96, "HERE!", 44)
    else:
        C.rest(ctx, t, act, beat)
