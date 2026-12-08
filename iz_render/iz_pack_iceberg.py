"""IZ-029 'the tip of the iceberg' - gag: Bruno shrugs at one little ice tip; the huge berg hides below."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.74, 0.90, 1.00), bot=(0.86, 0.96, 1.00), floor=(0.70, 0.52, 0.36), glow=0.0),
    "hook":    dict(top=(0.66, 0.86, 1.00), bot=(0.82, 0.94, 1.00), floor=(0.70, 0.52, 0.36), glow=1.0),
    "explain": dict(top=(0.80, 0.92, 1.00), bot=(0.90, 0.96, 1.00), floor=(0.66, 0.50, 0.36), glow=0.4),
    "payoff":  dict(top=(0.98, 0.90, 0.80), bot=(0.96, 0.84, 0.76), floor=(0.70, 0.52, 0.36), glow=0.9),
}
SEA_Y = 980
ICE = (0.92, 0.98, 1.00)


def _sea(ctx, t, beat=None):
    ctx.rectangle(0, SEA_Y, W, GROUND_Y - SEA_Y); ctx.set_source_rgb(0.24, 0.56, 0.86); ctx.fill()
    for i in range(5):
        y = SEA_Y + 30 + i * 60
        ctx.move_to(0, y)
        for x in range(0, W + 30, 30):
            ctx.line_to(x, y + 6 * math.sin(x * 0.025 + t * 2 + i))
        ctx.set_source_rgba(1, 1, 1, 0.22); ctx.set_line_width(4); ctx.stroke()
    if beat:
        sp = max(0.0, math.cos((t / beat) % 1.0 * 2 * math.pi))
        for k in range(10):
            x, y = (k * 113) % W, SEA_Y + 40 + (k * 57) % 250
            ctx.move_to(x - 16 * sp, y); ctx.line_to(x + 16 * sp, y); ctx.move_to(x, y - 16 * sp); ctx.line_to(x, y + 16 * sp)
            ctx.set_source_rgba(1, 1, 1, sp); ctx.set_line_width(4); ctx.stroke()


def _tip(ctx, x, y, s=1.0):
    ctx.move_to(x - 60 * s, y); ctx.line_to(x - 20 * s, y - 70 * s); ctx.line_to(x + 10 * s, y - 50 * s); ctx.line_to(x + 60 * s, y)
    ctx.close_path(); D.fill_stroke(ctx, ICE, lw=6)


def _cutaway(ctx, t, a):
    ctx.save(); ctx.translate(W / 2, 800); ctx.scale(a, a)
    D.rrect(ctx, -330, -230, 660, 520, 30); ctx.set_source_rgb(0.80, 0.92, 1.0); ctx.fill()
    ctx.rectangle(-330, -150, 660, 440); ctx.set_source_rgb(0.20, 0.44, 0.78); ctx.fill()
    ctx.move_to(-40, -150); ctx.line_to(-10, -210); ctx.line_to(30, -150)
    ctx.line_to(190, -40); ctx.line_to(250, 120); ctx.line_to(120, 260); ctx.line_to(-160, 250); ctx.line_to(-260, 80); ctx.line_to(-190, -60)
    ctx.close_path(); ctx.set_source_rgba(*ICE, 0.92); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(-330, -150); ctx.line_to(330, -150); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(5); ctx.stroke()
    D.rrect(ctx, -330, -230, 660, 520, 30); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "explain":
        C.sign(ctx, t, "MUCH MORE BELOW", (0.24, 0.50, 0.86), y=420)
        if C.pop(t) > 0.05:
            _cutaway(ctx, t, C.pop(t))
        return
    _sea(ctx, t, beat if act == "hook" else None)
    if act == "payoff":
        ctx.move_to(560, SEA_Y); ctx.line_to(700, 760); ctx.line_to(800, 820); ctx.line_to(900, 700); ctx.line_to(1060, SEA_Y)
        ctx.close_path(); D.fill_stroke(ctx, ICE, lw=7)
    else:
        _tip(ctx, 860, SEA_Y + 4 + 4 * math.sin(t * 1.5), 1.0)
    # wooden dock the duo stands on
    ctx.rectangle(0, GROUND_Y - 40, W, 40); ctx.set_source_rgb(*P["floor"]); ctx.fill()
    for x in range(0, W, 120):
        ctx.move_to(x, GROUND_Y - 40); ctx.line_to(x, GROUND_Y)
    ctx.set_source_rgba(*INK, 0.3); ctx.set_line_width(4); ctx.stroke()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "happy", "both_up", (0.8, 0.2), dx=-40)
        D.text(ctx, "JUST ONE?", BRUNO_X - 40, 900, 46, WHITE, INK, sw=6)
        E.kiki(ctx, t, "wise", "point", (0.6, 0.4), dx=-10, scale=0.94)
    else:
        C.rest(ctx, t, act, beat)
