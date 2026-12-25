"""IZ-135 'Go out on a limb' - gag: Bruno inches out along a long thin branch of a giant oak over a pond, holding up
his big idea (a light bulb); the branch creaks and bends lower and lower, then SNAP and SPLASH, and he pops up with a
lily pad on his head. Explain: a bold guess (a light bulb with a question mark at the tip of a thin branch). Payoff:
the scoreboard says our team won."""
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
    "gag":     dict(top=(0.46, 0.74, 0.98), bot=(0.82, 0.94, 1.00), floor=(0.40, 0.70, 0.34), glow=0.6),
    "hook":    dict(top=(0.30, 0.70, 0.40), bot=(0.70, 0.92, 0.56), floor=(0.18, 0.48, 0.26), glow=1.0),
    "explain": dict(top=(0.96, 0.99, 0.94), bot=(1.00, 1.00, 1.00), floor=(0.74, 0.86, 0.70), glow=0.4),
    "payoff":  dict(top=(0.98, 0.52, 0.30), bot=(1.00, 0.80, 0.50), floor=(0.36, 0.62, 0.30), glow=0.9),
}
BARK = (0.52, 0.34, 0.20)
LEAF = ((0.30, 0.66, 0.30), (0.40, 0.76, 0.36), (0.24, 0.56, 0.28))
POND = (0.30, 0.62, 0.88)
TRUNK_X, ROOT_Y = 130, 960                                            # where the long branch leaves the trunk
TIP_X = 1000
SNAP_U, SPLASH_U = 0.80, 0.88


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def bend(u):
    """How far the branch tip has dropped (px): more as Bruno crawls further out."""
    return 120 + 200 * _ease(u / SNAP_U)


def branch_y(x, u):
    k = max(0.0, (x - TRUNK_X) / (TIP_X - TRUNK_X))
    return ROOT_Y + bend(u) * k * k


def bulb(ctx, x, y, s=1.0, glow=1.0, q=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if glow > 0:
        ctx.arc(0, 0, 90, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.94, 0.50, 0.35 * glow); ctx.fill()
    ctx.arc(0, 0, 50, math.pi * 0.8, math.pi * 2.2)
    ctx.line_to(20, 62); ctx.line_to(-20, 62); ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.92, 0.40), lw=6)
    D.rrect(ctx, -24, 62, 48, 30, 6); D.fill_stroke(ctx, (0.70, 0.72, 0.78), lw=5)
    if q:
        D.text(ctx, "?", 0, 4, 64, color=INK, sw=0)
    else:
        ctx.move_to(-14, 30); ctx.line_to(-6, 0); ctx.line_to(6, 0); ctx.line_to(14, 30)
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def oak(ctx, t, u, snapped):
    ctx.rectangle(TRUNK_X - 110, 300, 200, GROUND_Y - 300); D.fill_stroke(ctx, BARK, lw=7)
    for k in range(4):                                                 # bark lines
        ctx.move_to(TRUNK_X - 60 + 34 * k, 380 + 90 * k); ctx.line_to(TRUNK_X - 50 + 34 * k, 560 + 90 * k)
    ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(5); ctx.stroke()
    for i, (cx, cy, r) in enumerate(((60, 260, 190), (250, 200, 170), (420, 250, 140), (-40, 420, 150))):
        ctx.arc(cx, cy, r, 0, 2 * math.pi); D.fill_stroke(ctx, LEAF[i % 3], lw=7)
    # the long thin branch: thick at the trunk, thin at the tip; after the snap the outer half hangs down
    end_x = TIP_X if not snapped else 560
    n = 24
    for i in range(n):
        x0 = TRUNK_X + (end_x - TRUNK_X) * i / n
        x1 = TRUNK_X + (end_x - TRUNK_X) * (i + 1) / n
        w = 34 - 24 * (x0 - TRUNK_X) / (TIP_X - TRUNK_X)
        ctx.move_to(x0, branch_y(x0, u)); ctx.line_to(x1, branch_y(x1, u))
        ctx.set_source_rgb(*INK); ctx.set_line_width(w + 10); ctx.set_line_cap(1); ctx.stroke()
        ctx.move_to(x0, branch_y(x0, u)); ctx.line_to(x1, branch_y(x1, u))
        ctx.set_source_rgb(*BARK); ctx.set_line_width(w); ctx.stroke()
    for x in (330, 620, 880):                                          # a few leaves along it
        if x < end_x:
            R.leaf(ctx, x, branch_y(x, u) - 30, 0.8, rot=-0.6 + 0.2 * math.sin(t * 3 + x), col=LEAF[1])
    if snapped:                                                        # the broken stub
        ctx.move_to(560, branch_y(560, u)); ctx.line_to(590, branch_y(560, u) - 18); ctx.line_to(600, branch_y(560, u) + 10)
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()


def pond(ctx, t):
    ctx.save(); ctx.translate(720, GROUND_Y + 70); ctx.scale(1.0, 0.24)
    ctx.arc(0, 0, 420, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, POND, lw=7)
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1.0
        ctx.save(); ctx.translate(720, GROUND_Y + 70); ctx.scale(1.0, 0.24)
        ctx.arc(0, 0, 120 + 260 * ph, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.35 * (1 - ph)); ctx.set_line_width(4); ctx.stroke()
    V.lily_pad(ctx, 960, GROUND_Y + 60, 0.8)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.cloud(ctx, 760, 300, 0.9, col=(1, 1, 1))
        C.cloud(ctx, 980, 520, 0.6, col=(1, 1, 1))
        pond(ctx, t)
        u = _u(t)
        oak(ctx, t, u, u > SNAP_U)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: R.leaf(ctx, x, y, 1.8, rot=0.5 * math.sin(t * 4 + i), col=LEAF[i % 3]), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "A BOLD GUESS", (0.30, 0.66, 0.30))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 0); ctx.scale(a, a); ctx.translate(-540, 0)
            ctx.move_to(150, 900); ctx.curve_to(400, 900, 640, 930, 820, 980)
            ctx.set_source_rgb(*INK); ctx.set_line_width(30); ctx.set_line_cap(1); ctx.stroke_preserve()
            ctx.set_source_rgb(*BARK); ctx.set_line_width(20); ctx.stroke()
            R.leaf(ctx, 420, 870, 0.9, rot=-0.5, col=LEAF[0])
            sway = 0.12 * math.sin(t * 2.4)
            ctx.save(); ctx.translate(820, 980); ctx.rotate(sway)
            bulb(ctx, 0, -170, 1.4, glow=1.0, q=True)
            ctx.restore()
            P.arrow(ctx, 300, 700, 640, 760, col=(0.30, 0.66, 0.30), lw=10)
            ctx.restore()
    else:
        C.stars(ctx, t, beat, n=14, y1=700, seed=2)
        x0, y0, w, h = 768, 860, 232, 190     # the scoreboard (Dec 25: was 790/250, its edge met the frame under the push-in)
        ctx.rectangle(x0 + w / 2 - 12, y0 + h, 24, GROUND_Y - y0 - h); D.fill_stroke(ctx, (0.40, 0.42, 0.48), lw=5)
        D.rrect(ctx, x0, y0, w, h, 16); D.fill_stroke(ctx, (0.14, 0.16, 0.22), lw=7)
        D.text(ctx, "US", x0 + 60, y0 + 44, 34, color=(1.0, 0.86, 0.30), sw=0)
        D.text(ctx, "THEM", x0 + 170, y0 + 44, 34, color=WHITE, sw=0)
        D.text(ctx, "3", x0 + 60, y0 + 122, 84, color=(1.0, 0.86, 0.30), sw=0)
        D.text(ctx, "1", x0 + 170, y0 + 122, 84, color=WHITE, sw=0)
        F.confetti(ctx, t, x0=600, x1=1080, y0=820, y1=1300, n=14)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        # Kiki safe on the thick part, near the trunk
        E.kiki(ctx, t, "shock" if u > 0.5 else "wise", "both_up" if u > 0.6 else "point",
               (0.8, 0.2), dx=240 - E.KIKI_X, dy=branch_y(240, u) - GROUND_Y + 10, scale=0.72)
        if u < SNAP_U:
            bx = 560 + 280 * _ease(u / 0.72)
            by = branch_y(bx, u)
            ang = math.atan2(branch_y(bx + 10, u) - by, 10)
            wob = 0.05 * math.sin(t * 9) * (u > 0.5)
            mood = "excited" if u < 0.5 else "panic"

            def dog():
                E.bruno(ctx, t, mood, "up" if u < 0.5 else "both_up", (0.6, 0.4), dx=bx - E.BRUNO_X, dy=by - GROUND_Y + 8, scale=0.80)
            C.tilted(ctx, ang + wob, bx, by, dog)
            if u < 0.5:                                                 # his big idea, held high
                bulb(ctx, bx + 100, by - 330, 0.8, glow=0.8 + 0.2 * math.sin(t * 6))
            for i, ui in enumerate((0.48, 0.58, 0.68, 0.76)):           # CREAK bubbles, bigger each time
                if ui < u < ui + 0.10:
                    C.burst(ctx, bx + (160 if i % 2 else -170), by - 360 + 40 * i, 80 + 16 * i, "CREAK!", size=30 + 4 * i,
                            fill=(1.0, 0.95, 0.80))
        else:
            k = min(1.0, (u - SNAP_U) / (SPLASH_U - SNAP_U))
            bx = 830 - 120 * k
            by = branch_y(830, SNAP_U) + (GROUND_Y + 70 - branch_y(830, SNAP_U)) * k * k
            if u < SPLASH_U:
                E.bruno(ctx, t, "panic", "both_up", (0, -0.6), dx=bx - E.BRUNO_X, dy=by - GROUND_Y, scale=0.80)
                if u < SNAP_U + 0.04:
                    C.burst(ctx, 600, branch_y(560, u) - 120, 110, "SNAP!", size=44)
            else:
                ks = (u - SPLASH_U) / (1 - SPLASH_U)
                rise = min(1.0, ks * 2.5)
                ctx.save()                                             # only his top half shows above the water
                ctx.rectangle(0, 0, W, GROUND_Y + 60); ctx.clip()
                dy = 380 - 210 * rise
                E.bruno(ctx, t, "shock", "rest", (0, 0), dx=710 - E.BRUNO_X, dy=dy, scale=0.80)
                ctx.restore()
                if rise > 0.5:
                    V.lily_pad(ctx, 710, GROUND_Y + dy - 262, 0.55)
                for i in range(8):                                     # the splash
                    a = math.pi * (0.1 + 0.8 * i / 7)
                    r = 60 + 380 * min(1.0, ks * 1.6)
                    C.drop(ctx, 710 - r * math.cos(a), GROUND_Y + 40 - 0.8 * r * math.sin(a) + 300 * ks * ks, 0.9, col=(0.70, 0.88, 1.0))
                if ks < 0.6:
                    C.burst(ctx, 710, GROUND_Y - 520, 120, "SPLASH!", size=46, fill=(0.70, 0.90, 1.0))
    else:
        C.rest(ctx, t, act, beat)
