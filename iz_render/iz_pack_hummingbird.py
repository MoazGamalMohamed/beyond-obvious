"""IZ-106 'hummingbirds fly backwards' (animal fact) - gag: a hummingbird zips backwards from a flower; Bruno
flaps his floppy ears to copy it and tumbles backwards into a bush. Explain: hummingbirds hover and fly
backwards and sideways (Smithsonian NMNH; UC Davis). Payoff: hummingbirds at flowers."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q
import iz_pack_props3 as R

PALETTE = {
    "gag":     dict(top=(0.62, 0.86, 0.98), bot=(0.88, 0.97, 1.00), floor=(0.52, 0.78, 0.42), glow=0.0),
    "hook":    dict(top=(0.16, 0.62, 0.52), bot=(0.44, 0.84, 0.70), floor=(0.14, 0.44, 0.38), glow=1.0),
    "explain": dict(top=(0.96, 0.88, 0.96), bot=(1.00, 0.96, 1.00), floor=(0.70, 0.58, 0.70), glow=0.4),
    "payoff":  dict(top=(0.98, 0.80, 0.60), bot=(1.00, 0.93, 0.80), floor=(0.54, 0.76, 0.42), glow=0.9),
}


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        R.bush(ctx, 260, GROUND_Y + 10, 1.25)
        for x, c in ((620, (0.98, 0.45, 0.55)), (720, (1.0, 0.70, 0.30)), (980, (0.70, 0.50, 0.96))):
            C.flower(ctx, x, GROUND_Y, 1.1, col=c, sway=0.1 * math.sin(t * 2 + x))
        C.sun(ctx, t, 900, 380, 70, rays=10)
    elif act == "hook":
        for i in range(4):
            ph = ((t / beat) * 0.25 + i / 4) % 1.0
            y = 860 - 80 * abs(math.sin((t / beat) * math.pi + i))
            R.hummingbird(ctx, W + 100 - (W + 200) * ph, y + 40 * (i % 2), 0.9, t + i, flip=1)
            P.arrow(ctx, W + 100 - (W + 200) * ph + 60, y + 40 * (i % 2) + 70, W + 100 - (W + 200) * ph - 40, y + 40 * (i % 2) + 70,
                    col=WHITE, lw=8, head=20, a=0.8)
    elif act == "explain":
        C.sign(ctx, t, "BACK, SIDE, HOVER", (0.70, 0.30, 0.66))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            R.hummingbird(ctx, 60, 0, 1.6, t)
            col = (0.70, 0.30, 0.66)
            P.arrow(ctx, -110, 40, -320, 40, col=col, lw=14, head=34)
            D.label(ctx, "BACK", -240, 120, 40, WHITE, col)
            P.arrow(ctx, -230, -110, -330, -170, col=col, lw=14, head=34)  # sideways: in and out of the picture
            P.arrow(ctx, -230, -110, -130, -50, col=col, lw=14, head=34)
            D.label(ctx, "SIDE", -250, -220, 40, WHITE, col)
            ctx.arc(80, -170, 40 + 6 * math.sin(t * 6), 0, 2 * math.pi); ctx.set_source_rgba(*col, 0.5); ctx.set_line_width(8); ctx.stroke()
            D.label(ctx, "HOVER", 250, -170, 40, WHITE, col)
            ctx.restore()
    else:
        for x, c in ((80, (0.98, 0.45, 0.55)), (180, (1.0, 0.70, 0.30)), (900, (0.70, 0.50, 0.96)), (1010, (0.98, 0.45, 0.55))):
            C.flower(ctx, x, GROUND_Y, 1.0, col=c, sway=0.1 * math.sin(t * 2 + x))
        R.hummingbird(ctx, 250, 1020 + 10 * math.sin(t * 3), 0.7, t, flip=-1)
        R.hummingbird(ctx, 830, 1000 + 10 * math.sin(t * 3 + 1), 0.7, t + 1, flip=1)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        hx = 800 - 220 * ((t * 0.5) % 1.0)
        R.hummingbird(ctx, hx, 900, 1.0, t, flip=1)
        P.arrow(ctx, hx + 40, 990, hx - 100, 990, col=(0.86, 0.30, 0.36), lw=10, head=26)

        def b():
            E.bruno(ctx, t, "shock", "both_up", (0.6, -0.5), dx=-10)
        bx, by = C.bruno_at(t, 0, 0, dx=-10)
        C.tilted(ctx, -0.42 - 0.05 * math.sin(t * 9), bx - 60, by, b)     # tipping backwards into the bush
        for k in range(5):
            ph = (t * 0.7 + k / 5) % 1.0
            R.leaf(ctx, 220 + 60 * k, 980 - 120 * ph, 0.9, t * 3 + k)
        E.kiki(ctx, t, "shock", "both_up", (-0.6, -0.2), dx=200, scale=0.8)
        R.burst(ctx, 300, 760, "BONK!", 44)
    else:
        C.rest(ctx, t, act, beat)
