"""IZ-022 'bend over backwards' - gag: Bruno does a wobbly backbend to hand Kiki a cup."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.96, 0.92, 0.82), bot=(0.92, 0.84, 0.70), floor=(0.62, 0.44, 0.32), glow=0.0),
    "hook":    dict(top=(1.00, 0.88, 0.74), bot=(0.98, 0.78, 0.62), floor=(0.64, 0.46, 0.32), glow=1.0),
    "explain": dict(top=(0.90, 0.94, 0.88), bot=(0.80, 0.88, 0.78), floor=(0.58, 0.46, 0.34), glow=0.4),
    "payoff":  dict(top=(1.00, 0.94, 0.78), bot=(0.98, 0.86, 0.64), floor=(0.64, 0.48, 0.34), glow=0.9),
}


def _sofa(ctx, x, y):
    D.rrect(ctx, x - 210, y - 230, 420, 150, 40); D.fill_stroke(ctx, (0.42, 0.58, 0.82), lw=7)
    D.rrect(ctx, x - 250, y - 140, 500, 120, 34); D.fill_stroke(ctx, (0.48, 0.64, 0.88), lw=7)
    for fx in (-210, 210):
        D.rrect(ctx, x + fx - 14, y - 22, 28, 22, 6); D.fill_stroke(ctx, (0.40, 0.30, 0.24), lw=4)


def _lamp(ctx, x, y):
    ctx.move_to(x, y); ctx.line_to(x, y - 380); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(x - 80, y - 380); ctx.line_to(x + 80, y - 380); ctx.line_to(x + 50, y - 500); ctx.line_to(x - 50, y - 500); ctx.close_path()
    D.fill_stroke(ctx, (1.0, 0.86, 0.50), lw=6)
    D.rrect(ctx, x - 60, y - 14, 120, 18, 8); D.fill_stroke(ctx, (0.40, 0.30, 0.24), lw=4)


def _cup(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-30, -40); ctx.line_to(30, -40); ctx.line_to(24, 16); ctx.line_to(-24, 16); ctx.close_path(); D.fill_stroke(ctx, WHITE, lw=5)
    ctx.arc(34, -14, 14, -1.5, 1.5); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for k in (-10, 10):
        ctx.move_to(k, -50); ctx.curve_to(k + 10, -66, k - 10, -80, k, -96); ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    C.wall_window(ctx, 120, 520, 320, 300)
    _lamp(ctx, 980, GROUND_Y)
    if act == "explain":
        C.sign(ctx, t, "TRY VERY HARD TO HELP", (0.86, 0.48, 0.24), w=760)
        if C.pop(t) > 0.05:
            C.heart(ctx, W / 2, 780, 2.6)
    elif act != "gag":
        _sofa(ctx, W / 2, 1120)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        wob = 0.05 * math.sin(t * 7)
        ang = -0.55 + wob
        px, py = BRUNO_X - 30, GROUND_Y
        C.tilted(ctx, ang, px, py, lambda: E.bruno(ctx, t, "excited", "present", (0.8, -0.6), dx=-30))
        # the cup rides on his reaching paw
        cx, cy = C.bruno_paw(t, "present", 1, dx=-30)
        ca, sa = math.cos(ang), math.sin(ang)
        rx, ry = cx - px, cy - py
        _cup(ctx, px + rx * ca - ry * sa, py + rx * sa + ry * ca - 30, 1.0)
        for k in range(2):
            C.drop(ctx, px - 250 + 60 * k, GROUND_Y - 300 - 30 * k + 12 * math.sin(t * 6 + k), 0.9, (0.55, 0.80, 1.0))
        E.kiki(ctx, t, "shock", "both_up", (-0.6, 0.2), dx=100)
    elif act == "hook":
        ang = 0.25 * math.sin(t * 2 * math.pi / (2 * beat))
        C.tilted(ctx, -abs(ang) - 0.1, BRUNO_X, GROUND_Y, lambda: E.bruno(ctx, t, "excited", "wave", (0.3, -0.3), dx=-30))
        E.kiki(ctx, t, "excited", "both_up", (0, -0.1), dx=30, dy=-16 * abs(math.sin(t * math.pi / beat)))
    elif act == "payoff":
        C.rest(ctx, t, act, beat)
        x, y = C.kiki_at(t, 86 + 76, -150 - 72, dx=0)
        _cup(ctx, x, y - 20, 0.8)
    else:
        C.rest(ctx, t, act, beat)
