"""IZ-060 'a storm in a teacup' - gag: Bruno comes for tea and finds a tiny thunderstorm in his cup; he hides
under a tiny umbrella. Explain: a big fuss about something small, like fighting over who gets the chair.
Payoff: the cup is calm and steaming; sunshine tea party."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, prog
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P

PALETTE = {
    "gag":     dict(top=(0.96, 0.90, 0.86), bot=(1.00, 0.97, 0.94), floor=(0.66, 0.52, 0.46), glow=0.0),
    "hook":    dict(top=(0.36, 0.44, 0.66), bot=(0.66, 0.74, 0.90), floor=(0.30, 0.36, 0.52), glow=1.0),
    "explain": dict(top=(0.98, 0.95, 0.86), bot=(0.94, 0.88, 0.74), floor=(0.60, 0.50, 0.38), glow=0.4),
    "payoff":  dict(top=(0.98, 0.86, 0.66), bot=(1.00, 0.96, 0.86), floor=(0.66, 0.52, 0.40), glow=0.9),
}


def table(ctx, cx, y, w):
    ctx.rectangle(cx - w / 2, y, w, 26); D.fill_stroke(ctx, P.WOOD, lw=6)
    ctx.move_to(cx - w / 2, y + 26); ctx.line_to(cx + w / 2, y + 26); ctx.line_to(cx + w / 2 - 20, y + 90)
    ctx.line_to(cx - w / 2 + 20, y + 90); ctx.close_path(); D.fill_stroke(ctx, (0.98, 0.92, 0.94), lw=5)
    for sx in (-1, 1):
        ctx.rectangle(cx + sx * (w / 2 - 50) - 12, y + 90, 24, GROUND_Y - y - 90); D.fill_stroke(ctx, P.WOOD, lw=5)


def chair(ctx, x, y, flip=1, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(flip * s, s)
    ctx.rectangle(-60, -170, 18, 170); D.fill_stroke(ctx, P.WOOD, lw=5)
    ctx.rectangle(42, -80, 18, 80); D.fill_stroke(ctx, P.WOOD, lw=5)
    ctx.rectangle(-60, -100, 120, 22); D.fill_stroke(ctx, (0.86, 0.40, 0.46), lw=5)
    ctx.rectangle(-60, -170, 18, 70); D.fill_stroke(ctx, (0.86, 0.40, 0.46), lw=5)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 640, 380, 320, 260)
        table(ctx, 700, 1000, 520)
        P.teacup(ctx, 640, 990, 0.85)
        P.storm(ctx, 640, 760, 1.0, t)
    elif act == "hook":
        b = abs(math.sin((t / beat) * math.pi))
        for i, x in enumerate((220, 860)):
            y = 980 - 40 * (b if i else 1 - b)
            P.teacup(ctx, x, y, 0.6)
            P.storm(ctx, x, y - 230, 0.8, t + i)
    elif act == "explain":
        C.sign(ctx, t, "A BIG FUSS, A SMALL THING", (0.36, 0.44, 0.66), w=880)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 900); ctx.scale(a, a)
            chair(ctx, 0, 60, 1, 1.1)
            P.speech(ctx, -230, -170, "MINE!", 44, bg=(1.0, 0.86, 0.86), tail=1)
            P.speech(ctx, 230, -170, "NO, MINE!", 44, bg=(0.86, 0.92, 1.0), tail=-1)
            P.storm(ctx, 0, -280, 0.6, t)
            ctx.restore()
    else:
        C.sun(ctx, t, 900, 880, 60, rays=8)
        P.teacup(ctx, 160, GROUND_Y + 10, 0.5)
        for k in range(3):   # calm steam curls
            ph = (t * 0.6 + k / 3) % 1.0
            ctx.move_to(130 + 30 * k, GROUND_Y - 130 - 120 * ph)
            ctx.rel_curve_to(20, -20, -20, -40, 0, -60)
            ctx.set_source_rgba(1, 1, 1, 0.9 * (1 - ph)); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "shock", "up", (1.0, -0.4), dx=-180)
        px, py = C.bruno_paw(t, "up", 1, dx=-180)
        P.umbrella(ctx, px + 10, py - 90, 0.8)
        E.kiki(ctx, t, "sly", "chin", (-0.8, 0.0), dx=270, scale=0.78)
        C.burst(ctx, 260, 640, 140, "A STORM?!", 34)
    else:
        C.rest(ctx, t, act, beat)
