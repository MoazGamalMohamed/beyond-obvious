"""IZ-016 'head in the clouds' - gag: Bruno's head drifts up into a fluffy cloud in class."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.86, 0.92, 0.98), bot=(0.76, 0.86, 0.96), floor=(0.66, 0.54, 0.42), glow=0.0),
    "hook":    dict(top=(0.78, 0.88, 1.00), bot=(0.66, 0.80, 0.98), floor=(0.62, 0.52, 0.42), glow=1.0),
    "explain": dict(top=(0.96, 0.94, 0.86), bot=(0.90, 0.86, 0.76), floor=(0.66, 0.54, 0.42), glow=0.4),
    "payoff":  dict(top=(1.00, 0.94, 0.76), bot=(0.98, 0.86, 0.64), floor=(0.68, 0.54, 0.40), glow=0.8),
}


def _board(ctx, txt, ok=False):
    D.rrect(ctx, 120, 420, 840, 270, 18); D.fill_stroke(ctx, (0.20, 0.40, 0.32), lw=9)
    D.text(ctx, txt, W / 2, 585, 86, WHITE, INK, sw=0)
    if ok:
        ctx.move_to(800, 560); ctx.line_to(840, 610); ctx.line_to(920, 490)
        ctx.set_source_rgb(0.56, 0.95, 0.56); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()


def _fluff(ctx, t, x, y, s):
    for dx, dy, r in ((-80, 16, 56), (-30, -26, 68), (40, -30, 72), (92, 10, 58), (0, 26, 70), (-100, 50, 40), (100, 50, 42)):
        ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.97); ctx.fill()
    for dx, dy, r in ((-80, 16, 56), (-30, -26, 68), (40, -30, 72), (92, 10, 58)):
        ctx.arc(x + dx * s, y + dy * s, r * s, math.pi * 1.0, math.pi * 2.0)
        ctx.set_source_rgba(*INK, 0.18); ctx.set_line_width(5); ctx.stroke()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    if act == "gag":
        _board(ctx, "2 + 2 = ?")
    elif act == "hook":
        for i in range(4):
            x = (i * 300 + t * 60 * (1 + i % 2)) % (W + 360) - 180
            C.cloud(ctx, x, 460 + (i % 2) * 260, 1.6, col=(1, 1, 1))
    elif act == "explain":
        C.sign(ctx, t, "DAYDREAMING", (0.36, 0.56, 0.90))
        C.cloud(ctx, 300, 760, 1.4, col=(1, 1, 1))
        C.cloud(ctx, 800, 820, 1.2, col=(1, 1, 1))
    else:
        _board(ctx, "2 + 2 = 4", ok=True)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "happy", "rest", (0, -1), dx=-20)
        E.kiki(ctx, t, "shock", "point", (-0.6, -0.4), dx=40)
        hx, hy = C.bruno_at(t, 0, -300, dx=-20)
        lift = 8 * math.sin(t * 1.6)
        _fluff(ctx, t, hx, hy - 66 + lift, 0.92)
        # what he is dreaming about: a bone drifting above the cloud
        bx, by = hx + 30, hy - 222 + 10 * math.sin(t * 2.2)
        for sx in (-1, 1):
            for sy in (-1, 1):
                ctx.arc(bx + sx * 54, by + sy * 14, 18, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.98, 0.92), lw=5)
        D.rrect(ctx, bx - 56, by - 16, 112, 32, 10); ctx.set_source_rgb(1.0, 0.98, 0.92); ctx.fill()
    else:
        C.rest(ctx, t, act, beat)
