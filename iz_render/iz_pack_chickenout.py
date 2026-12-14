"""IZ-113 'chicken out' - gag: Bruno at the top of the high diving board looks down and turns into a chicken:
feathers, a red comb and a beak, BAWK. Explain: too scared to do it (a jump arrow that turns back).
Payoff: a brave cannonball splash."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props3 as R
import iz_pack_props4 as F

PALETTE = {
    "gag":     dict(top=(0.52, 0.82, 0.98), bot=(0.84, 0.95, 1.00), floor=(0.86, 0.90, 0.94), glow=0.0),
    "hook":    dict(top=(0.98, 0.66, 0.22), bot=(1.00, 0.84, 0.50), floor=(0.70, 0.44, 0.18), glow=1.0),
    "explain": dict(top=(0.86, 0.92, 0.98), bot=(0.95, 0.98, 1.00), floor=(0.56, 0.64, 0.76), glow=0.4),
    "payoff":  dict(top=(0.56, 0.84, 0.98), bot=(0.86, 0.96, 1.00), floor=(0.86, 0.90, 0.94), glow=0.9),
}
TOP = 760


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        F.pool(ctx, 520, W + 20, GROUND_Y - 30, t)
        F.diving_board(ctx, 300, TOP, GROUND_Y, reach=300)
        for k in range(6):
            ph = (t * 0.5 + k / 6) % 1.0
            F.feather(ctx, 380 + 70 * k + 30 * math.sin(t * 2 + k), TOP - 80 + 500 * ph, 0.8, t * 2 + k, a=1 - ph)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: F.feather(ctx, x, y, 1.4, 0.5 * math.sin(t * 3 + i)))
    elif act == "explain":
        C.sign(ctx, t, "TOO SCARED", (0.86, 0.52, 0.16))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 840); ctx.scale(a, a)
            ctx.arc(-200, 0, 80, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.84, 0.70), lw=6)
            for ex in (-230, -170):
                ctx.arc(ex, -10, 16, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=4)
                ctx.arc(ex, -6, 7, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
            ctx.move_to(-230, 40); ctx.curve_to(-215, 30, -185, 50, -170, 40); ctx.set_line_width(5); ctx.stroke()
            for k in range(3):
                C.drop(ctx, -110 + 10 * k, -60 + 30 * k, 0.6)
            ctx.move_to(-80, -40); ctx.curve_to(40, -200, 220, -160, 250, -20)
            ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.set_dash([24, 18]); ctx.stroke(); ctx.set_dash([])
            P.cross(ctx, 250, 0, 1.0)
            P.arrow(ctx, 120, 60, -60, 60, col=(0.86, 0.52, 0.16), lw=14, head=34)
            ctx.restore()
    else:
        F.pool(ctx, -20, W + 20, GROUND_Y - 30, t)
        for k in range(9):
            ang = math.pi + k * math.pi / 8
            ph = (t * 1.2) % 1.0
            C.drop(ctx, 540 + 300 * math.cos(ang) * (0.5 + 0.5 * ph), 1040 + 120 * math.sin(ang) * (0.5 + 0.5 * ph), 1.3)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "panic", "both_up", (0.6, 0.6), dx=-10, dy=TOP - GROUND_Y - 16, scale=0.8)
        hx, hy = C.bruno_at(t, 0, -330, dx=-10, dy=TOP - GROUND_Y - 16, s=0.8)
        F.comb(ctx, hx, hy, 1.0)
        mx, my = C.bruno_at(t, 0, -200, dx=-10, dy=TOP - GROUND_Y - 16, s=0.8)
        F.beak(ctx, mx, my, 1.0, open_k=abs(math.sin(t * 8)))
        for k in range(6):
            a = k * math.pi / 3 + 0.3
            F.feather(ctx, mx + 120 * math.cos(a), my + 40 + 80 * math.sin(a), 0.7, a)
        E.kiki(ctx, t, "shock", "both_up", (-0.4, -0.8), dx=180, dy=60, scale=0.78)
        R.burst(ctx, 820, 560, "BAWK!", 46)
    else:
        C.rest(ctx, t, act, beat)
