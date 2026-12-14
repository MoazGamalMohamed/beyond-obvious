"""IZ-118 'koalas sleep about 20 hours a day' (animal fact) - gag: Bruno waits with a ball under a gum tree, but
the koala keeps snoozing from morning to night; Bruno yawns too. Explain: a 24-hour clock that is mostly SLEEP
(National Geographic; San Diego Zoo Wildlife Alliance). Payoff: koalas asleep, moon up."""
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
    "gag":     dict(top=(0.98, 0.76, 0.52), bot=(1.00, 0.92, 0.78), floor=(0.66, 0.62, 0.40), glow=0.0),
    "hook":    dict(top=(0.30, 0.36, 0.64), bot=(0.56, 0.62, 0.86), floor=(0.26, 0.28, 0.50), glow=1.0),
    "explain": dict(top=(0.86, 0.92, 0.86), bot=(0.95, 0.98, 0.95), floor=(0.58, 0.66, 0.56), glow=0.4),
    "payoff":  dict(top=(0.24, 0.26, 0.50), bot=(0.46, 0.46, 0.72), floor=(0.40, 0.44, 0.40), glow=0.9),
}


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        ph = (t * 0.08) % 1.0                                   # sun crossing the sky: a whole day goes by
        C.sun(ctx, t, 120 + 840 * ph, 520 - 160 * math.sin(math.pi * ph), 60, rays=10)
        F.gum_tree(ctx, 760, GROUND_Y, 780, 1.0)
        F.koala(ctx, 840, 700, 0.85, t)
        C.zzz(ctx, t, 900, 560, size=64)
    elif act == "hook":
        for i in range(6):
            b = abs(math.sin((t / beat) * math.pi + i * 0.6))
            D.text(ctx, "Z", 100 + i * 176, 900 - 140 * b, 90 + 20 * b, WHITE, INK, sw=5)
    elif act == "explain":
        C.sign(ctx, t, "SLEEP OR REST ~20 H", (0.36, 0.56, 0.40))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 0.2) / 1.5))
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            r = 190
            ctx.arc(0, 0, r, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.86, 0.50), lw=7)
            ctx.move_to(0, 0); ctx.arc(0, 0, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (20 / 24) * u); ctx.close_path()
            ctx.set_source_rgb(0.40, 0.46, 0.78); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_line_width(7); ctx.stroke()
            D.text(ctx, "SLEEP", -30, 40, 48, WHITE)
            if u >= 1:
                D.text(ctx, "EAT", -90, -120, 32, INK)
            F.koala(ctx, 280, 60, 0.45, t)
            ctx.restore()
    else:
        ctx.arc(900, 950, 60, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.96, 0.80); ctx.fill()
        C.stars(ctx, t, n=14, y1=1000)
        F.koala(ctx, 120, 1120, 0.6, t); F.koala(ctx, 960, 1130, 0.55, t + 1)
        C.zzz(ctx, t, 160, 1000, size=50)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "sad", "present", (0.6, -0.8), dx=-60)
        px, py = C.bruno_paw(t, "present", side=1, dx=-60)
        Q.striped_ball(ctx, px + 40, py - 20, 44, spin=0.0)
        hx, hy = C.bruno_at(t, 0, -330, dx=-60)
        C.zzz(ctx, t + 0.5, hx + 70, hy, size=44)
        E.kiki(ctx, t, "sad", "chin", (-0.4, -0.6), dx=-570, scale=0.62)
        R.burst(ctx, 380, 620, "WAKE UP!?", 34)
    else:
        C.rest(ctx, t, act, beat)
