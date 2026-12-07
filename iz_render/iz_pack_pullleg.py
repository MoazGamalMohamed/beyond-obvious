"""IZ-023 'pull your leg' - gag: on a park bench, Bruno gently tugs Kiki's leg, taking it literally."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.80, 0.92, 0.98), bot=(0.70, 0.88, 0.80), floor=(0.46, 0.66, 0.40), glow=0.0),
    "hook":    dict(top=(0.86, 0.96, 0.90), bot=(0.70, 0.90, 0.70), floor=(0.44, 0.64, 0.38), glow=1.0),
    "explain": dict(top=(0.98, 0.94, 0.84), bot=(0.90, 0.88, 0.70), floor=(0.48, 0.64, 0.40), glow=0.4),
    "payoff":  dict(top=(1.00, 0.94, 0.78), bot=(0.96, 0.88, 0.62), floor=(0.46, 0.64, 0.38), glow=0.9),
}


def _tree(ctx, x, y, s=1.0):
    D.rrect(ctx, x - 30 * s, y - 360 * s, 60 * s, 360 * s, 14); D.fill_stroke(ctx, (0.52, 0.36, 0.24), lw=6)
    for dx, dy, r in ((-90, -420, 120), (80, -430, 120), (0, -520, 140)):
        ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); D.fill_stroke(ctx, (0.40, 0.70, 0.38), lw=6)


def _bench(ctx, x, y):
    for k in range(2):
        D.rrect(ctx, x - 300, y - 230 + k * 50, 600, 34, 10); D.fill_stroke(ctx, (0.80, 0.52, 0.32), lw=6)
    D.rrect(ctx, x - 320, y - 120, 640, 40, 10); D.fill_stroke(ctx, (0.80, 0.52, 0.32), lw=6)
    for fx in (-270, 270):
        D.rrect(ctx, x + fx - 12, y - 90, 24, 90, 6); D.fill_stroke(ctx, (0.32, 0.30, 0.34), lw=5)


def _haha(ctx, t, x, y, k):
    ph = (t * 0.8 + k * 0.33) % 1.0
    D.text(ctx, "HA", x + 30 * math.sin(k + t * 2), y - 160 * ph, 54, (1.0, 0.70, 0.30), INK, sw=5, alpha=1 - ph)


def _wink(ctx, x, y, a):
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    C.disc(ctx, 0, 0, 120, (1.0, 0.84, 0.30), lw=8)
    ctx.arc(-42, -30, 14, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(22, -30); ctx.curve_to(36, -46, 56, -46, 70, -30)
    ctx.move_to(-60, 30); ctx.curve_to(-30, 80, 30, 80, 60, 30)
    ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    _tree(ctx, 140, GROUND_Y - 20, 1.0)
    _tree(ctx, 960, GROUND_Y - 40, 0.8)
    if act == "explain":
        C.sign(ctx, t, "JUST JOKING", (0.92, 0.52, 0.22))
        if C.pop(t) > 0.05:
            _wink(ctx, W / 2, 790, C.pop(t))
    else:
        _bench(ctx, W / 2, GROUND_Y)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        tug = 18 * max(0.0, math.sin(t * 5))
        E.bruno(ctx, t, "excited", "present", (0.6, 0.5), dx=40 - tug * 0.4)
        lift = 0.10 * tug / 18
        C.tilted(ctx, -lift, E.KIKI_X + 30, GROUND_Y,
                 lambda: E.kiki(ctx, t, "shock", "both_up", (-0.6, 0.4), dx=30, dy=-tug))
        # Bruno's paw holding Kiki's foot + the stretch lines
        fx, fy = E.KIKI_X + 30 - 30, GROUND_Y - tug
        ctx.arc(fx - 26, fy - 8, 22, 0, 2 * math.pi); D.fill_stroke(ctx, (0.95, 0.80, 0.56), lw=5)
        for k in range(3):
            ctx.move_to(fx - 80 - 26 * k, fy - 60 + 30 * k); ctx.line_to(fx - 120 - 26 * k, fy - 60 + 30 * k)
        ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(5); ctx.set_line_cap(1); ctx.stroke()
        C.burst(ctx, E.KIKI_X + 200, 950, 70, "TUG!", 38)
    elif act in ("hook", "payoff"):
        C.rest(ctx, t, act, beat)
        for k in range(3):
            _haha(ctx, t, W / 2 - 300 + 300 * k, 1000, k)
    else:
        C.rest(ctx, t, act, beat)
