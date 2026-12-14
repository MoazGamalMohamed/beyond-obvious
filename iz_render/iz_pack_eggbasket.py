"""IZ-123 'don't put all your eggs in one basket' - gag: on an Easter egg hunt Bruno piles fifty eggs into one
basket, trips on a rock, and every egg cracks. Explain: don't count on one thing, spread it out (one basket
crossed out, three small baskets ticked). Payoff: little baskets of eggs spread around."""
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
    "gag":     dict(top=(0.66, 0.86, 0.98), bot=(0.90, 0.97, 1.00), floor=(0.56, 0.80, 0.44), glow=0.0),
    "hook":    dict(top=(0.82, 0.62, 0.94), bot=(0.94, 0.84, 1.00), floor=(0.56, 0.42, 0.70), glow=1.0),
    "explain": dict(top=(0.90, 0.96, 0.88), bot=(0.97, 1.00, 0.95), floor=(0.60, 0.70, 0.56), glow=0.4),
    "payoff":  dict(top=(0.98, 0.86, 0.66), bot=(1.00, 0.95, 0.84), floor=(0.56, 0.74, 0.42), glow=0.9),
}
TRIP0, TRIP1 = 0.50, 0.60          # gag fractions: the trip (line 3); eggs smash by line 4
ROCK_X = 590


def _gag_u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def egg_pile(ctx, x, y, n, s=0.6):
    """Eggs heaped above a basket rim at (x, y), widest row first."""
    rows, k = [], 0
    for w in (5, 5, 4, 4, 4, 3, 3, 2, 2, 1):                       # a wobbly tower: far too many eggs
        if k >= n:
            break
        m = min(w, n - k); rows.append(m); k += m
    for r, m in enumerate(rows):
        for j in range(m):
            F.egg(ctx, x + (j - (m - 1) / 2) * 62 * s / 0.6, y - 30 * s / 0.6 - r * 56 * s / 0.6, s, rot=0.2 * ((j + r) % 3 - 1), k=j + 2 * r)


def basket_of(ctx, x, y, s, n):
    R.basket(ctx, x, y, s)
    egg_pile(ctx, x, y + 8 * s, n, 0.6 * s / 0.8)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 900, 470, 70, rays=10)
        R.bush(ctx, 1010, GROUND_Y, 0.8)
        for i, (x, col) in enumerate(((80, (0.98, 0.45, 0.55)), (190, (1.0, 0.80, 0.30)), (1010, (0.60, 0.50, 0.96)))):
            C.flower(ctx, x, GROUND_Y, 0.9, col=col, sway=math.sin(t * 2 + i))
        u = _gag_u(t)
        for i, x in enumerate((780, 870, 140)):                         # hidden eggs, picked up during line 1
            if u < 0.08 + 0.06 * i:
                F.egg(ctx, x, GROUND_Y - 30, 0.55, k=i + 1)
        P.rock(ctx, ROCK_X, GROUND_Y, 110, 60)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: F.egg(ctx, x, y, 1.3, rot=0.3 * math.sin(t * 4 + i), k=i), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "SPREAD IT OUT", (0.40, 0.62, 0.36))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 1.0) / 0.5))
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            basket_of(ctx, -190, 0, 0.9, 12)
            if u > 0:
                P.cross(ctx, -190, -20, 1.0 * u)
            for k, (bx, by) in enumerate(((110, -60), (260, -60), (185, 110))):
                basket_of(ctx, bx, by, 0.45, 3)
            if u > 0:
                P.tick(ctx, 185, -170, 0.8 * u)
            ctx.restore()
    else:
        basket_of(ctx, 120, 1120, 0.55, 3)
        basket_of(ctx, 960, 1120, 0.55, 3)
        for i, x in enumerate((60, 1020)):
            F.egg(ctx, x, GROUND_Y - 30, 0.55, k=i + 3)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _gag_u(t)
        dx = -150
        trip = min(1.0, max(0.0, (u - TRIP0) / (TRIP1 - TRIP0)))
        n = 18 + int(15 * min(1.0, u / 0.4))
        if u < TRIP0:
            E.bruno(ctx, t, "excited", "present", (0.8, -0.4), dx=dx)
            px, py = C.bruno_paw(t, "present", side=1, dx=dx)
            basket_of(ctx, px + 70, py - 40, 0.9, n)
        else:
            bx, by = C.bruno_at(t, 0, 0, dx=dx)
            C.tilted(ctx, 0.5 * trip, bx, by, lambda: E.bruno(ctx, t, "panic", "both_up", (0.8, 0.4), dx=dx))
            for i in range(14):                                         # eggs fly and crack on the grass
                ex = 520 + (i * 37) % 360 + 30 * (i % 3)
                if trip < 1:
                    fx = 400 + (ex - 400) * trip
                    fy = 1000 - 260 * math.sin(math.pi * trip) * (0.6 + 0.4 * (i % 3) / 2) + (GROUND_Y - 1030) * trip
                    F.egg(ctx, fx, fy, 0.5, rot=trip * 6 + i, k=i)
                else:
                    F.egg(ctx, ex, GROUND_Y - 22 - 6 * (i % 2), 0.5, rot=0.3 * ((i % 5) - 2), k=i, cracked=True)
            R.basket(ctx, 330 + 140 * trip, 1080 + 120 * trip, 0.7)
            if trip >= 1:
                R.burst(ctx, 820, 700, "CRACK!", 44)
        E.kiki(ctx, t, "shock" if u >= TRIP0 else "happy", "chin", (-0.8, -0.2), dx=260, scale=0.62)
    else:
        C.rest(ctx, t, act, beat)
