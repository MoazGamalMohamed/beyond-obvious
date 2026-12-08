"""IZ-041 'cool as a cucumber' - gag: Bruno lounges on an ice block in shades while Kiki panics."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.70, 0.90, 0.98), bot=(0.84, 0.96, 1.00), floor=(0.62, 0.80, 0.90), glow=0.0),
    "hook":    dict(top=(0.56, 0.84, 0.86), bot=(0.74, 0.94, 0.88), floor=(0.44, 0.66, 0.62), glow=1.0),
    "explain": dict(top=(0.14, 0.12, 0.24), bot=(0.26, 0.20, 0.36), floor=(0.40, 0.28, 0.30), glow=0.4),
    "payoff":  dict(top=(0.70, 0.94, 0.80), bot=(0.86, 1.00, 0.88), floor=(0.46, 0.72, 0.42), glow=0.9),
}
GREEN, LIGHT = (0.30, 0.66, 0.30), (0.78, 0.94, 0.62)


def cucumber(ctx, x, y, s=1.0, ang=0.0, shades=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    D.rrect(ctx, -60, -220, 120, 440, 60); D.fill_stroke(ctx, GREEN, lw=7 / max(0.4, s))
    for k in range(7):
        ctx.arc(-24 + 48 * (k % 2), -170 + 56 * k, 7, 0, 2 * math.pi); ctx.set_source_rgba(*LIGHT, 0.9); ctx.fill()
    if shades:
        for sx in (-1, 1):
            D.rrect(ctx, sx * 30 - 26, -150, 52, 34, 12); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.move_to(-4, -134); ctx.line_to(4, -134); ctx.set_line_width(6); ctx.stroke()
        ctx.arc(0, -86, 26, 0.3, math.pi - 0.3); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def slice_(ctx, x, y, r=34, ang=0.0):
    ctx.arc(x, y, r, 0, 2 * math.pi); D.fill_stroke(ctx, LIGHT, lw=6); ctx.arc(x, y, r * 0.86, 0, 2 * math.pi)
    ctx.set_source_rgb(*GREEN); ctx.set_line_width(5); ctx.stroke()
    for k in range(6):
        a = ang + k * math.pi / 3
        ctx.arc(x + 0.45 * r * math.cos(a), y + 0.45 * r * math.sin(a), 3.5, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 1, 0.9); ctx.fill()


def flakes(ctx, t, n=24, beat=None):
    for i in range(n):
        ph = (t * 0.12 + i / n) % 1.0
        x = (i * 211 + 40 * math.sin(t + i)) % W; y = 150 + 1050 * ph
        r = 9 + (i % 3) * 4
        for k in range(3):
            a = k * math.pi / 3 + t * 0.5
            ctx.move_to(x - r * math.cos(a), y - r * math.sin(a)); ctx.line_to(x + r * math.cos(a), y + r * math.sin(a))
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(3.5); ctx.stroke()


def iceblock(ctx, x, y, w, h):
    D.rrect(ctx, x - w / 2, y - h, w, h, 22); ctx.set_source_rgba(0.86, 0.97, 1.0, 0.85); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(x - w / 2 + 30, y - h + 30); ctx.line_to(x - w / 2 + 90, y - h + 30); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(10); ctx.stroke()


def shades(ctx, t, who="bruno", dx=0, dy=0):
    at = C.bruno_at if who == "bruno" else C.kiki_at
    ex, ey, rr = (34, -250, 30) if who == "bruno" else (40, -212, 34)
    for sx in (-1, 1):
        x, y = at(t, ex * sx + (8 if who == "bruno" else -6), ey, dx, dy)
        D.rrect(ctx, x - rr, y - rr * 0.7, 2 * rr, rr * 1.4, 12); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.move_to(x - rr * 0.5, y - rr * 0.3); ctx.line_to(x - rr * 0.1, y - rr * 0.3); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(5); ctx.stroke()


def spotlight(ctx, x):
    ctx.move_to(x - 70, 0); ctx.line_to(x + 70, 0); ctx.line_to(x + 330, GROUND_Y); ctx.line_to(x - 330, GROUND_Y); ctx.close_path()
    ctx.set_source_rgba(1.0, 0.96, 0.70, 0.22); ctx.fill()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=act == "explain")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        flakes(ctx, t)
        C.sun(ctx, t, 880, 300, 80, (1.0, 0.92, 0.50))
    elif act == "hook":
        flakes(ctx, t, 36)
        for i in range(6):
            b = abs(math.sin((t / beat) * math.pi + i))
            slice_(ctx, 100 + i * 175, 700 - 120 * b, 46, t + i)
    elif act == "explain":
        spotlight(ctx, W / 2)
        C.sign(ctx, t, "STAY CALM", (0.30, 0.66, 0.30))
    else:
        C.sun(ctx, t, 860, 340, 100)
        cucumber(ctx, 960, GROUND_Y - 220, 0.7, 0.1, shades=True)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        iceblock(ctx, E.BRUNO_X - 10, GROUND_Y, 380, 150)
        lean = 0.06 * math.sin(t * 1.2)
        E.bruno(ctx, t, "sly", "chin", (0.2, -0.2), dy=-150)
        shades(ctx, t, "bruno", dy=-150)
        cucumber(ctx, 640, GROUND_Y - 230, 0.8, -0.25 + lean)
        for k in range(3):
            slice_(ctx, 140 + 70 * k, 520 + 30 * math.sin(t * 2 + k), 30, t + k)
        E.kiki(ctx, t, "panic", "both_up", (-0.6, 0.0), dx=230, dy=-6 * abs(math.sin(t * 9)), scale=0.85)
        C.burst(ctx, 900, 760, 86, "CHILL!", 34, fill=(0.80, 0.96, 1.0), col=(0.20, 0.50, 0.70))
    elif act == "payoff":
        C.rest(ctx, t, act, beat)
        shades(ctx, t, "bruno", dx=-8 * math.sin(t * 1.3))
    else:
        C.rest(ctx, t, act, beat)
