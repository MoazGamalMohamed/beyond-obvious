"""IZ-008 'under the weather' - gag: a little rain cloud follows Bruno indoors."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.74, 0.78, 0.86), bot=(0.62, 0.66, 0.76), floor=(0.56, 0.50, 0.46), glow=0.0),
    "hook":    dict(top=(0.82, 0.86, 0.94), bot=(0.70, 0.76, 0.88), floor=(0.62, 0.54, 0.48), glow=0.4),
    "explain": dict(top=(0.96, 0.90, 0.84), bot=(0.90, 0.82, 0.74), floor=(0.70, 0.56, 0.44), glow=0.7),
    "payoff":  dict(top=(1.00, 0.90, 0.66), bot=(0.99, 0.80, 0.56), floor=(0.74, 0.58, 0.40), glow=1.0),
}


def _rain(ctx, t, cx, y0, y1):
    for i in range(22):
        x = cx - 130 + (i * 37) % 260
        y = y0 + ((t * 700 + i * 53) % (y1 - y0))
        ctx.move_to(x, y); ctx.line_to(x - 6, y + 40)
        ctx.set_source_rgba(0.40, 0.62, 0.95, 0.9); ctx.set_line_width(7); ctx.stroke()


def _tea(ctx, x, y):
    D.rrect(ctx, x - 60, y - 50, 120, 100, 24); D.fill_stroke(ctx, (1.0, 0.97, 0.92), lw=6)
    ctx.arc(x + 70, y, 26, -1.4, 1.4); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    for k in (-20, 20):
        ctx.move_to(x + k, y - 70); ctx.curve_to(x + k + 18, y - 100, x + k - 18, y - 120, x + k, y - 150)
        ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(6); ctx.stroke()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    if act in ("gag", "hook"):
        bob = 18 * math.sin(t * 2.2) if act == "hook" else 6 * math.sin(t * 1.4)
        _rain(ctx, t, BRUNO_X - 10, 800 + bob, 1080)
        C.cloud(ctx, BRUNO_X - 10, 720 + bob, 2.0, col=(0.42, 0.45, 0.54))
    elif act == "explain":
        C.sign(ctx, t, "FEELING A BIT SICK", (0.36, 0.52, 0.86))
        a = C.pop(t)
        if a > 0.05:
            _tea(ctx, W / 2, 760)
    else:
        ctx.arc(W / 2, 560, 120, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.84, 0.30), lw=7)
        for k in range(10):
            a = k * math.pi / 5 + t * 0.5
            ctx.move_to(W / 2 + 150 * math.cos(a), 560 + 150 * math.sin(a))
            ctx.line_to(W / 2 + 200 * math.cos(a), 560 + 200 * math.sin(a))
        ctx.set_source_rgb(1.0, 0.84, 0.30); ctx.set_line_width(14); ctx.stroke()


def stage_duo(ctx, t, act, beat):
    C.duo(ctx, t, act, beat, ("sad", "present", (0, -1), "excited", "wave", (-0.3, 0.1)))
