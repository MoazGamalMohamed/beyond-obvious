"""IZ-120 'break the bank' - gag: at the toy shop Bruno smashes his piggy bank with a toy mallet and the coins
bounce down the hall, but the big red ball costs one coin. Explain: it costs way too much, more than you have
(a 999 price tag against three coins). Payoff: a small treat and a happy, whole piggy bank."""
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
    "gag":     dict(top=(0.98, 0.82, 0.60), bot=(1.00, 0.93, 0.80), floor=(0.72, 0.54, 0.42), glow=0.0),
    "hook":    dict(top=(0.36, 0.66, 0.46), bot=(0.62, 0.86, 0.64), floor=(0.30, 0.52, 0.36), glow=1.0),
    "explain": dict(top=(0.96, 0.92, 0.84), bot=(1.00, 0.98, 0.93), floor=(0.70, 0.64, 0.56), glow=0.4),
    "payoff":  dict(top=(0.98, 0.76, 0.80), bot=(1.00, 0.90, 0.92), floor=(0.66, 0.48, 0.52), glow=0.9),
}
PIG_X = 500
SMASH = 0.3          # s after the gag starts: the mallet lands, so the cover (gag + 1 s) shows coins flying


def _g0():
    return E._TL.act_start("gag") or 0.0


def _gag_u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def big_ball(ctx, x, y, r):
    ctx.arc(x, y, r, 0, 2 * math.pi); D.fill_stroke(ctx, (0.90, 0.22, 0.26), lw=7)
    ctx.arc(x - r * 0.35, y - r * 0.35, r * 0.2, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill()


def mallet(ctx, x, y, ang):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.move_to(0, 0); ctx.line_to(150, 0); ctx.set_source_rgb(*INK); ctx.set_line_width(20); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(150, 0); ctx.set_source_rgb(0.80, 0.58, 0.32); ctx.set_line_width(10); ctx.stroke()
    D.rrect(ctx, 140, -50, 70, 100, 18); D.fill_stroke(ctx, (0.36, 0.62, 0.94), lw=6)
    ctx.restore()


def coins_out(ctx, t):
    """Coins burst out of the piggy at the smash and bounce away down the hall."""
    p = (t - _g0() - SMASH) / 3.0
    if p <= 0:
        return
    p = min(1.0, p)
    for i in range(9):
        side = 1 if i % 3 else -1
        reach = (180 + 60 * (i % 4)) * side
        x = PIG_X + reach * (1 - (1 - p) ** 2)
        hop = (220 - 18 * i) * abs(math.sin(math.pi * (1.5 + 0.3 * (i % 3)) * p)) * (1 - p) ** 1.5
        F.coin(ctx, x, GROUND_Y - 30 - hop, 24, spin=t * 9 + i)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act == "gag")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        D.rrect(ctx, 640, 860, 420, 26, 8); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=5)      # toy shelf
        big_ball(ctx, 760, 780, 80)
        Q.striped_ball(ctx, 930, 815, 45, spin=t)
        u = _gag_u(t)
        hi = 0.5 <= u < 0.75                                          # line 3: "the ball costs one coin"
        Q.tag(ctx, 760, 940, "1 COIN", size=40 if hi else 32, col=(1.0, 0.94, 0.60) if hi else (1.0, 0.98, 0.90), rot=-0.08)
        if hi:
            Q.sparkle(ctx, 860, 920, 26)
        D.label(ctx, "TOY SHOP", 840, 560, 44, WHITE, (0.86, 0.36, 0.30))
    elif act == "hook":
        def fn(x, y, i):
            if i % 2:
                F.coin(ctx, x, y, 60, spin=t * 5 + i)
            else:
                F.piggy(ctx, x, y + 90, 0.6)
        F.bounce_row(ctx, t, beat, fn, amp=150)
    elif act == "explain":
        C.sign(ctx, t, "COSTS TOO MUCH", (0.86, 0.36, 0.30))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 1.2) / 0.5))
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            ctx.save(); ctx.translate(-150, -20); ctx.rotate(-0.12)                          # the big price tag
            ctx.move_to(-150, -110); ctx.line_to(110, -110); ctx.line_to(170, 0); ctx.line_to(110, 110); ctx.line_to(-150, 110)
            ctx.close_path(); D.fill_stroke(ctx, WHITE, lw=7)
            ctx.arc(120, 0, 14, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            D.text(ctx, "999", -20, 34, 96, (0.86, 0.22, 0.26))
            ctx.restore()
            for k in range(3):                                                                    # what you have
                F.coin(ctx, 230, 110 - 34 * k, 50, spin=0.0)
            if u > 0:
                P.cross(ctx, 230, 50, 0.9 * u)
            ctx.restore()
    else:
        F.piggy(ctx, 130, 1250, 0.6)
        Q.sparkle(ctx, 200, 1000, 22)
        F.ice_cream(ctx, 960, 1080, 0.9, rot=0.15)
        F.coin(ctx, 880, 1200, 30, spin=t * 4)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _gag_u(t)
        dx = -160
        mood = "excited" if u < 0.72 else "shock"
        E.bruno(ctx, t, mood, "point", (0.8, 0.3), dx=dx)
        px, py = C.bruno_paw(t, "point", side=1, dx=dx)
        tt = t - _g0()
        hit = math.atan2(GROUND_Y - 150 - py, PIG_X - 20 - px)                 # mallet head lands on the piggy's back
        swing = hit - 1.7 * (1 - min(1.0, max(0.0, (tt + 0.2) / 0.5)))      # raised, then down
        F.piggy(ctx, PIG_X, GROUND_Y, 0.75, cracked=min(1.0, max(0.0, (tt - SMASH) / 0.4)))
        coins_out(ctx, t)
        mallet(ctx, px, py, swing)
        E.kiki(ctx, t, "shock", "chin", (-0.8, 0.2), dx=230, scale=0.8)
        if u > 0.75:
            R.burst(ctx, 330, 640, "OOPS!", 40)
        else:
            R.burst(ctx, 330, 640, "CLINK CLANK!", 34, fill=(1.0, 0.90, 0.50))
    else:
        C.rest(ctx, t, act, beat)
