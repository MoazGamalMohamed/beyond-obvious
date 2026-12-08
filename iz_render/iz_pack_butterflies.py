"""IZ-013 'butterflies in your stomach' - gag: Bruno thinks he swallowed real butterflies."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.36, 0.14, 0.28), bot=(0.24, 0.10, 0.22), floor=(0.46, 0.30, 0.24), glow=0.4),
    "hook":    dict(top=(0.44, 0.18, 0.36), bot=(0.28, 0.12, 0.26), floor=(0.52, 0.34, 0.26), glow=1.0),
    "explain": dict(top=(0.30, 0.16, 0.30), bot=(0.20, 0.10, 0.22), floor=(0.46, 0.30, 0.24), glow=0.5),
    "payoff":  dict(top=(0.52, 0.22, 0.40), bot=(0.34, 0.14, 0.30), floor=(0.56, 0.36, 0.28), glow=0.9),
}
WINGS = [(1.0, 0.70, 0.30), (0.50, 0.80, 1.0), (1.0, 0.55, 0.75), (0.70, 0.95, 0.55)]


def _fly(ctx, t, x, y, s, col):
    s = s * 0.85
    flap = 0.45 + 0.55 * abs(math.sin(t * 12 + x))
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sg in (-1, 1):
        ctx.save(); ctx.scale(sg * flap, 1)
        ctx.arc(34, -14, 30, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=4)
        ctx.arc(26, 22, 20, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=4)
        ctx.restore()
    D.rrect(ctx, -6, -30, 12, 60, 6); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def _swarm(ctx, t, cx, cy, rad, n, rise=0.0):
    for i in range(n):
        a = t * 1.6 + i * 2 * math.pi / n
        _fly(ctx, t, cx + rad * math.cos(a), cy + 0.5 * rad * math.sin(a) - rise * i * 40, 1.0, WINGS[i % 4])


def _curtains(ctx):
    for x0, x1 in ((0, 170), (W - 170, W)):
        ctx.rectangle(x0, 0, x1 - x0, GROUND_Y); ctx.set_source_rgb(0.62, 0.10, 0.16); ctx.fill()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    ctx.move_to(W / 2 - 120, 0); ctx.line_to(W / 2 + 120, 0); ctx.line_to(W / 2 + 380, GROUND_Y); ctx.line_to(W / 2 - 380, GROUND_Y)
    ctx.close_path(); ctx.set_source_rgba(1, 0.95, 0.75, 0.12 * (1 + P["glow"])); ctx.fill()
    _curtains(ctx)
    if act == "explain":
        C.sign(ctx, t, "FEELING NERVOUS", (0.86, 0.40, 0.56), y=520)


def stage_duo(ctx, t, act, beat):
    C.duo(ctx, t, act, beat, ("shock", "present", (0, 1), "happy", "wave", (-0.4, 0.2)))
    if act == "gag":
        _swarm(ctx, t, BRUNO_X - 10, 1190, 95, 5)
    elif act == "hook":
        _swarm(ctx, t, W / 2, 760, 300, 8)
    elif act == "payoff":
        _swarm(ctx, t, W / 2, 620, 340, 6, rise=0.3)
