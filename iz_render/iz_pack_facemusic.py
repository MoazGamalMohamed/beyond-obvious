"""IZ-057 'face the music' - gag: Bruno breaks a vase, Grandma says 'face the music', and he turns to face a
giant marching band. Explain: accept the results of what you did; own it, don't hide or blame a friend.
Payoff: the glued-up vase with a SORRY note."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, prog
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P

PALETTE = {
    "gag":     dict(top=(0.94, 0.88, 0.98), bot=(0.99, 0.96, 1.00), floor=(0.56, 0.46, 0.62), glow=0.0),
    "hook":    dict(top=(0.56, 0.36, 0.86), bot=(0.86, 0.62, 0.96), floor=(0.40, 0.28, 0.58), glow=1.0),
    "explain": dict(top=(0.98, 0.95, 0.86), bot=(0.94, 0.88, 0.74), floor=(0.60, 0.50, 0.38), glow=0.4),
    "payoff":  dict(top=(0.98, 0.84, 0.90), bot=(1.00, 0.95, 0.97), floor=(0.62, 0.44, 0.52), glow=0.9),
}


def band(ctx, t, beat):
    """A big brass band on a stage platform behind Kiki."""
    hit = abs(math.sin((t / beat) * math.pi))
    D.rrect(ctx, 470, 960, 640, 60, 10); D.fill_stroke(ctx, (0.86, 0.30, 0.36), lw=6)
    P.drum(ctx, 600, 960, 0.85, t, hit)
    P.tuba(ctx, 800, 960, 0.8)
    P.drum(ctx, 990, 960, 0.85, t, 1 - hit)
    for k in range(5):
        ph = (t * 0.5 + k / 5) % 1.0
        P.note(ctx, 520 + 110 * k, 700 - 300 * ph, 1.0, a=1 - ph)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        D.rrect(ctx, 80, 1040, 220, 30, 8); D.fill_stroke(ctx, P.WOOD, lw=5)              # little table
        ctx.rectangle(176, 1070, 28, GROUND_Y - 1070); D.fill_stroke(ctx, P.WOOD, lw=5)
        P.vase(ctx, 440, GROUND_Y + 30, 0.9, broken=True)
        band(ctx, t, beat)
    elif act == "hook":
        hit = abs(math.sin((t / beat) * math.pi))
        P.drum(ctx, 160, 760, 1.0, t, hit); P.drum(ctx, 920, 760, 1.0, t, 1 - hit)
        for k in range(8):
            ph = (t * 0.4 + k / 8) % 1.0
            P.note(ctx, 70 + k * 130, 1100 - 700 * ph, 1.1, col=WHITE, a=1 - ph)
    elif act == "explain":
        C.sign(ctx, t, "OWN WHAT YOU DID", (0.56, 0.36, 0.86), w=720)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 780); ctx.scale(a, a)
            P.vase(ctx, -300, 60, 0.8, broken=True)
            P.arrow(ctx, -200, 0, -110, 0, col=(0.56, 0.36, 0.86))
            P.speech(ctx, 0, -10, "SORRY!", 44, bg=(1.0, 0.95, 0.70))
            P.arrow(ctx, 110, 0, 200, 0, col=(0.56, 0.36, 0.86))
            P.vase(ctx, 300, 80, 0.8)
            C.heart(ctx, 340, -90, 1.2)
            ctx.restore()
    else:
        a = C.pop(t, "payoff")
        P.vase(ctx, 540, GROUND_Y + 40, 0.9)
        for k, (x, y) in enumerate(((120, 960), (960, 940), (200, 1120), (900, 1130))):
            C.heart(ctx, x, y + 14 * math.sin(t * 3 + k), 1.1, a=a)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "panic", "both_up", (1.0, -0.3), dx=-170)
        E.kiki(ctx, t, "wise", "chin", (-0.6, 0.0), dx=250, scale=0.80)
        C.burst(ctx, 250, 700, 140, "THE MUSIC?!", 32)
    else:
        C.rest(ctx, t, act, beat)
