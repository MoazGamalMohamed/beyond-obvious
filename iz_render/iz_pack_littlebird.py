"""IZ-131 'A little bird told me' - gag: night-time detective office, a lineup wall with height marks and five tiny
birds on a bench; Bruno in a deerstalker moves his magnifying glass down the row ("was it you, or you?") and ends
on Kiki, whistling innocently at the end of the line. Explain: I won't say who (a zipped beak and a TOP SECRET
envelope). Payoff: the birthday the little bird told about."""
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
import iz_pack_props5 as V

PALETTE = {
    "gag":     dict(top=(0.20, 0.16, 0.34), bot=(0.36, 0.28, 0.52), floor=(0.26, 0.20, 0.30), glow=0.2),
    "hook":    dict(top=(0.52, 0.34, 0.86), bot=(0.80, 0.66, 0.98), floor=(0.38, 0.24, 0.64), glow=1.0),
    "explain": dict(top=(0.95, 0.93, 0.99), bot=(1.00, 1.00, 1.00), floor=(0.70, 0.66, 0.80), glow=0.4),
    "payoff":  dict(top=(0.98, 0.70, 0.40), bot=(1.00, 0.90, 0.70), floor=(0.74, 0.50, 0.36), glow=0.9),
}
BIRDS = ((0.98, 0.70, 0.30), (0.56, 0.80, 0.98), (0.98, 0.56, 0.66), (0.66, 0.86, 0.46), (0.96, 0.90, 0.40))
ROW = (330, 450, 570, 690, 810)


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def lineup_wall(ctx):
    ctx.rectangle(120, 380, 900, GROUND_Y - 520); ctx.set_source_rgb(0.86, 0.84, 0.92); ctx.fill()
    for k in range(9):
        y = GROUND_Y - 160 - 80 * k
        ctx.move_to(120, y); ctx.line_to(1020, y); ctx.set_source_rgba(*INK, 0.45 if k % 2 == 0 else 0.2); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(120, 380, 900, GROUND_Y - 520); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()


def spotlight(ctx, x, t):
    ctx.move_to(x - 40, 140); ctx.line_to(x + 40, 140); ctx.line_to(x + 190, GROUND_Y); ctx.line_to(x - 190, GROUND_Y); ctx.close_path()
    ctx.set_source_rgba(1.0, 0.96, 0.70, 0.22); ctx.fill()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act == "gag")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        lineup_wall(ctx)
        ctx.rectangle(260, GROUND_Y - 150, 820, 36); D.fill_stroke(ctx, (0.56, 0.40, 0.30), lw=6)      # the bench
        for bx in (300, 1040):
            ctx.rectangle(bx - 12, GROUND_Y - 114, 24, 114); D.fill_stroke(ctx, (0.56, 0.40, 0.30), lw=5)
        u = _u(t)
        spotlight(ctx, ROW[0] + (ROW[-1] + 140 - ROW[0]) * u, t)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: V.small_bird(ctx, x, y + 90, 0.9, col=BIRDS[i % 5], t=t + i, flip=1 if i % 2 else -1), amp=140)
    elif act == "explain":
        C.sign(ctx, t, "I WON'T SAY WHO", (0.52, 0.34, 0.86))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 780); ctx.scale(a, a)
            ctx.save(); ctx.translate(110, 0); ctx.scale(0.82, 0.82)
            ctx.move_to(-420, -110); ctx.curve_to(-260, -110, -120, -60, -40, 0); ctx.line_to(-420, 0); ctx.close_path()
            D.fill_stroke(ctx, (1.0, 0.70, 0.20), lw=7)                          # a big closed beak...
            ctx.move_to(-420, 0); ctx.line_to(-40, 0); ctx.curve_to(-140, 60, -280, 100, -420, 100); ctx.close_path()
            D.fill_stroke(ctx, (0.96, 0.58, 0.16), lw=7)
            for k in range(12):                                                  # ...zipped shut
                ctx.rectangle(-400 + 28 * k, -9, 16, 18); D.fill_stroke(ctx, (0.80, 0.80, 0.86), lw=3)
            D.rrect(ctx, -70, -20, 40, 56, 10); D.fill_stroke(ctx, (0.80, 0.80, 0.86), lw=4)
            ctx.restore()
            D.rrect(ctx, 70, -130, 320, 220, 16); D.fill_stroke(ctx, (0.98, 0.94, 0.84), lw=7)            # envelope
            ctx.move_to(70, -130); ctx.line_to(230, -10); ctx.line_to(390, -130); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            ctx.save(); ctx.translate(230, 40); ctx.rotate(-0.12)
            D.rrect(ctx, -130, -34, 260, 64, 10); ctx.set_source_rgb(0.86, 0.22, 0.24); ctx.set_line_width(6); ctx.stroke()
            D.text(ctx, "TOP SECRET", 0, 14, 40, (0.86, 0.22, 0.24), stroke=INK, sw=0)
            ctx.restore()
            ctx.restore()
    else:
        Q.bunting(ctx, 300, t)
        pass


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        for i, x in enumerate(ROW):
            look = (-0.6, 0) if abs(x - (ROW[0] + 480 * u)) < 80 else (0.2 * math.sin(t + i), 0)
            V.small_bird(ctx, x, GROUND_Y - 150, 1.05, col=BIRDS[i], t=t * (0.6 + 0.1 * i) + i, mouth=0.5 * max(0.0, math.sin(t * 6 + i)), look=look)
        E.kiki(ctx, t, "sly", "rest", (-0.6, -0.3), dx=290, dy=-150, scale=0.72)               # Kiki at the end of the row
        kx, ky = C.kiki_at(t, -40, -250, dx=290, dy=-150, s=0.72)
        for i in range(2):
            ph = (t * 0.9 + i / 2) % 1.0
            P.note(ctx, kx - 60 - 40 * ph, ky - 60 - 120 * ph, 0.7, col=(1.0, 0.86, 0.30), a=1 - ph)
        lx = ROW[0] + 600 * u
        E.bruno(ctx, t, "sly", "point", (0.9, -0.3), dx=-260, dy=0, scale=0.96)
        hx, hy = C.bruno_at(t, 0, -318, dx=-260, s=0.96)
        V.detective_hat(ctx, hx, hy + 10, 0.92)
        V.magnifier(ctx, lx, GROUND_Y - 260 + 14 * math.sin(t * 4), 0.8, rot=0.3)
        P.speech(ctx, 300, 520, "WAS IT YOU?", 40)
    else:
        C.rest(ctx, t, act, beat)
        if act == "payoff":
            R.whole_cake(ctx, 545, GROUND_Y + 40, 0.55, candles=5, t=t)
            for i, (x, c) in enumerate(((150, BIRDS[0]), (950, BIRDS[1]))):
                V.small_bird(ctx, x, 1180, 0.8, col=c, t=t + i)
