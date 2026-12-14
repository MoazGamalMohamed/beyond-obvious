"""IZ-102 'throw in the towel' - gag: at a kangaroo boxing match Bruno throws a towel into the ring to help,
then ten more, then a hundred, until the kangaroo is buried. Explain: give up, quit (a waved towel, QUIT
crossed out by KEEP GOING). Payoff: the kangaroo climbs out of the pile, thumbs up."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props3 as R

PALETTE = {
    "gag":     dict(top=(0.20, 0.22, 0.34), bot=(0.40, 0.40, 0.56), floor=(0.36, 0.56, 0.86), glow=0.0),
    "hook":    dict(top=(0.92, 0.48, 0.20), bot=(0.99, 0.74, 0.42), floor=(0.62, 0.32, 0.18), glow=1.0),
    "explain": dict(top=(0.84, 0.92, 0.84), bot=(0.95, 0.99, 0.94), floor=(0.56, 0.70, 0.54), glow=0.4),
    "payoff":  dict(top=(0.98, 0.80, 0.52), bot=(1.00, 0.93, 0.76), floor=(0.36, 0.56, 0.86), glow=0.9),
}
STRIPES = ((0.36, 0.62, 0.94), (0.92, 0.28, 0.30), (0.40, 0.78, 0.42), (1.0, 0.80, 0.26))


def towel_pile(ctx, x, y, n, t=0.0):
    for k in range(n):
        row = k // 5; col = k % 5
        R.towel(ctx, x - 160 + 80 * col + 30 * (row % 2), y - 30 - 46 * row, 0.9, 0.3 * math.sin(k * 1.7),
                stripe=STRIPES[k % 4])


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for k in range(5):   # spotlights
            ctx.move_to(200 + 170 * k, 0); ctx.line_to(80 + 230 * k, GROUND_Y); ctx.line_to(200 + 230 * k, GROUND_Y); ctx.close_path()
            ctx.set_source_rgba(1, 1, 0.9, 0.05); ctx.fill()
        R.ring_ropes(ctx, GROUND_Y, t=t)
    elif act == "hook":
        for i in range(6):
            ph = ((t / beat) * 0.5 + i / 6) % 1.0
            R.towel(ctx, -60 + (W + 120) * ph, 900 - 260 * math.sin(math.pi * ph), 1.1, 6 * ph, stripe=STRIPES[i % 4])
    elif act == "explain":
        C.sign(ctx, t, "GIVE UP = QUIT", (0.30, 0.56, 0.36))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 1.2) / 0.5))
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            ctx.move_to(-260, 200); ctx.line_to(-200, -160); ctx.set_source_rgb(0.62, 0.42, 0.26); ctx.set_line_width(16); ctx.stroke()
            wave = 0.25 * math.sin(t * 6)
            ctx.save(); ctx.translate(-150, -120); ctx.rotate(wave)
            R.towel(ctx, 0, 0, 1.4, 0.0, stripe=(0.36, 0.62, 0.94)); ctx.restore()
            D.label(ctx, "QUIT", 150, -80, 64, INK, WHITE)
            if u > 0:
                P.cross(ctx, 150, -80, 1.4 * u)
                ctx.save(); ctx.translate(150, 90); ctx.scale(u, u); ctx.rotate(-0.06)
                D.label(ctx, "KEEP GOING!", 0, 0, 56, WHITE, (0.30, 0.56, 0.36)); ctx.restore()
            ctx.restore()
    else:
        towel_pile(ctx, 140, GROUND_Y + 40, 8)
        R.kangaroo(ctx, 960, GROUND_Y + 30, 0.62, t, gloves=True)
        P.tick(ctx, 960, 900, 1.0)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        towel_pile(ctx, 820, GROUND_Y, 15)
        R.kangaroo(ctx, 860, GROUND_Y - 120, 0.6, t, gloves=True, mood="shock")
        towel_pile(ctx, 820, GROUND_Y + 40, 10)
        E.bruno(ctx, t, "excited", "wave", (0.8, -0.4), dx=-120)
        px, py = C.bruno_paw(t, "wave", side=1, dx=-120)
        for k in range(4):
            ph = (t * 0.9 + k / 4) % 1.0
            R.towel(ctx, px + (820 - px) * ph, py - 300 * math.sin(math.pi * ph) + 200 * ph, 0.9, 5 * ph,
                    stripe=STRIPES[k % 4])
        E.kiki(ctx, t, "shock", "both_up", (0.6, -0.3), dx=-560, dy=10, scale=0.6)
        R.burst(ctx, 820, 640, "DING DING!", 32)
    else:
        C.rest(ctx, t, act, beat)
