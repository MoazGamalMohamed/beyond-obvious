"""IZ-031 'cry over spilled milk' - gag: Bruno sobs dramatically over one tiny puddle of milk."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.86, 0.90, 0.96), bot=(0.76, 0.82, 0.92), floor=(0.82, 0.76, 0.66), glow=0.0),
    "hook":    dict(top=(0.84, 0.92, 1.00), bot=(0.72, 0.84, 0.98), floor=(0.80, 0.74, 0.64), glow=1.0),
    "explain": dict(top=(0.94, 0.96, 0.88), bot=(0.86, 0.90, 0.78), floor=(0.80, 0.74, 0.62), glow=0.4),
    "payoff":  dict(top=(1.00, 0.94, 0.80), bot=(0.98, 0.86, 0.66), floor=(0.82, 0.74, 0.60), glow=0.9),
}
MILK = (0.99, 0.99, 0.97)


def glass(ctx, x, y, s=1.0, ang=0.0, full=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(-46, -150); ctx.line_to(46, -150); ctx.line_to(36, 0); ctx.line_to(-36, 0); ctx.close_path()
    ctx.set_source_rgba(0.86, 0.95, 1.0, 0.8); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    if full:
        ctx.move_to(-42, -110); ctx.line_to(42, -110); ctx.line_to(36, -4); ctx.line_to(-36, -4); ctx.close_path()
        ctx.set_source_rgb(*MILK); ctx.fill()
    ctx.restore()


def _puddle(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s * 0.35)
    ctx.move_to(-90, 0)
    for k in range(9):
        a = math.pi + k * math.pi / 8
        ctx.line_to(90 * math.cos(a) + 12 * math.sin(k * 2.1), 90 * math.sin(a) * -1)
    ctx.close_path(); ctx.set_source_rgb(*MILK); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.7); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()


def _tears(ctx, t, dx):
    for sgn in (-1, 1):
        ex, ey = C.bruno_at(t, sgn * 34, -228, dx=dx)
        for k in range(3):
            ph = (t * 1.6 + k / 3) % 1.0
            C.drop(ctx, ex + sgn * (30 + 90 * ph), ey + 160 * ph * ph, 0.8, (0.50, 0.76, 1.0), a=1 - 0.5 * ph)


def _counter(ctx):
    D.rrect(ctx, 560, 900, 520, 400, 12); D.fill_stroke(ctx, (0.96, 0.92, 0.84), lw=7)
    D.rrect(ctx, 540, 880, 560, 40, 10); D.fill_stroke(ctx, (0.62, 0.46, 0.36), lw=7)
    for x in (600, 830):
        D.rrect(ctx, x, 960, 200, 300, 10); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(5); ctx.stroke()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    beat = 60.0 / E._TL.bpm
    if act in ("gag", "hook", "payoff"):
        _counter(ctx)
    if act == "gag":
        glass(ctx, 220, GROUND_Y - 20, 0.7, ang=-1.45, full=False)
        _puddle(ctx, 150, GROUND_Y - 10, 1.1)
    elif act == "hook":
        for k in range(5):
            ph = ((t / beat) + k / 5) % 1.0
            C.drop(ctx, 140 + 200 * k, 380 + 700 * ph, 1.6, MILK, a=1 - 0.4 * ph)
    elif act == "explain":
        C.sign(ctx, t, "YOU CAN'T CHANGE IT", (0.36, 0.52, 0.86), w=700)
        if C.pop(t) > 0.05:
            ctx.save(); ctx.translate(W / 2, 760); ctx.rotate(0.3)
            D.rrect(ctx, -14, -180, 28, 300, 8); D.fill_stroke(ctx, (0.80, 0.56, 0.36), lw=6)
            ctx.restore()
            D.rrect(ctx, W / 2 + 10, 880, 160, 60, 14); D.fill_stroke(ctx, (0.40, 0.66, 0.94), lw=6)
    else:
        glass(ctx, 820, 880, 1.0)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        sob = 6 * math.sin(t * 14)
        E.bruno(ctx, t, "sad", "both_up", (-0.4, 0.8), dx=40, dy=sob)
        _tears(ctx, t, 40)
        C.burst(ctx, BRUNO_X + 50, 880, 72, "WAAH!", 34, fill=(0.86, 0.94, 1.0), col=(0.20, 0.44, 0.80))
        E.kiki(ctx, t, "wise", "chin", (-0.5, 0.2), dx=120, scale=0.94)
    else:
        C.rest(ctx, t, act, beat)
