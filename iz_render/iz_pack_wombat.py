"""IZ-063 'wombats poop cubes' (animal fact) - gag: Bruno finds little brown cubes on a rock and shakes them
like dice; Kiki yells no. Explain: the end of a wombat's gut has stiffer and softer bands that shape the
sides into cubes; up to about a hundred a night, stacked on rocks and logs to mark territory.
Sources: Yang et al., Soft Matter 17, 475 (2021); Ig Nobel Physics 2019."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, prog
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P

PALETTE = {
    "gag":     dict(top=(0.98, 0.86, 0.66), bot=(1.00, 0.95, 0.84), floor=(0.72, 0.52, 0.34), glow=0.0),
    "hook":    dict(top=(0.56, 0.78, 0.46), bot=(0.84, 0.94, 0.70), floor=(0.44, 0.58, 0.32), glow=1.0),
    "explain": dict(top=(0.98, 0.95, 0.86), bot=(0.94, 0.88, 0.74), floor=(0.60, 0.50, 0.38), glow=0.4),
    "payoff":  dict(top=(0.20, 0.22, 0.44), bot=(0.44, 0.36, 0.62), floor=(0.40, 0.34, 0.30), glow=0.9),
}


def gut(ctx, cx, cy, t, a=1.0):
    """A horizontal gut tube with alternating stiff (dark) and soft (light) bands squeezing a cube out."""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(a, a)
    for k in range(8):
        x = -360 + 80 * k
        stiff = k % 2 == 0
        squeeze = 0 if stiff else 10 * math.sin(t * 4 + k)
        D.rrect(ctx, x, -90 + squeeze, 80, 180 - 2 * squeeze, 18)
        D.fill_stroke(ctx, (0.86, 0.46, 0.50) if stiff else (0.98, 0.76, 0.78), lw=5)
    P.cube(ctx, 360, 60, 54)
    P.arrow(ctx, 220, 0, 290, 0, col=INK, lw=8, head=22)
    D.label(ctx, "STIFF", -320, 150, 30, fg=WHITE, bg=(0.86, 0.46, 0.50), pad=12)
    D.label(ctx, "SOFT", -160, 150, 30, fg=INK, bg=(0.98, 0.76, 0.78), pad=12)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 880, 420, 70, rays=10)
        P.rock(ctx, 760, GROUND_Y + 10, 300, 170)
        for k, (dx, lv) in enumerate(((-50, 0), (10, 0), (70, 0), (-20, 1), (40, 1))):
            P.cube(ctx, 760 + dx, GROUND_Y - 160 - 52 * lv, 30)
    elif act == "hook":
        b = abs(math.sin((t / beat) * math.pi))
        for k in range(6):
            x = 110 + 172 * k
            P.cube(ctx, x, 980 - 120 * (b if k % 2 else 1 - b), 44)
        x = ((t * 150) % (W + 500)) - 250
        P.wombat(ctx, x, GROUND_Y + 90, 0.8, t)
    elif act == "explain":
        C.sign(ctx, t, "THE GUT SHAPES THE CUBES", (0.56, 0.40, 0.28), w=860)
        a = C.pop(t)
        if a > 0.05:
            gut(ctx, 540, 760, t, a * 0.85)   # centred: inside every explain framing
            ctx.save(); ctx.translate(540, 990); ctx.scale(a, a)
            D.label(ctx, "UP TO 100 A NIGHT", 0, 0, 44, fg=WHITE, bg=(0.56, 0.40, 0.28), pad=18)
            ctx.restore()
    else:
        C.stars(ctx, t, beat, n=26, y1=900, seed=9)
        C.disc(ctx, 900, 380, 56, (0.96, 0.94, 0.80))
        P.rock(ctx, 920, GROUND_Y + 10, 220, 130)
        for dx in (-40, 10, 60):
            P.cube(ctx, 920 + dx - 10, GROUND_Y - 120, 24)
        P.wombat(ctx, 140, GROUND_Y + 40, 0.6, t)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "excited", "up", (0.6, -0.6), dx=-200)
        px, py = C.bruno_paw(t, "up", 1, dx=-200)
        for k in range(2):   # shaking the 'dice'
            P.cube(ctx, px - 10 + 40 * k + 8 * math.sin(t * 30 + k), py + 10, 26)
        E.kiki(ctx, t, "panic", "both_up", (-1.0, -0.2), dx=290, scale=0.74)
        C.burst(ctx, 470, 640, 140, "NOT DICE!", 34)
    else:
        C.rest(ctx, t, act, beat)
