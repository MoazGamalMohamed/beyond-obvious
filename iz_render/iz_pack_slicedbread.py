"""IZ-114 'the best thing since sliced bread' - gag: Bruno throws a party for a sliced loaf on a pedestal:
crown, trophy, confetti, fireworks. Explain: something really great and new (a NEW sticker, 10/10 stars).
Payoff: toast pops, the duo plays the new game."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q
import iz_pack_props3 as R
import iz_pack_props4 as F

PALETTE = {
    "gag":     dict(top=(0.42, 0.26, 0.60), bot=(0.70, 0.50, 0.84), floor=(0.52, 0.36, 0.56), glow=0.0),
    "hook":    dict(top=(0.98, 0.72, 0.26), bot=(1.00, 0.88, 0.56), floor=(0.70, 0.48, 0.20), glow=1.0),
    "explain": dict(top=(0.84, 0.94, 0.98), bot=(0.95, 0.99, 1.00), floor=(0.56, 0.66, 0.76), glow=0.4),
    "payoff":  dict(top=(0.98, 0.80, 0.58), bot=(1.00, 0.93, 0.80), floor=(0.62, 0.48, 0.36), glow=0.9),
}


def toast(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-50, 50); ctx.line_to(-50, -20); ctx.curve_to(-60, -70, 60, -70, 50, -20); ctx.line_to(50, 50); ctx.close_path()
    D.fill_stroke(ctx, (0.88, 0.62, 0.32), lw=5)
    ctx.move_to(-38, 40); ctx.line_to(-38, -16); ctx.curve_to(-46, -54, 46, -54, 38, -16); ctx.line_to(38, 40); ctx.close_path()
    ctx.set_source_rgb(0.98, 0.86, 0.60); ctx.fill()
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act == "gag")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        Q.bunting(ctx, 300, t)
        F.firework(ctx, 220, 560, 140, t, (1.0, 0.84, 0.30)); F.firework(ctx, 880, 520, 120, t + 0.4, (0.96, 0.40, 0.56))
        F.confetti(ctx, t)
        px = 590
        ctx.move_to(px - 110, GROUND_Y); ctx.line_to(px - 80, GROUND_Y - 170); ctx.line_to(px + 80, GROUND_Y - 170); ctx.line_to(px + 110, GROUND_Y)
        ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.84, 0.30), lw=6)                           # gold pedestal
        D.rrect(ctx, px - 150, GROUND_Y - 215, 300, 55, 26); D.fill_stroke(ctx, (0.86, 0.24, 0.32), lw=6)   # red velvet cushion
        F.loaf(ctx, px + 10, GROUND_Y - 205, 0.95)
        F.crown(ctx, px + 2, GROUND_Y - 380, 0.75)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: toast(ctx, x, y, 1.1, 0.4 * math.sin(t * 4 + i)), amp=170)
    elif act == "explain":
        C.sign(ctx, t, "SUPER GREAT AND NEW", (0.30, 0.56, 0.80))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            D.rrect(ctx, -200, -130, 400, 260, 40); D.fill_stroke(ctx, (0.36, 0.40, 0.52), lw=7)    # a new game console
            D.rrect(ctx, -150, -90, 300, 150, 20); D.fill_stroke(ctx, (0.60, 0.86, 0.98), lw=5)
            Q.sparkle(ctx, -60, -20, 30); Q.sparkle(ctx, 60, 10, 22)
            ctx.save(); ctx.translate(170, -150); ctx.rotate(0.2)
            C.burst(ctx, 0, 0, 80, "NEW!", 40, fill=(1.0, 0.86, 0.30)); ctx.restore()
            for k in range(5):
                stx = -160 + 80 * k
                ctx.save(); ctx.translate(stx, 200); ctx.scale(0.45, 0.45)
                F.star_face(ctx, 0, 0, 60, mood="happy"); ctx.restore()
            ctx.restore()
    else:
        for k in range(4):
            ph = (t * 0.6 + k / 4) % 1.0
            toast(ctx, 120 + (k % 2) * 840, 1150 - 260 * math.sin(math.pi * ph), 0.8, 2 * ph)
        F.confetti(ctx, t, y0=860, y1=1300, n=14)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        bow = 0.22 + 0.1 * math.sin(t * 3)
        bx, by = C.bruno_at(t, 0, 0, dx=-170)
        C.tilted(ctx, bow, bx, by, lambda: E.bruno(ctx, t, "excited", "both_up", (0.8, -0.4), dx=-170))
        E.kiki(ctx, t, "shock", "both_up", (-0.6, -0.4), dx=210, dy=0, scale=0.8)    # a stunned party guest
        R.burst(ctx, 330, 660, "HOORAY!", 40)
    else:
        C.rest(ctx, t, act, beat)
