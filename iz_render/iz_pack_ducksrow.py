"""IZ-084 'get your ducks in a row' - gag: Bruno blows a whistle to line up ducklings; they waddle off in every
direction, QUACK. Explain: get organized first (school things lined up and a ticked checklist). Payoff: the
ducklings finally march in a perfect row."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.70, 0.88, 0.98), bot=(0.90, 0.97, 1.00), floor=(0.48, 0.74, 0.40), glow=0.0),
    "hook":    dict(top=(1.00, 0.84, 0.36), bot=(1.00, 0.94, 0.64), floor=(0.60, 0.56, 0.28), glow=1.0),
    "explain": dict(top=(0.58, 0.72, 0.96), bot=(0.82, 0.88, 1.00), floor=(0.42, 0.50, 0.70), glow=0.4),
    "payoff":  dict(top=(0.72, 0.90, 0.70), bot=(0.90, 0.98, 0.86), floor=(0.44, 0.70, 0.40), glow=0.9),
}
YEL = (1.0, 0.86, 0.30)


def duckling(ctx, x, y, s=1.0, t=0.0, flip=1):
    wad = 0.12 * math.sin(t * 10)
    ctx.save(); ctx.translate(x, y); ctx.rotate(wad); ctx.scale(flip * s, s)
    ctx.save(); ctx.scale(1.3, 1.0); ctx.arc(0, -40, 40, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, YEL, lw=5)
    C.disc(ctx, 34, -96, 30, YEL, lw=5)
    C.disc(ctx, 44, -102, 6, INK, lw=0)
    ctx.move_to(60, -96); ctx.line_to(90, -88); ctx.line_to(60, -80); ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.56, 0.20), lw=4)
    ctx.move_to(-20, -50); ctx.curve_to(0, -70, 20, -60, 10, -30); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def pond(ctx, t):
    ctx.save(); ctx.translate(820, 1120); ctx.scale(1, 0.28); ctx.arc(0, 0, 360, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, (0.40, 0.70, 0.96), lw=6)
    for k in range(3):
        ctx.save(); ctx.translate(760 + 80 * k, 1120 + 10 * math.sin(t * 2 + k)); ctx.scale(1, 0.3)
        ctx.arc(0, 0, 30 + 10 * k, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(3); ctx.stroke()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.cloud(ctx, 220, 380, 1.0, (1, 1, 1)); C.cloud(ctx, 820, 320, 1.2, (1, 1, 1))
        for x in (60, 1000):   # reeds
            for k in range(4):
                ctx.move_to(x + 16 * k, GROUND_Y - 160); ctx.line_to(x + 16 * k, 1000 - 30 * k)
        ctx.set_source_rgb(0.30, 0.56, 0.30); ctx.set_line_width(8); ctx.stroke()
        pond(ctx, t)
    elif act == "hook":
        for i in range(6):
            step = abs(math.sin((t / beat) * math.pi + i * 0.5))
            duckling(ctx, 110 + i * 172, 880 - 50 * step, 1.3, t + i)
    elif act == "explain":
        C.sign(ctx, t, "GET ORGANIZED", (0.26, 0.40, 0.80))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            for k, (lbl, col) in enumerate((("BAG", (0.95, 0.40, 0.40)), ("BOOKS", (0.36, 0.60, 0.96)),
                                            ("PENS", (0.40, 0.76, 0.40)), ("SNACK", (1.0, 0.76, 0.26)))):
                x = -270 + 180 * k
                D.rrect(ctx, x - 70, -160, 140, 160, 16); D.fill_stroke(ctx, col, lw=6)
                D.text(ctx, lbl, x, 40, 34, INK)
                if t - h0 > 0.6 + 0.5 * k:
                    P.tick(ctx, x, -80, 0.8)
            ctx.restore()
    else:
        for k in range(6):   # a perfect row at last
            duckling(ctx, 160 + 150 * k + 30 * math.sin(t * 2), 1220, 0.8, t + k * 0.3)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        for k in range(6):   # scattering ducklings, each on its own escape path
            ang = k * 1.05 + 0.4
            r = 120 + 140 * ((t * 0.5 + k / 6) % 1.0)
            x = 560 + r * math.cos(ang) * 1.6; y = GROUND_Y - 10 + 50 * math.sin(ang)
            duckling(ctx, x, y, 1.1, t + k, flip=1 if math.cos(ang) > 0 else -1)
            if k % 2 == 0:
                D.text(ctx, "QUACK", x, y - 180, 38, INK, WHITE, sw=6)
        E.bruno(ctx, t, "panic", "up", (0.6, -0.2), dx=-150)
        px, py = C.bruno_paw(t, "up", 1, dx=-150)
        D.rrect(ctx, px - 10, py - 20, 60, 34, 10); D.fill_stroke(ctx, (0.80, 0.82, 0.88), lw=5)   # whistle
        C.burst(ctx, 200, 640, 100, "TWEET!", 40)
        E.kiki(ctx, t, "sly", "chin", (-0.6, 0.0), dx=330, scale=0.62)
    else:
        C.rest(ctx, t, act, beat)
