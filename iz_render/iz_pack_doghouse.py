"""IZ-098 'in the doghouse' - gag: Bruno ate Kiki's birthday cake; told he's in the doghouse, he happily moves
into a tiny doghouse with a pillow and a snack bowl. Explain: someone is upset with you (a grumpy cloud) until
you say sorry. Payoff: a new cake, friends again."""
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
    "gag":     dict(top=(0.56, 0.80, 0.98), bot=(0.84, 0.94, 1.00), floor=(0.48, 0.74, 0.40), glow=0.0),
    "hook":    dict(top=(0.90, 0.34, 0.38), bot=(0.99, 0.62, 0.56), floor=(0.62, 0.26, 0.30), glow=1.0),
    "explain": dict(top=(0.86, 0.84, 0.96), bot=(0.96, 0.95, 1.00), floor=(0.60, 0.58, 0.72), glow=0.4),
    "payoff":  dict(top=(0.99, 0.78, 0.60), bot=(1.00, 0.92, 0.80), floor=(0.56, 0.72, 0.42), glow=0.9),
}


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        R.fence(ctx, GROUND_Y - 260, 0, W, col=(0.96, 0.94, 0.90))
        C.cloud(ctx, 220, 360, 1.0, WHITE); C.cloud(ctx, 860, 300, 0.8, WHITE)
        R.doghouse(ctx, 330, GROUND_Y + 10, w=440, h=380, name="BRUNO")
    elif act == "hook":
        for i in range(4):
            b = abs(math.sin((t / beat) * math.pi + i * 0.7))
            R.doghouse(ctx, 160 + i * 254, 960 - 120 * b, w=150, h=130, name="")
    elif act == "explain":
        C.sign(ctx, t, "SOMEONE IS MAD AT YOU", (0.86, 0.30, 0.34))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 1.6) / 0.8))
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            ctx.save(); ctx.translate(-190, -10)
            if u < 1:
                P.storm(ctx, 0, -60, 1.0 - 0.6 * u, t, a=1 - u)
            ctx.arc(0, 90, 70, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.84, 0.70), lw=6)
            for ex in (-24, 24):
                ctx.move_to(ex - 14, 70); ctx.line_to(ex + 14, 78 if ex < 0 else 62)
            ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
            if u < 0.5:
                ctx.arc(0, 140, 26, 1.15 * math.pi, 1.85 * math.pi)
            else:
                ctx.arc(0, 108, 26, 0.15 * math.pi, 0.85 * math.pi)
            ctx.stroke(); ctx.restore()
            P.arrow(ctx, -60, 40, 60, 40)
            ctx.save(); ctx.translate(200, 30); ctx.rotate(-0.08)
            D.rrect(ctx, -130, -70, 260, 140, 24); D.fill_stroke(ctx, (1.0, 0.95, 0.84), lw=7)
            D.text(ctx, "SORRY", 0, 18, 64, (0.86, 0.30, 0.34))
            C.heart(ctx, 110, -70, 0.7)
            ctx.restore()
            if u > 0:
                C.sun(ctx, t, -190, -90, 50 * u, rays=8)
            ctx.restore()
    else:
        R.whole_cake(ctx, 540, 1000, 0.72, candles=3, t=t)
        for i in range(10):
            ph = (t * 0.35 + i / 10) % 1.0
            C.heart(ctx, 60 + (i * 197) % (W - 120), 1150 - 300 * ph, 0.6, a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        R.pillow(ctx, 260, GROUND_Y - 40, 0.9, -0.15)
        E.bruno(ctx, t, "happy", "present", (0.4, -0.1), dx=-60, scale=0.92)
        R.bowl(ctx, 500, GROUND_Y + 20, 0.8)
        Q.tag(ctx, 330, 650, "HOME SWEET HOME", 32, rot=-0.05)
        Q.plate(ctx, 650, GROUND_Y + 30, 200)
        for k in range(6):
            C.disc(ctx, 604 + 18 * k, GROUND_Y + 22 - 6 * (k % 2), 6, (0.98, 0.88, 0.62), lw=0)
        E.kiki(ctx, t, "shock", "both_up", (-0.7, -0.1), dx=110, scale=0.86)
        R.burst(ctx, 840, 760, "MY CAKE!", 34)
    else:
        C.rest(ctx, t, act, beat)
