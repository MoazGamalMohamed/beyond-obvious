"""IZ-010 'hit the hay' - gag: Bruno drags a real hay bale into the bedroom."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.20, 0.24, 0.44), bot=(0.30, 0.32, 0.54), floor=(0.46, 0.36, 0.40), glow=0.2),
    "hook":    dict(top=(0.16, 0.18, 0.40), bot=(0.28, 0.26, 0.52), floor=(0.42, 0.34, 0.40), glow=1.0),
    "explain": dict(top=(0.22, 0.26, 0.48), bot=(0.34, 0.34, 0.58), floor=(0.48, 0.38, 0.42), glow=0.6),
    "payoff":  dict(top=(0.14, 0.16, 0.36), bot=(0.24, 0.24, 0.48), floor=(0.40, 0.32, 0.38), glow=0.8),
}
HAY = (0.96, 0.80, 0.36)


def _stars(ctx, t, glow):
    for i in range(16):
        x, y = (i * 137) % W, 120 + (i * 89) % 520
        a = 0.35 + 0.65 * glow * abs(math.sin(t * 2 + i))
        ctx.arc(x, y, 6 + (i % 3) * 2, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 0.85, a); ctx.fill()


def _moon(ctx, x, y):
    ctx.arc(x, y, 80, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.95, 0.75); ctx.fill()


def _bale(ctx, t, cx, cy, s=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    D.rrect(ctx, -170, -100, 340, 200, 26); D.fill_stroke(ctx, HAY, lw=7)
    ctx.set_source_rgba(0.70, 0.52, 0.18, 0.8); ctx.set_line_width(4)
    for i in range(14):
        x = -150 + i * 23
        ctx.move_to(x, -90); ctx.line_to(x + 10 * math.sin(i), 90); ctx.stroke()
    for x in (-80, 80):
        ctx.rectangle(x - 8, -100, 16, 200); ctx.set_source_rgb(0.55, 0.30, 0.20); ctx.fill()
    for i in range(6):
        a = i * 1.1 + t
        ctx.move_to(-170 + i * 60, -100); ctx.line_to(-180 + i * 60 + 20 * math.cos(a), -140)
        ctx.set_source_rgb(*HAY); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def _bed(ctx, cx, cy, s=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    D.rrect(ctx, -230, -40, 460, 110, 20); D.fill_stroke(ctx, (0.46, 0.60, 0.95), lw=7)
    D.rrect(ctx, -210, -90, 150, 70, 30); D.fill_stroke(ctx, WHITE, lw=6)
    D.rrect(ctx, -250, -140, 40, 220, 14); D.fill_stroke(ctx, (0.60, 0.42, 0.30), lw=6)
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    _stars(ctx, t, P["glow"])
    if act == "gag":
        _bale(ctx, t, W / 2 + 40, 820, 1.15)
    elif act == "hook":
        _moon(ctx, 840, 300)
    elif act == "explain":
        _moon(ctx, 840, 300)
        C.sign(ctx, t, "GO TO SLEEP", (0.40, 0.36, 0.80), y=540)
        if C.pop(t) > 0.05:
            _bed(ctx, W / 2, 820, 0.9)
    else:
        _moon(ctx, 840, 300)
        _bed(ctx, W / 2, 860, 1.0)
        C.zzz(ctx, t, W / 2 - 120, 760)


def stage_duo(ctx, t, act, beat):
    C.duo(ctx, t, act, beat, ("excited", "both_up", (0.3, -0.2), "shock", "present", (-0.3, 0)))
