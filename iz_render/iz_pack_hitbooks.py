"""IZ-009 'hit the books' - gag: Bruno boxes a tower of books."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.96, 0.90, 0.80), bot=(0.90, 0.80, 0.66), floor=(0.62, 0.44, 0.30), glow=0.0),
    "hook":    dict(top=(1.00, 0.88, 0.70), bot=(0.98, 0.78, 0.58), floor=(0.66, 0.46, 0.30), glow=1.0),
    "explain": dict(top=(0.88, 0.92, 0.98), bot=(0.78, 0.84, 0.94), floor=(0.60, 0.46, 0.34), glow=0.5),
    "payoff":  dict(top=(1.00, 0.92, 0.74), bot=(0.98, 0.82, 0.60), floor=(0.66, 0.48, 0.32), glow=0.8),
}
BOOKS = [(0.90, 0.36, 0.36), (0.36, 0.62, 0.92), (0.98, 0.78, 0.30), (0.42, 0.74, 0.46), (0.70, 0.46, 0.86)]


def _tower(ctx, t, cx, base, hop=0.0):
    for i, col in enumerate(BOOKS):
        dy = -hop * abs(math.sin(t * 4 + i)) * 30
        wob = 0.04 * math.sin(t * 3 + i) if hop else 0.0
        ctx.save(); ctx.translate(cx + (i % 2) * 16 - 8, base - i * 70 + dy); ctx.rotate(wob)
        D.rrect(ctx, -130, -32, 260, 64, 10); D.fill_stroke(ctx, col, lw=6)
        ctx.rectangle(-110, -10, 220, 8); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
        ctx.restore()


def _glove(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 60, 0, 2 * math.pi); D.fill_stroke(ctx, (0.90, 0.22, 0.24), lw=7)
    D.rrect(ctx, -40, 40, 80, 50, 12); D.fill_stroke(ctx, WHITE, lw=6)
    ctx.restore()


def _open_book(ctx, cx, cy, s=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    for sg in (-1, 1):
        ctx.move_to(0, 0); ctx.curve_to(sg * 60, -30, sg * 150, -30, sg * 190, -10)
        ctx.line_to(sg * 190, 120); ctx.curve_to(sg * 150, 100, sg * 60, 100, 0, 130); ctx.close_path()
        D.fill_stroke(ctx, (1.0, 0.98, 0.92), lw=6)
        for k in range(3):
            ctx.move_to(sg * 40, 20 + k * 30); ctx.line_to(sg * 160, 15 + k * 30)
            ctx.set_source_rgba(*INK, 0.3); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    if act == "gag":
        _tower(ctx, t, 770, 900)
        jab = 40 * max(0.0, math.sin(t * 6))
        _glove(ctx, 560 + jab, 760, 1.0)
        C.burst(ctx, 820, 470, 110, "POW!", size=46)
    elif act == "hook":
        _tower(ctx, t, W / 2, 900, hop=P["glow"])
    elif act == "explain":
        C.sign(ctx, t, "STUDY HARD", (0.30, 0.50, 0.86))
        if C.pop(t) > 0.05:
            _open_book(ctx, W / 2, 680)
    else:
        _open_book(ctx, W / 2, 640, 1.2)


def stage_duo(ctx, t, act, beat):
    C.duo(ctx, t, act, beat, ("excited", "point", (0.6, -0.2), "shock", "both_up", (0.3, 0)))
