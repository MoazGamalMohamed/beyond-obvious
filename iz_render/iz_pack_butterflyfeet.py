"""IZ-082 animal fact 'butterflies taste with their feet' - gag: at a picnic a butterfly lands on Bruno's sandwich
and just stands there: it is tasting it with its feet. Explain: taste sensors on the feet (a foot on a leaf with
taste sparkles). Payoff: butterflies landing on flowers."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.66, 0.86, 0.98), bot=(0.90, 0.97, 0.98), floor=(0.50, 0.76, 0.40), glow=0.0),
    "hook":    dict(top=(0.84, 0.60, 0.96), bot=(0.96, 0.84, 1.00), floor=(0.54, 0.40, 0.66), glow=1.0),
    "explain": dict(top=(0.56, 0.84, 0.56), bot=(0.84, 0.96, 0.78), floor=(0.36, 0.60, 0.34), glow=0.4),
    "payoff":  dict(top=(0.98, 0.80, 0.60), bot=(1.00, 0.94, 0.80), floor=(0.52, 0.74, 0.40), glow=0.9),
}
WING = [(1.0, 0.62, 0.20), (0.40, 0.66, 0.98), (0.96, 0.40, 0.66)]


def butterfly(ctx, x, y, s=1.0, t=0.0, col=WING[0], legs=False):
    flap = 0.6 + 0.4 * abs(math.sin(t * 7))
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sx in (-1, 1):
        ctx.save(); ctx.scale(sx * flap, 1.0)
        ctx.move_to(0, -10); ctx.curve_to(40, -90, 110, -70, 90, -10); ctx.curve_to(80, 20, 30, 10, 0, 0); ctx.close_path()
        D.fill_stroke(ctx, col, lw=5 / s)
        ctx.move_to(0, 4); ctx.curve_to(30, 20, 70, 40, 50, 70); ctx.curve_to(30, 80, 10, 50, 0, 10); ctx.close_path()
        D.fill_stroke(ctx, col, lw=5 / s)
        C.disc(ctx, 56, -40, 12, WHITE, lw=3 / s)
        ctx.restore()
    D.rrect(ctx, -8, -40, 16, 100, 8); D.fill_stroke(ctx, (0.24, 0.20, 0.24), lw=3)
    for sx in (-1, 1):
        ctx.move_to(0, -40); ctx.curve_to(sx * 10, -70, sx * 20, -80, sx * 30, -86)
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    if legs:
        for k in range(3):
            for sx in (-1, 1):
                ctx.move_to(0, 10 + 14 * k); ctx.line_to(sx * 26, 46 + 14 * k)
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def sandwich(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -150, -40, 300, 50, 22); D.fill_stroke(ctx, (0.96, 0.82, 0.56), lw=6)
    ctx.move_to(-160, -46)
    for k in range(9):
        ctx.line_to(-160 + 40 * k, -40 - 18 * (k % 2))
    ctx.line_to(160, -46); ctx.line_to(160, -36); ctx.line_to(-160, -36); ctx.close_path(); D.fill_stroke(ctx, (0.50, 0.80, 0.36), lw=4)
    ctx.rectangle(-150, -64, 300, 22); D.fill_stroke(ctx, (0.98, 0.56, 0.50), lw=4)
    D.rrect(ctx, -150, -110, 300, 54, 24); D.fill_stroke(ctx, (0.96, 0.82, 0.56), lw=6)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 900, 330, 70, rays=10); C.cloud(ctx, 260, 380, 1.0, (1, 1, 1))
        for i in range(7):
            C.flower(ctx, 60 + i * 160, 1180 + 20 * (i % 2), 1.0, col=WING[i % 3], sway=0.05 * math.sin(t * 2 + i))
        ctx.save(); ctx.translate(560, GROUND_Y + 40); ctx.scale(1, 0.25)   # picnic blanket
        D.rrect(ctx, -420, -200, 840, 400, 30); ctx.restore(); D.fill_stroke(ctx, (0.94, 0.36, 0.40), lw=6)
    elif act == "hook":
        for i in range(5):
            b = abs(math.sin((t / beat) * math.pi + i * 0.7))
            butterfly(ctx, 140 + i * 200, 860 - 160 * b, 1.1, t + i, col=WING[i % 3])
    elif act == "explain":
        C.sign(ctx, t, "THEY TASTE WITH THEIR FEET", (0.24, 0.56, 0.30), w=760)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            ctx.move_to(-300, 160); ctx.curve_to(-120, -60, 160, -60, 320, 100); ctx.curve_to(120, 220, -120, 220, -300, 160)
            ctx.close_path(); D.fill_stroke(ctx, (0.40, 0.76, 0.40), lw=7)   # a leaf
            butterfly(ctx, 0, -40, 2.0, t * 0.3, col=WING[1], legs=True)
            for k in range(5):
                Q.sparkle(ctx, -90 + 45 * k, 110 + 10 * math.sin(t * 6 + k), 16 + 6 * math.sin(t * 8 + k))
            D.label(ctx, "FEET = TASTE", 0, 250, 46, WHITE, (0.86, 0.36, 0.20))
            ctx.restore()
    else:
        for i in range(6):
            C.flower(ctx, 90 + i * 180, 1180, 1.2, col=WING[i % 3], sway=0.05 * math.sin(t * 2 + i))
            butterfly(ctx, 90 + i * 180, 1030 - 20 * abs(math.sin(t * 2 + i)), 0.55, t + i, col=WING[(i + 1) % 3], legs=True)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "shock", "present", (0.8, -0.4), dx=-80)
        px, py = C.bruno_paw(t, "present", 1, dx=-80)
        sandwich(ctx, px + 150, py + 30, 1.4)
        butterfly(ctx, px + 150, py - 190, 1.6, t, col=WING[0], legs=True)
        P.speech(ctx, px + 300, py - 420, "YUM?", size=54, tail=-1)
        E.kiki(ctx, t, "happy", "point", (-0.8, -0.2), dx=-570, scale=0.66)
    else:
        C.rest(ctx, t, act, beat)
