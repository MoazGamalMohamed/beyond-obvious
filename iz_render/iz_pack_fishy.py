"""IZ-142 'Something fishy' - gag: Bruno opens his front door and a fish flops out, then ten more; there is a fish
in his shoe on the rack, a fish in his bed, and when he lifts his hat, a fish on his head. Explain: something just
seems wrong (a question mark with a suspicious side-eye, sniffing). Payoff: the empty cookie jar, crumbs leading to
a sneaky cat."""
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

PALETTE = {
    "gag":     dict(top=(1.00, 0.94, 0.56), bot=(1.00, 0.98, 0.82), floor=(0.22, 0.62, 0.62), glow=0.6),
    "hook":    dict(top=(0.16, 0.66, 0.68), bot=(0.56, 0.90, 0.88), floor=(0.08, 0.44, 0.48), glow=1.0),
    "explain": dict(top=(1.00, 0.99, 0.90), bot=(1.00, 1.00, 1.00), floor=(0.80, 0.86, 0.70), glow=0.4),
    "payoff":  dict(top=(0.98, 0.82, 0.40), bot=(1.00, 0.94, 0.72), floor=(0.20, 0.56, 0.56), glow=0.8),
}
FISH = ((1.0, 0.60, 0.30), (0.40, 0.70, 0.98), (0.96, 0.40, 0.56), (0.50, 0.80, 0.44), (0.98, 0.80, 0.30))
DOOR_X = 150
OPEN_U, FLOOD_U, SHOE_U, BED_U, HAT_U = 0.14, 0.27, 0.52, 0.62, 0.80
COVER_U = 0.88                                                        # cold open: hat lifted, a fish on his head


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def bed(ctx, x, y, t, fish_up):
    D.rrect(ctx, x - 170, y - 230, 30, 230, 8); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=5)      # headboard
    D.rrect(ctx, x - 170, y - 110, 340, 80, 14); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=5)
    D.rrect(ctx, x - 140, y - 160, 120, 56, 24); D.fill_stroke(ctx, WHITE, lw=5)
    lump = 30 * fish_up * (0.6 + 0.4 * abs(math.sin(t * 7)))
    ctx.move_to(x - 40, y - 110); ctx.curve_to(x + 10, y - 140 - lump, x + 90, y - 140 - lump, x + 170, y - 110)
    ctx.line_to(x + 170, y - 60); ctx.line_to(x - 40, y - 60); ctx.close_path(); D.fill_stroke(ctx, (0.30, 0.60, 0.92), lw=5)
    if fish_up > 0.02:                                                  # a tail flapping out of the blanket
        V.fish(ctx, x + 70, y - 150 - lump * 0.6, 0.6 * fish_up, rot=-0.9, col=FISH[2], t=t)


def shoe_rack(ctx, x, y, t, fish_in):
    ctx.rectangle(x - 115, y - 150, 230, 16); D.fill_stroke(ctx, (0.80, 0.62, 0.40), lw=4)
    ctx.rectangle(x - 115, y - 16, 230, 16); D.fill_stroke(ctx, (0.80, 0.62, 0.40), lw=4)
    for sx in (-1, 1):
        ctx.rectangle(x + sx * 115 - 8, y - 150, 16, 150); D.fill_stroke(ctx, (0.70, 0.52, 0.32), lw=4)
    Q.sneaker(ctx, x - 50, y - 16, 0.62, flip=1, letter=None, col=(0.95, 0.36, 0.46))
    Q.sneaker(ctx, x + 55, y - 16, 0.62, flip=1, letter=None, col=(0.95, 0.36, 0.46))
    Q.sneaker(ctx, x - 40, y - 150, 0.55, flip=1, letter=None, col=(0.30, 0.62, 0.96))
    if fish_in > 0.02:                                                  # the fish tail flips out of the shoe
        V.fish(ctx, x + 55, y - 80 - 20 * abs(math.sin(t * 8)), 0.62 * fish_in, rot=-1.2, col=FISH[1], t=t)


def flopper(ctx, i, t, u):
    """One of the eleven fish that pour out of the door and flop across the floor."""
    start = FLOOD_U + (0.0 if i == 0 else 0.08 + 0.012 * i)
    if u < start:
        return
    k = _ease((u - start) / 0.10)
    tx = 260 + (i * 83) % 760
    x = DOOR_X + 40 + (tx - DOOR_X - 40) * k
    hop = abs(math.sin(t * 7 + i * 1.3))
    y = GROUND_Y + 30 + (i % 3) * 40 - 70 * hop - 120 * math.sin(math.pi * k) * (k < 1)
    V.fish(ctx, x, y, 0.62, rot=0.6 * math.sin(t * 7 + i), col=FISH[i % 5], flip=1 if i % 2 else -1, t=t + i)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=True)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        u = _u(t)
        for k in range(6):                                              # wavy wallpaper stripes
            ctx.rectangle(80 + 180 * k, 300, 60, GROUND_Y - 300); ctx.set_source_rgba(0.98, 0.84, 0.30, 0.25); ctx.fill()
        P.door(ctx, DOOR_X, GROUND_Y, w=240, h=430, open_k=_ease((u - OPEN_U) / 0.06))
        if u > OPEN_U:                                                  # water splashing out of the doorway
            for k in range(4):
                ph = (t * 1.4 + k / 4) % 1.0
                C.drop(ctx, DOOR_X + 40 + 120 * ph, GROUND_Y - 300 + 260 * ph * ph, 0.8, col=(0.60, 0.86, 1.0), a=1 - ph)
        C.wall_window(ctx, 420, 520, 200, 220, sky=(0.60, 0.84, 1.0))
        shoe_rack(ctx, 575, GROUND_Y - 20, t, _ease((u - SHOE_U) / 0.04))
        bed(ctx, 890, GROUND_Y - 10, t, _ease((u - BED_U) / 0.04))
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: V.fish(ctx, x, y, 1.0, rot=0.5 * math.sin(t * 6 + i), col=FISH[i % 5],
                                                         flip=1 if i % 2 else -1, t=t), amp=170)
    elif act == "explain":
        C.sign(ctx, t, "SEEMS WRONG", (0.16, 0.62, 0.64))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 760); ctx.scale(a, a)
            R.qmark(ctx, 0, 30, 320, col=(0.98, 0.80, 0.24))
            side = 0.8 * math.sin(t * 1.7)                                  # a suspicious side-eye
            for sx in (-1, 1):
                ctx.save(); ctx.translate(sx * 62, -120); ctx.scale(1.0, 0.62)
                R.big_eye(ctx, 0, 0, 44, look=(side, 0.2), vein=False)
                ctx.restore()
                ctx.move_to(sx * 62 - 50, -150); ctx.line_to(sx * 62 + 50, -142)
                ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()
            ctx.save(); ctx.translate(0, -50); ctx.scale(1.3, 1.0); ctx.arc(0, 0, 26, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(*INK); ctx.fill()
            for k in range(3):                                              # sniff, sniff
                ph = (t * 1.6 + k / 3) % 1.0
                ctx.arc(-60 - 70 * ph, -40 - 20 * k, 18 + 10 * ph, -0.8, 0.8)
                ctx.set_source_rgba(*INK, 0.7 * (1 - ph)); ctx.set_line_width(5); ctx.stroke()
            ctx.restore()
    else:
        R.cookie_jar(ctx, 870, GROUND_Y - 40, 0.8)
        for k in range(6):                                                  # crumbs to the culprit
            ctx.arc(930 + 22 * k, GROUND_Y - 30 + 8 * math.sin(k * 2.1), 7, 0, 2 * math.pi)
            ctx.set_source_rgb(0.80, 0.56, 0.30); ctx.fill()
        peek = 0.5 + 0.5 * math.sin(t * 1.8)
        R.kitten(ctx, 1030 - 30 * peek, GROUND_Y - 160, 0.8, col=(0.98, 0.66, 0.34), t=t)
        R.cookie(ctx, 1000 - 30 * peek, GROUND_Y - 100, 26)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        E.kiki(ctx, t, "sly", "chin", (-0.4, 0.2), dx=735 - E.KIKI_X, dy=-240, scale=0.56)                   # perched on the headboard
        for i in range(11):
            flopper(ctx, i, t, u)
        bx = 300 + 30 * _ease((u - FLOOD_U) / 0.1)
        mood = "excited" if u < FLOOD_U else ("shock" if u < HAT_U else "panic")
        pose = "point" if u < HAT_U else "up"
        E.bruno(ctx, t, mood, pose, (-0.8, 0.2) if u < SHOE_U else (0.8, 0.0) if u < HAT_U else (0.0, -1.0),
                dx=bx - E.BRUNO_X, dy=0, scale=1.0)
        hx, hy = C.bruno_at(t, 0, -318, dx=bx - E.BRUNO_X, s=1.0)
        lift = _ease((u - HAT_U) / 0.05)
        if lift > 0.02:                                                  # under the hat: a fish!
            V.fish(ctx, hx, hy + 6 - 12 * abs(math.sin(t * 6)), 0.95, rot=0.15 * math.sin(t * 8), col=FISH[1], t=t)
        P.hat(ctx, hx + 70 * lift, hy + 12 - 150 * lift, 1.15, rot=0.3 * lift)
        if lift > 0.5:
            C.burst(ctx, hx - 150, hy - 170, 78, "WHAT?!", size=30)
        elif FLOOD_U < u < FLOOD_U + 0.06:
            C.burst(ctx, DOOR_X + 220, GROUND_Y - 560, 74, "FLOP!", size=30)
    else:
        C.rest(ctx, t, act, beat)
