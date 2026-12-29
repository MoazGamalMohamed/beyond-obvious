"""IZ-148 'Look before you leap' - gag: at an evening pond with fireflies Bruno hops across a line of stepping
stones without looking; he leaps onto one more 'rock', but the rock pokes out a head: it is a turtle, and it swims
away with him on its back, then dives. SPLASH. Explain: think first (a STOP hand, then eyes that look both ways).
Payoff: Bruno reads the rules card before the game."""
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
    "gag":     dict(top=(0.28, 0.22, 0.52), bot=(0.30, 0.56, 0.66), floor=(0.18, 0.40, 0.36), glow=0.8),
    "hook":    dict(top=(0.22, 0.62, 0.56), bot=(0.56, 0.86, 0.78), floor=(0.10, 0.40, 0.36), glow=1.0),
    "explain": dict(top=(0.97, 0.96, 1.00), bot=(1.00, 1.00, 1.00), floor=(0.80, 0.78, 0.90), glow=0.4),
    "payoff":  dict(top=(0.46, 0.36, 0.76), bot=(0.74, 0.66, 0.96), floor=(0.36, 0.28, 0.56), glow=0.9),
}
WATER_Y = GROUND_Y - 40
STONE = (0.62, 0.62, 0.68)
SHELL = (0.40, 0.62, 0.36)
STONES = (250, 410, 570)                                              # real stones
TURTLE_X = 760                                                        # the 'rock' that is a turtle
HOP0, LEAP_U, REVEAL_U, DIVE_U = 0.25, 0.52, 0.58, 0.77
COVER_U = 0.62                                                        # cold open: the rock pokes its head out


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def mix(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


def turtle_state(u):
    """(x, y, reveal) of the turtle-rock."""
    rv = _ease((u - REVEAL_U) / 0.04)
    x = TURTLE_X + 100 * _ease((u - REVEAL_U - 0.03) / (DIVE_U - REVEAL_U))
    y = WATER_Y + 130 * _ease((u - DIVE_U) / 0.05)
    return x, y, rv


def stone(ctx, x):
    ctx.move_to(x - 100, WATER_Y); ctx.curve_to(x - 90, WATER_Y - 100, x + 90, WATER_Y - 100, x + 100, WATER_Y)
    ctx.close_path(); D.fill_stroke(ctx, STONE, lw=7)


def bruno_spot(u, t):
    """Bruno's feet: the bank, hops along the stones, the leap, a ride, the splash."""
    bank = (110, WATER_Y - 10)
    if u < HOP0:
        return bank, "bank"
    path = [bank] + [(x, WATER_Y - 82) for x in STONES]
    if u < LEAP_U:
        k = (u - HOP0) / (LEAP_U - HOP0) * 3
        i = min(2, int(k)); f = _ease((k - i) / 0.6)
        a, b = path[i], path[i + 1]
        return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f - 120 * math.sin(math.pi * f)), "hop"
    tx, ty, rv = turtle_state(u)
    if u < REVEAL_U:                                                    # the big leap, not looking
        f = _ease((u - LEAP_U) / (REVEAL_U - LEAP_U - 0.01))
        a, b = path[-1], (TURTLE_X, WATER_Y - 82)
        b = (b[0], WATER_Y - 104)
        return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f - 180 * math.sin(math.pi * f)), "leap"
    if u < DIVE_U:                                                      # riding the rock as it swims off
        return (tx, WATER_Y - 104 + 6 * math.sin(t * 6)), "ride"
    return (TURTLE_X + 100, WATER_Y + 150), "splash"


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        u = _u(t)
        ctx.arc(860, 380, 70, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.92, 0.70); ctx.fill()       # evening moon
        for k in range(4):                                              # reeds and the far bank
            R.bush(ctx, 120 + 290 * k, WATER_Y - 120, 0.9, col=(0.20, 0.42, 0.38))
        ctx.rectangle(0, WATER_Y, W, H - WATER_Y); ctx.set_source_rgb(0.20, 0.46, 0.56); ctx.fill()
        for k in range(5):
            ph = (t * 0.3 + k / 5) % 1.0
            ctx.move_to(80 + 200 * k + 30 * ph, WATER_Y + 40 + 60 * k % 200); ctx.line_to(160 + 200 * k + 30 * ph, WATER_Y + 40 + 60 * k % 200)
        ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(5); ctx.stroke()
        ctx.rectangle(0, WATER_Y - 20, 170, 40); D.fill_stroke(ctx, (0.30, 0.52, 0.30), lw=5)       # Bruno's bank
        V.lily_pad(ctx, 480, WATER_Y + 40, 0.8)
        V.lily_pad(ctx, 960, WATER_Y + 70, 0.9)
        for x in STONES:
            stone(ctx, x)
        for i in range(12):                                              # fireflies
            fx = (i * 173 + 40 * math.sin(t * 0.7 + i)) % 1080
            fy = 500 + (i * 97) % 600 + 30 * math.sin(t * 1.3 + i)
            a = 0.5 + 0.5 * math.sin(t * 3 + i * 1.7)
            ctx.arc(fx, fy, 14, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.96, 0.50, 0.25 * a); ctx.fill()
            ctx.arc(fx, fy, 5, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.96, 0.60, a); ctx.fill()
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: V.lily_pad(ctx, x, y + 40, 1.2, col=((0.36, 0.72, 0.40), (0.46, 0.80, 0.44))[i % 2]), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "THINK FIRST", (0.46, 0.36, 0.76))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            sp = next(((ac, t0, t1) for ac, t0, t1 in E._TL.spans if ac == "explain"), None)
            mid = h0 + (0.5 * (sp[2] - sp[1]) if sp else 3.0)
            ctx.save(); ctx.translate(310, 790); ctx.scale(a, a)           # the STOP hand
            ctx.new_path()
            for k in range(8):
                ang = math.pi / 8 + k * math.pi / 4
                ctx.line_to(150 * math.cos(ang), 150 * math.sin(ang))
            ctx.close_path(); D.fill_stroke(ctx, (0.90, 0.22, 0.24), lw=8)
            D.text(ctx, "STOP", 0, 0, 70, color=WHITE, sw=0)
            ctx.restore()
            if t > mid - 0.5:                                             # then look both ways
                b = min(1.0, (t - mid + 0.5) / 0.4)
                look = math.sin(t * 2.6)
                ctx.save(); ctx.translate(770, 790); ctx.scale(b, b)
                for sx in (-1, 1):
                    R.big_eye(ctx, sx * 80, 0, 70, look=(look, 0.0), vein=False)
                P.arrow(ctx, -60, 130, -190, 130, col=INK, lw=8, head=24)
                P.arrow(ctx, 60, 130, 190, 130, col=INK, lw=8, head=24)
                ctx.restore()
    else:
        x, y = 900, 990                                                   # the game box waiting
        D.rrect(ctx, x - 130, y + 60, 260, 120, 12); D.fill_stroke(ctx, (0.98, 0.84, 0.30), lw=6)
        for k in range(4):
            ctx.rectangle(x - 110 + 56 * k, y + 80, 40, 40); ctx.set_source_rgb(*((0.95, 0.36, 0.46), (0.36, 0.62, 0.96))[k % 2]); ctx.fill()
        V.die(ctx, x + 60, y + 30, 0.6, rot=0.3, n=4)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        E.kiki(ctx, t, "shock" if u > LEAP_U else "wise", "both_up" if u > LEAP_U else "point", (-0.8, 0.0),
               dx=1025 - E.KIKI_X, dy=WATER_Y - 30 - GROUND_Y, scale=0.55)
        tx, ty, rv = turtle_state(u)
        (bx, by), mode = bruno_spot(u, t)
        if mode == "splash":                                             # only his head pokes out
            ks = _ease((u - DIVE_U) / 0.06)
            ctx.save(); ctx.rectangle(0, 0, W, WATER_Y + 4); ctx.clip()
            E.bruno(ctx, t, "shock", "rest", (0.0, -0.3), dx=bx - E.BRUNO_X, dy=by - GROUND_Y - 30 * ks, scale=0.80)
            ctx.restore()
            for i in range(8):
                a = math.pi * (0.1 + 0.8 * i / 7)
                r = 60 + 260 * ks
                C.drop(ctx, bx - r * math.cos(a), WATER_Y - 0.9 * r * math.sin(a) + 260 * ks * ks, 0.9, col=(0.70, 0.88, 1.0), a=1 - 0.6 * ks)
            if u < DIVE_U + 0.12:
                C.burst(ctx, bx, WATER_Y - 470, 110, "SPLASH!", size=44, fill=(0.70, 0.90, 1.0))
        if ty < WATER_Y + 120:
            ctx.save(); ctx.rectangle(0, 0, W, WATER_Y + 2); ctx.clip()
            V.turtle(ctx, tx, ty, 1.2, t=t, shell=mix(STONE, SHELL, rv), head=rv, flip=-1)
            ctx.restore()
            if REVEAL_U < u < REVEAL_U + 0.08:
                C.burst(ctx, tx - 230, WATER_Y - 380, 80, "HUH?", size=32)
        if mode != "splash":
            look = (0.0, -0.8) if mode in ("hop", "leap") else (0.6, 0.6)   # eyes up in the air, not on the stones
            mood = "excited" if mode in ("bank", "hop", "leap") else "panic"
            E.bruno(ctx, t, mood, "both_up" if mode != "bank" else "point", look, dx=bx - E.BRUNO_X, dy=by - GROUND_Y, scale=0.80)
            if mode == "hop" and int(t * 3) % 2 == 0:
                C.burst(ctx, bx + 150, by - 360, 64, "HOP!", size=28)
    elif act == "payoff":
        C.rest(ctx, t, act, beat)
        ctx.save(); ctx.translate(E.BRUNO_X - 255, GROUND_Y - 330); ctx.rotate(-0.08)   # the rules card (Dec 29: moved left of Bruno, it covered his eye)
        D.rrect(ctx, -90, -110, 180, 220, 12); D.fill_stroke(ctx, WHITE, lw=6)
        D.text(ctx, "RULES", 0, -70, 34, color=(0.46, 0.36, 0.76), sw=0)
        for k in range(4):
            ctx.move_to(-60, -20 + 34 * k); ctx.line_to(60, -20 + 34 * k)
        ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(5); ctx.stroke()
        ctx.restore()
    else:
        C.rest(ctx, t, act, beat)
