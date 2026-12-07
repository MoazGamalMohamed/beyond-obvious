"""IZ-019 'night owl' - gag: Bruno sticks on feathers and copies the owl at the moonlit window."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.12, 0.14, 0.32), bot=(0.24, 0.24, 0.46), floor=(0.40, 0.30, 0.34), glow=0.0),
    "hook":    dict(top=(0.14, 0.14, 0.38), bot=(0.28, 0.24, 0.52), floor=(0.42, 0.30, 0.36), glow=1.0),
    "explain": dict(top=(0.20, 0.22, 0.44), bot=(0.34, 0.34, 0.58), floor=(0.44, 0.32, 0.38), glow=0.4),
    "payoff":  dict(top=(0.16, 0.18, 0.40), bot=(0.30, 0.28, 0.54), floor=(0.42, 0.30, 0.36), glow=0.8),
}
OWL = (0.62, 0.44, 0.30)


def _owl(ctx, t, x, y, s=1.0, wink=False, blink=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.0, 1.25); ctx.arc(0, 0, 80, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, OWL, lw=6)
    ctx.save(); ctx.scale(1.0, 1.2); ctx.arc(0, 26, 50, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, (0.92, 0.82, 0.62), lw=4)
    for sgn in (-1, 1):
        ctx.move_to(sgn * 30, -88); ctx.line_to(sgn * 64, -140); ctx.line_to(sgn * 72, -78); ctx.close_path(); D.fill_stroke(ctx, OWL, lw=5)
        ctx.arc(sgn * 34, -36, 30, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.86, 0.30), lw=5)
        if wink and sgn > 0:
            ctx.move_to(sgn * 34 - 18, -36); ctx.line_to(sgn * 34 + 18, -36); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        else:
            ctx.save(); ctx.translate(sgn * 34, -36); ctx.scale(1, max(0.12, blink)); ctx.arc(0, 0, 14, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(-12, -8); ctx.line_to(12, -8); ctx.line_to(0, 14); ctx.close_path(); D.fill_stroke(ctx, (0.98, 0.64, 0.24), lw=4)
    ctx.restore()


def _branch(ctx, x0, y, x1):
    ctx.move_to(x0, y); ctx.line_to(x1, y - 20); ctx.set_source_rgb(*INK); ctx.set_line_width(30); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(x0, y); ctx.line_to(x1, y - 20); ctx.set_source_rgb(0.46, 0.32, 0.22); ctx.set_line_width(20); ctx.stroke()


def _window(ctx, t, beat):
    D.rrect(ctx, 150, 300, 780, 640, 30); D.fill_stroke(ctx, (0.08, 0.10, 0.26), lw=10)
    ctx.save(); D.rrect(ctx, 150, 300, 780, 640, 30); ctx.clip()
    C.stars(ctx, t, beat, n=18, y1=900)
    ctx.arc(780, 430, 70, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.96, 0.78); ctx.fill()
    ctx.restore()


def _feathers(ctx, t, x, y):
    for k, (fx, fy, a) in enumerate(((-120, -170, -2.4), (120, -170, -0.7), (-128, -110, -2.8), (128, -110, -0.3), (0, -340, -1.57))):
        ctx.save(); ctx.translate(x + fx, y + fy); ctx.rotate(a + 0.12 * math.sin(t * 9 + k))
        ctx.save(); ctx.scale(60, 18); ctx.arc(0.8, 0, 1, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, OWL, lw=4)
        ctx.move_to(0, 0); ctx.line_to(96, 0); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(3); ctx.stroke()
        ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    beat = 60.0 / E._TL.bpm
    _window(ctx, t, beat if act == "hook" else 1.4)
    _branch(ctx, 150, 820, 760)
    bl = 0.1 if ((t / beat) % 2.0 < 0.12 and act == "hook") or (t % 3.3 < 0.12) else 1.0
    if act in ("gag", "hook"):
        _owl(ctx, t, 600, 700, 0.9, blink=bl)
    elif act == "explain":
        C.sign(ctx, t, "STAYS UP LATE", (0.40, 0.36, 0.80), y=215, w=560)
        _owl(ctx, t, 600, 700, 0.9, blink=bl)
    else:
        _owl(ctx, t, 600, 700, 0.9, wink=(t % 2.0) < 1.0)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        bx, by = C.bruno_at(t, 0, 0, dx=-30)
        _feathers(ctx, t, bx, by)
        E.bruno(ctx, t, "excited", "up", (0.6, -0.7), dx=-30)
        E.kiki(ctx, t, "wise", "rest", (-0.5, -0.2), dx=40)
    elif act == "payoff":
        C.rest(ctx, t, act, beat)
        C.zzz(ctx, t, BRUNO_X + 60, 960, n=3, size=50)
    else:
        C.rest(ctx, t, act, beat)
