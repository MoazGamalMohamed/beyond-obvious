"""IZ-001 'raining cats and dogs' — scene pack (rain).

gag=panic (Bruno under umbrella, cats & dogs tumble), hook=downpour,
explain=history (thatched cottage where critters sheltered), payoff=sunshine + rainbow.
"""
import math, cairo
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X, KIKI_X, prog, ease, ease_out_back, lerp, mouth
import draw as D
import idiomzoo as IZ
from draw import INK

PALETTE = {
    "gag":     dict(top=(0.56, 0.60, 0.68), bot=(0.33, 0.39, 0.51), rain=0.85, warm=0.00, sepia=0.0),
    "hook":    dict(top=(0.40, 0.53, 0.72), bot=(0.18, 0.28, 0.50), rain=1.00, warm=0.06, sepia=0.0),
    "explain": dict(top=(0.88, 0.74, 0.50), bot=(0.58, 0.42, 0.28), rain=0.33, warm=0.70, sepia=0.8),
    "payoff":  dict(top=(0.60, 0.83, 0.98), bot=(1.00, 0.88, 0.60), rain=0.00, warm=1.00, sepia=0.0),
}


def _falling_pets(ctx, t, k):
    if k <= 0:
        return
    pets = [(200, 0.0, "cat"), (520, 0.4, "dog"), (820, 0.15, "cat"), (960, 0.7, "dog"),
            (360, 0.9, "dog"), (680, 0.55, "cat")]
    for bx, ph, kind in pets:
        cyc = ((t * 0.16 + ph) % 1.0)
        y = -60 + cyc * (GROUND_Y - 120)
        x = bx + 60 * math.sin(t * 0.8 + ph * 6)
        a = k * (1.0 if cyc < 0.82 else (1 - prog(cyc, 0.82, 1.0)))
        if a <= 0:
            continue
        ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(t * 2 + ph * 5) * 0.4)
        E.mini_pet(ctx, kind, a)
        ctx.restore()


def _umbrella(ctx, cx, cy, t, col=(0.90, 0.28, 0.30)):
    cy += 4 * math.sin(t * 2.0)
    R = 150
    ctx.move_to(cx - R, cy + 36)
    for i in range(6):
        x0 = cx - R + (2 * R) * i / 6
        x1 = cx - R + (2 * R) * (i + 1) / 6
        ctx.curve_to(x0, cy + 36, (x0 + x1) / 2, cy - 70, x1, cy + 36)
    ctx.line_to(cx, cy - 86); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for i in range(1, 6):
        x = cx - R + (2 * R) * i / 6
        ctx.move_to(x, cy + 34); ctx.line_to(cx, cy - 84)
        ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(2); ctx.stroke()
    ctx.move_to(cx, cy - 86); ctx.line_to(cx, cy - 108)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(cx, cy + 20); ctx.line_to(cx, cy + 160)
    ctx.set_source_rgb(0.5, 0.36, 0.26); ctx.set_line_width(7); ctx.stroke()
    ctx.arc(cx + 12, cy + 160, 12, math.pi, 2 * math.pi)
    ctx.set_source_rgb(0.5, 0.36, 0.26); ctx.set_line_width(7); ctx.stroke()


def _puddles(ctx, t, raink):
    if raink <= 0.1:
        return
    for px, py in ((300, 1360), (780, 1400), (560, 1440)):
        ctx.save(); ctx.translate(px, py); ctx.scale(1.0, 0.34)
        for rr in range(3):
            phs = ((t * 0.9 + rr / 3.0) % 1.0)
            ctx.arc(0, 0, 18 + phs * 60, 0, 2 * math.pi)
            ctx.set_source_rgba(0.85, 0.92, 1.0, (1 - phs) * 0.30 * raink)
            ctx.set_line_width(3); ctx.stroke()
        ctx.restore()


def _cottage(ctx, t, k):
    if k <= 0:
        return
    cx, base = W / 2, 1120
    a = ease_out_back(prog(k, 0, 1))
    ctx.save(); ctx.translate(cx, base); ctx.scale(a, a)
    D.rrect(ctx, -150, -150, 300, 170, 10); D.fill_stroke(ctx, (0.93, 0.86, 0.72), lw=6)
    ctx.move_to(-190, -150); ctx.line_to(0, -280); ctx.line_to(190, -150); ctx.close_path()
    D.fill_stroke(ctx, (0.80, 0.62, 0.30), lw=6)
    for row in range(3):
        yy = -150 - row * 30; ww = 190 - row * 36
        ctx.move_to(-ww, yy)
        for xx in range(int(-ww), int(ww), 26):
            ctx.line_to(xx, yy + 8 * ((xx // 26) % 2))
        ctx.set_source_rgba(0.55, 0.40, 0.18, 0.6); ctx.set_line_width(3); ctx.stroke()
    D.rrect(ctx, -34, -74, 68, 94, 8); D.fill_stroke(ctx, (0.55, 0.38, 0.24), lw=5)
    ctx.arc(85, -70, 26, 0, 2 * math.pi); D.fill_stroke(ctx, (0.62, 0.82, 0.95), lw=5)
    ctx.restore()
    ctx.save(); ctx.translate(cx - 150 * a, base - 150 * a); E.mini_pet(ctx, "cat", k, s=1.0); ctx.restore()
    ctx.save(); ctx.translate(cx + 150 * a, base - 150 * a); E.mini_pet(ctx, "dog", k, s=1.0); ctx.restore()


def _sun_rainbow(ctx, t, k):
    if k <= 0:
        return
    rr = ease(k)
    ctx.save(); ctx.translate(250, 360); ctx.rotate(t * 0.15)
    for i in range(14):
        ang = i * 2 * math.pi / 14
        ctx.move_to(0, 0)
        ctx.line_to(math.cos(ang - 0.1) * 900, math.sin(ang - 0.1) * 900)
        ctx.line_to(math.cos(ang + 0.1) * 900, math.sin(ang + 0.1) * 900)
        ctx.close_path()
    ctx.set_source_rgba(1.0, 0.95, 0.70, 0.07 * rr); ctx.fill()
    ctx.restore()
    ctx.arc(250, 360, 95, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.92, 0.50, 0.95 * rr); ctx.fill()
    for i, col in enumerate([(0.92, 0.30, 0.30), (0.98, 0.60, 0.25), (1.0, 0.85, 0.30),
                             (0.45, 0.80, 0.45), (0.35, 0.62, 0.92), (0.55, 0.42, 0.80)]):
        ctx.arc(W / 2 + 120, 1180, 560 - i * 26, math.pi, 2 * math.pi)
        ctx.set_source_rgba(*col, 0.5 * rr); ctx.set_line_width(24); ctx.stroke()


def paint_back(ctx, t, act, P):
    D.vgrad(ctx, P["top"], P["bot"], 0, H)
    E.clouds(ctx, t, 1.0 - P["warm"])
    if act == "payoff":
        _sun_rainbow(ctx, t, prog(t, E._TL.payoff0 - 0.2, E._TL.payoff0 + 1.4))
    if act == "explain":
        h0 = E._TL.act_start("explain") or t
        _cottage(ctx, t, prog(t, h0 - 0.2, h0 + 1.1))
    if act == "gag":
        g0 = E._TL.act_start("gag") or 0.0
        _falling_pets(ctx, t, prog(t, g0 + 0.3, g0 + 1.2))
    wet = (0.22 + 0.10 * P["warm"], 0.24 + 0.22 * P["warm"], 0.30 + 0.10 * P["warm"])
    dry = (0.42, 0.66, 0.40)
    E.ground(ctx, tuple(lerp(wet[i], dry[i], P["warm"]) for i in range(3)))
    _puddles(ctx, t, P["rain"])
    E.rain(ctx, t, P["rain"])
    if P["sepia"] > 0.02:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.45, 0.32, 0.15, 0.16 * P["sepia"]); ctx.fill()


def stage_duo(ctx, t, act, beat):
    bounce = -abs(math.sin((t / beat) % 1.0 * math.pi))
    if act == "gag":
        jx = 3 * math.sin(t * 22)
        _umbrella(ctx, BRUNO_X + jx, GROUND_Y - 470, t)
        E.bruno(ctx, t, "panic", "up", (0.1, -0.7), dx=jx)
        E.kiki(ctx, t, "happy", "present", (-0.4, -0.05))
    elif act == "hook":
        sway = 16 * math.sin(t * 1.8)
        _umbrella(ctx, BRUNO_X - sway, GROUND_Y - 452 + bounce * 16, t)
        E.bruno(ctx, t, "excited", "wave", (0, 0), dy=bounce * 16, dx=-sway)
        E.kiki(ctx, t, "excited", "up", (0, 0), dy=bounce * 16, dx=sway)
    elif act == "explain":
        E.bruno(ctx, t, "happy", "chin", (0.4, -0.1), scale=0.9, dx=-150, dy=10)
        E.kiki(ctx, t, "wise", "point", (0.5, -0.1), scale=0.9, dx=150, dy=10)
    else:
        sway = 10 * math.sin(t * 1.3)
        E.bruno(ctx, t, "happy", "wave", (0, 0), dy=bounce * 10, dx=-sway)
        E.kiki(ctx, t, "happy", "up", (0, 0), dy=bounce * 12, dx=sway)
