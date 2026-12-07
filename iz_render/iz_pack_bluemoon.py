"""IZ-015 'once in a blue moon' - gag: Bruno camps all night with a telescope, waiting for the moon to turn blue."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.10, 0.12, 0.30), bot=(0.22, 0.24, 0.46), floor=(0.24, 0.38, 0.30), glow=0.0),
    "hook":    dict(top=(0.12, 0.14, 0.36), bot=(0.26, 0.26, 0.52), floor=(0.26, 0.40, 0.32), glow=1.0),
    "explain": dict(top=(0.16, 0.20, 0.42), bot=(0.30, 0.34, 0.58), floor=(0.28, 0.42, 0.34), glow=0.3),
    "payoff":  dict(top=(0.12, 0.20, 0.46), bot=(0.24, 0.36, 0.64), floor=(0.24, 0.40, 0.34), glow=0.9),
}


def _moon(ctx, t, x, y, r, blue=0.0):
    col = (1.0 - 0.45 * blue, 0.96 - 0.22 * blue, 0.78 + 0.22 * blue)
    for k in range(4, 0, -1):
        ctx.arc(x, y, r + k * 22, 0, 2 * math.pi); ctx.set_source_rgba(*col, 0.06 + 0.05 * blue); ctx.fill()
    C.disc(ctx, x, y, r, col)
    for cx, cy, cr in ((-30, -20, 18), (28, 18, 24), (-10, 40, 12)):
        ctx.arc(x + cx, y + cy, cr, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.10); ctx.fill()


def _telescope(ctx, x, y):
    for a in (-0.35, 0.0, 0.35):
        ctx.move_to(x, y - 150); ctx.line_to(x + 150 * math.sin(a), y)
    ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    ctx.save(); ctx.translate(x, y - 160); ctx.rotate(-0.75)
    D.rrect(ctx, -40, -26, 190, 52, 16); D.fill_stroke(ctx, (0.92, 0.36, 0.34), lw=6)
    D.rrect(ctx, 140, -34, 40, 68, 10); D.fill_stroke(ctx, (0.98, 0.84, 0.40), lw=6)
    ctx.restore()


def _calendar(ctx, t, x, y):
    a = C.pop(t)
    if a <= 0.02:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    D.rrect(ctx, -170, -150, 340, 300, 22); D.fill_stroke(ctx, WHITE, lw=7)
    D.rrect(ctx, -170, -150, 340, 70, 22); D.fill_stroke(ctx, (0.90, 0.34, 0.36), lw=7)
    for i in range(20):
        cx, cy = -128 + (i % 5) * 64, -40 + (i // 5) * 50
        ctx.arc(cx, cy, 9, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
    ctx.arc(-128 + 3 * 64, -40 + 2 * 50, 24, 0, 2 * math.pi); ctx.set_source_rgb(0.34, 0.52, 0.96); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    beat = 60.0 / E._TL.bpm
    C.stars(ctx, t, beat if act == "hook" else None, n=30, y1=1000)
    ctx.move_to(0, GROUND_Y); ctx.curve_to(260, 1180, 820, 1180, W, GROUND_Y); ctx.line_to(W, GROUND_Y + 2); ctx.line_to(0, GROUND_Y + 2)
    ctx.close_path(); ctx.set_source_rgb(*P["floor"]); ctx.fill()
    if act in ("gag", "hook"):
        _moon(ctx, t, 820, 520, 120, 0.0)
        _telescope(ctx, BRUNO_X + 140, 1240)
    elif act == "explain":
        C.sign(ctx, t, "VERY RARELY", (0.34, 0.52, 0.96))
        _calendar(ctx, t, W / 2, 780)
    else:
        _moon(ctx, t, W / 2, 930, 95, 1.0)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "excited", "chin", (0.7, -1), dx=-70)
        E.kiki(ctx, t, "sad", "rest", (-0.3, 0.2), dx=180)
        C.zzz(ctx, t, E.KIKI_X + 260, 1000, n=3, size=52)
    else:
        C.rest(ctx, t, act, beat)
