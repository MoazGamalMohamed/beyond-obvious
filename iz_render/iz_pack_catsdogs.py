"""IZ-101 'raining cats and dogs' - gag: kittens and puppies float down from grey clouds under tiny umbrellas
and Bruno runs out with a basket to catch his new friends. Explain: the rain is very, very hard (a big cloud,
thick rain, a puddle meter rising). Payoff: the duo under one big umbrella."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props3 as R

PALETTE = {
    "gag":     dict(top=(0.52, 0.58, 0.70), bot=(0.74, 0.80, 0.88), floor=(0.40, 0.46, 0.54), glow=0.0),
    "hook":    dict(top=(0.22, 0.40, 0.66), bot=(0.46, 0.64, 0.86), floor=(0.20, 0.30, 0.48), glow=1.0),
    "explain": dict(top=(0.78, 0.84, 0.94), bot=(0.92, 0.95, 1.00), floor=(0.52, 0.58, 0.70), glow=0.4),
    "payoff":  dict(top=(0.66, 0.78, 0.92), bot=(0.86, 0.92, 0.98), floor=(0.44, 0.54, 0.62), glow=0.9),
}
FALLERS = [(160, 0.0, "kit", (0.98, 0.70, 0.40)), (420, 0.35, "pup", (0.92, 0.86, 0.76)),
           (700, 0.15, "kit", (0.62, 0.62, 0.66)), (920, 0.55, "pup", (0.98, 0.94, 0.90)),
           (300, 0.70, "pup", (0.86, 0.66, 0.44)), (820, 0.85, "kit", (0.98, 0.86, 0.60))]
UMB = ((0.96, 0.36, 0.50), (1.0, 0.80, 0.26), (0.36, 0.70, 0.96), (0.50, 0.82, 0.46))


def faller(ctx, x, y, kind, col, k, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.15 * math.sin(t * 2 + k))
    P.umbrella(ctx, 0, -110, 0.55, col=UMB[k % 4])
    (R.kitten if kind == "kit" else R.puppy)(ctx, 0, 0, 0.62, col=col)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for x in (40, 1040):   # street houses
            ctx.rectangle(x - 120, GROUND_Y - 420, 240, 420); D.fill_stroke(ctx, (0.70, 0.62, 0.70), lw=6)
            C.wall_window(ctx, x - 55, GROUND_Y - 300, 110, 120, sky=(1.0, 0.90, 0.56))
        R.rain(ctx, t, n=46, a=0.45)
        for x, y, s in ((200, 230, 1.6), (560, 200, 1.9), (920, 240, 1.5)):
            C.cloud(ctx, x, y, s, (0.46, 0.50, 0.60))
        for k, (x, ph0, kind, col) in enumerate(FALLERS):
            ph = (t * 0.16 + ph0) % 1.0
            faller(ctx, x + 30 * math.sin(t * 1.5 + k), 360 + 640 * ph, kind, col, k, t)
        for x in (160, 860):   # puddles
            ctx.save(); ctx.translate(x, GROUND_Y + 60); ctx.scale(1, 0.22); ctx.arc(0, 0, 120, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgba(0.36, 0.56, 0.86, 0.7); ctx.fill()
    elif act == "hook":
        R.rain(ctx, t, n=30, a=0.35)
        for i in range(7):
            b = abs(math.sin((t / beat) * math.pi + i * 0.5))
            C.drop(ctx, 110 + i * 143, 900 - 150 * b, 1.5)
    elif act == "explain":
        C.sign(ctx, t, "RAINING VERY HARD", (0.30, 0.46, 0.80))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 0.4) / 2.0))
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            ctx.save(); ctx.rectangle(-330, -160, 470, 330); ctx.clip()
            R.rain(ctx, t, x0=-330, x1=170, y0=-130, y1=170, n=28, speed=2.6, a=0.9, lw=9)
            ctx.restore()
            C.cloud(ctx, -90, -150, 2.4, (0.42, 0.46, 0.56))
            ctx.save(); ctx.translate(-90, 180); ctx.scale(1, 0.25); ctx.arc(0, 0, 220 * (0.4 + 0.6 * u), 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgba(0.36, 0.56, 0.86, 0.85); ctx.fill()
            D.rrect(ctx, 230, -150, 90, 330, 30); D.fill_stroke(ctx, WHITE, lw=7)
            hh = 300 * u
            D.rrect(ctx, 245, 165 - hh, 60, hh, 20); D.fill_stroke(ctx, (0.36, 0.56, 0.86), lw=0)
            C.drop(ctx, 275, -190, 1.6)
            ctx.restore()
    else:
        R.rain(ctx, t, n=30, a=0.35)
        P.umbrella(ctx, 540, 945, 2.0, col=(0.96, 0.36, 0.50))


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "excited", "both_up", (0.2, -0.9), dx=-40)
        bx, by = C.bruno_at(t, 0, -150, dx=-40)
        R.basket(ctx, bx, by + 10, 0.9)
        R.puppy(ctx, bx - 30, by - 20, 0.5); R.kitten(ctx, bx + 40, by - 10, 0.48)
        E.kiki(ctx, t, "shock", "both_up", (-0.5, -0.8), dx=150, scale=0.84)
        kx, ky = C.kiki_at(t, 0, -330, dx=150, s=0.84)
        P.umbrella(ctx, kx, ky - 20, 0.8, col=(0.36, 0.70, 0.96))
    else:
        C.rest(ctx, t, act, beat)
