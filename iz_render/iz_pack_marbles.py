"""IZ-071 'lose your marbles' - gag: Bruno trips with a big jar of marbles; they roll under the couch and out
the door and he skates across the floor on them. Explain: act a little crazy (too much homework, swirly eyes).
Payoff: marbles everywhere, dizzy swirls."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.96, 0.90, 0.78), bot=(1.00, 0.96, 0.88), floor=(0.72, 0.52, 0.36), glow=0.0),
    "hook":    dict(top=(0.62, 0.50, 0.92), bot=(0.84, 0.76, 1.00), floor=(0.42, 0.34, 0.62), glow=1.0),
    "explain": dict(top=(0.52, 0.80, 0.70), bot=(0.78, 0.94, 0.86), floor=(0.38, 0.56, 0.46), glow=0.4),
    "payoff":  dict(top=(0.98, 0.72, 0.56), bot=(1.00, 0.90, 0.72), floor=(0.66, 0.46, 0.36), glow=0.9),
}
COLS = [(0.30, 0.62, 0.96), (0.95, 0.36, 0.46), (0.40, 0.80, 0.46), (1.0, 0.80, 0.26), (0.70, 0.46, 0.92)]


def couch(ctx, x, y):
    D.rrect(ctx, x - 200, y - 230, 400, 150, 40); D.fill_stroke(ctx, (0.40, 0.64, 0.80), lw=7)
    D.rrect(ctx, x - 230, y - 130, 460, 100, 30); D.fill_stroke(ctx, (0.46, 0.72, 0.88), lw=7)
    for sx in (-1, 1):
        D.rrect(ctx, x + sx * 230 - 40, y - 170, 80, 150, 30); D.fill_stroke(ctx, (0.40, 0.64, 0.80), lw=7)
        ctx.rectangle(x + sx * 190 - 10, y - 30, 20, 30); ctx.set_source_rgb(*INK); ctx.fill()


def jar(ctx, x, y, ang):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    D.rrect(ctx, -70, -170, 140, 170, 30); ctx.set_source_rgba(0.80, 0.92, 1.0, 0.55); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for k in range(5):
        Q.marble(ctx, -36 + 36 * (k % 3), -40 - 36 * (k // 3), 18, COLS[k])
    D.rrect(ctx, -60, -192, 120, 26, 8); D.fill_stroke(ctx, (0.95, 0.36, 0.46), lw=5)
    ctx.restore()


def rolling(ctx, t, n=14, y0=1240, spread=1.0):
    for i in range(n):
        sp = 120 + 40 * (i % 4)
        x = (i * 211 + t * sp * (1 if i % 2 else -1)) % (W + 80) - 40
        Q.marble(ctx, x, y0 + 30 * spread * ((i * 37) % 5) / 5, 20 + 4 * (i % 3), COLS[i % 5], swirl=t * 4 + i)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act in ("gag", "payoff"))
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 120, 560, 200, 200)
        P.door(ctx, 960, GROUND_Y, 220, 420, open_k=0.6)
        couch(ctx, 300, 1180)
    elif act == "hook":
        for i in range(8):
            b = abs(math.sin((t / beat) * math.pi + i * 0.45))
            Q.marble(ctx, 90 + i * 128, 860 - 220 * b, 46, COLS[i % 5], swirl=t * 3 + i)
    elif act == "explain":
        C.sign(ctx, t, "GO A LITTLE CRAZY", (0.20, 0.56, 0.46))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 860); ctx.scale(a, a)
            for k in range(7):   # the homework pile
                P.paper(ctx, -170 + 6 * math.sin(k * 2), 60 - 30 * k, 0.06 * math.sin(k * 3), 1.0)
            D.text(ctx, "HOMEWORK", -170, 130, 42, INK, WHITE, sw=6)
            wob = 0.12 * math.sin(t * 6)
            ctx.save(); ctx.translate(170, -40); ctx.rotate(wob)   # a dizzy face
            C.disc(ctx, 0, 0, 120, (1.0, 0.86, 0.36), lw=7)
            for sx in (-1, 1):
                P.swirl(ctx, sx * 44, -26, 30, t * 4 * sx)
            ctx.move_to(-50, 54)
            for k in range(1, 9):
                ctx.line_to(-50 + 100 * k / 8, 54 + 10 * (-1) ** k)
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            ctx.restore()
            ctx.restore()
    else:
        rolling(ctx, t, 18, 1060, 2.0)
        for sx in (-1, 1):
            P.swirl(ctx, 540 + sx * 340, 700, 44, t * 4 * sx)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        rolling(ctx, t)
        tilt = 0.18 * math.sin(t * 5)
        bx, by = C.bruno_at(t, 0, 0, dx=-20)
        C.tilted(ctx, tilt, bx, by, lambda: E.bruno(ctx, t, "panic", "both_up", (0.0, -0.4), dx=-20 + 30 * math.sin(t * 2.5)))
        jar(ctx, 620, GROUND_Y - 10, 1.2)
        for k in range(5):   # spilling out of the jar mouth
            ph = (t * 1.2 + k / 5) % 1.0
            Q.marble(ctx, 720 + 260 * ph, GROUND_Y - 60 + 40 * ph, 20, COLS[k], swirl=t * 6)
        C.burst(ctx, 200, 760, 100, "WHOA!", 44)
        E.kiki(ctx, t, "shock", "both_up", (-0.8, 0.2), dx=330, scale=0.62)
    else:
        C.rest(ctx, t, act, beat)
