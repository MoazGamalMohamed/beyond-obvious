"""IZ-058 'a wild goose chase' - gag: Bruno chases a goose round and round a tree, dizzy, catching nothing.
Explain: a pointless search; check the map before you race. Payoff: a map with a straight route to the flag."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, prog
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P

PALETTE = {
    "gag":     dict(top=(0.70, 0.88, 0.98), bot=(0.90, 0.97, 1.00), floor=(0.42, 0.66, 0.38), glow=0.0),
    "hook":    dict(top=(0.42, 0.78, 0.52), bot=(0.78, 0.94, 0.70), floor=(0.30, 0.54, 0.30), glow=1.0),
    "explain": dict(top=(0.98, 0.95, 0.86), bot=(0.94, 0.88, 0.74), floor=(0.60, 0.50, 0.38), glow=0.4),
    "payoff":  dict(top=(0.62, 0.86, 0.98), bot=(0.92, 0.98, 1.00), floor=(0.40, 0.64, 0.40), glow=0.9),
}
MAP = (0.98, 0.92, 0.74)


def map_card(ctx, cx, cy, w, h, t, loop=True, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(a, a)
    D.rrect(ctx, -w / 2, -h / 2, w, h, 16); D.fill_stroke(ctx, MAP, lw=6)
    ctx.set_dash([14, 12])
    if loop:
        ctx.save(); ctx.scale(w * 0.32, h * 0.30); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    else:
        ctx.move_to(-w * 0.38, h * 0.25); ctx.curve_to(-w * 0.1, h * 0.25, 0, -h * 0.2, w * 0.32, -h * 0.25)
    ctx.set_source_rgb(0.86, 0.30, 0.30); ctx.set_line_width(7); ctx.stroke(); ctx.set_dash([])
    if loop:
        ang = t * 2.0
        P.goose(ctx, w * 0.32 * math.cos(ang), h * 0.30 * math.sin(ang) + 30, 0.35, -1 if math.sin(ang) > 0 else 1, t)
        P.cross(ctx, 0, 0, 0.9)
    else:
        ctx.move_to(w * 0.32, -h * 0.25); ctx.line_to(w * 0.32, -h * 0.25 - 90); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.move_to(w * 0.32, -h * 0.25 - 90); ctx.line_to(w * 0.32 + 60, -h * 0.25 - 70); ctx.line_to(w * 0.32, -h * 0.25 - 50)
        ctx.close_path(); D.fill_stroke(ctx, (0.30, 0.66, 0.40), lw=4)
        P.tick(ctx, -w * 0.38, h * 0.25, 0.7)
    ctx.restore()


WR = 2.0


def bruno_run_dx(t):
    return 22 + 250 * math.sin(WR * t - 0.9)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act in ("gag", "payoff"))
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.cloud(ctx, 220, 420, 1.0, col=(1, 1, 1)); C.cloud(ctx, 860, 360, 0.8, col=(1, 1, 1))
        P.tree(ctx, 400, GROUND_Y - 120, 0.9)
    elif act == "hook":
        for k in range(3):
            x = ((t * 240 + k * 420) % (W + 400)) - 200
            P.goose(ctx, x, 520 + 120 * k + 20 * math.sin(t * 3 + k), 0.8, 1, t + k)
        P.swirl(ctx, 540, 1040, 130, t)
    elif act == "explain":
        C.sign(ctx, t, "A SEARCH THAT GOES NOWHERE", (0.86, 0.38, 0.44), w=900)
        a = C.pop(t)
        if a > 0.05:
            map_card(ctx, 540, 800, 620, 380, t, loop=True, a=a)
    else:
        C.sun(ctx, t, 920, 900, 60, rays=8)
        P.tree(ctx, 130, GROUND_Y - 60, 0.6)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        dx = bruno_run_dx(t)
        gx = 420 + 280 * math.sin(WR * t)
        gdir = 1 if math.cos(WR * t) > 0 else -1
        P.goose(ctx, gx, 1180 - 20 * abs(math.sin(t * 9)), 0.75, gdir, t)
        E.bruno(ctx, t, "excited", "point", (1.0 if math.cos(WR * t - 0.9) > 0 else -1.0, 0.0), dx=dx)
        hx, hy = C.bruno_at(t, 0, -360, dx=dx)
        P.swirl(ctx, hx, hy, 46, t)
        E.kiki(ctx, t, "wise", "chin", (-0.6, 0.0), dx=230, scale=0.80)
        C.burst(ctx, 870, 640, 150, "ROUND AGAIN?!", 28)
    elif act == "payoff":
        a = C.pop(t, "payoff")
        if a > 0.05:   # the planned route: a straight dashed path along the floor to the flag
            ctx.move_to(60, GROUND_Y + 70); ctx.line_to(60 + 880 * a, GROUND_Y + 70)
            ctx.set_source_rgb(0.86, 0.30, 0.30); ctx.set_line_width(8); ctx.set_dash([18, 14]); ctx.stroke(); ctx.set_dash([])
            fx = 980
            ctx.move_to(fx, GROUND_Y + 80); ctx.line_to(fx, GROUND_Y - 120); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
            ctx.move_to(fx, GROUND_Y - 120); ctx.line_to(fx + 70, GROUND_Y - 95); ctx.line_to(fx, GROUND_Y - 70); ctx.close_path()
            D.fill_stroke(ctx, (0.30, 0.66, 0.40), lw=4)
        C.rest(ctx, t, act, beat)
    else:
        C.rest(ctx, t, act, beat)
