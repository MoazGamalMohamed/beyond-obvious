"""IZ-042 'go bananas' - gag: bananas rain down and Bruno, in a banana suit, juggles them like crazy."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.62, 0.86, 0.56), bot=(0.80, 0.94, 0.62), floor=(0.44, 0.62, 0.30), glow=0.0),
    "hook":    dict(top=(1.00, 0.88, 0.40), bot=(1.00, 0.76, 0.30), floor=(0.62, 0.52, 0.26), glow=1.0),
    "explain": dict(top=(0.40, 0.66, 0.90), bot=(0.56, 0.80, 0.96), floor=(0.34, 0.58, 0.32), glow=0.4),
    "payoff":  dict(top=(0.98, 0.70, 0.86), bot=(1.00, 0.86, 0.60), floor=(0.56, 0.70, 0.40), glow=0.9),
}
YEL, TIP = (1.0, 0.86, 0.24), (0.42, 0.30, 0.16)


def banana(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(-60, -10); ctx.curve_to(-30, 40, 30, 40, 60, -10); ctx.curve_to(30, 14, -30, 14, -60, -10); ctx.close_path()
    D.fill_stroke(ctx, YEL, lw=4 / max(0.4, s))
    ctx.arc(-60, -10, 5, 0, 2 * math.pi); ctx.arc(60, -10, 5, 0, 2 * math.pi); ctx.set_source_rgb(*TIP); ctx.fill()
    ctx.restore()


def rain(ctx, t, n=16, speed=0.35, s=0.9):
    for i in range(n):
        ph = (t * speed + i / n) % 1.0
        banana(ctx, (i * 137 + 60 * math.sin(i)) % W, 120 + 1100 * ph, s, t * 3 + i)


def palm(ctx, x, y, s=1.0, sway=0.0):
    ctx.move_to(x, y); ctx.curve_to(x + 20 * s, y - 200 * s, x - 20 * s, y - 400 * s, x + 30 * s, y - 560 * s)
    ctx.set_source_rgb(0.56, 0.40, 0.24); ctx.set_line_width(30 * s); ctx.stroke()
    for k in range(6):
        a = -math.pi / 2 + (k - 2.5) * 0.55 + sway
        ctx.move_to(x + 30 * s, y - 560 * s)
        ctx.curve_to(x + 30 * s + 120 * s * math.cos(a), y - 560 * s + 60 * s * math.sin(a) - 60 * s,
                     x + 30 * s + 200 * s * math.cos(a), y - 560 * s + 160 * s * math.sin(a),
                     x + 30 * s + 240 * s * math.cos(a), y - 560 * s + 220 * s * math.sin(a) + 80 * s)
        ctx.set_source_rgb(0.24, 0.60, 0.28); ctx.set_line_width(26 * s); ctx.set_line_cap(1); ctx.stroke()


def suit(ctx, t):
    """A banana-peel costume around Bruno: the hood behind his head + peel flaps at his sides."""
    x, y = C.bruno_at(t, 40, -290)
    ctx.move_to(x - 120, y + 220); ctx.curve_to(x - 150, y - 60, x - 40, y - 200, x + 10, y - 230)
    ctx.curve_to(x + 60, y - 200, x + 170, y - 60, x + 140, y + 220); ctx.close_path()
    D.fill_stroke(ctx, YEL, lw=7)
    ctx.arc(x + 10, y - 232, 12, 0, 2 * math.pi); ctx.set_source_rgb(*TIP); ctx.fill()


def flaps(ctx, t):
    for sx in (-1, 1):
        x, y = C.bruno_at(t, 40 + sx * 120, -90)
        ctx.move_to(x, y - 60); ctx.curve_to(x + sx * 70, y, x + sx * 60, y + 80, x + sx * 30, y + 120)
        ctx.curve_to(x + sx * 10, y + 60, x - sx * 10, y, x, y - 60); ctx.close_path(); D.fill_stroke(ctx, YEL, lw=6)


def scoreboard(ctx, t, a):
    ctx.save(); ctx.translate(W / 2, 760); ctx.scale(a, a)
    D.rrect(ctx, -280, -150, 560, 300, 26); D.fill_stroke(ctx, (0.16, 0.18, 0.26), lw=8)
    blink = 0.6 + 0.4 * math.sin(t * 10)
    D.text(ctx, "GOAL!", 0, 40, 130, (1.0, 0.86, 0.24), INK, sw=0, alpha=blink)
    ctx.restore()
    for i in range(9):   # the crowd: bouncing heads along the bottom
        hx = 60 + i * 120; hy = 1060 - 40 * abs(math.sin(t * 6 + i))
        C.disc(ctx, hx, hy, 46, [(0.98, 0.70, 0.56), (0.70, 0.50, 0.36), (0.90, 0.80, 0.60)][i % 3], lw=5)
        ctx.move_to(hx - 30, hy - 60); ctx.line_to(hx - 50, hy - 120); ctx.move_to(hx + 30, hy - 60); ctx.line_to(hx + 50, hy - 120)
        ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        palm(ctx, 90, GROUND_Y, 1.0, 0.05 * math.sin(t))
        palm(ctx, 1000, GROUND_Y, 0.85, 0.05 * math.sin(t + 1))
        rain(ctx, t)
    elif act == "hook":
        for i in range(8):
            b = abs(math.sin((t / beat) * math.pi + i * 0.4))
            banana(ctx, 80 + i * 130, 780 - 140 * b, 1.5, (t / beat) * math.pi + i)
    elif act == "explain":
        C.sign(ctx, t, "SUPER EXCITED", (0.96, 0.60, 0.10))
        if C.pop(t) > 0.05:
            scoreboard(ctx, t, C.pop(t))
    else:
        rain(ctx, t, 26, 0.5, 0.7)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        suit(ctx, t)
        E.bruno(ctx, t, "excited", "both_up", (0.0, -0.8))
        flaps(ctx, t)
        cx, cy = C.bruno_at(t, 40, -560)
        for k in range(3):   # the juggle: three bananas on a loop above his paws
            a = t * 5.0 + k * 2 * math.pi / 3
            banana(ctx, cx + 170 * math.cos(a), cy + 90 * math.sin(a) - 40, 0.9, a * 1.5)
        C.burst(ctx, 820, 520, 84, "WHEE!", 38)
        E.kiki(ctx, t, "shock", "both_up", (-0.5, -0.3), dx=160, scale=0.86)
    else:
        C.rest(ctx, t, act, beat)
