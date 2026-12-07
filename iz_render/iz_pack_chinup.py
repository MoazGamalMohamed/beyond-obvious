"""IZ-067 'keep your chin up' - gag: told to keep his chin up, Bruno walks with his nose pointed at the sky and
bonks into a lamppost. Explain: stay hopeful when things are hard; try once more, better days are at the door.
Payoff: sunrise and a rainbow."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, prog
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P

PALETTE = {
    "gag":     dict(top=(0.78, 0.88, 0.98), bot=(0.94, 0.97, 1.00), floor=(0.56, 0.58, 0.64), glow=0.0),
    "hook":    dict(top=(0.98, 0.62, 0.40), bot=(1.00, 0.86, 0.60), floor=(0.62, 0.40, 0.30), glow=1.0),
    "explain": dict(top=(0.70, 0.74, 0.86), bot=(0.90, 0.92, 0.98), floor=(0.46, 0.50, 0.62), glow=0.4),
    "payoff":  dict(top=(0.98, 0.80, 0.56), bot=(1.00, 0.95, 0.82), floor=(0.52, 0.66, 0.40), glow=0.9),
}
POST_X = 700


def bonk_phase(t):
    g0 = E._TL.act_start("gag") or 0.0
    return ((t - g0) % 4.0) / 4.0


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for k, x in enumerate((60, 330, 900)):   # houses
            D.rrect(ctx, x - 100, 820, 200, 300, 8); D.fill_stroke(ctx, (0.96, 0.86, 0.74) if k % 2 else (0.86, 0.90, 0.98), lw=6)
            ctx.move_to(x - 120, 830); ctx.line_to(x, 720); ctx.line_to(x + 120, 830); ctx.close_path(); D.fill_stroke(ctx, (0.80, 0.40, 0.36), lw=6)
        ctx.rectangle(0, GROUND_Y - 30, W, 30); ctx.set_source_rgb(0.76, 0.76, 0.80); ctx.fill()   # pavement
        P.lamppost(ctx, POST_X, GROUND_Y, 560)
    elif act == "hook":
        b = abs(math.sin((t / beat) * math.pi))
        C.sun(ctx, t, 540, 560 - 60 * b, 110, rays=12)
    elif act == "explain":
        C.sign(ctx, t, "STAY HOPEFUL", (0.36, 0.44, 0.80), w=600)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 840); ctx.scale(a, a)
            C.cloud(ctx, -250, -80, 1.0)
            for k in range(5):
                ph = (t * 1.5 + k / 5) % 1.0
                ctx.move_to(-320 + 34 * k, -20 + 90 * ph); ctx.rel_line_to(-6, 22)
            ctx.set_source_rgb(0.40, 0.62, 0.96); ctx.set_line_width(5); ctx.set_line_cap(1); ctx.stroke()
            P.arrow(ctx, -110, -40, 40, -40, col=(0.36, 0.44, 0.80))
            P.door(ctx, 230, 120, 200, 330, open_k=0.5 + 0.5 * math.sin(t * 1.5))
            C.sun(ctx, t, 300, -200, 46, rays=8)
            ctx.restore()
    else:
        P.rainbow(ctx, 540, 1100, 520, a=C.pop(t, "payoff"))
        C.sun(ctx, t, 540, 1080, 80, rays=10)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = bonk_phase(t)
        walk = min(u / 0.6, 1.0)
        dx = -320 + (POST_X - 398 - 150 + 320) * walk
        if u < 0.6:
            E.bruno(ctx, t, "happy", "rest", (0.6, -1.0), dx=dx, dy=-6 * abs(math.sin(t * 8)))
        else:
            E.bruno(ctx, t, "shock", "both_up", (0.0, -0.2), dx=dx - 20 * min(1.0, (u - 0.6) * 10))
            hx, hy = C.bruno_at(t, 0, -390, dx=dx)
            for k in range(5):   # dizzy stars
                ang = t * 5 + k * 2 * math.pi / 5
                C.disc(ctx, hx + 90 * math.cos(ang), hy - 40 + 26 * math.sin(ang), 12, (1.0, 0.86, 0.30), lw=4)
            C.burst(ctx, POST_X - 20, 760, 130, "BONK!", 44)
        E.kiki(ctx, t, "panic", "both_up", (-1.0, -0.2), dx=320, scale=0.70)
    else:
        C.rest(ctx, t, act, beat)
