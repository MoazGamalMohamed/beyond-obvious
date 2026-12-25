"""IZ-128 'His bark is worse than his bite' - gag: at the picket fence Bruno holds a BARK meter up to the tiny puppy
next door; its giant WOOF slams the needle to MAX, shakes the yard and blows the leaves, then the BITE meter barely
moves while the puppy nibbles a squeaky toy. Explain: sounds tough, is kind (a grumpy face that melts into a smile).
Payoff: the puppy asleep on Bruno's head."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q
import iz_pack_props3 as R
import iz_pack_props4 as F

PALETTE = {
    "gag":     dict(top=(0.99, 0.74, 0.46), bot=(1.00, 0.92, 0.76), floor=(0.50, 0.70, 0.36), glow=0.4),
    "hook":    dict(top=(0.86, 0.36, 0.30), bot=(0.99, 0.66, 0.50), floor=(0.62, 0.24, 0.22), glow=1.0),
    "explain": dict(top=(0.99, 0.95, 0.88), bot=(1.00, 0.99, 0.95), floor=(0.76, 0.66, 0.54), glow=0.4),
    "payoff":  dict(top=(0.56, 0.48, 0.80), bot=(0.86, 0.78, 0.96), floor=(0.44, 0.62, 0.36), glow=0.9),
}
PUP = (0.96, 0.90, 0.80)


def woof_k(t):
    """1 on each bark, decaying; the puppy barks every 2.2 s."""
    ph = (t % 2.2) / 2.2
    return max(0.0, 1.0 - ph * 3.0)


def meter(ctx, x, y, frac, title, col):
    D.rrect(ctx, x - 150, y - 190, 300, 230, 26); D.fill_stroke(ctx, col, lw=7)
    R.gauge(ctx, x, y - 30, 120, frac)
    D.text(ctx, title, x, y + 14, 40, WHITE, stroke=INK, sw=6)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 160, 300, 80)
        Q.house(ctx, 880, GROUND_Y - 380, 300, 260)
        R.fence(ctx, GROUND_Y - 30, 560, 1080)
        k = woof_k(t)
        for i in range(6):                                     # leaves blown left by the woof
            ph = (t * 0.9 + i / 6) % 1.0
            R.leaf(ctx, 900 - 800 * ph * (0.4 + k), 700 + 60 * math.sin(i * 2 + t * 3), 0.6, rot=t * 4 + i,
                   col=((0.96, 0.62, 0.26), (0.86, 0.36, 0.24))[i % 2])
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: R.bowl(ctx, x, y + 70, 0.9, col=((0.36, 0.62, 0.94), (0.98, 0.80, 0.26))[i % 2]), amp=140)
    elif act == "explain":
        C.sign(ctx, t, "SOUNDS TOUGH, IS KIND", (0.86, 0.36, 0.30))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            mood = "grumpy" if t - h0 < 1.6 else "happy"
            ctx.save(); ctx.translate(540, 780); ctx.scale(a, a)
            F.star_face(ctx, 0, 0, 170, mood=mood, t=t, col=(1.0, 0.80, 0.30) if mood == "happy" else (0.96, 0.56, 0.40))
            if mood == "grumpy":
                P.speech(ctx, 200, -200, "GRRR!", 40)
            else:
                C.heart(ctx, 210, -170, 1.0); C.heart(ctx, -220, -150, 0.8)
            ctx.restore()
    else:
        for i in range(5):
            C.heart(ctx, 160 + 190 * i, 620 + 40 * math.sin(t * 2 + i), 0.8, a=0.85)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        k = woof_k(t)
        sh = 10 * k * math.sin(t * 60)                          # the whole yard shakes on each woof
        ctx.save(); ctx.translate(sh, 0)
        E.bruno(ctx, t, "shock" if k > 0.3 else "happy", "present", (0.8, -0.1), dx=-170)
        px, py = C.bruno_paw(t, "present", side=1, dx=-170)
        meter(ctx, px + 40, py - 210, 0.15 + 0.85 * k, "BARK", (0.36, 0.56, 0.86))
        meter(ctx, 190, 640, 0.08 + 0.04 * math.sin(t * 8), "BITE", (0.40, 0.72, 0.44))
        R.puppy(ctx, 860, GROUND_Y - 170, 1.7, col=PUP)
        Q.bone(ctx, 930, GROUND_Y - 20, 0.6, rot=0.3 * math.sin(t * 7))
        if k > 0.15:
            R.burst(ctx, 820, 840, "WOOF!", int(44 + 40 * k))
            Q.speed_lines(ctx, 700, 1020, n=5, length=220, a=0.7 * k, dirn=-1)
        else:
            P.speech(ctx, 930, 960, "nibble", 30)
        ctx.restore()
        E.kiki(ctx, t, "happy", "chin", (0.4, 0), dx=-80, dy=20, scale=0.66)
    elif act == "payoff":
        C.rest(ctx, t, act, beat)
        # Dec 25: the sleeping puppy was on Bruno's head, hidden behind the recap card; now it naps on the grass
        R.puppy(ctx, 930, GROUND_Y - 100, 1.0, col=PUP)
        C.zzz(ctx, t, 975, GROUND_Y - 250, n=3, size=50)
    else:
        C.rest(ctx, t, act, beat)
