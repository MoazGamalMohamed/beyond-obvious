"""IZ-110 'don't judge a book by its cover' - gag: Bruno holds up judge's score cards at the library, shiny cover
10, plain cover 2; the plain book opens and a friendly dragon pops out. Explain: look inside before you decide
(a plain box opens to a glowing gift). Payoff: the dragon reads with the duo."""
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
    "gag":     dict(top=(0.90, 0.82, 0.68), bot=(0.98, 0.94, 0.86), floor=(0.62, 0.44, 0.32), glow=0.0),
    "hook":    dict(top=(0.30, 0.46, 0.84), bot=(0.58, 0.74, 0.98), floor=(0.28, 0.36, 0.66), glow=1.0),
    "explain": dict(top=(0.90, 0.86, 0.98), bot=(0.97, 0.95, 1.00), floor=(0.62, 0.58, 0.74), glow=0.4),
    "payoff":  dict(top=(0.98, 0.78, 0.56), bot=(1.00, 0.92, 0.80), floor=(0.62, 0.46, 0.34), glow=0.9),
}
BOOKS = ((0.36, 0.62, 0.94), (0.92, 0.36, 0.40), (0.40, 0.76, 0.46), (0.98, 0.76, 0.30), (0.62, 0.46, 0.86))


def shelves(ctx, x0, x1, y0, rows=3):
    for r in range(rows):
        y = y0 + 190 * r
        ctx.rectangle(x0, y, x1 - x0, 18); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=5)
        x = x0 + 10; k = r * 3
        while x < x1 - 40:
            w = 34 + 10 * ((k * 7) % 3); h = 120 + 20 * ((k * 5) % 3)
            ctx.rectangle(x, y - h, w, h); D.fill_stroke(ctx, BOOKS[k % 5], lw=4)
            x += w + 4; k += 1


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act == "gag")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        shelves(ctx, 20, 1060, 560)
        ctx.rectangle(470, GROUND_Y - 220, 520, 34); D.fill_stroke(ctx, (0.70, 0.50, 0.34), lw=6)   # table
        for lx in (500, 940):
            ctx.rectangle(lx, GROUND_Y - 186, 22, 186); D.fill_stroke(ctx, (0.70, 0.50, 0.34), lw=5)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: F.book(ctx, x, y, 0.8, BOOKS[i], rot=0.2 * math.sin(t * 3 + i), shiny=i % 2 == 0))
    elif act == "explain":
        C.sign(ctx, t, "LOOK INSIDE FIRST", (0.46, 0.36, 0.80))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 1.0) / 0.6))
            ctx.save(); ctx.translate(540, 840); ctx.scale(a, a)
            Q.box(ctx, -150, 130, 260, 200)
            ctx.save(); ctx.translate(-150, -70); ctx.rotate(-1.2 * u)
            D.rrect(ctx, -140, -24, 280, 40, 10); D.fill_stroke(ctx, (0.84, 0.64, 0.40), lw=6); ctx.restore()
            if u < 0.5:
                R.qmark(ctx, -150, 60, 110, col=(0.46, 0.36, 0.80))
            else:
                for k in range(6):
                    ang = k * math.pi / 3 + t
                    Q.sparkle(ctx, -150 + 120 * math.cos(ang), -100 + 60 * math.sin(ang), 18)
                F.dragon(ctx, -150, -60, 0.7 * u, t)
            P.arrow(ctx, 40, 0, 160, 0, col=(0.46, 0.36, 0.80))
            P.tick(ctx, 260, 0, 1.2)
            ctx.restore()
    else:
        F.dragon(ctx, 950, GROUND_Y - 20, 0.9, t)
        F.book(ctx, 120, 1180, 0.8, BOOKS[3], rot=-0.15)
        Q.sparkle(ctx, 900, 980, 20); Q.sparkle(ctx, 1010, 1020, 14)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "sly", "up", (0.6, 0.0), dx=-150)
        for side, n, col in ((-1, 10, (1.0, 0.92, 0.50)), (1, 2, (0.86, 0.88, 0.94))):
            px, py = C.bruno_paw(t, "up", side=side, dx=-150)
            F.score_card(ctx, px, py + 50, n, 0.8, rot=side * 0.15, col=col)
        F.book(ctx, 620, GROUND_Y - 316, 0.8, (1.0, 0.80, 0.26), shiny=True)
        Q.sparkle(ctx, 660, GROUND_Y - 420, 20, a=0.6 + 0.4 * math.sin(t * 6))
        F.book(ctx, 840, GROUND_Y - 316, 0.8, (0.62, 0.50, 0.40))
        k = 0.6 + 0.4 * abs(math.sin(t * 2.2))
        F.dragon(ctx, 840, GROUND_Y - 380, 0.62 * k, t)
        E.kiki(ctx, t, "shock", "both_up", (-0.6, -0.4), dx=330, dy=-170, scale=0.5)    # peeking from the top shelf
        R.burst(ctx, 880, 620, "SURPRISE!", 34)
    else:
        C.rest(ctx, t, act, beat)
