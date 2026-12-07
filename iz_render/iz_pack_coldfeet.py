"""IZ-017 'cold feet' - gag: at the diving board, Bruno's feet are frozen in two ice blocks."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.80, 0.92, 0.98), bot=(0.60, 0.82, 0.94), floor=(0.86, 0.92, 0.96), glow=0.0),
    "hook":    dict(top=(0.74, 0.88, 1.00), bot=(0.56, 0.78, 0.96), floor=(0.84, 0.90, 0.96), glow=1.0),
    "explain": dict(top=(0.98, 0.92, 0.84), bot=(0.94, 0.84, 0.74), floor=(0.86, 0.90, 0.94), glow=0.4),
    "payoff":  dict(top=(0.84, 0.96, 1.00), bot=(0.56, 0.84, 0.96), floor=(0.84, 0.92, 0.96), glow=0.9),
}


def _pool(ctx, t, splash=0.0):
    ctx.rectangle(0, 880, W, 300); ctx.set_source_rgb(0.30, 0.66, 0.92); ctx.fill()
    for i in range(7):
        y = 920 + i * 40
        ctx.move_to(0, y)
        for x in range(0, W + 40, 40):
            ctx.line_to(x, y + 6 * math.sin(x * 0.03 + t * 2 + i))
        ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(0, 1180, W, 120); ctx.set_source_rgb(0.92, 0.96, 0.98); ctx.fill()
    for x in range(0, W, 90):
        ctx.move_to(x, 1180); ctx.line_to(x, 1300)
    ctx.set_source_rgba(*INK, 0.12); ctx.set_line_width(3); ctx.stroke()
    # diving board + ladder
    D.rrect(ctx, 40, 830, 520, 34, 12); D.fill_stroke(ctx, (0.98, 0.92, 0.70), lw=6)
    D.rrect(ctx, 60, 864, 40, 320, 8); D.fill_stroke(ctx, (0.80, 0.84, 0.90), lw=6)
    if splash > 0:
        for k in range(9):
            a = math.pi * (0.1 + 0.8 * k / 8)
            C.drop(ctx, 820 + 160 * math.cos(a) * splash, 900 - 220 * math.sin(a) * splash, 1.3)


def _ice(ctx, t, x, y):
    for fx in (-42, 42):
        D.rrect(ctx, x + fx - 52, y - 70, 104, 86, 14)
        ctx.set_source_rgba(0.80, 0.94, 1.0, 0.78); ctx.fill_preserve()
        ctx.set_source_rgba(0.30, 0.52, 0.70, 0.9); ctx.set_line_width(5); ctx.stroke()
        ctx.move_to(x + fx - 34, y - 54); ctx.line_to(x + fx - 10, y - 54)
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(6); ctx.stroke()


def _flakes(ctx, t, n=22):
    for i in range(n):
        x = (i * 151 + 40 * math.sin(t + i)) % W
        y = (i * 97 + t * (90 + (i % 4) * 30)) % 1200
        s = 8 + (i % 3) * 4
        for k in range(3):
            a = k * math.pi / 3
            ctx.move_to(x - s * math.cos(a), y - s * math.sin(a)); ctx.line_to(x + s * math.cos(a), y + s * math.sin(a))
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(3); ctx.stroke()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    if act == "explain":
        C.sign(ctx, t, "TOO NERVOUS TO GO", (0.30, 0.56, 0.86))
        a = C.pop(t)
        if a > 0.05:
            D.rrect(ctx, W / 2 - 150, 640, 300, 190, 30); D.fill_stroke(ctx, (0.98, 0.56, 0.42), lw=7)
            for k in range(3):
                ctx.move_to(W / 2 - 150, 680 + k * 50); ctx.line_to(W / 2 + 150, 680 + k * 50)
            ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(10); ctx.stroke()
        return
    _pool(ctx, t, splash=(0.6 + 0.4 * math.sin(t * 3)) if act == "payoff" else 0.0)
    if act in ("gag", "hook"):
        _flakes(ctx, t)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        shiver = 4 * math.sin(t * 40)
        E.bruno(ctx, t, "panic", "both_up", (0.5, 0.6), dx=-20 + shiver)
        E.kiki(ctx, t, "excited", "wave", (-0.4, 0), dx=30)
        _ice(ctx, t, BRUNO_X - 20, GROUND_Y)
        C.burst(ctx, BRUNO_X - 200, 960, 80, "BRRR!", 36, fill=(0.86, 0.96, 1.0), col=(0.20, 0.44, 0.74))
    else:
        C.rest(ctx, t, act, beat)
