"""IZ-108 'let off steam' - gag: grumpy Bruno turns red and steam shoots out of both ears like a kettle;
Kiki holds a teapot under it to make tea. Explain: let out extra energy or big feelings (a pressure gauge
drops from red to green: RUN, JUMP, DANCE). Payoff: calm and happy in the park."""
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
    "gag":     dict(top=(0.96, 0.86, 0.78), bot=(1.00, 0.95, 0.90), floor=(0.66, 0.52, 0.44), glow=0.0),
    "hook":    dict(top=(0.44, 0.44, 0.56), bot=(0.70, 0.70, 0.82), floor=(0.34, 0.34, 0.46), glow=1.0),
    "explain": dict(top=(0.84, 0.94, 0.86), bot=(0.95, 0.99, 0.95), floor=(0.56, 0.70, 0.58), glow=0.4),
    "payoff":  dict(top=(0.64, 0.86, 0.98), bot=(0.88, 0.96, 1.00), floor=(0.50, 0.76, 0.42), glow=0.9),
}


def jet(ctx, t, x, y, dirn):
    """A steam jet blowing sideways out of an ear."""
    for k in range(6):
        ph = (t * 1.4 + k / 6) % 1.0
        R.puff(ctx, x + dirn * (30 + 240 * ph), y - 40 - 140 * ph * ph, 20 + 34 * ph, a=1 - ph * 0.8)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act == "gag")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 80, 480, 200, 240)
        ctx.rectangle(820, 820, 260, 480); D.fill_stroke(ctx, (0.94, 0.94, 0.96), lw=6)        # stove
        for k in range(2):
            ctx.save(); ctx.translate(890 + 120 * k, 830); ctx.scale(1, 0.25); ctx.arc(0, 0, 44, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    elif act == "hook":
        for i in range(5):
            b = abs(math.sin((t / beat) * math.pi + i * 0.6))
            R.puff(ctx, 130 + i * 205, 880 - 150 * b, 50 + 14 * b)
    elif act == "explain":
        C.sign(ctx, t, "LET IT OUT", (0.30, 0.62, 0.40))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 0.4) / 1.6))
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            R.gauge(ctx, 0, 60, 210, 0.92 - 0.8 * u)
            for k, (txt, x) in enumerate((("RUN", -250), ("JUMP", 0), ("DANCE", 250))):
                kk = min(1.0, max(0.0, (t - h0 - 0.5 - 0.4 * k) / 0.3))
                if kk > 0.03:
                    ctx.save(); ctx.translate(x, 170); ctx.scale(kk, kk)
                    D.label(ctx, txt, 0, 0, 44, WHITE, (0.30, 0.62, 0.40)); ctx.restore()
            ctx.restore()
    else:
        C.sun(ctx, t, 540, 960, 60, rays=10)
        for i in range(8):
            ph = (t * 0.4 + i / 8) % 1.0
            C.heart(ctx, (i * 151 + 60) % W, 1120 - 240 * ph, 0.6, a=1 - ph)
        Q.striped_ball(ctx, 120, 1220, 60, spin=t * 3)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        def b():
            E.bruno(ctx, t, "shock", "rest", (0.0, 0.0), dx=-90)
        Q.tinted(ctx, b, (1.0, 0.55, 0.50), 0.6)
        for sgn in (-1, 1):
            x, y = C.bruno_at(t, sgn * 100, -230, dx=-90)
            jet(ctx, t, x, y, sgn)
        R.burst(ctx, 300, 700, "GRRR!", 40)
        E.kiki(ctx, t, "happy", "present", (-0.6, -0.6), dx=60, scale=0.86)
        kx, ky = C.kiki_at(t, 120, -140, dx=60, s=0.86)
        R.teapot(ctx, kx - 40, ky + 40, 0.8)
    else:
        C.rest(ctx, t, act, beat)
