"""IZ-095 'on cloud nine' - gag: Bruno climbs a tall ladder past clouds numbered 1 to 8 and bounces happily on
cloud number 9. Explain: super happy (a happiness meter rising to 9). Payoff: a spelling-bee trophy and confetti."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.46, 0.72, 0.98), bot=(0.76, 0.90, 1.00), floor=(0.50, 0.76, 0.42), glow=0.0),
    "hook":    dict(top=(0.62, 0.84, 0.98), bot=(0.90, 0.97, 1.00), floor=(0.46, 0.66, 0.80), glow=1.0),
    "explain": dict(top=(0.98, 0.76, 0.50), bot=(1.00, 0.92, 0.74), floor=(0.62, 0.48, 0.34), glow=0.4),
    "payoff":  dict(top=(0.70, 0.62, 0.98), bot=(0.90, 0.86, 1.00), floor=(0.48, 0.44, 0.70), glow=0.9),
}


def num_cloud(ctx, x, y, s, n, col=(1, 1, 1)):
    C.cloud(ctx, x, y, s, INK)
    C.cloud(ctx, x, y, s * 0.94, col)
    D.text(ctx, str(n), x, y, 56 * s, (0.30, 0.50, 0.86), WHITE, sw=0)


def ladder(ctx, x, y0, y1, w=90):
    for sx in (-1, 1):
        ctx.move_to(x + sx * w / 2, y0); ctx.line_to(x + sx * w / 2 + 30, y1)
    ctx.set_source_rgb(0.62, 0.42, 0.26); ctx.set_line_width(14); ctx.stroke()
    n = int((y0 - y1) / 70)
    for k in range(n):
        u = k / n; yy = y0 + (y1 - y0) * u; xx = x + 30 * u
        ctx.move_to(xx - w / 2, yy); ctx.line_to(xx + w / 2, yy)
    ctx.set_line_width(10); ctx.stroke()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for n, (x, y) in enumerate(((880, 1060), (230, 1000), (880, 940), (230, 880), (880, 820), (230, 760), (880, 700), (230, 640)), 1):
            num_cloud(ctx, x, y + 6 * math.sin(t * 2 + n), 0.9, n)
        ladder(ctx, 560, GROUND_Y, 600)
    elif act == "hook":
        for i in range(4):
            b = abs(math.sin((t / beat) * math.pi + i * 0.7))
            num_cloud(ctx, 170 + i * 250, 860 - 120 * b, 1.1, 9)
    elif act == "explain":
        C.sign(ctx, t, "SUPER HAPPY", (0.86, 0.46, 0.20))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 0.6) / 1.8))
            ctx.save(); ctx.translate(540, 840); ctx.scale(a, a)
            D.rrect(ctx, -90, -280, 180, 520, 40); D.fill_stroke(ctx, WHITE, lw=8)
            h = 480 * u
            D.rrect(ctx, -70, 220 - h, 140, h, 30); D.fill_stroke(ctx, (0.98, 0.56, 0.40), lw=0)
            for k in range(1, 10):
                D.text(ctx, str(k), 140, 220 - 53 * k + 26, 36, INK)
            num_cloud(ctx, -250, -200 + 40 * (1 - u), 0.9, 9)
            ctx.restore()
    else:
        a = C.pop(t, "payoff")
        if a > 0.05:
            ctx.save(); ctx.translate(540, 900); ctx.scale(a, a)
            D.rrect(ctx, -70, 40, 140, 40, 10); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=5)
            ctx.move_to(-80, -120); ctx.line_to(80, -120); ctx.curve_to(70, -20, 30, 10, 0, 20); ctx.curve_to(-30, 10, -70, -20, -80, -120)
            ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.80, 0.26), lw=6)
            ctx.rectangle(-12, 20, 24, 24); D.fill_stroke(ctx, (1.0, 0.80, 0.26), lw=4)
            ctx.restore()
        for i in range(16):
            ph = (t * 0.45 + i / 16) % 1.0
            ctx.save(); ctx.translate((i * 151) % W, 560 + 640 * ph); ctx.rotate(t * 3 + i)
            ctx.rectangle(-10, -5, 20, 10); ctx.set_source_rgb(*[(0.95, 0.36, 0.46), (1.0, 0.84, 0.30), (0.36, 0.70, 0.96)][i % 3])
            ctx.fill(); ctx.restore()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        bounce = 30 * abs(math.sin(t * 5))
        num_cloud(ctx, 590, 560, 1.5, 9, col=(1.0, 0.96, 0.80))
        ctx.save(); ctx.translate(0, -690)
        E.bruno(ctx, t, "excited", "both_up", (0.0, 0.4), dx=190, dy=-60 - bounce, scale=0.64)
        ctx.restore()
        E.kiki(ctx, t, "shock", "both_up", (-0.6, -0.8), dx=320, scale=0.6)
    else:
        C.rest(ctx, t, act, beat)
