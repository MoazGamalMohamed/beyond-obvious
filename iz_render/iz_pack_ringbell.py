"""IZ-075 'ring a bell' - gag: Kiki asks if a name rings a bell; Bruno hauls the rope of the town bell, DING DONG,
the whole town wakes and the birds fly off. Explain: it sounds familiar (a half-remembered face in a thought
bubble). Payoff: a little bell rings over the duo."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.98, 0.72, 0.58), bot=(1.00, 0.90, 0.74), floor=(0.70, 0.62, 0.56), glow=0.0),
    "hook":    dict(top=(0.98, 0.84, 0.36), bot=(1.00, 0.94, 0.66), floor=(0.66, 0.56, 0.28), glow=1.0),
    "explain": dict(top=(0.52, 0.62, 0.92), bot=(0.78, 0.84, 1.00), floor=(0.40, 0.46, 0.66), glow=0.4),
    "payoff":  dict(top=(0.98, 0.70, 0.80), bot=(1.00, 0.88, 0.76), floor=(0.62, 0.50, 0.56), glow=0.9),
}
TOWER_X = 760


def tower(ctx, t, swing):
    D.rrect(ctx, TOWER_X - 170, 640, 340, GROUND_Y - 640, 6); D.fill_stroke(ctx, (0.84, 0.56, 0.44), lw=7)
    for r in range(12):
        for c in range(4):
            ctx.rectangle(TOWER_X - 170 + c * 85 + (r % 2) * 42, 660 + r * 54, 2, 54)
        ctx.rectangle(TOWER_X - 170, 640 + r * 54, 340, 2)
    ctx.set_source_rgba(*INK, 0.25); ctx.fill()
    D.rrect(ctx, TOWER_X - 130, 330, 260, 330, 8); D.fill_stroke(ctx, (0.30, 0.24, 0.30), lw=7)   # belfry opening
    ctx.move_to(TOWER_X - 210, 340); ctx.line_to(TOWER_X, 160); ctx.line_to(TOWER_X + 210, 340); ctx.close_path()
    D.fill_stroke(ctx, (0.40, 0.50, 0.80), lw=7)
    Q.bell(ctx, TOWER_X, 360, 1.15, swing)


def bird(ctx, x, y, s, flap):
    ctx.move_to(x - 30 * s, y - 10 * s * flap); ctx.curve_to(x - 20 * s, y - 20 * s * flap, x - 8 * s, y - 14 * s * flap, x, y)
    ctx.curve_to(x + 8 * s, y - 14 * s * flap, x + 20 * s, y - 20 * s * flap, x + 30 * s, y - 10 * s * flap)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.set_line_cap(1); ctx.stroke()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 160, 1000, 90, col=(1.0, 0.76, 0.36), rays=12)   # dawn
        for x, h, c in ((90, 220, (0.96, 0.86, 0.76)), (300, 170, (0.86, 0.90, 0.98)), (1010, 190, (0.98, 0.80, 0.70))):
            Q.house(ctx, x, GROUND_Y, 170, h, wall=c)
        swing = 0.45 * math.sin(t * math.pi / (60.0 / E._TL.bpm) / 2)
        tower(ctx, t, swing)
        for i in range(6):
            ph = (t * 0.35 + i / 6) % 1.0
            bird(ctx, TOWER_X - 100 + 520 * ph + 40 * i, 400 - 260 * ph - 30 * i, 1.0, math.sin(t * 12 + i))
    elif act == "hook":
        for i in range(5):
            sw = 0.5 * math.sin((t / beat) * math.pi + i)
            Q.bell(ctx, 140 + i * 200, 650, 0.8, sw)
    elif act == "explain":
        C.sign(ctx, t, "SOUNDS FAMILIAR", (0.30, 0.40, 0.80))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 780); ctx.scale(a, a)
            P.thought(ctx, 0, 0, 520, 340, col=(0.92, 0.94, 1.0))
            fade = 0.35 + 0.35 * (1 + math.sin(t * 3)) / 2
            ctx.arc(-60, -10, 90, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.86, 0.72, fade); ctx.fill_preserve()
            ctx.set_dash([18, 12]); ctx.set_source_rgba(*INK, fade); ctx.set_line_width(6); ctx.stroke(); ctx.set_dash([])
            D.text(ctx, "?", -60, 0, 110, INK, WHITE, sw=0, alpha=fade)
            Q.bell(ctx, 170, -110, 0.6, 0.4 * math.sin(t * 8))
            ctx.restore()
    else:
        for i in range(8):
            ph = (t * 0.4 + i / 8) % 1.0
            P.note(ctx, (i * 197) % W, 1000 - 420 * ph, 0.9, a=1 - ph)
        Q.bell(ctx, 540, 640, 0.7, 0.5 * math.sin(t * 7))


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        pull = abs(math.sin(t * math.pi / (60.0 / E._TL.bpm) / 2))
        rx, ry = TOWER_X - 40, 560
        px, py = C.bruno_paw(t, "up", 1, dx=-20, dy=-40 * pull)
        ctx.move_to(rx, ry); ctx.curve_to(rx, ry + 200, px + 40, py - 200, px, py)
        ctx.set_source_rgb(*INK); ctx.set_line_width(20); ctx.stroke_preserve()
        ctx.set_source_rgb(0.86, 0.70, 0.44); ctx.set_line_width(12); ctx.stroke()
        E.bruno(ctx, t, "excited", "up", (0.8, -0.8), dx=-20, dy=-40 * pull)
        C.burst(ctx, 300, 640, 120, "DONG!", 50)
        E.kiki(ctx, t, "panic", "both_up", (0.6, -0.2), dx=-560, scale=0.66)
    else:
        C.rest(ctx, t, act, beat)
