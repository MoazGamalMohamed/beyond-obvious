"""IZ-141 'We blink about 15 times a minute' (body fact) - gag: at a kids' bedroom table at night Bruno has a staring
contest with a teddy bear; he opens his eyes wide and stares bravely (eyes watering), then blinks and loses again
and again while the BLINKS counter ticks up, because the teddy's button eyes never blink. Explain: a big eye whose
lid sweeps across it, about 15 a minute and more than 13,000 a day. Payoff: Bruno hugs the teddy; the counter keeps
ticking."""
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
    "gag":     dict(top=(0.12, 0.16, 0.36), bot=(0.30, 0.30, 0.56), floor=(0.36, 0.26, 0.40), glow=0.8),
    "hook":    dict(top=(0.98, 0.78, 0.30), bot=(1.00, 0.92, 0.62), floor=(0.82, 0.54, 0.16), glow=1.0),
    "explain": dict(top=(0.95, 0.96, 1.00), bot=(1.00, 1.00, 1.00), floor=(0.76, 0.78, 0.90), glow=0.4),
    "payoff":  dict(top=(0.20, 0.22, 0.48), bot=(0.44, 0.42, 0.72), floor=(0.40, 0.30, 0.46), glow=0.9),
}
GOLD = (1.0, 0.82, 0.36)
BLINKS = (0.52, 0.60, 0.68, 0.76, 0.84, 0.92)                         # he loses on line 3 and keeps losing
BX, TX = 380, 690                                                     # Bruno and the teddy, nose to nose
COVER_U = 0.40                                                        # cold open: the big brave stare


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def n_blinks(u):
    return sum(1 for b in BLINKS if u >= b)


def closed(u):
    return any(b <= u < b + 0.03 for b in BLINKS)


def no_auto_blink(t):
    """The character kit blinks by itself every 3.6 s; skip those frames so only our blinks show."""
    return t + 0.17 if ((t + 1.3) % 3.6) < 0.165 else t


def lids(ctx, t, dx, dy, s):
    for sx in (-1, 1):
        x, y = C.bruno_at(t, sx * 34, -250, dx=dx, dy=dy, s=s)
        r = 26 * 1.3 * s
        ctx.save(); ctx.translate(x, y); ctx.scale(1.0, 1.0)
        ctx.arc(0, 0, r + 3, 0, 2 * math.pi); ctx.set_source_rgb(*IZ.TAN); ctx.fill()
        if sx > 0:
            ctx.arc(0, 0, r + 3, 0, 2 * math.pi); ctx.set_source_rgba(*IZ.BROWN, 0.55); ctx.fill()
        ctx.arc(0, -r * 0.2, r * 0.8, 0.25 * math.pi, 0.75 * math.pi)
        ctx.set_source_rgb(*INK); ctx.set_line_width(7 * s); ctx.set_line_cap(1); ctx.stroke()
        ctx.restore()


def blink_counter(ctx, x, y, n, s=1.0):
    D.label(ctx, "BLINKS", x, y - 96 * s, 34 * s, INK, GOLD)
    F.counter(ctx, x, y, n, s)


def bedroom(ctx, t):
    C.wall_window(ctx, 760, 420, 240, 280, sky=(0.10, 0.14, 0.34))
    ctx.arc(905, 500, 40, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.96, 0.78); ctx.fill()
    ctx.arc(890, 490, 36, 0, 2 * math.pi); ctx.set_source_rgb(0.10, 0.14, 0.34); ctx.fill()
    for k in range(5):
        ctx.arc(790 + 40 * k, 610 - 30 * (k % 2), 4, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 0.8, 0.9); ctx.fill()
    # lamp glow (warm), lamp and the table
    ctx.arc(130, 930, 260, 0, 2 * math.pi); ctx.set_source_rgba(*GOLD, 0.16 + 0.03 * math.sin(t * 3)); ctx.fill()
    ctx.rectangle(118, 960, 24, 140); D.fill_stroke(ctx, (0.40, 0.30, 0.24), lw=4)
    ctx.move_to(60, 960); ctx.line_to(90, 860); ctx.line_to(170, 860); ctx.line_to(200, 960); ctx.close_path()
    D.fill_stroke(ctx, GOLD, lw=5)
    D.rrect(ctx, 40, 1196, 1000, 30, 10); D.fill_stroke(ctx, (0.74, 0.52, 0.32), lw=6)         # a low play table
    for x in (90, 990):
        ctx.rectangle(x - 12, 1226, 24, GROUND_Y - 1226); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=4)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=True)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.stars(ctx, t, None, n=10, y1=360, seed=6)
        bedroom(ctx, t)
        u = _u(t)
        blink_counter(ctx, 540, 640, n_blinks(u), 1.1)
        if any(b <= u < b + 0.06 for b in BLINKS):
            C.burst(ctx, 540, 860, 78, "BLINK!", size=30)
    elif act == "hook":
        def eye(x, y, i):
            op = abs(math.sin(math.pi * (t / beat + 0.25 * i)))
            ctx.save(); ctx.translate(x, y); ctx.scale(1.0, max(0.08, op))
            R.big_eye(ctx, 0, 0, 70, look=(0.3 * math.sin(t + i), 0), vein=False)
            ctx.restore()
            ctx.move_to(x - 76, y); ctx.curve_to(x - 40, y - 76, x + 40, y - 76, x + 76, y)
            ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        F.bounce_row(ctx, t, beat, eye, amp=130)
    elif act == "explain":
        C.sign(ctx, t, "ABOUT 15 A MINUTE", (0.40, 0.46, 0.86))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            sp = next(((ac, t0, t1) for ac, t0, t1 in E._TL.spans if ac == "explain"), None)
            mid = h0 + (0.5 * (sp[2] - sp[1]) if sp else 3.0)
            ctx.save(); ctx.translate(540, 720); ctx.scale(a, a)
            R.big_eye(ctx, 0, 0, 150, look=(0.0, 0.0), vein=False)
            ph = ((t - h0) / 4.0) % 1.0                                   # one sweep every 4 s (15 a minute)
            lid = max(0.0, math.sin(math.pi * min(1.0, ph / 0.12)))
            if lid > 0.02:
                ctx.save(); ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.clip()
                ctx.rectangle(-160, -160, 320, 300 * lid + 10); ctx.set_source_rgb(0.98, 0.80, 0.66); ctx.fill()
                ctx.move_to(-150, -160 + 300 * lid + 10); ctx.line_to(150, -160 + 300 * lid + 10)
                ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
                ctx.restore()
            ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
            C.drop(ctx, 150 - 300 * ph, 60, 1.0, col=(0.60, 0.86, 1.0), a=0.9)  # the wet film the lid spreads
            ctx.restore()
            D.label(ctx, "15 PER MINUTE", 540, 940, 50, WHITE, (0.40, 0.46, 0.86))
            if t > mid:
                D.label(ctx, "13,000+ A DAY", 540, 1030, 50, INK, GOLD)
    else:
        C.stars(ctx, t, beat, n=16, y1=700, seed=7)
        n = 6 + int(max(0.0, t - (E._TL.act_start("payoff") or 0.0)) / 4.0)
        blink_counter(ctx, 920, 1020, n, 0.9)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        tb = no_auto_blink(t)
        # Kiki is the referee
        E.kiki(ctx, t, "wise" if u < 0.5 else "excited", "point" if u < 0.5 else "up", (-0.6, 0.0),
               dx=950 - E.KIKI_X, dy=1196 - GROUND_Y, scale=0.62)
        V.teddy(ctx, TX, 1198, 1.0, t=t)
        lean = 40 if u < 0.5 else 0
        mood = "excited" if u < 0.25 else ("shock" if u < 0.5 else "sad")
        dx, dy = BX - E.BRUNO_X + lean, 0
        E.bruno(ctx, tb, mood, "chin" if u < 0.5 else "rest", (0.9, 0.0), dx=dx, dy=dy, scale=1.0)
        if closed(u):
            lids(ctx, tb, dx, dy, 1.0)
        if 0.25 < u < 0.5:                                               # eyes watering from the effort
            for sx in (-1, 1):
                x, y = C.bruno_at(tb, sx * 50, -228, dx=dx, dy=dy, s=1.0)
                ph = (t * 1.2 + 0.5 * (sx > 0)) % 1.0
                C.drop(ctx, x, y + 60 * ph, 0.6, col=(0.60, 0.86, 1.0), a=1 - ph)
        if u < 0.5:
            ey = C.bruno_at(tb, 34, -250, dx=dx, dy=dy, s=1.0)[1]
            ctx.move_to(BX + lean + 110, ey); ctx.line_to(TX - 60, ey - 50)  # the stare line
            ctx.set_dash([18, 14]); ctx.set_source_rgba(1.0, 0.36, 0.40, 0.9); ctx.set_line_width(6); ctx.stroke(); ctx.set_dash([])
    elif act == "payoff":
        E.kiki(ctx, t, "happy", "present", (-0.6, 0.0))
        E.bruno(ctx, t, "happy", "both_up", (0.3, 0.0), dx=-20)
        V.teddy(ctx, E.BRUNO_X - 10, GROUND_Y - 110, 0.8, t=t)          # a big hug
        C.heart(ctx, E.BRUNO_X + 110, GROUND_Y - 420 - 10 * math.sin(t * 3), 0.8)
    else:
        C.rest(ctx, t, act, beat)
