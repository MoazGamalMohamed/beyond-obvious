"""IZ-134 'Lose vs loose' - gag: at a soccer match Bruno holds up his cheer sign DON'T LOOSE (an OOPS stamp lands on
the extra O); he kicks so hard that his loose sneaker flies off in a high arc and bonks the goalie, who sees stars.
Explain: two cards, LOSE (one O, don't win) and LOOSE (two O's, not tight, wobbly lace). Payoff: Bruno's lace tied
in a bow, the sign fixed to DON'T LOSE."""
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
    "gag":     dict(top=(0.52, 0.80, 0.98), bot=(0.84, 0.94, 1.00), floor=(0.30, 0.66, 0.32), glow=0.6),
    "hook":    dict(top=(0.98, 0.56, 0.22), bot=(1.00, 0.80, 0.42), floor=(0.82, 0.38, 0.14), glow=1.0),
    "explain": dict(top=(0.95, 0.99, 0.94), bot=(1.00, 1.00, 1.00), floor=(0.70, 0.84, 0.68), glow=0.4),
    "payoff":  dict(top=(0.14, 0.24, 0.52), bot=(0.30, 0.50, 0.82), floor=(0.24, 0.56, 0.30), glow=0.9),
}
SHOE = (0.96, 0.34, 0.30)
RED = (0.90, 0.16, 0.20)
GOALIE = (0.98, 0.70, 0.40)
KICK_U, BONK_U = 0.50, 0.74                                           # the kick lands on line 3, the bonk on line 4
GX = 900                                                              # goal centre


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def goal(ctx, cx, y):
    w, h = 300, 290
    ctx.set_source_rgba(1, 1, 1, 0.55); ctx.set_line_width(2.5)
    for k in range(1, 9):
        ctx.move_to(cx - w / 2 + k * w / 9, y - h); ctx.line_to(cx - w / 2 + 20 + k * w / 9, y)
    for k in range(1, 6):
        ctx.move_to(cx - w / 2, y - h + k * h / 6); ctx.line_to(cx + w / 2, y - h + k * h / 6)
    ctx.stroke()
    for x0 in (cx - w / 2, cx + w / 2):
        ctx.rectangle(x0 - 9, y - h, 18, h); D.fill_stroke(ctx, WHITE, lw=5)
    ctx.rectangle(cx - w / 2 - 9, y - h - 9, w + 18, 18); D.fill_stroke(ctx, WHITE, lw=5)


def chalk(ctx):
    ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(8)
    ctx.move_to(0, GROUND_Y + 40); ctx.line_to(W, GROUND_Y + 40); ctx.stroke()
    ctx.save(); ctx.translate(540, GROUND_Y + 220); ctx.scale(1.0, 0.22)
    ctx.arc(0, 0, 330, 0, 2 * math.pi); ctx.restore(); ctx.stroke()
    for k in range(6):                                                 # mowing stripes
        ctx.rectangle(k * 200, GROUND_Y, 100, H - GROUND_Y); ctx.set_source_rgba(1, 1, 1, 0.06); ctx.fill()


def stamp(ctx, x, y, a, txt="OOPS!", rot=-0.22, size=54):
    if a <= 0.02:
        return
    s = 1.0 + 1.4 * max(0.0, 1.0 - a)                                # slams down from big to normal
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.push_group()
    D.rrect(ctx, -130, -46, 260, 92, 12); ctx.set_source_rgb(*RED); ctx.set_line_width(9); ctx.stroke()
    D.text(ctx, txt, 0, 0, size, color=RED, sw=0)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1.0, a) * 0.95)
    ctx.restore()


def cheer_sign(ctx, x, y, txt, fixed=False, rot=0.0):
    V.placard(ctx, x, y, 320, 130, txt, col=(1.0, 0.98, 0.86), size=44, rot=rot)


def shoe_path(u):
    """The sneaker: on Bruno's foot until the kick, then a high arc that ends on the goalie's head."""
    x0, y0 = E.BRUNO_X - 60 + 50, GROUND_Y - 10
    x1, y1 = GX + 10, GROUND_Y - 330
    k = (u - KICK_U) / (BONK_U - KICK_U)
    if k <= 0:
        return x0, y0, 0.0, False
    if k < 1:
        x = x0 + (x1 - x0) * k
        y = y0 + (y1 - y0) * k - 620 * math.sin(math.pi * k)
        return x, y, 9.0 * k, False
    kb = min(1.0, (k - 1) * 3)                                          # bounces off and lands on the grass
    return x1 + 90 * kb, y1 - 80 * math.sin(math.pi * kb) + 300 * kb, 9.0 + 3 * kb, True


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 140, 300, 80)
        C.cloud(ctx, 560, 250, 0.8, col=(1, 1, 1))
        for k in range(4):                                             # little crowd flags along the far side
            F.pennant(ctx, 120 + 260 * k, GROUND_Y - 330, 0.7, col=((0.95, 0.36, 0.46), (0.36, 0.62, 0.96), (1.0, 0.84, 0.30), (0.40, 0.78, 0.46))[k], wave=t * 3 + k)
        chalk(ctx)
        goal(ctx, GX, GROUND_Y + 30)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: Q.sneaker(ctx, x, y + 40, 1.1, flip=1 if i % 2 else -1, letter=None,
                                                              col=(SHOE, (0.30, 0.62, 0.96), (1.0, 0.84, 0.30), (0.40, 0.78, 0.46), (0.72, 0.42, 0.86))[i % 5]), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "LOSE OR LOOSE?", (0.30, 0.66, 0.32))
        h0 = E._TL.act_start("explain") or 0.0
        sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "explain"), None)
        mid = h0 + (0.5 * (sp[2] - sp[1]) if sp else 3.0)
        # Dec 25: cards moved in from the frame edge (the LOSE card touched it in the top/exp shots)
        for (cx, word, sub, note, t0) in ((335, "LOSE", "ONE O", "DON'T WIN", h0), (745, "LOOSE", "TWO O'S", "NOT TIGHT", mid)):
            a = min(1.0, max(0.0, (t - t0 + 0.1) / 0.5))
            if a <= 0.02:
                continue
            s = 0.6 + 0.4 * a
            ctx.save(); ctx.translate(cx, 760); ctx.scale(s, s)
            D.rrect(ctx, -150, -200, 300, 400, 26); D.fill_stroke(ctx, WHITE, lw=7)
            D.text(ctx, word, 0, -145, 76, color=INK, sw=0)
            D.label(ctx, sub, 0, -75, 36, WHITE, (0.30, 0.66, 0.32))
            if word == "LOSE":
                F.trophy(ctx, 0, 92, 0.52)                      # Dec 25: was at y 40 and hid the ONE O label
                P.cross(ctx, 52, 44, 0.6)
            else:
                Q.sneaker(ctx, -20, 70, 1.0, flip=1, letter=None, col=SHOE)
                ctx.move_to(-10, 22)                                    # the untied lace wiggles
                for i in range(1, 11):
                    ctx.line_to(-10 + 12 * i, 22 + 24 * math.sin(i * 0.9 + t * 6))
                ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke_preserve()
                ctx.set_source_rgb(*WHITE); ctx.set_line_width(6); ctx.stroke()
            D.label(ctx, note, 0, 150, 36, WHITE, RED if word == "LOSE" else (0.36, 0.62, 0.96))
            ctx.restore()
    else:
        C.stars(ctx, t, beat, n=20, y1=700, seed=5)
        chalk(ctx)



def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        kick = math.exp(-((u - KICK_U) / 0.03) ** 2)                   # a quick lunge on the kick
        E.kiki(ctx, t, "shock" if u > BONK_U else "happy", "both_up" if u > KICK_U else "point",
               (0.6, -0.8) if KICK_U < u < BONK_U else (-0.6, 0), dx=-90, dy=0, scale=0.78)
        # goalie with gloves, dizzy after the bonk
        bonked = u > BONK_U
        wob = 0.18 * math.sin(t * 8) if bonked else 0.0
        ctx.save(); ctx.translate(GX, GROUND_Y - 170); ctx.rotate(wob)
        R.kitten(ctx, 0, 0, 1.7, col=GOALIE, t=t)
        for sgn in (-1, 1):
            Q.glove(ctx, sgn * 110, 70 - (40 if not bonked else -20), 0.55, col=(0.30, 0.62, 0.96))
        ctx.restore()
        if bonked:
            for i in range(4):                                         # seeing stars
                a = t * 4 + i * math.pi / 2
                Q.sparkle(ctx, GX + 110 * math.cos(a), GROUND_Y - 300 + 30 * math.sin(a), 22, col=(1.0, 0.90, 0.30))
            if u < BONK_U + 0.12:
                C.burst(ctx, GX - 60, GROUND_Y - 520, 110, "BONK!", size=46)
        # cheer sign: Bruno holds it up, OOPS lands on the extra O
        sx0 = E.BRUNO_X + 120 + 50 * kick                               # held up between Bruno and Kiki: every shot sees it
        cheer_sign(ctx, sx0, GROUND_Y - 220 - 30 * kick, "DON'T LOOSE", rot=-0.04 + 0.04 * math.sin(t * 5))
        stamp(ctx, sx0 + 40, GROUND_Y - 545, (u - 0.24) / 0.05, size=46)  # OOPS lands as he sings the sign line
        E.bruno(ctx, t, "shock" if u > KICK_U else "excited", "up", (0.8, -0.2),
                dx=-60 + 50 * kick, dy=-30 * kick)
        # ball and sneaker
        kb = (u - KICK_U) / 0.10
        if kb < 0:
            V.soccer_ball(ctx, E.BRUNO_X + 60, GROUND_Y - 40, 40)
        else:
            k = min(1.0, kb)
            bx = E.BRUNO_X + 60 + (GX - 80 - E.BRUNO_X - 60) * k
            by = GROUND_Y - 40 - 60 * math.sin(math.pi * k)
            V.soccer_ball(ctx, bx, by, 40, spin=t * 10)
        sx, sy, rot, landed = shoe_path(u)
        if KICK_U < u < BONK_U:
            Q.speed_lines(ctx, sx - 60, sy, n=4, length=120, gap=28, a=0.6)
        ctx.save(); ctx.translate(sx, sy); ctx.rotate(rot)
        Q.sneaker(ctx, 0, 0, 0.6, flip=1, letter=None, col=SHOE)
        ctx.restore()
    elif act == "payoff":
        V.placard(ctx, E.BRUNO_X + 120, GROUND_Y - 200, 320, 120, "DON'T LOSE!", col=(1.0, 0.98, 0.86), size=44)
        P.tick(ctx, E.BRUNO_X + 300, GROUND_Y - 420, 0.6)
        C.rest(ctx, t, act, beat)
        Q.sneaker(ctx, E.BRUNO_X + 70, GROUND_Y + 20, 0.6, flip=1, letter=None, col=SHOE)
        bx, by = E.BRUNO_X + 80, GROUND_Y - 30                           # a neat bow on top
        for sgn in (-1, 1):
            ctx.save(); ctx.translate(bx + sgn * 18, by); ctx.scale(1.0, 0.6)
            ctx.arc(0, 0, 18, 0, 2 * math.pi); ctx.restore()
            D.fill_stroke(ctx, WHITE, lw=4)
    else:
        C.rest(ctx, t, act, beat)
