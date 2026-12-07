"""IZ-028 'save it for a rainy day' - gag: Bruno guards a cookie under a clear sky, waiting for real rain."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.56, 0.80, 1.00), bot=(0.80, 0.92, 1.00), floor=(0.66, 0.50, 0.36), glow=0.0),
    "hook":    dict(top=(0.98, 0.88, 0.80), bot=(0.96, 0.78, 0.74), floor=(0.66, 0.50, 0.38), glow=1.0),
    "explain": dict(top=(0.92, 0.96, 0.88), bot=(0.82, 0.90, 0.78), floor=(0.60, 0.48, 0.36), glow=0.4),
    "payoff":  dict(top=(0.50, 0.56, 0.68), bot=(0.64, 0.70, 0.80), floor=(0.56, 0.46, 0.38), glow=0.9),
}
PIG = (1.0, 0.70, 0.78)


def cookie(ctx, x, y, s=1.0):
    C.disc(ctx, x, y, 34 * s, (0.86, 0.62, 0.34), lw=5)
    for dx, dy in ((-12, -10), (10, -4), (-2, 12), (14, 14)):
        ctx.arc(x + dx * s, y + dy * s, 5 * s, 0, 2 * math.pi); ctx.set_source_rgb(0.34, 0.20, 0.14); ctx.fill()


def piggy(ctx, t, x, y, s=1.0, coin=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for lx in (-50, 40):
        D.rrect(ctx, lx - 16, 50, 32, 46, 10); D.fill_stroke(ctx, PIG, lw=5)
    ctx.save(); ctx.scale(1.3, 1.0); ctx.arc(0, 0, 90, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, PIG, lw=7)
    ctx.move_to(-40, -94); ctx.line_to(-10, -140); ctx.line_to(0, -86); ctx.close_path(); D.fill_stroke(ctx, PIG, lw=5)
    D.rrect(ctx, -30, -96, 60, 12, 6); ctx.set_source_rgb(*INK); ctx.fill()
    C.disc(ctx, 118, 4, 30, (1.0, 0.62, 0.72), lw=5)
    ctx.arc(70, -26, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    if coin > 0:
        yy = -240 + 150 * coin
        C.disc(ctx, 0, yy, 30, (1.0, 0.84, 0.30), lw=5)
    ctx.restore()


def _porch(ctx):
    D.rrect(ctx, -20, 360, W + 40, 60, 0); D.fill_stroke(ctx, (0.92, 0.42, 0.38), lw=7)
    for x in (30, W - 70):
        D.rrect(ctx, x, 420, 40, GROUND_Y - 420, 6); D.fill_stroke(ctx, (0.98, 0.96, 0.90), lw=5)
    D.rrect(ctx, 0, 1090, W, 26, 6); D.fill_stroke(ctx, (0.98, 0.96, 0.90), lw=5)
    for x in range(90, W - 60, 70):
        D.rrect(ctx, x, 1116, 18, GROUND_Y - 1116, 4); D.fill_stroke(ctx, (0.98, 0.96, 0.90), lw=4)


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 820, 640, 90)
        _porch(ctx)
    elif act == "hook":
        _porch(ctx)
        ph = (t / beat) % 1.0
        piggy(ctx, t, W / 2, 720 - 20 * abs(math.sin(ph * math.pi)), 1.2, coin=ph)
    elif act == "explain":
        C.sign(ctx, t, "SAVE IT FOR LATER", (0.86, 0.42, 0.56))
        if C.pop(t) > 0.05:
            piggy(ctx, t, W / 2, 800, C.pop(t))
    else:
        E.clouds(ctx, t, 0.8)
        E.rain(ctx, t, 1.0, n=120)
        _porch(ctx)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "sly", "chin", (0.4, -1), dx=-20)
        x, y = C.bruno_paw(t, "chin", 1, dx=-20)
        cookie(ctx, x + 8, y - 6, 1.4)
        D.text(ctx, "?", BRUNO_X + 150, 900 + 10 * math.sin(t * 3), 110, (0.36, 0.56, 0.90), INK, sw=6)
        E.kiki(ctx, t, "wise", "present", (-0.5, 0), dx=50)
    elif act == "payoff":
        E.bruno(ctx, t, "excited", "up", (0.2, -0.4))
        x, y = C.bruno_paw(t, "up", 1)
        cookie(ctx, x, y - 8, 1.4)
        E.kiki(ctx, t, "happy", "wave", (-0.3, 0))
    else:
        C.rest(ctx, t, act, beat)
