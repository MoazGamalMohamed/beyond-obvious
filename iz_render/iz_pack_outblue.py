"""IZ-046 'out of the blue' - gag: a blue paint splash bursts open in a clear sky and Bruno pops out of
it, peekaboo-style, while Kiki jumps in surprise."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.36, 0.66, 0.98), bot=(0.74, 0.90, 1.00), floor=(0.52, 0.80, 0.42), glow=0.0),
    "hook":    dict(top=(0.30, 0.50, 0.96), bot=(0.56, 0.80, 1.00), floor=(0.40, 0.56, 0.90), glow=1.0),
    "explain": dict(top=(0.94, 0.96, 1.00), bot=(0.80, 0.88, 0.98), floor=(0.56, 0.62, 0.78), glow=0.4),
    "payoff":  dict(top=(0.56, 0.80, 1.00), bot=(0.90, 0.96, 1.00), floor=(0.52, 0.80, 0.42), glow=0.9),
}
BLUE = (0.16, 0.40, 0.94)


def splash(ctx, cx, cy, r, t, col=BLUE, a=1.0):
    ctx.new_path()
    n = 14
    for i in range(2 * n + 1):
        an = math.pi * i / n
        rr = r * (1.0 if i % 2 == 0 else 0.72) * (1 + 0.05 * math.sin(t * 6 + i))
        ctx.line_to(cx + rr * math.cos(an), cy + rr * math.sin(an))
    ctx.close_path(); ctx.set_source_rgba(*col, a); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(6); ctx.stroke()
    for i in range(6):   # flying droplets
        an = i * 1.05 + 0.4
        d = r * (1.25 + 0.15 * math.sin(t * 5 + i))
        ctx.arc(cx + d * math.cos(an), cy + d * math.sin(an), 14, 0, 2 * math.pi); ctx.set_source_rgba(*col, a); ctx.fill()


def gift(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-80, -80, 160, 140); D.fill_stroke(ctx, (0.96, 0.40, 0.46), lw=6)
    ctx.rectangle(-14, -80, 28, 140); ctx.set_source_rgb(1.0, 0.86, 0.30); ctx.fill()
    ctx.restore()


def phone(ctx, t, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.12 * math.sin(t * 30)); ctx.scale(s, s)
    D.rrect(ctx, -55, -100, 110, 200, 20); D.fill_stroke(ctx, (0.20, 0.20, 0.26), lw=6)
    D.rrect(ctx, -42, -80, 84, 150, 8); ctx.set_source_rgb(0.56, 0.86, 1.0); ctx.fill()
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for i, (x, y) in enumerate(((160, 300), (900, 420), (420, 520))):
            C.cloud(ctx, (x + 20 * t) % (W + 200) - 100, y, 1.2, col=(1, 1, 1))
        splash(ctx, 540, 640, 230, t)
    elif act == "hook":
        for i in range(6):
            k = ((t / beat) * 0.5 + i / 6) % 1.0
            if k < 0.6:
                splash(ctx, (i * 331) % 900 + 90, 260 + (i * 173) % 600, 50 + 120 * k, t, a=1 - k / 0.6)
    elif act == "explain":
        C.sign(ctx, t, "SUDDEN SURPRISE!", BLUE)
        a = C.pop(t)
        if a > 0.05:
            phone(ctx, t, 300, 840, a); gift(ctx, 780, 860, a)
    else:
        for i in range(5):   # blue balloons drifting up
            x = 120 + i * 210; y = 900 - ((t * 70 + i * 160) % 900)
            ctx.save(); ctx.scale(1, 1.2); ctx.arc(x, y / 1.2, 46, 0, 2 * math.pi); ctx.restore()
            D.fill_stroke(ctx, BLUE if i % 2 else (0.40, 0.70, 1.0), lw=5)
            ctx.move_to(x, y + 56); ctx.line_to(x + 8 * math.sin(t * 3 + i), y + 170); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        pk = 0.5 + 0.5 * math.sin(t * 2.2 + 1.2)   # peeking in and out of the splash (high at frame 0)
        ctx.save(); ctx.arc(540, 640, 205, 0, 2 * math.pi); ctx.clip()
        E.bruno(ctx, t, "excited", "both_up", (0.3, 0.2), dx=540 - E.BRUNO_X, dy=-470 - 160 * pk, scale=0.95)
        ctx.restore()
        E.kiki(ctx, t, "shock", "both_up", (-0.3, -0.8), dx=-40, dy=-30 * abs(math.sin(t * 5)))
        C.burst(ctx, 860, 1000, 92, "WHERE?!", 34)
    else:
        C.rest(ctx, t, act, beat)
