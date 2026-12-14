"""IZ-092 'steal the show' - gag: in a sneaky eye mask Bruno carries the whole stage away in a sack: curtains,
lights and the spotlight. Explain: the star everyone cheers (a puppy in the spotlight with roses). Payoff:
applause and a gold star."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.24, 0.18, 0.34), bot=(0.40, 0.28, 0.48), floor=(0.52, 0.34, 0.22), glow=0.0),
    "hook":    dict(top=(0.20, 0.20, 0.40), bot=(0.42, 0.36, 0.66), floor=(0.24, 0.22, 0.40), glow=1.0),
    "explain": dict(top=(0.98, 0.84, 0.50), bot=(1.00, 0.94, 0.74), floor=(0.62, 0.44, 0.30), glow=0.4),
    "payoff":  dict(top=(0.86, 0.30, 0.40), bot=(0.98, 0.56, 0.56), floor=(0.52, 0.24, 0.28), glow=0.9),
}
CURT = (0.82, 0.14, 0.22)


def spot(ctx, x0, y0, x1, w, a=0.25):
    ctx.move_to(x0 - 20, y0); ctx.line_to(x0 + 20, y0); ctx.line_to(x1 + w, GROUND_Y); ctx.line_to(x1 - w, GROUND_Y); ctx.close_path()
    ctx.set_source_rgba(1.0, 0.96, 0.70, a); ctx.fill()


def sack(ctx, x, y, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.15 * math.sin(t * 4))
    ctx.move_to(-160, 0); ctx.curve_to(-200, -220, 200, -220, 160, 0); ctx.curve_to(120, 80, -120, 80, -160, 0); ctx.close_path()
    D.fill_stroke(ctx, (0.80, 0.70, 0.52), lw=7)
    ctx.move_to(-60, -200); ctx.curve_to(-120, -300, -40, -360, -20, -420); ctx.line_to(30, -420); ctx.curve_to(10, -340, 60, -280, 20, -200)
    ctx.close_path(); D.fill_stroke(ctx, CURT, lw=6)   # curtain poking out
    D.rrect(ctx, 50, -330, 120, 80, 14); D.fill_stroke(ctx, (0.30, 0.30, 0.36), lw=6)   # spotlight lamp
    C.disc(ctx, 170, -290, 30, (1.0, 0.94, 0.60), lw=5)
    D.label(ctx, "STAGE", -10, -60, 40, WHITE, (0.40, 0.30, 0.20))
    ctx.restore()


def mask(ctx, x, y):
    D.rrect(ctx, x - 110, y - 26, 220, 52, 26); D.fill_stroke(ctx, (0.16, 0.16, 0.20), lw=4)
    for sx in (-1, 1):
        ctx.save(); ctx.translate(x + sx * 48, y); ctx.scale(1.4, 1.0); ctx.arc(0, 0, 14, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(1, 1, 1); ctx.fill()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        ctx.rectangle(0, 0, W, 120); ctx.set_source_rgb(*CURT); ctx.fill()   # what is left of the theatre
        for i in range(9):   # the audience gasping
            hx = 60 + i * 120; hy = 1260
            C.disc(ctx, hx, hy, 50, (0.20, 0.16, 0.26), lw=5)
            C.disc(ctx, hx - 14, hy - 10, 8, WHITE, lw=0); C.disc(ctx, hx + 14, hy - 10, 8, WHITE, lw=0)
            ctx.arc(hx, hy + 18, 10, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        spot(ctx, 200, 0, 700 + 120 * math.sin(t * 2), 160, 0.18)
    elif act == "hook":
        for k in range(3):
            a = math.sin((t / beat) * math.pi * 0.5 + k * 2)
            spot(ctx, 180 + 360 * k, 0, 540 + 400 * a, 140, 0.25)
        Q.bunting(ctx, 160, t, cols=((0.86, 0.14, 0.22), (1.0, 0.84, 0.30)))
    elif act == "explain":
        C.sign(ctx, t, "THE STAR OF IT ALL", (0.86, 0.36, 0.20))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 900); ctx.scale(a, a)
            D.rrect(ctx, -300, 40, 600, 60, 10); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=6)
            spot(ctx, 0, -1000, 0, 120, 0.3)
            C.disc(ctx, 0, -60, 90, (0.86, 0.66, 0.44), lw=6)   # puppy star
            for sx in (-1, 1):
                ctx.save(); ctx.translate(sx * 70, -100); ctx.rotate(sx * 0.4); ctx.scale(0.5, 1.0)
                ctx.arc(0, 0, 40, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, (0.56, 0.38, 0.24), lw=5)
                C.disc(ctx, sx * 30, -70, 10, INK, lw=0)
            C.disc(ctx, 0, -40, 14, INK, lw=0)
            for k in range(4):
                C.flower(ctx, -240 + 160 * k, 60, 0.6, col=(0.92, 0.22, 0.32), sway=0.4 * (k - 1.5))
            Q.sparkle(ctx, -160, -160, 30); Q.sparkle(ctx, 170, -180, 26)
            ctx.restore()
    else:
        for i in range(12):
            ph = (t * 0.5 + i / 12) % 1.0
            D.text(ctx, "CLAP", (i * 197) % W, 1000 - 380 * ph, 40, WHITE, INK, sw=6, alpha=1 - ph)
        Q.sparkle(ctx, 540, 860, 60 + 8 * math.sin(t * 5), col=(1.0, 0.86, 0.30))


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        run = 20 * math.sin(t * 10)
        E.bruno(ctx, t, "sly", "both_up", (0.8, 0.0), dx=-60 + run * 0.3, dy=-abs(run))
        hx, hy = C.bruno_at(t, 0, -262, dx=-60 + run * 0.3, dy=-abs(run))
        mask(ctx, hx, hy)
        px, py = C.bruno_paw(t, "both_up", 1, dx=-60 + run * 0.3, dy=-abs(run))
        sack(ctx, px + 70, py + 10, t)
        C.burst(ctx, 880, 520, 100, "GASP!", 44)
        E.kiki(ctx, t, "panic", "both_up", (-0.6, -0.2), dx=330, scale=0.62)
    else:
        C.rest(ctx, t, act, beat)
