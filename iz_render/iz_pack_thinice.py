"""IZ-105 'on thin ice' - gag: Bruno figure-skates on a frozen pond, spinning and posing while cracks spread
under his skates. Explain: you're close to big trouble (a trouble meter sliding into the red: ONE MORE).
Payoff: warm cocoa, snowflakes."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q
import iz_pack_props3 as R

PALETTE = {
    "gag":     dict(top=(0.66, 0.80, 0.96), bot=(0.88, 0.94, 1.00), floor=(0.94, 0.97, 1.00), glow=0.0),
    "hook":    dict(top=(0.26, 0.44, 0.80), bot=(0.56, 0.74, 0.96), floor=(0.30, 0.42, 0.70), glow=1.0),
    "explain": dict(top=(0.98, 0.90, 0.80), bot=(1.00, 0.97, 0.92), floor=(0.70, 0.62, 0.54), glow=0.4),
    "payoff":  dict(top=(0.98, 0.74, 0.56), bot=(1.00, 0.91, 0.80), floor=(0.88, 0.93, 1.00), glow=0.9),
}
ICE = (0.80, 0.92, 1.00)


def snowflake(ctx, x, y, r, rot=0.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    for k in range(6):
        ctx.rotate(math.pi / 3); ctx.move_to(0, 0); ctx.line_to(0, -r)
        ctx.move_to(0, -r * 0.6); ctx.line_to(-r * 0.25, -r * 0.8); ctx.move_to(0, -r * 0.6); ctx.line_to(r * 0.25, -r * 0.8)
    ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(max(3, r * 0.12)); ctx.set_line_cap(1); ctx.stroke(); ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for x, s in ((110, 1.2), (980, 1.0)):    # snowy pines
            Q.pine(ctx, x, GROUND_Y - 40, s)
        ctx.save(); ctx.translate(520, GROUND_Y + 40); ctx.scale(1, 0.2); ctx.arc(0, 0, 520, 0, 2 * math.pi); ctx.restore()
        D.fill_stroke(ctx, ICE, lw=6)
        for k in range(3):
            ctx.move_to(260 + 160 * k, GROUND_Y + 20); ctx.line_to(320 + 160 * k, GROUND_Y + 10)
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(8); ctx.set_line_cap(1); ctx.stroke()
        for i in range(16):
            ph = (t * 0.2 + i / 16) % 1.0
            snowflake(ctx, (i * 151 + 30 * math.sin(t + i)) % W, 240 + 900 * ph, 12, t + i, a=0.9)
    elif act == "hook":
        for i in range(5):
            b = abs(math.sin((t / beat) * math.pi + i * 0.6))
            x = 130 + i * 205
            ctx.save(); ctx.translate(x, 860 - 120 * b); ctx.scale(1, 1)
            ctx.arc(0, 0, 70, 0, 2 * math.pi); D.fill_stroke(ctx, ICE, lw=6)
            R.crack(ctx, 0, 0, 0.5 + 0.5 * b, seed=i, r=130)
            ctx.restore()
    elif act == "explain":
        C.sign(ctx, t, "CLOSE TO TROUBLE", (0.86, 0.30, 0.30))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 0.3) / 1.6))
            ctx.save(); ctx.translate(540, 900); ctx.scale(a, a)
            R.gauge(ctx, 0, 0, 230, 0.15 + 0.68 * u)
            D.text(ctx, "OK", -170, 50, 40, (0.30, 0.60, 0.32))
            D.text(ctx, "TROUBLE", 160, 50, 40, (0.86, 0.30, 0.30))
            if u > 0.8:
                Q.tag(ctx, 210, -250, "ONE MORE...", 40, col=(1.0, 0.95, 0.84), rot=0.08)
            ctx.restore()
    else:
        R.mug(ctx, 540, 1000, 0.85, t)
        for i in range(12):
            ph = (t * 0.25 + i / 12) % 1.0
            snowflake(ctx, (i * 131) % W, 900 + 300 * ph, 14, t + i, a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        k = min(1.0, 0.45 + 0.55 * ((t * 0.35) % 1.0))
        R.crack(ctx, 400, GROUND_Y + 30, k, seed=2, r=330)
        R.crack(ctx, 520, GROUND_Y + 50, k * 0.8, seed=5, r=220)

        def b():
            E.bruno(ctx, t, "excited", "both_up", (0.3, -0.6), dx=-20)
            R.skates(ctx, t, E.BRUNO_X - 20, GROUND_Y, 1.06)
        C.tilted(ctx, 0.14 * math.sin(t * 3.0), E.BRUNO_X - 20, GROUND_Y, b)
        Q.sparkle(ctx, 260, 980, 18); Q.sparkle(ctx, 560, 940, 14)
        E.kiki(ctx, t, "shock", "both_up", (-0.6, 0.2), dx=230, scale=0.78)
        R.burst(ctx, 860, 790, "CRACK!", 40, fill=(0.86, 0.94, 1.0), col=(0.20, 0.40, 0.80))
    else:
        C.rest(ctx, t, act, beat)
