"""IZ-143 'Bury the hatchet' - gag: in the backyard Bruno and Kiki tug at one ball, arguing (MINE!) while the sky
turns to night and back; Kiki says bury it, so Bruno digs like a dog burying a bone, dirt flying in a fountain, and
drops a little wooden toy hatchet in; old bones pop out and the hatchet is gone. Explain: stop the fight (a paw and
a wing shaking, a dove). Payoff: a flower grows on the spot and they play ball together."""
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
import iz_pack_props5 as V
import idiomzoo as IZ

PALETTE = {
    "gag":     dict(top=(0.56, 0.82, 0.98), bot=(0.86, 0.96, 0.98), floor=(0.36, 0.66, 0.30), glow=0.6),
    "hook":    dict(top=(0.62, 0.44, 0.28), bot=(0.86, 0.70, 0.50), floor=(0.40, 0.26, 0.14), glow=1.0),
    "explain": dict(top=(0.96, 0.99, 0.94), bot=(1.00, 1.00, 1.00), floor=(0.76, 0.86, 0.70), glow=0.4),
    "payoff":  dict(top=(0.98, 0.76, 0.56), bot=(1.00, 0.92, 0.80), floor=(0.40, 0.68, 0.32), glow=0.9),
}
DIRT = (0.56, 0.38, 0.22)
HOLE_X = 640
NIGHT0, NIGHT1, DIG_U, DROP_U = 0.27, 0.50, 0.52, 0.76
COVER_U = 0.66                                                        # cold open: the dirt fountain


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def night(u):
    return math.sin(math.pi * min(1.0, max(0.0, (u - NIGHT0) / (NIGHT1 - NIGHT0))))


def hole(ctx, k):
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(HOLE_X, GROUND_Y + 50); ctx.scale(1.0, 0.30)
    ctx.arc(0, 0, 150 * k, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, (0.30, 0.20, 0.12), lw=6)
    ctx.save(); ctx.translate(HOLE_X + 170 * k, GROUND_Y + 30); ctx.scale(1.0, 0.45)   # the dirt pile
    ctx.arc(0, 0, 110 * k, math.pi, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, DIRT, lw=6)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        u = _u(t)
        n = night(u)
        if n > 0.01:                                                    # they argued all night
            ctx.rectangle(0, 0, W, GROUND_Y); ctx.set_source_rgba(0.08, 0.10, 0.30, 0.82 * n); ctx.fill()
            if n > 0.5:
                C.stars(ctx, t, None, n=22, y1=900, seed=8)
            ctx.arc(860, 360, 70, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.96, 0.78, n); ctx.fill()
        else:
            C.sun(ctx, t, 880, 330, 90)
        R.fence(ctx, GROUND_Y - 120, 0, 1080, col=(0.92, 0.80, 0.62))
        R.bush(ctx, 120, GROUND_Y - 110, 1.2)
        R.bush(ctx, 980, GROUND_Y - 110, 1.0)
        hole(ctx, _ease((u - DIG_U) / 0.18))
    elif act == "hook":
        def clod(x, y, i):
            ctx.arc(x, y + 30, 46 + 8 * (i % 2), 0, 2 * math.pi); D.fill_stroke(ctx, DIRT, lw=6)
            ctx.arc(x - 14, y + 16, 10, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
        F.bounce_row(ctx, t, beat, clod, amp=160)
    elif act == "explain":
        C.sign(ctx, t, "STOP THE FIGHT", (0.30, 0.62, 0.32))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 850); ctx.scale(a, a)       # Dec 22: dove clear of the sign in exp shots
            shake = 18 * math.sin(t * 9)
            for sx, col in ((-1, IZ.TAN), (1, (0.16, 0.70, 0.66))):       # Bruno's paw and Kiki's wing, shaking
                ctx.move_to(sx * 330, 230); ctx.curve_to(sx * 260, 150, sx * 150, shake + 40, sx * 40, shake)
                ctx.set_source_rgb(*INK); ctx.set_line_width(70); ctx.set_line_cap(1); ctx.stroke()
                ctx.move_to(sx * 330, 230); ctx.curve_to(sx * 260, 150, sx * 150, shake + 40, sx * 40, shake)
                ctx.set_source_rgb(*col); ctx.set_line_width(54); ctx.stroke()
            ctx.save(); ctx.translate(34, shake - 4); ctx.rotate(-0.5); ctx.scale(1.5, 0.8)
            ctx.arc(0, 0, 40, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, (0.16, 0.70, 0.66), lw=6)
            ctx.arc(-26, shake + 6, 46, 0, 2 * math.pi); D.fill_stroke(ctx, IZ.TAN, lw=6)
            for sx in (-1, 1):                                              # shake lines
                for k in range(2):
                    ctx.arc(sx * (90 + 26 * k), shake - 10, 30 + 14 * k, -0.6 if sx > 0 else math.pi - 0.6, 0.6 if sx > 0 else math.pi + 0.6)
                    ctx.set_source_rgba(*INK, 0.7); ctx.set_line_width(5); ctx.stroke()
            V.small_bird(ctx, 0, -100 + 10 * math.sin(t * 3), 1.15, col=(0.98, 0.98, 1.0), t=t)   # the dove of peace
            C.heart(ctx, -150, -140 - 10 * math.sin(t * 4), 0.7)
            C.heart(ctx, 150, -140 - 10 * math.sin(t * 4 + 1), 0.7)
            ctx.restore()
    else:
        C.flower(ctx, HOLE_X + 290, GROUND_Y - 10, 1.4 * min(1.0, 0.3 + C.pop(t, "payoff")), col=(0.98, 0.45, 0.55), sway=0.1 * math.sin(t * 2))
        C.flower(ctx, HOLE_X + 380, GROUND_Y - 10, 1.0 * min(1.0, C.pop(t, "payoff")), col=(1.0, 0.82, 0.30), sway=0.1 * math.sin(t * 2 + 1))


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        if u < DIG_U - 0.02:                                            # the silly fight over one ball
            tug = 30 * math.sin(t * 5)
            E.bruno(ctx, t, "sly" if u < 0.15 else "panic", "point", (0.8, 0.0), dx=-40 + tug, dy=0, scale=1.0)
            E.kiki(ctx, t, "sly" if u < 0.15 else "shock", "point", (-0.8, 0.0), dx=60 + tug, dy=0, scale=0.92)
            Q.striped_ball(ctx, 540 + tug, GROUND_Y - 300, 52, spin=t * 2)
            i = int(t * 2.2) % 2
            P.speech(ctx, (300, 790)[i] + tug, 760, "MINE!", 46)
        else:
            E.kiki(ctx, t, "wise" if u < DROP_U else "shock", "present" if u < DROP_U else "both_up", (-0.6, 0.2),
                   dx=880 - E.KIKI_X, dy=0, scale=0.86)
            kx, ky = C.kiki_at(t, -110, -170, dx=880 - E.KIKI_X, s=0.86)
            Q.striped_ball(ctx, kx, ky, 44, spin=0.0)
            k = min(1.0, (u - DIG_U) / 0.04)
            bx = HOLE_X - 150
            dig = u < DROP_U
            E.bruno(ctx, t, "excited" if dig else "shock", "both_up" if not dig else "rest", (0.6, 0.8) if dig else (0.0, -0.3),
                    dx=bx - E.BRUNO_X, dy=20 * abs(math.sin(t * 14)) if dig else 0, scale=0.96)
            if dig:                                                      # the dirt fountain, dog style
                for i in range(12):
                    ph = (t * 1.8 + i / 12) % 1.0
                    x = HOLE_X - 40 - 520 * ph
                    y = GROUND_Y + 20 - 620 * ph + 760 * ph * ph
                    ctx.arc(x, y, 18 + 10 * (i % 3), 0, 2 * math.pi); D.fill_stroke(ctx, DIRT, lw=4)
                if int(t * 3) % 2 == 0:
                    C.burst(ctx, HOLE_X + 40, GROUND_Y - 560, 78, "DIG!", size=34)
            # the toy hatchet drops in; old bones pop out
            if u > DROP_U - 0.08:
                kd = _ease((u - (DROP_U - 0.08)) / 0.08)
                if kd < 1.0:
                    ctx.save(); ctx.rectangle(0, 0, W, GROUND_Y + 50); ctx.clip()
                    V.hatchet(ctx, HOLE_X, GROUND_Y - 300 + 360 * kd, 0.8, rot=3.0 * kd)
                    ctx.restore()
            if u > DROP_U:
                kb = (u - DROP_U) / (1 - DROP_U)
                for j in range(3):
                    kk = min(1.0, max(0.0, kb * 3 - j * 0.4))
                    x = HOLE_X + (-160 + 160 * j) * kk
                    y = GROUND_Y + 30 - 420 * math.sin(math.pi * min(1.0, kk)) * (1 - 0.3 * j) + 40 * kk
                    Q.bone(ctx, x, y, 0.7, rot=kk * 6 + j)
                if kb > 0.4:
                    R.qmark(ctx, bx, GROUND_Y - 470 - 16 * math.sin(t * 4), 170, col=(0.98, 0.62, 0.20))
    elif act == "payoff":                                               # playing ball together, the ball bouncing between them
        C.rest(ctx, t, act, beat)
        ph = (t * 0.8) % 2.0
        k = ph if ph < 1 else 2 - ph
        x = E.BRUNO_X + 40 + (E.KIKI_X - E.BRUNO_X - 80) * k
        y = 960 - 80 * math.sin(math.pi * k)          # Dec 27: was 140, the top of the arc slid under the recap card
        Q.striped_ball(ctx, x, y, 40, spin=t * 4)
    else:
        C.rest(ctx, t, act, beat)
