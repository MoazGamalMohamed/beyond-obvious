"""IZ-124 'disaster = bad star' (word_origin) - gag: Bruno's day goes wrong (ice cream on the ground, a rain cloud
just for him) and he points at a grumpy star in the sky. Explain: dis = bad, astro = star, so disaster is a bad
star; people once blamed the stars for bad days (Merriam-Webster; Etymonline). Payoff: grumpy little stars."""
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
    "gag":     dict(top=(0.36, 0.34, 0.62), bot=(0.66, 0.62, 0.84), floor=(0.44, 0.54, 0.40), glow=0.0),
    "hook":    dict(top=(0.20, 0.22, 0.48), bot=(0.44, 0.40, 0.70), floor=(0.24, 0.24, 0.44), glow=1.0),
    "explain": dict(top=(0.90, 0.90, 0.98), bot=(0.97, 0.97, 1.00), floor=(0.62, 0.62, 0.76), glow=0.4),
    "payoff":  dict(top=(0.26, 0.24, 0.52), bot=(0.50, 0.46, 0.76), floor=(0.36, 0.40, 0.40), glow=0.9),
}


def storm(ctx, x, y, s=1.0):
    C.cloud(ctx, x, y, s)
    ctx.move_to(x - 10 * s, y + 40 * s); ctx.line_to(x - 40 * s, y + 110 * s); ctx.line_to(x - 5 * s, y + 105 * s); ctx.line_to(x - 30 * s, y + 170 * s)
    ctx.line_to(x + 30 * s, y + 90 * s); ctx.line_to(x - 5 * s, y + 95 * s); ctx.line_to(x + 20 * s, y + 40 * s); ctx.close_path()
    D.fill_stroke(ctx, (1.0, 0.86, 0.30), lw=4)


def splat(ctx, x, y):
    """Dropped ice cream: a pink splat with drips and the empty cone lying on its side."""
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(-90, 0)
    for k in range(9):
        a = math.pi + k * math.pi / 8
        rr = 70 + (18 if k % 2 else 0)
        ctx.line_to(rr * math.cos(a) * 1.25, rr * math.sin(a) * 0.55)
    ctx.close_path(); D.fill_stroke(ctx, (0.98, 0.70, 0.80), lw=5)
    ctx.save(); ctx.scale(1.0, 0.8); ctx.arc(-6, -30, 58, math.pi, 2 * math.pi); ctx.close_path(); ctx.restore()
    D.fill_stroke(ctx, (0.98, 0.70, 0.80), lw=5)                                     # the squashed scoop
    ctx.arc(-26, -56, 10, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    ctx.save(); ctx.translate(110, -26); ctx.rotate(-1.85)
    ctx.move_to(-34, -60); ctx.line_to(34, -60); ctx.line_to(0, 60); ctx.close_path(); D.fill_stroke(ctx, (0.92, 0.70, 0.40), lw=5)
    for k in (-1, 1):
        ctx.move_to(-22, -40 + 30 * k); ctx.line_to(22, -10 + 30 * k)
    ctx.set_source_rgba(0.70, 0.46, 0.20, 0.8); ctx.set_line_width(3); ctx.stroke()
    ctx.restore(); ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.stars(ctx, t, n=10, y1=800)
        F.star_face(ctx, 830, 600, 120, mood="grumpy", t=t)
        splat(ctx, 560, GROUND_Y - 4)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: F.star_face(ctx, x, y, 75, mood="grumpy", t=t + i), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "BAD + STAR", (0.42, 0.40, 0.72))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 2.2) / 0.5))
            ctx.save(); ctx.translate(540, 760); ctx.scale(a, a)
            for x, word, col in ((-180, "DIS", (0.46, 0.48, 0.64)), (170, "ASTRO", (0.98, 0.72, 0.20))):
                D.rrect(ctx, x - 130, -170, 260, 250, 28); D.fill_stroke(ctx, WHITE, lw=7)
                D.text(ctx, word, x, -110, 54, col, INK, sw=4)
            storm(ctx, -180, -10, 0.62)
            F.star_face(ctx, 170, 10, 66, mood="happy", t=t)
            D.text(ctx, "+", -5, -40, 80, INK)
            if u > 0:
                ctx.save(); ctx.translate(0, 170); ctx.scale(u, u)
                D.label(ctx, "DISASTER", 0, 0, 56, WHITE, (0.86, 0.30, 0.30))
                ctx.restore()
            ctx.restore()
    else:
        C.stars(ctx, t, n=12, y1=1000)
        F.star_face(ctx, 120, 1060, 70, mood="grumpy", t=t)
        F.star_face(ctx, 960, 1120, 60, mood="grumpy", t=t + 1)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        dx = -150
        E.bruno(ctx, t, "sad", "wave", (0.9, -0.9), dx=dx)                  # pointing up at the star
        hx, hy = C.bruno_at(t, 0, -340, dx=dx)
        storm(ctx, hx, hy - 215, 1.15)
        Q_rain(ctx, t, hx - 90, hx + 90, hy - 160, hy + 160)
        E.kiki(ctx, t, "wise", "chin", (-0.8, -0.6), dx=230, scale=0.78)
    else:
        C.rest(ctx, t, act, beat)


def Q_rain(ctx, t, x0, x1, y0, y1):
    for i in range(8):
        ph = (t * 1.8 + i / 8) % 1.0
        x = x0 + (i * 53) % max(1, int(x1 - x0))
        y = y0 + (y1 - y0) * ph
        C.drop(ctx, x, y, 0.45, a=1 - ph * 0.6)
