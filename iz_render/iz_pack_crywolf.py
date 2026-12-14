"""IZ-119 'cry wolf' - gag: on the hill with the sheep Bruno yells WOLF through a megaphone for fun; the sheep
run, but there is no wolf anywhere. Explain: a fake alarm, then nobody believes you (alarm bell crossed out,
ears turning away). Payoff: honest tick, calm sheep."""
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
    "gag":     dict(top=(0.66, 0.86, 0.98), bot=(0.90, 0.97, 1.00), floor=(0.46, 0.74, 0.38), glow=0.0),
    "hook":    dict(top=(0.36, 0.30, 0.60), bot=(0.62, 0.56, 0.84), floor=(0.28, 0.24, 0.46), glow=1.0),
    "explain": dict(top=(0.96, 0.90, 0.80), bot=(1.00, 0.97, 0.92), floor=(0.70, 0.62, 0.52), glow=0.4),
    "payoff":  dict(top=(0.98, 0.82, 0.60), bot=(1.00, 0.94, 0.82), floor=(0.50, 0.74, 0.40), glow=0.9),
}


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        ctx.move_to(0, GROUND_Y); ctx.curve_to(300, GROUND_Y - 260, 700, GROUND_Y - 240, W, GROUND_Y - 40); ctx.line_to(W, GROUND_Y)
        ctx.close_path(); D.fill_stroke(ctx, (0.54, 0.80, 0.44), lw=6)
        for k in range(4):                 # sheep running away
            ph = (t * 0.4 + k / 4) % 1.0
            F.sheep(ctx, 560 + 520 * ph, GROUND_Y - 120 + 40 * k % 80 - 30 * abs(math.sin(t * 10 + k)), 0.6, t, flip=-1)
        R.qmark(ctx, 900, 700, 110, col=(0.86, 0.30, 0.30))
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: F.sheep(ctx, x, y + 60, 0.7, t, flip=1 if i % 2 else -1))
    elif act == "explain":
        C.sign(ctx, t, "FAKE ALARM", (0.86, 0.30, 0.30))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 1.0) / 0.5))
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            Q.bell(ctx, -210, -190, 1.0, swing=0.3 * math.sin(t * 10))
            D.label(ctx, "WOLF!", -210, 80, 48, WHITE, (0.86, 0.30, 0.30))
            P.arrow(ctx, -60, 0, 60, 0)
            for k, sx in enumerate((150, 280)):
                ctx.save(); ctx.translate(sx, 0)
                ctx.arc(0, 0, 54, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.84, 0.70), lw=6)
                ctx.move_to(-20, 10); ctx.line_to(20, 10); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                ctx.restore()
            if u > 0:
                D.label(ctx, "NOBODY BELIEVES", 215, 130, 36, WHITE, INK)
            ctx.restore()
    else:
        F.sheep(ctx, 120, GROUND_Y, 0.7, t); F.sheep(ctx, 960, GROUND_Y, 0.7, t, flip=-1)
        P.tick(ctx, 540, 980, 1.0)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "excited", "present", (0.8, -0.3), dx=-80)
        mx, my = C.bruno_at(t, 40, -190, dx=-80)
        R.megaphone(ctx, mx, my, 0.9, rot=-0.2)
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1.0
            ctx.arc(mx + 150, my - 30, 60 + 120 * ph, -0.6, 0.4); ctx.set_source_rgba(*INK, 1 - ph); ctx.set_line_width(7); ctx.stroke()
        E.kiki(ctx, t, "sly", "chin", (-0.6, 0.0), dx=-575, scale=0.62)
        R.burst(ctx, 640, 640, "NO WOLF?", 34)
    else:
        C.rest(ctx, t, act, beat)
