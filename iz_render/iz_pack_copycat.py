"""IZ-020 'copycat' - gag: Bruno copies a cat's every move, tilt for tilt."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.98, 0.90, 0.92), bot=(0.94, 0.80, 0.86), floor=(0.62, 0.48, 0.50), glow=0.0),
    "hook":    dict(top=(1.00, 0.86, 0.90), bot=(0.96, 0.74, 0.82), floor=(0.64, 0.48, 0.52), glow=1.0),
    "explain": dict(top=(0.92, 0.92, 0.98), bot=(0.82, 0.84, 0.96), floor=(0.56, 0.50, 0.58), glow=0.4),
    "payoff":  dict(top=(1.00, 0.94, 0.78), bot=(0.98, 0.84, 0.64), floor=(0.64, 0.50, 0.40), glow=0.9),
}
CAT_X = 720


def _cat(ctx, t, x, ang, s=4.2):
    ctx.save(); ctx.translate(x, GROUND_Y - 25 * s); ctx.rotate(ang); ctx.scale(-1, 1)
    E.mini_pet(ctx, "cat", 1.0, s)
    ctx.restore()


def _mirror(ctx, x, y):
    D.rrect(ctx, x - 150, y - 230, 300, 460, 150); D.fill_stroke(ctx, (0.80, 0.90, 0.98), lw=10)
    ctx.move_to(x - 70, y - 120); ctx.line_to(x - 10, y - 180); ctx.move_to(x - 70, y - 60); ctx.line_to(x + 30, y - 160)
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(10); ctx.stroke()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    C.wall_window(ctx, 640, 560, 300, 300)
    if act == "explain":
        C.sign(ctx, t, "COPIES OTHERS", (0.80, 0.36, 0.56), y=420)
        a = C.pop(t)
        if a > 0.05:
            for k, sx in enumerate((-1, 1)):
                ctx.save(); ctx.translate(W / 2 + sx * 120, 760); ctx.scale(sx * 2.6 * a, 2.6 * a)
                E.mini_pet(ctx, "cat", 1.0, 1.0); ctx.restore()
            D.text(ctx, "=", W / 2, 780, 90, (0.80, 0.36, 0.56), WHITE, sw=0)
    elif act == "payoff":
        for k in range(8):
            ang = k * math.pi / 4 + t
            C.heart(ctx, W / 2 + 420 * math.cos(ang), 1000 + 80 * math.sin(ang), 0.8, a=0.85)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        ang = 0.22 * math.sin(t * 2 * math.pi / (2 * beat))
        _cat(ctx, t, CAT_X, ang)
        C.tilted(ctx, ang, BRUNO_X - 20, GROUND_Y,
                 lambda: E.bruno(ctx, t, "happy", "wave", (0.6, 0), dx=-20))
        E.kiki(ctx, t, "sly", "chin", (-0.6, 0), dx=270, scale=0.86)
    elif act == "hook":
        ang = 0.2 * math.sin(t * 2 * math.pi / (2 * beat))
        C.tilted(ctx, ang, BRUNO_X, GROUND_Y, lambda: E.bruno(ctx, t, "excited", "wave", (0.3, -0.1), dx=-30))
        C.tilted(ctx, ang, E.KIKI_X, GROUND_Y, lambda: E.kiki(ctx, t, "excited", "both_up", (0, -0.1), dx=30))
    elif act == "payoff":
        spin = 0.3 * math.sin(t * 5)
        C.tilted(ctx, spin, BRUNO_X, GROUND_Y, lambda: E.bruno(ctx, t, "excited", "both_up", (0, -0.2), dy=-30 * abs(math.sin(t * 5))))
        E.kiki(ctx, t, "happy", "up", (-0.3, 0))
    else:
        C.rest(ctx, t, act, beat)
