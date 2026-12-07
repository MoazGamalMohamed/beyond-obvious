"""IZ-033 'dog days of summer' - gag: Bruno pants under a blazing sun, sure the hot days are named after him."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(1.00, 0.80, 0.50), bot=(1.00, 0.90, 0.66), floor=(0.84, 0.70, 0.40), glow=0.0),
    "hook":    dict(top=(1.00, 0.70, 0.46), bot=(1.00, 0.86, 0.60), floor=(0.84, 0.66, 0.38), glow=1.0),
    "explain": dict(top=(0.10, 0.14, 0.34), bot=(0.22, 0.26, 0.50), floor=(0.40, 0.42, 0.36), glow=0.4),
    "payoff":  dict(top=(0.80, 0.94, 1.00), bot=(0.92, 0.98, 1.00), floor=(0.56, 0.74, 0.44), glow=0.9),
}


def _heat(ctx, t, beat=None, y0=900):
    for k in range(5):
        y = y0 + k * 80
        amp = 10 + (8 * max(0.0, math.cos((t / beat) % 1.0 * 2 * math.pi)) if beat else 0)
        ctx.move_to(0, y)
        for x in range(0, W + 20, 20):
            ctx.line_to(x, y + amp * math.sin(x * 0.03 + t * 4 + k))
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(5); ctx.stroke()


def _tongue(ctx, t, dx):
    x, y = C.bruno_at(t, 0, -170, dx=dx)
    ln = 40 + 14 * abs(math.sin(t * 9))
    D.rrect(ctx, x - 20, y, 40, ln, 20); D.fill_stroke(ctx, (1.0, 0.50, 0.56), lw=5)
    ctx.move_to(x, y + 10); ctx.line_to(x, y + ln - 14); ctx.set_source_rgba(*INK, 0.4); ctx.set_line_width(3); ctx.stroke()


def _star(ctx, t, x, y, r):
    for k in range(3, 0, -1):
        ctx.arc(x, y, r + 30 * k, 0, 2 * math.pi); ctx.set_source_rgba(0.80, 0.90, 1.0, 0.08); ctx.fill()
    ctx.move_to(x, y - r)
    for k in range(1, 10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        ctx.line_to(x + rr * math.cos(a), y + rr * math.sin(a))
    ctx.close_path(); D.fill_stroke(ctx, (0.90, 0.96, 1.0), lw=6)


def _lemonade(ctx, x, y):
    ctx.move_to(x - 44, y - 150); ctx.line_to(x + 44, y - 150); ctx.line_to(x + 34, y); ctx.line_to(x - 34, y); ctx.close_path()
    ctx.set_source_rgb(1.0, 0.92, 0.46); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(x + 16, y - 140); ctx.line_to(x + 50, y - 220); ctx.set_source_rgb(0.92, 0.36, 0.40); ctx.set_line_width(8); ctx.stroke()
    ctx.arc(x - 40, y - 150, 26, math.pi, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.90, 0.30), lw=5)


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    beat = 60.0 / E._TL.bpm
    if act in ("gag", "hook"):
        C.sun(ctx, t, 800, 560, 130, col=(1.0, 0.70, 0.20))
        _heat(ctx, t, beat if act == "hook" else None)
        for x in (120, 960):
            ctx.move_to(x, GROUND_Y); ctx.curve_to(x - 10, 1200, x + 30, 1180, x + 10, 1140)
            ctx.set_source_rgb(0.70, 0.56, 0.24); ctx.set_line_width(8); ctx.stroke()
    elif act == "explain":
        C.stars(ctx, t, None, n=24, y1=1100)
        C.sign(ctx, t, "SIRIUS, THE DOG STAR", (0.30, 0.40, 0.80), y=420, w=700)
        if C.pop(t) > 0.05:
            _star(ctx, t, W / 2, 800, 110 * C.pop(t))
    else:
        C.sun(ctx, t, 900, 380, 70)
        _lemonade(ctx, 960, GROUND_Y - 10)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "excited", "present", (0.4, -0.6), dx=-30)
        _tongue(ctx, t, -30)
        for k in range(2):
            C.drop(ctx, BRUNO_X - 150 + 40 * k, 1010 + 20 * math.sin(t * 5 + k), 0.9, (0.55, 0.80, 1.0))
        C.burst(ctx, BRUNO_X - 220, 860, 80, "MINE?!", 36)
        E.kiki(ctx, t, "sly", "chin", (-0.5, 0), dx=60)
    else:
        C.rest(ctx, t, act, beat)
