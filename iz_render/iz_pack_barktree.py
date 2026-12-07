"""IZ-012 'barking up the wrong tree' - gag: Bruno barks at an empty tree; the cat waves from the other one."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.70, 0.88, 0.98), bot=(0.88, 0.96, 0.98), floor=(0.40, 0.68, 0.36), glow=0.0),
    "hook":    dict(top=(0.76, 0.90, 1.00), bot=(0.92, 0.98, 1.00), floor=(0.44, 0.72, 0.38), glow=1.0),
    "explain": dict(top=(0.84, 0.92, 0.98), bot=(0.94, 0.97, 0.98), floor=(0.42, 0.68, 0.38), glow=0.4),
    "payoff":  dict(top=(1.00, 0.88, 0.70), bot=(0.99, 0.94, 0.84), floor=(0.46, 0.70, 0.36), glow=0.7),
}


def _tree(ctx, t, x, shake=0.0):
    D.rrect(ctx, x - 40, 640, 80, 420, 20); D.fill_stroke(ctx, (0.55, 0.38, 0.24), lw=7)
    dx = shake * 10 * math.sin(t * 14)
    for ox, oy, r in ((-90, 560, 120), (90, 560, 120), (0, 450, 140), (0, 620, 110)):
        ctx.arc(x + ox + dx, oy, r, 0, 2 * math.pi); D.fill_stroke(ctx, (0.30, 0.66, 0.34), lw=7)


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    shake = P["glow"] if act == "hook" else (1.0 if act == "gag" else 0.0)
    _tree(ctx, t, 230, shake)
    _tree(ctx, t, 850, 0.0)
    ctx.save(); ctx.translate(850, 470); E.mini_pet(ctx, "cat", 1.0, 2.0); ctx.restore()
    if act == "gag":
        C.burst(ctx, 520, 600, 100, "WOOF!", size=42)
    elif act == "explain":
        C.sign(ctx, t, "WRONG IDEA", (0.86, 0.36, 0.36), y=860)
    elif act == "payoff":
        C.burst(ctx, 850, 250, 90, "HERE!", size=38, fill=(0.80, 0.95, 0.70), col=(0.16, 0.50, 0.22))


def stage_duo(ctx, t, act, beat):
    C.duo(ctx, t, act, beat, ("excited", "point", (-0.6, -0.8), "excited", "wave", (0.4, -0.4)))
