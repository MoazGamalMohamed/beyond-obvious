"""IZ-116 'in the same boat' - gag: Bruno rows a tiny blue rowboat; Kiki, a hippo, a lion and a kangaroo all
squeeze in until the water reaches the rim. Explain: we share the same trouble (two friends under one rain
cloud with one umbrella). Payoff: paper boats."""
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
    "gag":     dict(top=(0.64, 0.86, 0.98), bot=(0.88, 0.96, 1.00), floor=(0.40, 0.66, 0.40), glow=0.0),
    "hook":    dict(top=(0.18, 0.46, 0.76), bot=(0.44, 0.72, 0.94), floor=(0.16, 0.34, 0.58), glow=1.0),
    "explain": dict(top=(0.82, 0.86, 0.94), bot=(0.94, 0.96, 1.00), floor=(0.58, 0.62, 0.74), glow=0.4),
    "payoff":  dict(top=(0.98, 0.82, 0.60), bot=(1.00, 0.94, 0.82), floor=(0.40, 0.66, 0.86), glow=0.9),
}
WL = 1180


def paper_boat(ctx, x, y, s=1.0, col=WHITE):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-90, -20); ctx.line_to(90, -20); ctx.line_to(60, 20); ctx.line_to(-60, 20); ctx.close_path(); D.fill_stroke(ctx, col, lw=5)
    ctx.move_to(-40, -20); ctx.line_to(0, -100); ctx.line_to(40, -20); ctx.close_path(); D.fill_stroke(ctx, col, lw=5)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for x, s in ((120, 1.0), (980, 0.9)):
            ctx.save(); ctx.translate(x, WL - 60); ctx.scale(s, s)
            ctx.move_to(-140, 0); ctx.line_to(0, -260); ctx.line_to(140, 0); ctx.close_path(); D.fill_stroke(ctx, (0.56, 0.66, 0.60), lw=6)
            ctx.restore()
        F.water(ctx, t, WL)
    elif act == "hook":
        F.water(ctx, t, 1000, col=(0.26, 0.54, 0.84))
        F.bounce_row(ctx, t, beat, lambda x, y, i: paper_boat(ctx, x, y + 120, 0.9), amp=60)
    elif act == "explain":
        C.sign(ctx, t, "SAME TROUBLE", (0.30, 0.46, 0.80))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            P.storm(ctx, 0, -200, 1.6, t)
            P.umbrella(ctx, 0, -60, 1.6, col=(0.96, 0.36, 0.50))
            for sx, col in ((-70, (0.36, 0.62, 0.94)), (70, (0.98, 0.62, 0.30))):
                D.rrect(ctx, sx - 44, 60, 88, 130, 34); D.fill_stroke(ctx, col, lw=6)
                ctx.arc(sx, 30, 40, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.84, 0.70), lw=6)
            ctx.restore()
    else:
        F.water(ctx, t, 1120, col=(0.40, 0.66, 0.90))
        paper_boat(ctx, 120 + 20 * math.sin(t), 1150, 0.9); paper_boat(ctx, 960 + 20 * math.sin(t + 1), 1160, 0.9, (1.0, 0.92, 0.70))


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        rock = 0.06 * math.sin(t * 2.4)

        def crew():
            R.hippo(ctx, 690, WL - 60, 0.5, t, shades=False)
            R.lion_head(ctx, 820, WL - 170, 0.5)
            R.kangaroo(ctx, 270, WL - 50, 0.45, t, gloves=False, flip=-1)
            E.bruno(ctx, t, "panic", "both_up", (0.2, -0.3), dx=40, dy=WL - GROUND_Y - 40, scale=0.62)
            E.kiki(ctx, t, "shock", "both_up", (-0.2, -0.3), dx=-140, dy=WL - GROUND_Y - 60, scale=0.5)
            F.rowboat(ctx, 540, WL + 20, w=620)
        C.tilted(ctx, rock, 540, WL, crew)
        for k in range(3):
            C.drop(ctx, 260 + 260 * k, WL - 40 - 30 * abs(math.sin(t * 3 + k)), 1.0)
        R.burst(ctx, 540, 640, "SQUEEZE!", 38)
    else:
        C.rest(ctx, t, act, beat)
