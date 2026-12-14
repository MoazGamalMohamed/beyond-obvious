"""IZ-122 'the last straw' - gag: Bruno piles bundle after bundle of straw on a patient camel, then adds one tiny
straw and the camel flops down. Explain: one small thing too many after lots of trouble (a patience meter that
jumps to the red when a single straw lands). Payoff: the spilled juice and the single straw."""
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
    "gag":     dict(top=(0.98, 0.76, 0.48), bot=(1.00, 0.91, 0.72), floor=(0.88, 0.72, 0.44), glow=0.0),
    "hook":    dict(top=(0.86, 0.48, 0.30), bot=(0.98, 0.70, 0.46), floor=(0.62, 0.36, 0.22), glow=1.0),
    "explain": dict(top=(0.94, 0.92, 0.86), bot=(0.99, 0.98, 0.94), floor=(0.66, 0.62, 0.54), glow=0.4),
    "payoff":  dict(top=(0.98, 0.84, 0.52), bot=(1.00, 0.94, 0.76), floor=(0.74, 0.58, 0.36), glow=0.9),
}
CAMEL_X = 680
DROP0, DROP1, FLOP = 0.55, 0.70, 0.74     # gag fractions: last straw falls, lands, camel flops (line 4)


def _gag_u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def juice(ctx, x, y, s=1.0):
    """A tipped-over glass with a juice puddle; (x, y) = floor under the glass."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.0, 0.25); ctx.arc(110, -40, 120, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, (1.0, 0.66, 0.20), lw=5)
    ctx.save(); ctx.translate(0, -40); ctx.rotate(-1.45)
    ctx.move_to(-40, -70); ctx.line_to(40, -70); ctx.line_to(30, 70); ctx.line_to(-30, 70); ctx.close_path()
    ctx.set_source_rgba(0.86, 0.94, 1.0, 0.9); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.restore(); ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 900, 470, 70, rays=10)
        for x, yy, r in ((150, GROUND_Y + 40, 260), (820, GROUND_Y + 60, 340)):
            ctx.save(); ctx.translate(x, yy); ctx.scale(1.6, 0.5); ctx.arc(0, 0, r, math.pi, 2 * math.pi); ctx.restore()
            ctx.set_source_rgba(0.96, 0.80, 0.52, 0.9); ctx.fill()
        Q.cactus(ctx, 60, GROUND_Y, 0.9)
    elif act == "hook":
        def fn(x, y, i):
            if i % 2:
                F.one_straw(ctx, x, y, 140, rot=t * 3 + i)
            else:
                F.straw_bundle(ctx, x, y, 150, 60, rot=0.2 * math.sin(t * 3 + i))
        F.bounce_row(ctx, t, beat, fn, amp=150)
    elif act == "explain":
        C.sign(ctx, t, "ONE TOO MANY", (0.80, 0.42, 0.24))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            tt = t - h0
            land = min(1.0, max(0.0, (tt - 1.6) / 0.5))
            frac = 0.25 + 0.55 * min(1.0, tt / 1.6) + 0.25 * land
            ctx.save(); ctx.translate(540, 840); ctx.scale(a, a)
            R.gauge(ctx, 0, 60, 220, frac)
            D.label(ctx, "PATIENCE", 0, 120, 36, WHITE, INK)
            F.one_straw(ctx, 0, -260 + 110 * land, 130, rot=0.15 * (1 - land))
            if land >= 1:
                R.burst(ctx, 230, -150, "TOO MANY!", 30)
            ctx.restore()
    else:
        juice(ctx, 90, 1250, 0.8)
        F.straw_bundle(ctx, 950, 1230, 170, 64)
        F.one_straw(ctx, 950, 1170, 130, rot=-0.1)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _gag_u(t)
        flop = min(1.0, max(0.0, (u - FLOP) / 0.05))
        hx, hy = F.camel(ctx, CAMEL_X, GROUND_Y, 0.8, sag=flop)
        n = 4 + int(3 * min(1.0, u / 0.45))                            # the pile grows: more and more
        top = hy
        for k in range(n):
            spread = flop * (k + 1) * 30
            F.straw_bundle(ctx, hx + 20 + (12 if k % 2 else -12) + spread * (1 if k % 2 else -1) * 0.6,
                           hy - 28 - 46 * k + flop * 12 * k, 190, 50, rot=(0.06 if k % 2 else -0.06) + flop * (0.3 if k % 2 else -0.3))
            top = hy - 28 - 46 * k - 30
        dx = -210
        mood = "excited" if u < DROP0 else ("shock" if u >= FLOP else "wise")
        pose = "up" if u < DROP0 else "rest"
        E.bruno(ctx, t, mood, pose, (0.8, -0.6), dx=dx)
        if u < DROP0:
            px, py = C.bruno_paw(t, "up", side=1, dx=dx)
            F.one_straw(ctx, px + 20, py - 10, 120, rot=-0.5)                # "just one more!"
        elif u < FLOP:
            k = min(1.0, (u - DROP0) / (DROP1 - DROP0))
            F.one_straw(ctx, hx + 20, top - 260 * (1 - k) - 8, 120, rot=0.4 * (1 - k))
        else:
            F.one_straw(ctx, hx + 60, GROUND_Y - 40, 120, rot=0.2)
            R.burst(ctx, 820, 620, "FLOP!", 44)
        E.kiki(ctx, t, "shock" if u >= FLOP else "sly", "chin", (-0.8, -0.4), dx=275, scale=0.6)
    else:
        C.rest(ctx, t, act, beat)
