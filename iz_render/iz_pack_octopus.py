"""IZ-073 animal fact 'octopuses have three hearts' - gag: Doctor Bruno listens to an octopus by a rock pool,
hears THUMP THUMP THUMP and faints. Explain: two hearts pump blood through the gills, one pumps it round the body,
and the blood is blue. Payoff: the octopus waves three hearts."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.56, 0.84, 0.96), bot=(0.86, 0.96, 1.00), floor=(0.94, 0.84, 0.62), glow=0.0),
    "hook":    dict(top=(0.98, 0.46, 0.58), bot=(1.00, 0.74, 0.70), floor=(0.62, 0.32, 0.42), glow=1.0),
    "explain": dict(top=(0.16, 0.36, 0.62), bot=(0.30, 0.56, 0.82), floor=(0.18, 0.34, 0.52), glow=0.4),
    "payoff":  dict(top=(0.36, 0.72, 0.92), bot=(0.70, 0.90, 1.00), floor=(0.90, 0.80, 0.58), glow=0.9),
}
BLUE = (0.24, 0.46, 0.96)
OCT_X = 790


def thump_k(t):
    """Index 0..2 of the heartbeat now sounding in a three-beat loop, or -1 in the pause."""
    u = (t % 2.0) / 2.0
    return int(u / 0.2) if u < 0.6 else -1


def stethoscope(ctx, x0, y0, x1, y1):
    ctx.move_to(x0, y0); ctx.curve_to(x0 + 40, y0 + 180, x1 - 160, y1 + 160, x1 - 30, y1)
    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke_preserve()
    ctx.set_source_rgb(0.30, 0.34, 0.40); ctx.set_line_width(8); ctx.stroke()
    C.disc(ctx, x1 - 20, y1, 22, (0.80, 0.82, 0.88), lw=6)


def head_mirror(ctx, x, y):
    ctx.move_to(x - 70, y + 10); ctx.line_to(x + 70, y + 10); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    C.disc(ctx, x, y - 10, 30, (0.86, 0.90, 0.96), lw=6)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        P.sea(ctx, 980, t)
        C.sun(ctx, t, 900, 300, 70, rays=10)
        P.rock(ctx, OCT_X, GROUND_Y, 380, 170, col=(0.62, 0.64, 0.70))
        ctx.save(); ctx.translate(OCT_X, GROUND_Y - 170); ctx.scale(1, 0.2); ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(0.40, 0.70, 0.96, 0.8); ctx.fill()
    elif act == "hook":
        for i in range(3):
            on = int(t / beat) % 3 == i
            C.heart(ctx, 240 + i * 300, 820, 3.6 if on else 2.8, col=(0.95, 0.30, 0.42) if on else (0.98, 0.62, 0.70))
    elif act == "explain":
        C.sign(ctx, t, "3 HEARTS + BLUE BLOOD", (0.16, 0.36, 0.70), w=700)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            Q.octopus(ctx, 0, 40, 1.5, t)
            beatk = 1 + 0.18 * max(0.0, math.sin(t * 8))
            for sx in (-1, 1):
                C.heart(ctx, sx * 210, -150, 1.5 * beatk, col=(0.95, 0.36, 0.46))
                D.label(ctx, "GILLS", sx * 210, -240, 34, WHITE, (0.16, 0.36, 0.70))
            C.heart(ctx, 0, -10, 2.2 * beatk, col=(0.95, 0.30, 0.42))
            D.label(ctx, "BODY", 0, 70, 34, WHITE, (0.16, 0.36, 0.70))
            for k in range(10):   # blue blood flowing round
                a0 = t * 2 + k * 2 * math.pi / 10
                C.drop(ctx, 260 * math.cos(a0), -60 + 150 * math.sin(a0), 0.8, col=BLUE)
            ctx.restore()
    else:
        P.sea(ctx, 980, t)
        for i in range(8):
            ph = (t * 0.4 + i / 8) % 1.0
            ctx.arc((i * 157) % W, 1000 - 400 * ph, 10 + 6 * (i % 3), 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - ph)); ctx.fill()
        a = C.pop(t, "payoff")
        if a > 0.05:
            Q.octopus(ctx, 540, 960, 0.7 * a, t)
            for i in range(3):
                C.heart(ctx, 420 + 120 * i, 860 + 10 * math.sin(t * 6 + i), 0.9 * a, col=(0.95, 0.36, 0.46))


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        Q.octopus(ctx, OCT_X, GROUND_Y - 260, 1.05, t, mood="o")
        k = thump_k(t)
        faint = 0.10 * math.sin(t * 2.0) + (0.12 if k == 2 else 0.0)
        bx, by = C.bruno_at(t, 0, 0, dx=-40)
        def doc():
            E.bruno(ctx, t, "shock" if k >= 0 else "happy", "present", (0.9, 0.0), dx=-40)
            hx, hy = C.bruno_at(t, -10, -400, dx=-40)
            head_mirror(ctx, hx, hy)
            ex, ey = C.bruno_at(t, 70, -330, dx=-40)
            stethoscope(ctx, ex, ey, OCT_X - 60, GROUND_Y - 300)
        C.tilted(ctx, -faint, bx, by, doc)
        if k >= 0:
            for j in range(k + 1):
                D.text(ctx, "THUMP", 640 + 90 * j, 620 + 80 * j, 46 + 6 * j, (0.95, 0.30, 0.42), WHITE, sw=8)
        C.burst(ctx, 200, 640, 100, "x3?!", 48)
        E.kiki(ctx, t, "shock", "both_up", (0.8, -0.2), dx=-570, scale=0.62)
    else:
        C.rest(ctx, t, act, beat)
