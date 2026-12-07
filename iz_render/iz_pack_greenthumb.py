"""IZ-018 'green thumb' - gag: Bruno paints his paw green and waits for plants to sprout from it."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.86, 0.94, 0.98), bot=(0.78, 0.90, 0.86), floor=(0.52, 0.40, 0.30), glow=0.0),
    "hook":    dict(top=(0.84, 0.96, 0.88), bot=(0.70, 0.90, 0.74), floor=(0.50, 0.40, 0.30), glow=1.0),
    "explain": dict(top=(0.96, 0.96, 0.86), bot=(0.88, 0.92, 0.76), floor=(0.52, 0.40, 0.30), glow=0.4),
    "payoff":  dict(top=(0.98, 0.96, 0.80), bot=(0.86, 0.94, 0.72), floor=(0.50, 0.40, 0.30), glow=0.9),
}
GREEN = (0.36, 0.78, 0.36)


def _fence(ctx):
    for x in range(20, W, 110):
        ctx.move_to(x, 1300); ctx.line_to(x, 1010); ctx.line_to(x + 40, 970); ctx.line_to(x + 80, 1010); ctx.line_to(x + 80, 1300)
        ctx.close_path(); D.fill_stroke(ctx, (0.98, 0.96, 0.90), lw=5)


def _can(ctx, x, y):
    D.rrect(ctx, x - 80, y - 90, 160, 130, 20); D.fill_stroke(ctx, (0.36, 0.62, 0.92), lw=7)
    ctx.move_to(x + 70, y - 60); ctx.line_to(x + 170, y - 140); ctx.set_source_rgb(*INK); ctx.set_line_width(22); ctx.stroke()
    ctx.move_to(x + 70, y - 60); ctx.line_to(x + 170, y - 140); ctx.set_source_rgb(0.36, 0.62, 0.92); ctx.set_line_width(12); ctx.stroke()
    ctx.arc(x, y - 110, 44, math.pi, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    _fence(ctx)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for x in (900, 1010):
            C.pot(ctx, x, 1290, 0.75)
        D.rrect(ctx, 70, 1200, 110, 96, 12); D.fill_stroke(ctx, GREEN, lw=6)       # paint tin
        D.rrect(ctx, 64, 1190, 122, 22, 8); D.fill_stroke(ctx, (0.80, 0.82, 0.86), lw=5)
        ctx.move_to(90, 1212); ctx.curve_to(90, 1262, 118, 1252, 118, 1232); ctx.set_source_rgb(*GREEN); ctx.set_line_width(12); ctx.stroke()
    elif act == "hook":
        for i, x in enumerate((90, 260, 830, 990)):
            C.flower(ctx, x, 1300, 1.3, ((0.98, 0.45, 0.55), (0.98, 0.70, 0.30), (0.60, 0.50, 0.95), (0.98, 0.45, 0.55))[i],
                     sway=0.18 * math.sin(t * 2 * math.pi / beat + i))
    elif act == "explain":
        C.sign(ctx, t, "GOOD AT GROWING PLANTS", (0.30, 0.62, 0.34), w=760)
        if C.pop(t) > 0.05:
            _can(ctx, W / 2 - 40, 820)
    else:
        for i, x in enumerate((70, 200, 880, 1010)):
            C.flower(ctx, x, 1300, 1.5, ((0.98, 0.45, 0.55), (0.98, 0.70, 0.30), (0.60, 0.50, 0.95), (0.98, 0.56, 0.70))[i],
                     sway=0.08 * math.sin(t * 1.5 + i))


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "excited", "up", (0.7, -0.8), dx=-30)
        E.kiki(ctx, t, "shock", "both_up", (-0.5, 0), dx=70)
        px, py = C.bruno_paw(t, "up", 1, dx=-30)
        py += 6 * math.sin(t * 6 + 92)
        for k in range(3, 0, -1):
            ctx.arc(px, py, 26 + 14 * k, 0, 2 * math.pi); ctx.set_source_rgba(0.6, 1.0, 0.5, 0.10); ctx.fill()
        C.disc(ctx, px, py, 30, GREEN, lw=6)
        for k in range(3):   # dripping paint
            ph = (t * 0.8 + k / 3) % 1.0
            C.drop(ctx, px - 8 + 10 * k, py + 30 + 120 * ph, 0.55, GREEN, a=1 - ph)
        C.burst(ctx, BRUNO_X - 230, 900, 78, "GROW!", 34, fill=(0.86, 1.0, 0.80), col=(0.20, 0.56, 0.24))
    else:
        C.rest(ctx, t, act, beat)
