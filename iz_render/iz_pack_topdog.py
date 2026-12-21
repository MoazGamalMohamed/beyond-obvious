"""IZ-136 'Top dog' - gag: Bruno stacks boxes, then a chair, a lamp and a table into a tower up past the clouds,
climbs to the very top and puts on a crown; birds fly past and the whole tower starts to wobble. Explain: the best
one, the leader (a #1 podium). Payoff: the captain's jersey, three goals and the trophy."""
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
    "gag":     dict(top=(0.30, 0.20, 0.62), bot=(0.70, 0.60, 0.96), floor=(0.40, 0.30, 0.56), glow=0.7),
    "hook":    dict(top=(0.98, 0.76, 0.20), bot=(1.00, 0.92, 0.56), floor=(0.80, 0.52, 0.10), glow=1.0),
    "explain": dict(top=(0.97, 0.95, 1.00), bot=(1.00, 1.00, 1.00), floor=(0.78, 0.74, 0.88), glow=0.4),
    "payoff":  dict(top=(0.18, 0.52, 0.36), bot=(0.50, 0.82, 0.56), floor=(0.20, 0.50, 0.28), glow=0.9),
}
GOLD = (1.0, 0.80, 0.22)
TX = 470                                                              # tower centre
# (kind, height, appears at u): bottom to top
LEVELS = (("box", 140, -1.0), ("box", 120, -1.0), ("box", 110, -1.0), ("chair", 120, 0.28), ("lamp", 100, 0.36), ("table", 80, 0.44))
NATIVE = {"chair": 170, "lamp": 150, "table": 120}                   # drawn height of each piece at scale 1
CLIMB_U, CROWN_U, WOBBLE_U = 0.50, 0.62, 0.75
COVER_U = 0.80                                                        # the cold open shows the crowned, wobbling top dog
LADDER = ((TX + 320, GROUND_Y), (TX + 170, GROUND_Y - 390))


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def sway(t, u):
    """Sideways lean per pixel of height: nothing at first, a growing wobble at the end."""
    k = max(0.0, (u - WOBBLE_U) / (1 - WOBBLE_U))
    return (0.05 + 0.10 * k) * math.sin(t * 6.5) * min(1.0, k * 4)


def tower_top(t, u):
    """(x, y) of the top surface of what has been stacked so far, with the sway."""
    y = GROUND_Y
    for kind, h, ua in LEVELS:
        if u >= ua:
            y -= h
    return TX + sway(t, u) * (GROUND_Y - y), y


def chair(ctx, x, y):
    ctx.rectangle(x - 70, y - 80, 140, 18); D.fill_stroke(ctx, (0.92, 0.36, 0.36), lw=5)
    for dx in (-60, 50):
        ctx.rectangle(x + dx, y - 62, 12, 62); D.fill_stroke(ctx, (0.62, 0.40, 0.24), lw=4)
    ctx.rectangle(x - 70, y - 170, 18, 92); D.fill_stroke(ctx, (0.62, 0.40, 0.24), lw=4)
    D.rrect(ctx, -70 + x, y - 170, 120, 26, 8); D.fill_stroke(ctx, (0.92, 0.36, 0.36), lw=5)


def lamp(ctx, x, y):
    ctx.rectangle(x - 40, y - 14, 80, 14); D.fill_stroke(ctx, (0.30, 0.30, 0.36), lw=4)
    ctx.rectangle(x - 6, y - 100, 12, 86); D.fill_stroke(ctx, (0.30, 0.30, 0.36), lw=4)
    ctx.move_to(x - 70, y - 100); ctx.line_to(x - 40, y - 150); ctx.line_to(x + 40, y - 150); ctx.line_to(x + 70, y - 100)
    ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.86, 0.40), lw=5)


def table(ctx, x, y):
    for dx in (-90, 78):
        ctx.rectangle(x + dx, y - 100, 12, 100); D.fill_stroke(ctx, (0.56, 0.36, 0.22), lw=4)
    D.rrect(ctx, x - 110, y - 120, 220, 24, 6); D.fill_stroke(ctx, (0.74, 0.50, 0.30), lw=5)


def tower(ctx, t, u):
    sw = sway(t, u)
    y = GROUND_Y
    for i, (kind, h, ua) in enumerate(LEVELS):
        if u < ua:
            break
        drop = min(1.0, (u - ua) / 0.04) if ua > 0 else 1.0               # each new piece drops in from above
        yy = y - 260 * (1 - drop)
        cx = TX + sw * (GROUND_Y - y)
        ctx.save(); ctx.translate(cx, yy); ctx.rotate(-sw * 0.8); ctx.translate(-cx, -yy)
        if kind == "box":
            Q.box(ctx, cx, yy, w=(300, 260, 220)[i], h=h, col=((0.84, 0.64, 0.40), (0.78, 0.58, 0.36), (0.88, 0.70, 0.46))[i])
        else:
            k = h / NATIVE[kind]
            ctx.translate(cx, yy); ctx.scale(k, k)
            {"chair": chair, "lamp": lamp, "table": table}[kind](ctx, 0, 0)
        ctx.restore()
        y -= h


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.stars(ctx, t, None, n=18, y1=520, seed=4)
        u = _u(t)
        for k, (cx, cy, s) in enumerate(((820, 640, 1.0), (180, 520, 0.8), (900, 860, 0.7))):
            C.cloud(ctx, cx + 30 * math.sin(t * 0.6 + k), cy, s, col=(1, 1, 1))
        for k in range(3):                                             # birds fly past at the top
            bx = (t * 160 + 420 * k) % 1500 - 200
            V.small_bird(ctx, bx, 420 + 70 * k, 0.8, col=((0.98, 0.70, 0.30), (0.40, 0.78, 0.92), (0.95, 0.45, 0.55))[k], t=t)
        (x0, y0), (x1, y1) = LADDER                                    # the ladder he climbs with each piece
        for dx in (-34, 34):
            ctx.move_to(x0 + dx, y0); ctx.line_to(x1 + dx, y1)
        for k in range(1, 8):
            f = k / 8
            ctx.move_to(x0 - 34 + (x1 - x0) * f, y0 + (y1 - y0) * f); ctx.line_to(x0 + 34 + (x1 - x0) * f, y0 + (y1 - y0) * f)
        ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke_preserve()
        ctx.set_source_rgb(0.86, 0.66, 0.36); ctx.set_line_width(7); ctx.stroke()
        tower(ctx, t, u)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: F.crown(ctx, x, y + 50, 0.9), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "THE BEST, THE LEADER", (0.48, 0.34, 0.80))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 1000); ctx.scale(a, a)
            for (dx, h, n, col) in ((-230, 180, "2", (0.78, 0.80, 0.86)), (0, 300, "1", GOLD), (230, 120, "3", (0.86, 0.58, 0.36))):
                D.rrect(ctx, dx - 110, -h, 220, h, 10); D.fill_stroke(ctx, col, lw=7)
                D.text(ctx, n, dx, -h + 70, 84, color=INK, sw=0)
            F.crown(ctx, 0, -320 + 8 * math.sin(t * 5), 0.9)
            for k in range(4):
                Q.sparkle(ctx, -140 + 90 * k, -430 + 20 * math.sin(t * 4 + k), 16 + 6 * (k % 2), col=GOLD)
            ctx.restore()
    else:
        F.confetti(ctx, t, x0=600, x1=1080, y0=820, y1=1300, n=14)
        x, y = 935, 860                                                  # the captain's jersey
        ctx.move_to(x - 70, y); ctx.line_to(x - 120, y + 40); ctx.line_to(x - 100, y + 90); ctx.line_to(x - 70, y + 70)
        ctx.line_to(x - 70, y + 220); ctx.line_to(x + 70, y + 220); ctx.line_to(x + 70, y + 70); ctx.line_to(x + 100, y + 90)
        ctx.line_to(x + 120, y + 40); ctx.line_to(x + 70, y); ctx.line_to(x + 30, y); ctx.curve_to(x + 20, y + 26, x - 20, y + 26, x - 30, y)
        ctx.close_path(); D.fill_stroke(ctx, (0.95, 0.36, 0.46), lw=6)
        D.text(ctx, "C", x, y + 120, 80, color=WHITE, sw=6)
        for k in range(3):
            V.soccer_ball(ctx, x - 62 + 62 * k, y + 252, 24, spin=0.5 * k)
        F.trophy(ctx, x, GROUND_Y + 30, 0.66)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        E.kiki(ctx, t, "shock" if u > WOBBLE_U else "happy", "both_up" if u > WOBBLE_U else "point",
               (-0.4, -1.0), dx=860 - E.KIKI_X, dy=0, scale=0.80)
        tx, ty = tower_top(t, u)
        if u < CLIMB_U:                                                 # stacking from the top of the boxes
            (x0, y0), (x1, y1) = LADDER
            bx, by = x0 + (x1 - x0) * 0.62, y0 + (y1 - y0) * 0.62             # standing on the ladder
            for kind, h, ua in LEVELS[3:]:
                if ua <= u < ua + 0.05:
                    C.burst(ctx, TX + 250, ty - 120, 70, "PLONK!", size=28)
            E.bruno(ctx, t, "excited", "up", (-0.4, -1.0), dx=bx - E.BRUNO_X, dy=by - GROUND_Y, scale=0.66)
        else:
            (x0, y0), (x1, y1) = LADDER
            lx, ly = x0 + (x1 - x0) * 0.62, y0 + (y1 - y0) * 0.62
            k = min(1.0, (u - CLIMB_U) / 0.08)                          # hop up to the very top
            bx = lx + (tx - lx) * k
            by = ly + (ty - ly) * k - 120 * math.sin(math.pi * k)
            sw = sway(t, u)

            def dog():
                E.bruno(ctx, t, "panic" if u > WOBBLE_U else "excited", "both_up" if u > CROWN_U else "up",
                        (0.4, 0.4) if u > WOBBLE_U else (0.6, -0.2), dx=bx - E.BRUNO_X, dy=by - GROUND_Y, scale=0.66)
                if u > CROWN_U:                                         # the crown drops onto his head
                    kc = min(1.0, (u - CROWN_U) / 0.04)
                    F.crown(ctx, bx, by - 0.66 * 300 - 200 * (1 - kc), 0.5)
            C.tilted(ctx, -sw * 0.8, bx, by, dog)
            cxl = (t * 40) % 1400 - 260                                 # a cloud drifts past in front: we are up high
            C.cloud(ctx, cxl, 820, 0.9, col=(1, 1, 1))
            if u > WOBBLE_U:
                i = int(t * 2) % 2
                C.burst(ctx, TX + (310 if i else -270), 700 + 120 * i, 80, "WOBBLE!", size=26)
    else:
        C.rest(ctx, t, act, beat)
