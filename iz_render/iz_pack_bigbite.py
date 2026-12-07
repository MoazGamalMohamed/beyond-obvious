"""IZ-037 'bite off more than you can chew' - gag: Bruno chomps a sandwich taller than he is; cheeks balloon."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(1.00, 0.93, 0.78), bot=(0.99, 0.84, 0.66), floor=(0.78, 0.56, 0.38), glow=0.0),
    "hook":    dict(top=(1.00, 0.82, 0.62), bot=(0.98, 0.70, 0.52), floor=(0.74, 0.50, 0.34), glow=1.0),
    "explain": dict(top=(0.88, 0.94, 1.00), bot=(0.76, 0.86, 0.98), floor=(0.56, 0.52, 0.62), glow=0.4),
    "payoff":  dict(top=(0.99, 0.90, 0.70), bot=(0.98, 0.80, 0.60), floor=(0.62, 0.74, 0.46), glow=0.9),
}
LAYERS = [((0.92, 0.70, 0.40), 34), ((0.40, 0.76, 0.34), 18), ((0.96, 0.36, 0.30), 22), ((1.0, 0.84, 0.30), 16),
          ((0.80, 0.46, 0.38), 26), ((0.40, 0.76, 0.34), 18), ((1.0, 0.84, 0.30), 16), ((0.96, 0.36, 0.30), 22)]


def sandwich(ctx, x, base, w, n, t=0.0, wob=0.0):
    """A stack of n layer pairs on top of a bottom bun at y=base; returns the top y."""
    y = base
    D.rrect(ctx, x - w / 2, y - 40, w, 40, 18); D.fill_stroke(ctx, (0.92, 0.70, 0.40), lw=6); y -= 40
    for i in range(n):
        col, h = LAYERS[i % len(LAYERS)]
        sx = wob * math.sin(t * 5 + i * 0.7) * (i + 1) / n * 14
        D.rrect(ctx, x - w / 2 - 8 + sx, y - h, w + 16, h, h / 2); D.fill_stroke(ctx, col, lw=5); y -= h
    ctx.move_to(x - w / 2, y); ctx.curve_to(x - w / 2, y - 90, x + w / 2, y - 90, x + w / 2, y); ctx.close_path()
    D.fill_stroke(ctx, (0.92, 0.70, 0.40), lw=6)
    for k in range(5):
        ctx.arc(x - w / 3 + k * w / 6, y - 40 + 8 * (k % 2), 5, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 0.96, 0.86); ctx.fill()
    return y


def cheeks(ctx, t, puff):
    for side in (-1, 1):
        x, y = C.bruno_at(t, 40 + side * 64, -196)
        ctx.arc(x, y, 36 + 34 * puff, 0, 2 * math.pi); D.fill_stroke(ctx, (0.90, 0.72, 0.52), lw=5)
        ctx.arc(x + side * 6, y - 6, 9 + 6 * puff, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.6, 0.6, 0.6); ctx.fill()


def goals(ctx, t, a):
    ctx.save(); ctx.translate(W / 2, 760); ctx.scale(a, a)
    n = 3 + int(min(6, (t * 2.2) % 9))
    D.rrect(ctx, -230, -230, 460, 70 + 52 * n, 20); D.fill_stroke(ctx, WHITE, lw=6)
    D.text(ctx, "GOALS 2027", 0, -180, 46, (0.86, 0.30, 0.30), WHITE, sw=0)
    for i in range(n):
        ctx.rectangle(-190, -138 + 52 * i, 26, 26); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.rectangle(-140, -128 + 52 * i, 300 - 30 * (i % 3), 10); ctx.set_source_rgba(*INK, 0.35); ctx.fill()
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=act != "payoff")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 90, 300, 260, 220)
    elif act == "hook":
        for k, x in enumerate((170, 910)):
            b = abs(math.sin((t / beat) * math.pi + k))
            sandwich(ctx, x, 820 - 30 * b, 150, 4, t, wob=1.0)
    elif act == "explain":
        C.sign(ctx, t, "TOO MUCH AT ONCE", (0.86, 0.30, 0.30))
        if C.pop(t) > 0.05:
            goals(ctx, t - (E._TL.act_start("explain") or 0), C.pop(t))
    else:
        C.sun(ctx, t, 880, 340, 90)
        sandwich(ctx, 820, GROUND_Y - 6, 120, 2, t)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        top = sandwich(ctx, 740, GROUND_Y - 4, 250, 28, t, wob=0.5)
        puff = 0.8 + 0.2 * math.sin(t * 3.0)
        E.bruno(ctx, t, "excited", "both_up", (0.6, -0.4))
        cheeks(ctx, t, puff)
        C.burst(ctx, 300, 760, 104, "CHOMP!", 36)
        E.kiki(ctx, t, "shock", "both_up", (-0.4, 0.5), dx=50, dy=-(GROUND_Y - top) + 30, scale=0.55)
    else:
        C.rest(ctx, t, act, beat)
