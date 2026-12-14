"""IZ-078 'hit the road' - gag: Bruno puts on boxing gloves and punches the road, BONK, while a car honks.
Explain: time to go (a packed car with suitcases drives off). Payoff: driving off into the sunset."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.62, 0.84, 0.98), bot=(0.90, 0.96, 1.00), floor=(0.40, 0.66, 0.38), glow=0.0),
    "hook":    dict(top=(0.36, 0.40, 0.62), bot=(0.62, 0.62, 0.84), floor=(0.30, 0.30, 0.40), glow=1.0),
    "explain": dict(top=(0.98, 0.78, 0.52), bot=(1.00, 0.92, 0.74), floor=(0.56, 0.62, 0.42), glow=0.4),
    "payoff":  dict(top=(0.96, 0.52, 0.46), bot=(1.00, 0.80, 0.56), floor=(0.48, 0.44, 0.40), glow=0.9),
}
ROAD = (0.40, 0.40, 0.46)
HORIZON = 900


def road(ctx, t, speed=0.0):
    ctx.move_to(500, HORIZON); ctx.line_to(580, HORIZON); ctx.line_to(W + 260, H); ctx.line_to(-260, H); ctx.close_path()
    ctx.set_source_rgb(*ROAD); ctx.fill()
    for k in range(9):   # centre dashes, rushing toward us when speed > 0
        u = ((k / 9) + t * speed) % 1.0
        y0 = HORIZON + (H - HORIZON) * u * u; y1 = HORIZON + (H - HORIZON) * min(1.0, (u + 0.05)) ** 2
        w0 = 4 + 22 * u
        ctx.move_to(540 - w0 / 2, y0); ctx.line_to(540 + w0 / 2, y0); ctx.line_to(540 + w0 / 2 + 4, y1); ctx.line_to(540 - w0 / 2 - 4, y1)
        ctx.close_path(); ctx.set_source_rgb(1.0, 0.90, 0.40); ctx.fill()


def hills(ctx, col=(0.50, 0.76, 0.44)):
    ctx.move_to(0, HORIZON); ctx.curve_to(200, 780, 400, 820, 560, HORIZON); ctx.curve_to(720, 760, 900, 800, W, HORIZON)
    ctx.line_to(W, HORIZON + 10); ctx.line_to(0, HORIZON + 10); ctx.close_path(); D.fill_stroke(ctx, col, lw=6)


def paint_back(ctx, t, act, Pp):
    D.vgrad(ctx, Pp["top"], Pp["bot"], 0, H)
    ctx.rectangle(0, HORIZON, W, H - HORIZON); ctx.set_source_rgb(*Pp["floor"]); ctx.fill()
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.cloud(ctx, 200, 400, 1.0, (1, 1, 1)); C.cloud(ctx, 820, 330, 1.2, (1, 1, 1))
        hills(ctx); road(ctx, t)
    elif act == "hook":
        C.stars(ctx, t, beat, n=20, y1=HORIZON - 40)
        road(ctx, t, speed=1.0 / (4 * beat))
    elif act == "explain":
        hills(ctx); road(ctx, t, 0.3)
        C.sign(ctx, t, "TIME TO GO", (0.86, 0.46, 0.20))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            x = 300 + 120 * min(2.0, max(0.0, t - h0 - 1.0))
            ctx.save(); ctx.translate(x, 900); ctx.scale(a, a)
            Q.car(ctx, 0, 0, 1.0, t, luggage=True)
            Q.speed_lines(ctx, -190, -100, n=3, length=120, dirn=-1)
            ctx.restore()
    else:
        C.sun(ctx, t, 540, HORIZON - 40, 120, col=(1.0, 0.70, 0.36), rays=12)
        hills(ctx, (0.56, 0.42, 0.46)); road(ctx, t, 0.2)
        h0 = E._TL.act_start("payoff") or 0.0
        u = min(1.0, max(0.0, (t - h0) / 6.0))
        Q.car(ctx, 540, HORIZON + 160 - 120 * u, 0.6 - 0.4 * u, t, flip=1)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        hit = (t / beat) % 1.0 < 0.35
        E.bruno(ctx, t, "excited" if hit else "sly", "rest" if hit else "up", (0.2, 0.6), dx=-40, dy=12 if hit else 0)
        for side in (-1, 1):
            gx, gy = C.bruno_paw(t, "rest" if hit else "up", side, dx=-40, dy=12 if hit else 0)
            Q.glove(ctx, gx, gy, 1.0)
        if hit:
            C.burst(ctx, 360, 1350, 90, "BONK!", 40)
        Q.car(ctx, 860, GROUND_Y + 40, 0.75, t, col=(0.98, 0.76, 0.30), flip=-1)
        D.label(ctx, "HONK!", 900, 1020, 44, WHITE, (0.90, 0.30, 0.30))
        E.kiki(ctx, t, "shock", "both_up", (-0.6, -0.2), dx=-560, scale=0.62)
    else:
        C.rest(ctx, t, act, beat)
