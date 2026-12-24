"""IZ-127 'April fish' (word origin) - gag: Bruno struts through a spring park while two kittens giggle at the paper
fish taped to his back; he chases his tail round and round to see it. Explain: in France an April 1 prank is an
April fish (flag tag, APRIL 1 calendar, a paper fish sneaking onto a back). Payoff: Bruno tapes one on Kiki."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props3 as R
import iz_pack_props4 as F
import iz_pack_props5 as V
import idiomzoo as IZ

PALETTE = {
    "gag":     dict(top=(0.99, 0.84, 0.88), bot=(0.90, 0.97, 0.93), floor=(0.56, 0.80, 0.52), glow=0.3),
    "hook":    dict(top=(0.30, 0.66, 0.64), bot=(0.66, 0.92, 0.86), floor=(0.22, 0.50, 0.46), glow=1.0),
    "explain": dict(top=(0.96, 0.95, 0.99), bot=(1.00, 1.00, 1.00), floor=(0.72, 0.70, 0.82), glow=0.4),
    "payoff":  dict(top=(0.96, 0.56, 0.66), bot=(1.00, 0.82, 0.86), floor=(0.50, 0.74, 0.50), glow=0.9),
}
FISH_COLS = ((0.36, 0.70, 0.96), (1.0, 0.62, 0.30), (0.62, 0.86, 0.40), (0.96, 0.46, 0.62))
PINK = (0.98, 0.70, 0.80)


def cherry_tree(ctx, x, s=1.0, t=0.0):
    ctx.save(); ctx.translate(x, GROUND_Y); ctx.scale(s, s)
    ctx.move_to(-22, 0); ctx.curve_to(-18, -160, -30, -260, -60, -330); ctx.line_to(-30, -340)
    ctx.curve_to(0, -280, 10, -200, 22, 0); ctx.close_path(); D.fill_stroke(ctx, (0.50, 0.32, 0.24), lw=6)
    for k, (cx, cy, r) in enumerate(((-120, -380, 90), (0, -440, 110), (110, -370, 90), (-40, -330, 80), (60, -310, 70))):
        ctx.arc(cx, cy, r, 0, 2 * math.pi); D.fill_stroke(ctx, PINK, lw=6)
        for j in range(5):
            a = j * 1.3 + k
            ctx.arc(cx + 0.55 * r * math.cos(a), cy + 0.55 * r * math.sin(a), 9, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()
    for i in range(4):                                       # falling petals
        ph = (t * 0.35 + i / 4 + x * 0.001) % 1.0
        px, py = x - 150 + 300 * ph + 30 * math.sin(t * 2 + i), GROUND_Y - 520 + 520 * ph
        ctx.save(); ctx.translate(px, py); ctx.rotate(t * 2 + i); ctx.scale(1, 0.5); ctx.arc(0, 0, 10, 0, 2 * math.pi)
        ctx.restore(); ctx.set_source_rgba(*PINK, 0.95); ctx.fill()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        cherry_tree(ctx, 120, 1.0, t); cherry_tree(ctx, 980, 0.9, t + 3)
        for fx in range(60, W, 140):
            C.flower(ctx, fx, GROUND_Y + 70, 0.6, col=PINK if fx % 280 else (1.0, 0.86, 0.30), sway=0.2 * math.sin(t * 2 + fx))
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: V.paper_fish(ctx, x, y + 40, 1.0, 0.25 * math.sin(t * 3 + i),
                                                                col=FISH_COLS[i % 4], tape=False), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "AN APRIL 1 PRANK", (0.36, 0.56, 0.86))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 760); ctx.scale(a, a)
            for k, col in enumerate(((0.18, 0.32, 0.72), (1, 1, 1), (0.86, 0.20, 0.24))):   # France flag tag
                ctx.rectangle(-325 + 45 * k, -140, 45, 84); ctx.set_source_rgb(*col); ctx.fill()
            ctx.rectangle(-325, -140, 135, 84); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            D.label(ctx, "FRANCE", -257, -22, 32, WHITE, INK)
            R.calendar(ctx, 250, -48, 0.8, day="APR 1")          # Dec 22: top (rings) at world y 600, clear of the HUD sign
            ctx.move_to(-150, 260); ctx.curve_to(-170, 80, 170, 80, 150, 260); ctx.close_path()       # someone's back
            D.fill_stroke(ctx, (0.56, 0.78, 0.98), lw=7)
            h0 = E._TL.act_start("explain") or 0.0
            k = min(1.0, max(0.0, (t - h0 - 0.6) / 1.2))
            V.paper_fish(ctx, -330 + 330 * k, 190 - 30 * math.sin(k * math.pi), 0.9, 0.2 * (1 - k), col=FISH_COLS[1])
            if k >= 1.0:
                P.speech(ctx, 250, 100, "POISSON D'AVRIL", 32)
            ctx.restore()
    else:
        C.sun(ctx, t, 900, 330, 90)
        for fx in range(80, W, 180):
            C.flower(ctx, fx, GROUND_Y + 80, 0.7, col=PINK, sway=0.2 * math.sin(t * 2 + fx))


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        ang = t * 3.4
        x = E.BRUNO_X - 10 + 80 * math.cos(ang)
        y = GROUND_Y + 14 * math.sin(ang)
        flip = math.sin(ang) > 0                                      # faces the way he runs: chasing his tail
        s = 1.0
        IZ.dog(ctx, x, y, s, t, E.mouth("bruno", t), "excited", (0.6 if not flip else -0.6, 0.3), "both_up", flip=flip)
        bob = 5 * math.sin(t * 2 * math.pi * 0.7 + 1)
        sx = -1 if flip else 1
        V.paper_fish(ctx, x + sx * 84 * s, y - 138 * s + bob, 0.8, sx * 0.35 + 0.1 * math.sin(t * 9), col=FISH_COLS[0])
        P.swirl(ctx, x, y - 400, 36, t)
        R.kitten(ctx, 800, GROUND_Y + 10, 0.9, t=t)
        R.kitten(ctx, 940, GROUND_Y + 20, 0.8, col=(0.70, 0.70, 0.74), t=t + 1)
        P.speech(ctx, 860, 860, "HEE HEE!", 40)
        E.kiki(ctx, t, "happy", "point", (-0.4, 0.1), dx=-20, dy=-10, scale=0.82)
    elif act == "payoff":
        C.rest(ctx, t, act, beat)
        kx, ky = C.kiki_at(t, -92, -130, dx=0)
        V.paper_fish(ctx, kx + 30, ky, 0.7, -0.3 + 0.08 * math.sin(t * 6), col=FISH_COLS[3])
    else:
        C.rest(ctx, t, act, beat)
