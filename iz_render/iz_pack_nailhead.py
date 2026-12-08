"""IZ-035 'hit the nail on the head' - gag: Bruno taps a nail sitting on top of a wooden head-shaped block."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.92, 0.88, 0.80), bot=(0.86, 0.80, 0.70), floor=(0.56, 0.42, 0.30), glow=0.0),
    "hook":    dict(top=(0.98, 0.86, 0.72), bot=(0.94, 0.76, 0.60), floor=(0.58, 0.42, 0.30), glow=1.0),
    "explain": dict(top=(0.90, 0.94, 0.98), bot=(0.80, 0.88, 0.96), floor=(0.54, 0.46, 0.40), glow=0.4),
    "payoff":  dict(top=(1.00, 0.94, 0.80), bot=(0.98, 0.86, 0.66), floor=(0.58, 0.44, 0.32), glow=0.9),
}
WOOD = (0.86, 0.66, 0.42)


BENCH_Y = 1120


def _bench(ctx):
    D.rrect(ctx, 560, BENCH_Y, 500, 40, 10); D.fill_stroke(ctx, (0.66, 0.46, 0.30), lw=7)
    for x in (590, 1000):
        D.rrect(ctx, x, BENCH_Y + 40, 36, GROUND_Y - BENCH_Y - 40, 6); D.fill_stroke(ctx, (0.56, 0.38, 0.26), lw=6)


def _tools(ctx):
    D.rrect(ctx, 600, 540, 420, 260, 16); D.fill_stroke(ctx, (0.80, 0.66, 0.50), lw=7)
    for k, (x, y) in enumerate(((660, 590), (760, 590), (860, 590), (960, 590))):
        ctx.arc(x, y, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.move_to(x, y); ctx.line_to(x, y + 150); ctx.set_source_rgb(*(((0.56, 0.60, 0.68), (0.92, 0.36, 0.36))[k % 2])); ctx.set_line_width(16); ctx.stroke()


def _woodhead(ctx, x, y, nail_d=0.0):
    D.rrect(ctx, x - 70, y - 30, 140, 30, 8); D.fill_stroke(ctx, WOOD, lw=6)
    C.disc(ctx, x, y - 120, 92, WOOD)
    for sgn in (-1, 1):
        ctx.arc(x + sgn * 30, y - 130, 10, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(x - 22, y - 86); ctx.curve_to(x - 8, y - 76, x + 8, y - 76, x + 22, y - 86); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(x + 40, y - 160, 30, 3.6, 5.0); ctx.set_source_rgba(*INK, 0.3); ctx.set_line_width(4); ctx.stroke()
    ny = y - 212 + 26 * nail_d
    ctx.rectangle(x - 6, ny, 12, 90 - 26 * nail_d); ctx.set_source_rgb(0.62, 0.66, 0.72); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    D.rrect(ctx, x - 24, ny - 12, 48, 14, 5); D.fill_stroke(ctx, (0.70, 0.74, 0.80), lw=4)
    return ny - 12


def mallet(ctx, x, y, ang, L=200):
    """Handle from the paw (x, y); the head's striking face sits L px away along angle ang (0 = straight up)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    D.rrect(ctx, -10, -L + 30, 20, L - 10, 8); D.fill_stroke(ctx, (0.80, 0.58, 0.36), lw=5)
    D.rrect(ctx, -30, -L - 20, 120, 60, 14); D.fill_stroke(ctx, (0.92, 0.36, 0.36), lw=6)
    ctx.restore()


def target(ctx, x, y, r):
    for k, col in enumerate(((0.92, 0.30, 0.32), WHITE, (0.92, 0.30, 0.32), WHITE, (0.92, 0.30, 0.32))):
        C.disc(ctx, x, y, r * (1 - k * 0.19), col, lw=5)


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    beat = 60.0 / E._TL.bpm
    if act == "explain":
        C.sign(ctx, t, "EXACTLY RIGHT", (0.86, 0.30, 0.32))
        if C.pop(t) > 0.05:
            target(ctx, W / 2, 800, 140 * C.pop(t))
            ctx.move_to(W / 2 + 200, 640); ctx.line_to(W / 2 + 6, 796); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
        return
    _tools(ctx)
    _bench(ctx)
    if act == "hook":
        ph = (t / beat) % 1.0
        _woodhead(ctx, 820, BENCH_Y, nail_d=min(1.0, ph * 3))
    elif act == "payoff":
        target(ctx, 820, 900, 110)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        tap = max(0.0, math.sin(t * 4)) ** 4
        top = _woodhead(ctx, 780, BENCH_Y, nail_d=0.3 + 0.4 * tap)
        E.bruno(ctx, t, "excited", "up", (0.9, -0.6))
        x, y = C.bruno_paw(t, "up", 1)
        y += 6 * math.sin(t * 6 + 92)
        vx, vy = 780 - x, top - 20 - y
        L = math.hypot(vx, vy)
        ang = math.atan2(vx, -vy) - 0.55 * (1 - tap)
        mallet(ctx, x, y, ang, L)
        if tap > 0.5:
            C.burst(ctx, 930, 860, 62, "TAP!", 34)
        E.kiki(ctx, t, "excited", "both_up", (-0.4, 0.4), dx=120, dy=-760, scale=0.6)
    else:
        C.rest(ctx, t, act, beat)
