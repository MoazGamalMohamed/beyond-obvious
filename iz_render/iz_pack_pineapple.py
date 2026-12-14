"""IZ-079 word origin 'pineapple' - gag: Bruno shakes a pine tree for pineapples; a pine cone drops, he bites it,
CRUNCH, ouch, while Kiki holds up a real pineapple. Explain: from the 1300s pineapple meant a pine cone; the fruit
(1600s) looked like one, so the name moved. Payoff: pineapple and pine cone side by side."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.70, 0.88, 0.84), bot=(0.90, 0.97, 0.92), floor=(0.44, 0.60, 0.34), glow=0.0),
    "hook":    dict(top=(1.00, 0.80, 0.30), bot=(1.00, 0.92, 0.56), floor=(0.62, 0.56, 0.24), glow=1.0),
    "explain": dict(top=(0.46, 0.66, 0.50), bot=(0.74, 0.88, 0.70), floor=(0.34, 0.48, 0.32), glow=0.4),
    "payoff":  dict(top=(0.98, 0.70, 0.46), bot=(1.00, 0.90, 0.66), floor=(0.52, 0.60, 0.34), glow=0.9),
}


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for x, s, c in ((80, 1.0, (0.24, 0.50, 0.34)), (1010, 1.1, (0.22, 0.46, 0.30)), (300, 0.7, (0.30, 0.56, 0.38)),
                        (840, 0.75, (0.30, 0.56, 0.38))):
            Q.pine(ctx, x, GROUND_Y - 220 * (1 - s), s * 1.3, c)
        sh = 10 * math.sin(t * 20)
        Q.pine(ctx, 560 + sh, GROUND_Y, 1.9, (0.20, 0.48, 0.30))
        for k, (cx, cy) in enumerate(((470, 820), (650, 760), (560, 620), (500, 1000))):
            Q.pine_cone(ctx, cx + sh, cy, 0.6, 0.3 * math.sin(t * 6 + k))
    elif act == "hook":
        for i in range(5):
            b = abs(math.sin((t / beat) * math.pi + i * 0.6))
            Q.pineapple(ctx, 140 + i * 200, 860 - 200 * b, 0.9, 0.2 * math.sin(t * 3 + i))
    elif act == "explain":
        C.sign(ctx, t, "FIRST IT MEANT A PINE CONE", (0.20, 0.46, 0.28), w=740)
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            Q.pine_cone(ctx, -220, 0, 1.6, 0.0)
            D.label(ctx, "1300s", -220, -170, 40, WHITE, (0.20, 0.46, 0.28))
            P.arrow(ctx, -90, 0, 90, 0, col=(0.20, 0.46, 0.28), lw=12)
            if t - h0 > 1.0:
                Q.pineapple(ctx, 220, 20, 1.3, 0.0)
                D.label(ctx, "1600s", 220, -190, 40, WHITE, (0.86, 0.56, 0.12))
            D.text(ctx, "PINEAPPLE", 0, 190, 56, INK, WHITE, sw=8)
            ctx.restore()
    else:
        a = C.pop(t, "payoff")
        if a > 0.05:
            Q.pine_cone(ctx, 140, 1150, 1.1 * a, 0.2 * math.sin(t * 3))
            Q.pineapple(ctx, 940, 1150, 1.0 * a, -0.2 * math.sin(t * 3))
        for i in range(10):
            ph = (t * 0.4 + i / 10) % 1.0
            C.heart(ctx, (i * 211) % W, 1000 - 400 * ph, 0.6, a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "shock", "chin", (0.6, 0.0), dx=-120)
        mx, my = C.bruno_at(t, 50, -320, dx=-120)
        Q.pine_cone(ctx, mx + 10, my + 10, 0.8, 1.2)
        for k in range(4):   # crumbs from the crunch
            ph = (t * 2 + k / 4) % 1.0
            ctx.arc(mx + 30 + 90 * ph * math.cos(k * 1.7), my + 40 * ph + 120 * ph * ph, 6, 0, 2 * math.pi)
            ctx.set_source_rgba(0.62, 0.40, 0.22, 1 - ph); ctx.fill()
        Q.plate(ctx, 160, GROUND_Y - 6, 220, col=(0.98, 0.90, 0.70))
        C.burst(ctx, 210, 700, 116, "CRUNCH!", 30)
        E.kiki(ctx, t, "sly", "up", (-0.8, -0.3), dx=230, scale=0.82)
        kx, ky = C.kiki_at(t, -60, -420, dx=230, s=0.82)
        Q.pineapple(ctx, kx, ky, 0.9, 0.15 * math.sin(t * 3))
    else:
        C.rest(ctx, t, act, beat)
