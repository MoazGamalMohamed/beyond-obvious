"""IZ-021 'in hot water' - gag: Bruno relaxes in a steaming bubble bath, sure that's the idiom."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.56, 0.78, 0.82), bot=(0.46, 0.70, 0.76), floor=(0.80, 0.86, 0.90), glow=0.0),
    "hook":    dict(top=(0.56, 0.74, 0.90), bot=(0.44, 0.64, 0.86), floor=(0.78, 0.84, 0.92), glow=1.0),
    "explain": dict(top=(0.98, 0.90, 0.86), bot=(0.94, 0.80, 0.76), floor=(0.70, 0.56, 0.50), glow=0.4),
    "payoff":  dict(top=(1.00, 0.94, 0.80), bot=(0.98, 0.86, 0.66), floor=(0.70, 0.56, 0.44), glow=0.9),
}


def _tiles(ctx):
    for x in range(0, W, 120):
        for y in range(400, GROUND_Y, 120):
            ctx.rectangle(x + 3, y + 3, 114, 114); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()


def _bubbles(ctx, t, x0, x1, y, n=14, beat=None):
    for i in range(n):
        ph = (t * 0.5 + i * 0.37) % 1.0 if beat is None else ((t / beat + i * 0.25) % 1.0)
        x = x0 + (i * 71) % (x1 - x0)
        r = 14 + (i % 4) * 6
        yy = y - 260 * ph
        ctx.arc(x, yy, r * (0.6 + 0.6 * ph), 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.85 * (1 - ph)); ctx.fill_preserve()
        ctx.set_source_rgba(0.40, 0.70, 0.95, 0.6 * (1 - ph)); ctx.set_line_width(3); ctx.stroke()


def _steam(ctx, t, x, y):
    for k in range(4):
        ph = (t * 0.4 + k / 4) % 1.0
        xx = x - 150 + k * 100
        ctx.move_to(xx, y); ctx.curve_to(xx + 30, y - 80, xx - 30, y - 160, xx + 10 * math.sin(t + k), y - 240 * (0.5 + ph))
        ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - ph)); ctx.set_line_width(16); ctx.set_line_cap(1); ctx.stroke()


def _tub_front(ctx, x, y):
    D.rrect(ctx, x - 250, y - 150, 500, 140, 60); D.fill_stroke(ctx, WHITE, lw=8)
    for fx in (-190, 190):
        D.rrect(ctx, x + fx - 20, y - 20, 40, 30, 10); D.fill_stroke(ctx, (0.98, 0.80, 0.30), lw=5)
    for i in range(9):
        ctx.arc(x - 220 + i * 55, y - 150, 24 + (i % 3) * 5, math.pi, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.arc(x - 220 + i * 55, y - 150, 24 + (i % 3) * 5, math.pi * 1.1, math.pi * 1.9)
        ctx.set_source_rgba(0.40, 0.70, 0.95, 0.6); ctx.set_line_width(4); ctx.stroke()


def _duck(ctx, t, x, y):
    ctx.save(); ctx.translate(x, y + 6 * math.sin(t * 3))
    ctx.save(); ctx.scale(1.3, 0.9); ctx.arc(0, 0, 40, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, (1.0, 0.86, 0.28), lw=5)
    C.disc(ctx, 26, -40, 26, (1.0, 0.86, 0.28), lw=5)
    ctx.move_to(46, -44); ctx.line_to(74, -36); ctx.line_to(46, -28); ctx.close_path(); D.fill_stroke(ctx, (0.98, 0.56, 0.24), lw=4)
    ctx.arc(32, -48, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def _vase(ctx, x, y, broken):
    if broken:
        for k, (dx, dy, a) in enumerate(((-60, 0, -0.4), (0, 10, 0.2), (60, 0, 0.6))):
            ctx.save(); ctx.translate(x + dx, y + dy); ctx.rotate(a)
            ctx.move_to(-34, 0); ctx.line_to(-20, -60); ctx.line_to(10, -40); ctx.line_to(34, 0); ctx.close_path()
            D.fill_stroke(ctx, (0.36, 0.56, 0.90), lw=5); ctx.restore()
    else:
        ctx.move_to(x - 40, y); ctx.curve_to(x - 80, y - 80, x - 40, y - 140, x - 24, y - 170); ctx.line_to(x + 24, y - 170)
        ctx.curve_to(x + 40, y - 140, x + 80, y - 80, x + 40, y); ctx.close_path(); D.fill_stroke(ctx, (0.36, 0.56, 0.90), lw=6)
        C.flower(ctx, x - 10, y - 160, 0.9, sway=-0.2); C.flower(ctx, x + 14, y - 160, 0.8, (0.98, 0.70, 0.30), sway=0.25)


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    if act in ("gag", "hook"):
        _tiles(ctx)
        beat = 60.0 / E._TL.bpm
        _bubbles(ctx, t, 100, 1000, 1180, n=16, beat=beat if act == "hook" else None)
    elif act == "explain":
        C.sign(ctx, t, "IN TROUBLE", (0.86, 0.36, 0.36))
        if C.pop(t) > 0.05:
            _vase(ctx, W / 2, 860, True)
            C.burst(ctx, W / 2 + 230, 700, 70, "OOPS!", 34)
    else:
        D.rrect(ctx, 720, 1120, 300, 30, 8); D.fill_stroke(ctx, (0.72, 0.52, 0.36), lw=6)
        _vase(ctx, 870, 1120, False)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        _steam(ctx, t, BRUNO_X + 20, 900)
        E.bruno(ctx, t, "happy", "wave", (0.5, -0.3), dx=20, dy=-10)
        _tub_front(ctx, BRUNO_X + 20, GROUND_Y)
        _duck(ctx, t, BRUNO_X - 150, GROUND_Y - 168)
        E.kiki(ctx, t, "shock", "both_up", (-0.6, 0), dx=140)
    else:
        C.rest(ctx, t, act, beat)
