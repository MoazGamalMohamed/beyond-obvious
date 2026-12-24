"""IZ-147 'Back to square one' - gag: a giant board game covers the living-room floor (seen from above); Bruno is
the playing piece. Kiki rolls the huge die, Bruno hops up the board square by square until he is one step from WIN,
lands on the slide square and whooshes down a long twisty slide all the way back to START, square one. Explain:
start again (a plan that fell apart, then a fresh blank page). Payoff: the block tower being rebuilt from the
bottom."""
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
    "gag":     dict(top=(0.99, 0.95, 0.84), bot=(1.00, 0.98, 0.92), floor=(0.92, 0.84, 0.66), glow=0.5),
    "hook":    dict(top=(0.30, 0.50, 0.92), bot=(0.62, 0.78, 1.00), floor=(0.16, 0.30, 0.66), glow=1.0),
    "explain": dict(top=(1.00, 0.98, 0.92), bot=(1.00, 1.00, 1.00), floor=(0.90, 0.84, 0.70), glow=0.4),
    "payoff":  dict(top=(0.98, 0.62, 0.32), bot=(1.00, 0.84, 0.60), floor=(0.80, 0.44, 0.20), glow=0.9),
}
SQ_COLS = ((0.95, 0.36, 0.40), (0.36, 0.62, 0.96), (1.0, 0.84, 0.30), (0.40, 0.78, 0.46))
X0, Y1, SW, SH = 165, 1270, 150, 140                                  # board left edge, bottom edge, square size
SHOTS = {"gag": ["wide", "med", "exp_b", "med", "exp_k", "wide", "med"]}     # Dec 22: every gag shot shows the whole board (no cut squares)
CLIMB0, CLIMB1, SLIDE0, SLIDE1 = 0.25, 0.50, 0.56, 0.72
SEG = (((390, 491), (879, 523), (915, 850), (576, 859)), ((576, 859), (272, 869), (245, 999), (317, 1121)))
COVER_U = 0.64                                                        # cold open: whooshing down the slide


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def sq_center(n):
    row, c = (n - 1) // 5, (n - 1) % 5
    col = c if row % 2 == 0 else 4 - c
    return X0 + SW / 2 + SW * col, Y1 - SH / 2 - SH * row


def bez(p, k):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p
    m = 1 - k
    return (m ** 3 * x0 + 3 * m * m * k * x1 + 3 * m * k * k * x2 + k ** 3 * x3,
            m ** 3 * y0 + 3 * m * m * k * y1 + 3 * m * k * k * y2 + k ** 3 * y3)


def slide_pt(k):
    return bez(SEG[0], k * 2) if k < 0.5 else bez(SEG[1], k * 2 - 1)


def piece_pos(u):
    """Where Bruno (the playing piece) stands, and whether he is sliding."""
    if u < CLIMB0:
        return sq_center(18), False
    if u < CLIMB1:
        k = (u - CLIMB0) / (CLIMB1 - CLIMB0) * 10
        n = 18 + int(k)
        a, b = sq_center(min(28, n)), sq_center(min(28, n + 1))
        f = _ease((k % 1.0) / 0.5)
        hop = 50 * math.sin(math.pi * min(1.0, (k % 1.0) / 0.5))
        return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f - hop), False
    if u < SLIDE0:
        a, b = sq_center(28), sq_center(29)
        f = _ease((u - CLIMB1) / 0.04)
        return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f - 60 * math.sin(math.pi * f)), False
    if u < SLIDE1:
        return slide_pt(_ease((u - SLIDE0) / (SLIDE1 - SLIDE0))), True
    return sq_center(1), False


def board(ctx, t):
    for n in range(1, 31):
        cx, cy = sq_center(n)
        D.rrect(ctx, cx - SW / 2 + 4, cy - SH / 2 + 4, SW - 8, SH - 8, 14)
        D.fill_stroke(ctx, SQ_COLS[n % 4] if n not in (1, 30) else WHITE, lw=5)
        if n == 1:
            D.text(ctx, "START", cx, cy - 34, 30, color=INK, sw=0)
            D.text(ctx, "1", cx, cy + 18, 46, color=INK, sw=0)
        elif n == 30:
            D.text(ctx, "WIN", cx, cy - 34, 36, color=INK, sw=0)
            ctx.save(); ctx.translate(cx, cy + 26); ctx.rotate(0.2 * math.sin(t * 3)); ctx.new_path()
            for j in range(10):
                r = 34 if j % 2 == 0 else 15
                ang = -math.pi / 2 + j * math.pi / 5
                ctx.line_to(r * math.cos(ang), r * math.sin(ang))
            ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.80, 0.20), lw=4); ctx.restore()
        else:
            D.text(ctx, str(n), cx - SW / 2 + 34, cy - SH / 2 + 32, 30, color=INK, sw=0)


def slide(ctx):
    ctx.move_to(*SEG[0][0]); ctx.curve_to(*SEG[0][1], *SEG[0][2], *SEG[0][3]); ctx.curve_to(*SEG[1][1], *SEG[1][2], *SEG[1][3])
    ctx.set_source_rgb(*INK); ctx.set_line_width(64); ctx.set_line_cap(1); ctx.stroke_preserve()
    ctx.set_source_rgb(0.98, 0.56, 0.20); ctx.set_line_width(50); ctx.stroke_preserve()
    ctx.set_dash([24, 30]); ctx.set_source_rgb(1.0, 0.86, 0.40); ctx.set_line_width(14); ctx.stroke(); ctx.set_dash([])
    x, y = SEG[0][0]
    ctx.arc(x, y, 40, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.56, 0.20), lw=6)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        ctx.rectangle(0, 300, W, H - 300); ctx.set_source_rgb(0.80, 0.62, 0.42); ctx.fill()        # the wooden floor
        for k in range(12):
            ctx.move_to(0, 330 + 120 * k); ctx.line_to(W, 330 + 120 * k)
        ctx.set_source_rgba(*INK, 0.12); ctx.set_line_width(4); ctx.stroke()
        board(ctx, t)
        slide(ctx)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: V.die(ctx, x, y + 20, 0.9, rot=0.6 * math.sin(t * 5 + i), n=1 + (i + int(t / beat)) % 6), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "START AGAIN", (0.30, 0.50, 0.92))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            sp = next(((ac, t0, t1) for ac, t0, t1 in E._TL.spans if ac == "explain"), None)
            mid = h0 + (0.5 * (sp[2] - sp[1]) if sp else 3.0)
            ctx.save(); ctx.translate(310, 800); ctx.scale(a, a)           # the plan that fell through
            for k, (dx, dy, rot) in enumerate(((-60, 120, 0.5), (40, 130, -0.3), (-10, 60, 1.2), (70, 40, 0.2))):
                ctx.save(); ctx.translate(dx, dy); ctx.rotate(rot)
                D.rrect(ctx, -50, -36, 100, 72, 8); D.fill_stroke(ctx, SQ_COLS[k], lw=5); ctx.restore()
            P.cross(ctx, 0, -100, 0.9)
            ctx.restore()
            P.arrow(ctx, 430, 800, 600, 800, col=INK, lw=10, head=30)
            if t > mid - 0.6:                                             # a fresh blank page
                b = min(1.0, (t - mid + 0.6) / 0.5)
                ctx.save(); ctx.translate(770, 800); ctx.scale(b, b); ctx.rotate(0.04)
                D.rrect(ctx, -120, -160, 240, 320, 12); D.fill_stroke(ctx, WHITE, lw=6)
                for k in range(3):
                    Q.sparkle(ctx, 80 - 60 * k, -120 + 50 * k, 14, col=(1.0, 0.80, 0.20))
                ctx.restore()
    else:
        p0 = E._TL.act_start("payoff") or 0.0
        n = min(5, 1 + int(max(0.0, t - p0) / 0.9))                       # the tower goes back up, block by block
        for k in range(n):
            drop = min(1.0, max(0.0, (t - p0 - 0.9 * k) / 0.35)) if k == n - 1 else 1.0
            D.rrect(ctx, 880 - 60 + 8 * (k % 2), GROUND_Y - 92 * (k + 1) - 200 * (1 - drop), 120, 88, 10)
            D.fill_stroke(ctx, SQ_COLS[k % 4], lw=5)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        # Kiki rolls the huge die at the side of the board
        E.kiki(ctx, t, "excited" if u < SLIDE0 else "shock", "both_up" if CLIMB0 < u < CLIMB1 else "point", (-0.8, -0.4),
               dx=990 - E.KIKI_X, dy=-40, scale=0.58)
        if CLIMB0 - 0.06 < u < CLIMB0 + 0.06:
            k = (u - (CLIMB0 - 0.06)) / 0.12
            V.die(ctx, 960 - 160 * k, 1080 - 220 * math.sin(math.pi * k), 1.1, rot=8 * k, n=6 if k > 0.8 else 1 + int(k * 10) % 6)
        else:
            V.die(ctx, 800 if u >= CLIMB0 else 960, 1090 if u >= CLIMB0 else 1080, 1.1, rot=0.2, n=6)
        (bx, by), sliding = piece_pos(u)
        mood = "excited" if u < SLIDE0 else ("panic" if sliding else "sad")
        pose = "both_up" if sliding else ("up" if u < SLIDE0 else "rest")
        E.bruno(ctx, t, mood, pose, (0.0, -0.4), dx=bx - E.BRUNO_X, dy=by + 40 - GROUND_Y, scale=0.56)
        if sliding:
            Q.speed_lines(ctx, bx - 120, by - 60, n=4, length=110, gap=26, a=0.8)
            C.burst(ctx, bx + 170, by - 180, 78, "WHOOSH!", size=28)
        elif SLIDE0 - 0.03 < u < SLIDE0:
            C.burst(ctx, bx + 160, by - 200, 64, "UH-OH!", size=26)
        elif u > SLIDE1:
            P.speech(ctx, bx + 230, by - 250, "NOT AGAIN!", 42)
    else:
        C.rest(ctx, t, act, beat)
