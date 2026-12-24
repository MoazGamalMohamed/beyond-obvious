"""IZ-155 'The lion's share' - gag: a savanna picnic at golden hour with a giant layer cake. A lion with a napkin
tucked under his chin sits down behind it; Kiki cuts the cake, the lion lifts away one huge piece (nearly all of
it) and gobbles it, and Bruno is left holding his plate with one crumb. Explain: the biggest part (a pie chart
with one huge slice). Payoff: a class poster that one kid (Sam) painted most of."""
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
    "gag":     dict(top=(0.98, 0.58, 0.30), bot=(1.00, 0.86, 0.56), floor=(0.86, 0.66, 0.30), glow=0.9),
    "hook":    dict(top=(0.56, 0.80, 0.30), bot=(0.86, 0.96, 0.60), floor=(0.36, 0.58, 0.18), glow=1.0),
    "explain": dict(top=(0.99, 0.97, 0.93), bot=(1.00, 1.00, 1.00), floor=(0.86, 0.82, 0.74), glow=0.4),
    "payoff":  dict(top=(0.64, 0.54, 0.90), bot=(0.88, 0.84, 1.00), floor=(0.46, 0.38, 0.70), glow=0.9),
}
MANE = (0.80, 0.44, 0.18)
FUR = (0.98, 0.76, 0.38)
SPONGE = (1.00, 0.90, 0.66)
ICING = (0.98, 0.56, 0.70)
CAKE_X0, CAKE_X1, CAKE_TOP = 360, 760, 980                             # the cake on the blanket (base at GROUND_Y + 10)
SLIVER = 24                                                           # what is left for Bruno
LION_X, LION_Y = 560, 700                                             # his head, behind the cake
BRUNO_AT, KIKI_AT = 230, 925
SIT_U, CUT_U, LIFT_U, CHOMP_U, CRUMB_U = 0.38, 0.50, 0.55, 0.68, 0.76
COVER_U = 0.64                                                        # cold open: the huge piece lifted away


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def cake_part(ctx, x0, x1, base, top, cherries=True):
    """A piece of the two-layer cake between x0 and x1 (side view)."""
    h = base - top
    ctx.rectangle(x0, top, x1 - x0, h); D.fill_stroke(ctx, SPONGE, lw=6)
    ctx.rectangle(x0 + 3, top + h * 0.48, x1 - x0 - 6, 18); ctx.set_source_rgb(0.92, 0.36, 0.46); ctx.fill()   # jam layer
    ctx.move_to(x0, top + 30)                                           # icing with drips
    n = max(1, int((x1 - x0) / 40))
    for k in range(n + 1):
        x = x0 + (x1 - x0) * k / n
        ctx.line_to(x, top + 30 + (26 if k % 2 else 6))
    ctx.line_to(x1, top - 8); ctx.line_to(x0, top - 8); ctx.close_path(); D.fill_stroke(ctx, ICING, lw=5)
    if cherries:
        for k in range(int((x1 - x0) / 80)):
            cx = x0 + 40 + 80 * k
            ctx.arc(cx, top - 24, 18, 0, 2 * math.pi); D.fill_stroke(ctx, (0.86, 0.12, 0.20), lw=4)


def lion(ctx, t, x, y, chomp=0.0, look=(0.0, 0.3)):
    """Sitting lion with a napkin; (x, y) = head centre."""
    V._ell(ctx, x, y + 300, 210, 230); D.fill_stroke(ctx, FUR, lw=7)          # body
    R.lion_head(ctx, x, y, 1.2, yawn=chomp)
    for sx in (-1, 1):                                                         # open eyes
        ex, ey = x + sx * 38, y - 24
        ctx.arc(ex, ey, 19, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=5)
        ctx.arc(ex + 7 * look[0], ey + 7 * look[1], 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(x - 76, y + 122); ctx.line_to(x + 76, y + 122); ctx.line_to(x, y + 250); ctx.close_path()   # the napkin
    D.fill_stroke(ctx, WHITE, lw=6)
    for k in range(3):
        ctx.move_to(x - 50 + 50 * k, y + 120); ctx.line_to(x - 30 + 30 * k, y + 170)
    ctx.set_source_rgba(0.40, 0.66, 0.96, 0.7); ctx.set_line_width(5); ctx.stroke()


def savanna(ctx, t):
    ctx.arc(200, 600, 130, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.94, 0.60, 0.9); ctx.fill()      # low sun
    for bx, by, sc in ((420, 520, 1.0), (480, 560, 0.8), (720, 470, 0.9)):    # birds heading home
        ctx.move_to(bx - 26 * sc, by - 10 * sc); ctx.curve_to(bx - 12 * sc, by - 22 * sc, bx - 4 * sc, by - 10 * sc, bx, by)
        ctx.curve_to(bx + 4 * sc, by - 10 * sc, bx + 12 * sc, by - 22 * sc, bx + 26 * sc, by - 10 * sc)
    ctx.set_source_rgb(0.46, 0.26, 0.18); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(970, 640, 34, GROUND_Y - 640); ctx.set_source_rgb(0.42, 0.28, 0.18); ctx.fill()
    ctx.move_to(986, 760); ctx.line_to(900, 660); ctx.move_to(986, 720); ctx.line_to(1060, 640)
    ctx.set_line_width(16); ctx.stroke()
    V._ell(ctx, 980, 620, 210, 50); ctx.set_source_rgb(0.40, 0.56, 0.24); ctx.fill()
    for k in range(7):
        x = 60 + 160 * k
        for j in range(3):
            ctx.move_to(x + 12 * j, GROUND_Y + 30); ctx.line_to(x - 14 + 18 * j, GROUND_Y - 30)
        ctx.set_source_rgb(0.74, 0.60, 0.24); ctx.set_line_width(5); ctx.stroke()
    ctx.save(); ctx.translate(560, GROUND_Y + 60); ctx.scale(1.0, 0.22)           # the picnic blanket
    ctx.arc(0, 0, 430, 0, 2 * math.pi); D.fill_stroke(ctx, (0.92, 0.30, 0.32), lw=10)
    ctx.restore()
    for k in range(-3, 4):
        ctx.move_to(560 + 110 * k, GROUND_Y + 2); ctx.line_to(560 + 130 * k, GROUND_Y + 118)
    ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(14); ctx.stroke()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        u = _u(t)
        savanna(ctx, t)
        if u > 0.24:                                                    # the lion walks in and sits behind the cake
            k = _ease((u - 0.24) / (SIT_U - 0.24))
            hop = 30 * abs(math.sin(t * 6)) * (1 - k)
            chomp = 0.8 * abs(math.sin((u - CHOMP_U) * 70)) if CHOMP_U < u < CRUMB_U else (0.3 if u >= CRUMB_U else 0.0)
            look = (0.0, 0.6) if u < LIFT_U else (-0.6, 0.0)
            lion(ctx, t, LION_X + 700 * (1 - k), LION_Y - hop, chomp=chomp, look=look)
    elif act == "hook":
        def slice_(x, y, i):
            ctx.save(); ctx.translate(x, y + 60); ctx.rotate(0.2 * math.sin(t * 2 * math.pi / beat + i))
            ctx.move_to(-80, 60); ctx.line_to(80, 60); ctx.line_to(80, -40); ctx.close_path(); D.fill_stroke(ctx, SPONGE, lw=6)
            ctx.move_to(-80, 60); ctx.line_to(80, -40); ctx.line_to(80, -60); ctx.line_to(-90, 50); ctx.close_path(); D.fill_stroke(ctx, ICING, lw=5)
            ctx.arc(60, -66, 14, 0, 2 * math.pi); D.fill_stroke(ctx, (0.86, 0.12, 0.20), lw=4)
            ctx.restore()
        F.bounce_row(ctx, t, beat, slice_, amp=120)
    elif act == "explain":
        C.sign(ctx, t, "THE BIGGEST PART", (0.96, 0.56, 0.24))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 830); ctx.scale(a, a)       # Dec 22: top at y 600, clear of the sign
            big = 2 * math.pi * 0.88
            st = -math.pi / 2 + 0.3
            ctx.move_to(0, 0); ctx.arc(0, 0, 190, st, st + big); ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.78, 0.30), lw=8)
            off = 30 + 10 * math.sin(t * 4)
            mid = st + big + (2 * math.pi - big) / 2
            ctx.save(); ctx.translate(off * math.cos(mid), off * math.sin(mid))
            ctx.move_to(0, 0); ctx.arc(0, 0, 190, st + big, st + 2 * math.pi); ctx.close_path(); D.fill_stroke(ctx, (0.60, 0.80, 0.98), lw=8)
            ctx.restore()
            R.lion_head(ctx, -35, 52, 0.55, yawn=0.4)
            ctx.restore()
    else:
        ctx.save(); ctx.translate(930, 1000); ctx.rotate(0.04)          # the class poster: Sam painted most of it
        D.rrect(ctx, -140, -170, 280, 340, 10); D.fill_stroke(ctx, WHITE, lw=7)
        ctx.rectangle(-124, -154, 248, 250); ctx.set_source_rgb(0.98, 0.62, 0.30); ctx.fill()
        ctx.arc(-20, -40, 70, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.90, 0.30); ctx.fill()
        ctx.rectangle(-124, 96, 248, 58); ctx.set_source_rgb(0.40, 0.70, 0.40); ctx.fill()
        ctx.rectangle(84, 112, 36, 40); ctx.set_source_rgb(0.60, 0.80, 0.98); ctx.fill()      # the tiny bit somebody else did
        ctx.restore()
        R.kitten(ctx, 1010, 1180 - 6 * abs(math.sin(t * 4)), 1.1, col=(0.98, 0.70, 0.40), t=t)
        ctx.save(); ctx.translate(960, 1170); ctx.rotate(-0.6 + 0.3 * math.sin(t * 5))         # Sam's brush
        ctx.rectangle(-6, -80, 12, 80); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=3)
        ctx.arc(0, -86, 12, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.62, 0.30); ctx.fill()
        ctx.restore()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        base = GROUND_Y + 10
        lift = _ease((u - LIFT_U) / 0.08)
        gone = _ease((u - CHOMP_U) / 0.06)
        cx0 = CAKE_X0 + SLIVER
        if u < CUT_U:
            cake_part(ctx, CAKE_X0, CAKE_X1, base, CAKE_TOP)
        else:
            if u < CRUMB_U:
                cake_part(ctx, CAKE_X0, cx0, base, CAKE_TOP, cherries=False)           # the sliver
            if gone < 0.99:                                                          # the huge piece goes up to the lion
                s = 1 - 0.9 * gone
                ctx.save(); ctx.translate((cx0 + CAKE_X1) / 2 + 20 * lift, base - 110 * lift - 60 * gone); ctx.scale(s, s)
                cake_part(ctx, -(CAKE_X1 - cx0) / 2 + 10 * _ease((u - CUT_U) / 0.03), (CAKE_X1 - cx0) / 2, 0, CAKE_TOP - base)
                ctx.restore()
                if lift > 0.05:                                                      # his paws hold it
                    for sx in (-1, 1):
                        ctx.arc((cx0 + CAKE_X1) / 2 + 20 * lift + sx * (CAKE_X1 - cx0) / 2 * s, base - 160 * s - 110 * lift - 60 * gone, 34 * s + 6, 0, 2 * math.pi)
                        D.fill_stroke(ctx, FUR, lw=6)
        if CUT_U - 0.02 < u < CUT_U + 0.05:
            C.burst(ctx, cx0 + 30, CAKE_TOP - 150, 70, "CHOP!", size=30)
        if CHOMP_U < u < CRUMB_U:
            C.burst(ctx, LION_X + 220, LION_Y - 120, 80, "CHOMP!", size=34)
        if SIT_U < u < LIFT_U:                                           # the gourmet lion's knife and fork
            k = _ease((u - CUT_U + 0.04) / 0.04) * (1 - _ease((u - CUT_U - 0.02) / 0.03))
            kx, ky = cx0 + 20, CAKE_TOP - 150 + 110 * k
            ctx.move_to(kx - 14, ky + 10); ctx.line_to(kx + 14, ky + 10); ctx.line_to(kx + 6, ky + 170); ctx.line_to(kx - 14, ky + 160); ctx.close_path()
            D.fill_stroke(ctx, (0.86, 0.88, 0.92), lw=4)
            ctx.arc(kx, ky, 36, 0, 2 * math.pi); D.fill_stroke(ctx, FUR, lw=6)
            fx, fy = LION_X + 230, LION_Y + 230
            ctx.move_to(fx, fy); ctx.line_to(fx, fy - 150); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
            ctx.move_to(fx, fy); ctx.line_to(fx, fy - 150); ctx.set_source_rgb(0.86, 0.88, 0.92); ctx.set_line_width(8); ctx.stroke()
            for dx in (-18, 0, 18):
                ctx.move_to(fx + dx, fy - 150); ctx.line_to(fx + dx, fy - 200)
            ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
            ctx.arc(fx, fy, 36, 0, 2 * math.pi); D.fill_stroke(ctx, FUR, lw=6)
        E.kiki(ctx, t, "shock" if u > LIFT_U else "happy", "both_up" if u > CHOMP_U else "rest", (-0.8, 0.2), dx=KIKI_AT - E.KIKI_X, dy=0, scale=0.68)
        crumb = u >= CRUMB_U
        mood = "sad" if crumb else ("shock" if u > LIFT_U else "excited")
        E.bruno(ctx, t, mood, "present" if crumb else "rest", (0.6, 0.0) if not crumb else (0.4, 0.4), dx=BRUNO_AT - E.BRUNO_X, dy=0, scale=1.0)
        px, py = C.bruno_paw(t, "present" if crumb else "rest", 1, BRUNO_AT - E.BRUNO_X, 0, 1.0)
        if not crumb:
            px, py = BRUNO_AT + 120, GROUND_Y - 120
        ctx.save(); ctx.translate(px + 30, py - 6); ctx.scale(1.0, 0.32)              # his plate
        ctx.arc(0, 0, 70, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=10); ctx.restore()
        if crumb:
            ctx.arc(px + 30, py - 22, 8, 0, 2 * math.pi); D.fill_stroke(ctx, SPONGE, lw=4)   # one crumb
            P.speech(ctx, BRUNO_AT + 40, GROUND_Y - 470, "A CRUMB?!", 50)
    else:
        C.rest(ctx, t, act, beat)
