"""IZ-011 'let sleeping dogs lie' - gag: Bruno tiptoes past a row of snoring puppies."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.18, 0.22, 0.42), bot=(0.30, 0.36, 0.56), floor=(0.30, 0.46, 0.34), glow=0.3),
    "hook":    dict(top=(0.16, 0.20, 0.40), bot=(0.28, 0.32, 0.54), floor=(0.28, 0.44, 0.32), glow=1.0),
    "explain": dict(top=(0.22, 0.26, 0.48), bot=(0.34, 0.38, 0.60), floor=(0.32, 0.48, 0.36), glow=0.6),
    "payoff":  dict(top=(0.20, 0.24, 0.46), bot=(0.32, 0.36, 0.58), floor=(0.30, 0.46, 0.34), glow=0.8),
}


def _pups(ctx, t, y, s=1.0):
    for i, x in enumerate((250, 540, 830)):
        br = 1.0 + 0.04 * math.sin(t * 2.4 + i)
        ctx.save(); ctx.translate(x, y); ctx.scale(br * s, s)
        E.mini_pet(ctx, "dog", 1.0, 2.4)
        ctx.restore()
        C.zzz(ctx, t + i * 0.4, x + 30, y - 120, n=2, size=64)


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    ctx.arc(900, 430, 70, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.95, 0.75); ctx.fill()
    if act in ("gag", "hook", "payoff"):
        _pups(ctx, t, 860, 1.0)
    else:
        C.sign(ctx, t, "LEAVE IT BE", (0.40, 0.36, 0.80), y=520)
        _pups(ctx, t, 860, 0.8)


def stage_duo(ctx, t, act, beat):
    C.duo(ctx, t, act, beat, ("shock", "both_up", (0.4, 0.4), "wise", "present", (-0.4, 0.2)))
