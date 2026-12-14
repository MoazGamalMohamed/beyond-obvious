"""IZ-112 'goodbye' (word origin) - gag: Bruno in a knight helmet bows low at the station and slowly says the old
'God be with ye' while the train has already left, Kiki waving from the window. Explain: 'God be with ye' got
squished into 'goodbye' (Merriam-Webster; Etymonline). Payoff: waving bye-bye."""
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
    "gag":     dict(top=(0.98, 0.80, 0.62), bot=(1.00, 0.93, 0.84), floor=(0.62, 0.60, 0.62), glow=0.0),
    "hook":    dict(top=(0.26, 0.62, 0.66), bot=(0.54, 0.84, 0.84), floor=(0.20, 0.42, 0.46), glow=1.0),
    "explain": dict(top=(0.96, 0.90, 0.78), bot=(1.00, 0.97, 0.90), floor=(0.70, 0.62, 0.50), glow=0.4),
    "payoff":  dict(top=(0.80, 0.70, 0.96), bot=(0.94, 0.90, 1.00), floor=(0.56, 0.52, 0.68), glow=0.9),
}


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for x in (60, 1020):
            ctx.rectangle(x - 16, 380, 32, GROUND_Y - 380); D.fill_stroke(ctx, (0.40, 0.40, 0.46), lw=5)
        ctx.rectangle(0, 360, W, 40); D.fill_stroke(ctx, (0.40, 0.40, 0.46), lw=5)
        Q.tag(ctx, 540, 470, "PLATFORM 9", 36, rot=0.0)
        tx = 780 + 260 * ((t * 0.12) % 1.0)
        F.train(ctx, tx, GROUND_Y - 140, 0.9, t)
        E.kiki(ctx, t, "happy", "wave", (0.6, 0.0), dx=tx - 690 - 140, dy=-310, scale=0.36)
        ctx.rectangle(0, GROUND_Y - 140, W, 20); D.fill_stroke(ctx, (0.92, 0.88, 0.40), lw=4)
    elif act == "hook":
        def hand(x, y, i):
            ctx.save(); ctx.translate(x, y); ctx.rotate(0.4 * math.sin(t * 8 + i))
            Q.foam_hand(ctx, 0, 0, 0.6, col=(0.98, 0.84, 0.70)); ctx.restore()
        F.bounce_row(ctx, t, beat, hand)
    elif act == "explain":
        C.sign(ctx, t, "1500s: GOD BE WITH YE", (0.70, 0.46, 0.20))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 0.8) / 1.0))
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            w = 560 - 220 * u
            D.rrect(ctx, -w / 2, -150, w, 100, 24); D.fill_stroke(ctx, (1.0, 0.95, 0.80), lw=6)
            D.text(ctx, "GOD BE WITH YE" if u < 0.6 else "GOD-B'-WY", 0, -86, 48 - 8 * u, INK)
            for sgn in (-1, 1):
                P.arrow(ctx, sgn * (w / 2 + 120), -100, sgn * (w / 2 + 20), -100, col=(0.70, 0.46, 0.20), lw=14, head=34)
            P.arrow(ctx, 0, -30, 0, 50, col=INK)
            D.label(ctx, "GOODBYE", 0, 130, 70, WHITE, (0.70, 0.46, 0.20))
            ctx.restore()
    else:
        for i in range(8):
            ph = (t * 0.35 + i / 8) % 1.0
            C.heart(ctx, (i * 151 + 60) % W, 1120 - 240 * ph, 0.6, a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        bow = 0.30 + 0.08 * math.sin(t * 2)

        def b():
            E.bruno(ctx, t, "wise", "present", (-0.2, 0.3), dx=-160)
            hx, hy = C.bruno_at(t, 0, -232, dx=-160)
            F.knight_helmet(ctx, hx, hy - 10, 1.0)
        bx, by = C.bruno_at(t, 0, 0, dx=-160)
        C.tilted(ctx, bow, bx, by, b)
        F.scroll(ctx, 470, GROUND_Y - 200, 0.8, ["GOD BE", "WITH YE"])
        R.burst(ctx, 280, 640, "SO LONG!", 34)
    else:
        C.rest(ctx, t, act, beat)
