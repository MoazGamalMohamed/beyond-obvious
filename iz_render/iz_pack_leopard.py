"""IZ-034 'a leopard can't change its spots' - gag: Bruno paints over a friendly leopard's spots, but they pop right back."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(1.00, 0.88, 0.62), bot=(0.98, 0.94, 0.76), floor=(0.80, 0.66, 0.36), glow=0.0),
    "hook":    dict(top=(1.00, 0.80, 0.56), bot=(0.98, 0.90, 0.70), floor=(0.78, 0.62, 0.34), glow=1.0),
    "explain": dict(top=(0.94, 0.94, 0.86), bot=(0.88, 0.88, 0.76), floor=(0.70, 0.60, 0.40), glow=0.4),
    "payoff":  dict(top=(1.00, 0.92, 0.74), bot=(0.98, 0.84, 0.62), floor=(0.80, 0.64, 0.36), glow=0.9),
}
FUR = (0.98, 0.78, 0.36)
SPOTS = ((-120, -150), (-40, -190), (50, -150), (-90, -90), (10, -100), (100, -96), (130, -170))


def leopard(ctx, t, x, y, s=1.0, spot_a=1.0, proud=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(170, -120); ctx.curve_to(260, -140, 270, -260, 230, -300 + 10 * math.sin(t * 2))
    ctx.set_source_rgb(*INK); ctx.set_line_width(34); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(170, -120); ctx.curve_to(260, -140, 270, -260, 230, -300 + 10 * math.sin(t * 2))
    ctx.set_source_rgb(*FUR); ctx.set_line_width(22); ctx.stroke()
    for lx in (-130, -60, 60, 130):
        D.rrect(ctx, lx - 26, -90, 52, 90, 20); D.fill_stroke(ctx, FUR, lw=6)
    ctx.save(); ctx.scale(1.5, 1.0); ctx.arc(0, -140, 120, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, FUR, lw=7)
    for sx, sy in SPOTS:
        ctx.arc(sx, sy, 16, 0, 2 * math.pi); ctx.set_source_rgba(0.32, 0.20, 0.12, spot_a); ctx.fill()
        ctx.arc(sx, sy, 24, 0.3, 2.2); ctx.set_source_rgba(0.32, 0.20, 0.12, spot_a); ctx.set_line_width(5); ctx.stroke()
    hx, hy = -200, -260
    for sgn in (-1, 1):
        ctx.arc(hx + sgn * 56, hy - 70, 28, 0, 2 * math.pi); D.fill_stroke(ctx, FUR, lw=6)
    C.disc(ctx, hx, hy, 96, FUR)
    for sgn in (-1, 1):
        ctx.arc(hx + sgn * 34, hy - 16, 12, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.arc(hx + sgn * 34 - 4, hy - 20, 4, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.move_to(hx - 12, hy + 14); ctx.line_to(hx + 12, hy + 14); ctx.line_to(hx, hy + 28); ctx.close_path(); ctx.set_source_rgb(0.36, 0.20, 0.20); ctx.fill()
    ctx.move_to(hx - 26, hy + 40); ctx.curve_to(hx - 10, hy + 56, hx + 10, hy + 56, hx + 26, hy + 40)
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    if proud:
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.5
            ctx.move_to(hx + 130 * math.cos(a), hy + 130 * math.sin(a)); ctx.line_to(hx + 170 * math.cos(a), hy + 170 * math.sin(a))
        ctx.set_source_rgb(1.0, 0.84, 0.30); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def roller(ctx, x, y, ang=-0.5):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.move_to(0, 0); ctx.line_to(0, -110); ctx.line_to(60, -110); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    D.rrect(ctx, 10, -150, 130, 56, 22); D.fill_stroke(ctx, FUR, lw=6)
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    C.sun(ctx, t, 160, 420, 70, col=(1.0, 0.86, 0.40))
    ctx.move_to(780, GROUND_Y - 40); ctx.line_to(820, 820); ctx.set_source_rgb(0.46, 0.34, 0.22); ctx.set_line_width(26); ctx.stroke()
    ctx.save(); ctx.translate(820, 800); ctx.scale(2.2, 0.55); ctx.arc(0, 0, 110, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, (0.44, 0.66, 0.34), lw=6)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        cyc = (t % 2.4) / 2.4
        a = 1.0 if cyc > 0.55 else max(0.0, 1.0 - cyc * 4)
        leopard(ctx, t, 800, GROUND_Y, 0.9, spot_a=a)
        if cyc > 0.55 and cyc < 0.7:
            C.burst(ctx, 940, 1000, 64, "POP!", 34)
    elif act == "hook":
        tw = 0.6 + 0.4 * max(0.0, math.cos((t / beat) % 1.0 * 2 * math.pi))
        leopard(ctx, t, 800, GROUND_Y, 0.9, spot_a=tw)
    elif act == "explain":
        C.sign(ctx, t, "YOU STAY WHO YOU ARE", (0.80, 0.52, 0.20), y=420, w=700)
        if C.pop(t) > 0.05:
            C.heart(ctx, W / 2, 760, 2.4 * C.pop(t), col=(0.98, 0.70, 0.30))
    else:
        leopard(ctx, t, 800, GROUND_Y, 0.9, proud=True)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "sly", "present", (0.7, 0.2), dx=-120)
        x, y = C.bruno_paw(t, "present", 1, dx=-120)
        roller(ctx, x, y, -0.4 + 0.2 * math.sin(t * 6))
        E.kiki(ctx, t, "shock", "both_up", (0.4, 0.6), dx=150, dy=-500, scale=0.66)
    elif act == "payoff":
        E.bruno(ctx, t, "happy", "wave", (0.4, 0), dx=-120)
        E.kiki(ctx, t, "happy", "up", (0.3, 0), dx=150, dy=-500, scale=0.66)
    else:
        C.rest(ctx, t, act, beat)
