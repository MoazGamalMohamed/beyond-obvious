"""IZ-125 'the cherry on top' - gag: Bruno has a basket of cherries and puts one on top of everything: the car,
Kiki's head, the house, the cat, even the mailbox. Explain: a little extra treat that makes a good thing extra
sweet (a sundae, then the cherry lands on top). Payoff: the trophy and the pizza, each with a cherry."""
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
    "gag":     dict(top=(0.60, 0.82, 0.98), bot=(0.88, 0.96, 1.00), floor=(0.62, 0.78, 0.50), glow=0.0),
    "hook":    dict(top=(0.92, 0.36, 0.48), bot=(1.00, 0.62, 0.70), floor=(0.66, 0.22, 0.32), glow=1.0),
    "explain": dict(top=(0.98, 0.92, 0.94), bot=(1.00, 0.97, 0.98), floor=(0.72, 0.60, 0.66), glow=0.4),
    "payoff":  dict(top=(0.98, 0.84, 0.56), bot=(1.00, 0.94, 0.78), floor=(0.62, 0.50, 0.34), glow=0.9),
}
CAR_X, HOUSE_X, MAIL_X = 870, 150, 1030


def _gag_u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _plop(u, u0):
    """0 before u0, then a quick drop-in with a small bounce."""
    k = min(1.0, max(0.0, (u - u0) / 0.05))
    return k, 30 * (1 - k)


def mailbox(ctx, x, y):
    ctx.rectangle(x - 8, y - 170, 16, 170); D.fill_stroke(ctx, (0.56, 0.40, 0.28), lw=4)
    ctx.move_to(x - 45, y - 160); ctx.line_to(x - 45, y - 220); ctx.curve_to(x - 45, y - 250, x + 45, y - 250, x + 45, y - 220)
    ctx.line_to(x + 45, y - 160); ctx.close_path(); D.fill_stroke(ctx, (0.36, 0.56, 0.90), lw=5)
    ctx.rectangle(x + 30, y - 236, 8, 40); D.fill_stroke(ctx, (0.92, 0.28, 0.30), lw=3)
    return x, y - 248


def sundae(ctx, x, y, s=1.0):
    """(x, y) = foot of the glass."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -60, -20, 120, 20, 8); D.fill_stroke(ctx, (0.86, 0.94, 1.0), lw=5)
    ctx.rectangle(-12, -80, 24, 60); D.fill_stroke(ctx, (0.86, 0.94, 1.0), lw=5)
    ctx.move_to(-110, -200); ctx.line_to(110, -200); ctx.curve_to(100, -110, 50, -80, 0, -80); ctx.curve_to(-50, -80, -100, -110, -110, -200)
    ctx.close_path(); D.fill_stroke(ctx, (0.86, 0.94, 1.0), lw=6)
    for dx_, col in ((-55, (0.98, 0.70, 0.80)), (55, (0.70, 0.48, 0.30)), (0, (1.0, 0.96, 0.86))):
        ctx.arc(dx_, -220 - (30 if dx_ == 0 else 0), 62, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=6)
    ctx.restore()
    return x, y - (220 + 30 + 62) * s


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        u = _gag_u(t)
        C.sun(ctx, t, 560, 480, 60, rays=10)
        Q.house(ctx, HOUSE_X, GROUND_Y, 220, 190)
        k, b = _plop(u, 0.50)                                       # line 3: "one on the house, one on the cat"
        if k > 0:
            F.cherry(ctx, HOUSE_X, GROUND_Y - 190 - 110 - 30 - b, 34)
        mx, my = mailbox(ctx, MAIL_X, GROUND_Y)
        k, b = _plop(u, 0.76)                                       # line 4: "even on the mailbox"
        if k > 0:
            F.cherry(ctx, mx, my - 26 - b, 28)
        Q.car(ctx, CAR_X, GROUND_Y, 0.62, t=0.0, col=(0.30, 0.62, 0.96))
        F.cherry(ctx, CAR_X, GROUND_Y - 0.62 * 186 - 34, 34)        # the car gets one first
        R.kitten(ctx, HOUSE_X + 30, GROUND_Y - 110, 0.7, t=t)
        k, b = _plop(u, 0.58)
        if k > 0:
            F.cherry(ctx, HOUSE_X + 30, GROUND_Y - 110 - 70 - b, 22)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: F.cherry(ctx, x, y + 40, 52), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "A LITTLE EXTRA", (0.86, 0.24, 0.36))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 1.4) / 0.6))
            ctx.save(); ctx.translate(540, 0); ctx.scale(a, a)
            tx, ty = sundae(ctx, 0, 980, 1.05)
            F.cherry(ctx, tx, ty - 30 - 300 * (1 - u) ** 2, 40)
            if u >= 1:
                Q.sparkle(ctx, -150, 640, 30); Q.sparkle(ctx, 160, 620, 24); Q.sparkle(ctx, 120, 760, 18)
            ctx.restore()
    else:
        F.trophy(ctx, 130, 1250, 0.6)
        F.cherry(ctx, 130, 1250 - 0.6 * 240 - 26, 26)
        R.pizza_slice(ctx, 960, 1160, 0.9, rot=0.1)
        F.cherry(ctx, 960, 1080, 24)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        dx = -60
        E.bruno(ctx, t, "excited", "present", (0.8, -0.4), dx=dx)
        px, py = C.bruno_paw(t, "present", side=1, dx=dx)
        R.basket(ctx, px + 40, py - 30, 0.55)
        for i in range(6):
            F.cherry(ctx, px + 40 + (i - 2.5) * 20, py - 40 - 12 * (i % 2), 18, stem=i % 2 == 0)
        E.kiki(ctx, t, "shock", "chin", (-0.6, -0.6), dx=-40, scale=0.74)
        kx, ky = C.kiki_at(t, 0, -300, dx=-40, s=0.74)
        F.cherry(ctx, kx, ky - 6, 32)                                # one on Kiki's head
    else:
        C.rest(ctx, t, act, beat)
