"""IZ-151 'At a snail's pace' - gag: on a dewy garden trail Bruno wears a big snail shell and antennae and creeps
toward the finish so slowly that Kiki, the referee, dozes off; then a real snail in a helmet zooms past him on a
skateboard, WHEE!, and wins. Bruno: HOW?! Explain: very, very slow (a traffic jam that barely moves, a clock with
lazy hands). Payoff: a queue of cars inching along while a snail overtakes them."""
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
    "gag":     dict(top=(1.00, 0.78, 0.64), bot=(1.00, 0.93, 0.80), floor=(0.46, 0.72, 0.42), glow=0.9),
    "hook":    dict(top=(0.98, 0.60, 0.46), bot=(1.00, 0.84, 0.64), floor=(0.78, 0.42, 0.32), glow=1.0),
    "explain": dict(top=(0.98, 0.97, 0.94), bot=(1.00, 1.00, 1.00), floor=(0.86, 0.84, 0.76), glow=0.4),
    "payoff":  dict(top=(0.54, 0.80, 0.58), bot=(0.82, 0.95, 0.78), floor=(0.36, 0.58, 0.36), glow=0.9),
}
TRAIL = (0.86, 0.72, 0.52)
SHELL_B = (0.98, 0.82, 0.42)                                          # Bruno's costume shell
SHELL_S = (0.80, 0.50, 0.76)                                          # the real snail's shell
BODY_S = (0.70, 0.88, 0.56)
FINISH_X = 640
KIKI_AT = 1000
STUMP_H = 110
ZOOM0, ZOOM1, HOW_U = 0.50, 0.63, 0.74
COVER_U = 0.60                                                        # cold open: the snail zooms past him


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def snail(ctx, x, y, s=1.0, t=0.0, helmet=False, board=False, flip=1):
    """A cute snail facing right (flip=-1 faces left); (x, y) = ground under its middle."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * flip, s)
    if board:
        V.skateboard(ctx, 0, 0, 1.0)
        ctx.translate(0, -46)
    ctx.move_to(-120, 0); ctx.curve_to(-120, -40, 60, -52, 92, -60)       # the foot and the neck
    ctx.curve_to(96, -110, 150, -130, 158, -88); ctx.curve_to(166, -40, 150, 0, 120, 0); ctx.close_path()
    D.fill_stroke(ctx, BODY_S, lw=6)
    for sx in (0, 1):                                                   # eye stalks
        ex, ey = 116 + 34 * sx, -176 + 8 * sx + 4 * math.sin(t * 5 + sx)
        ctx.move_to(122 + 16 * sx, -104); ctx.line_to(ex, ey); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
        ctx.arc(ex, ey, 15, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=5)
        ctx.arc(ex + 4, ey + 1, 7, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(136, -78, 14, 0.15 * math.pi, 0.85 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()   # smile
    V.snail_shell(ctx, -18, -92, 0.62, col=SHELL_S)
    if helmet:
        ctx.arc(136, -112, 40, math.pi, 2 * math.pi); ctx.close_path(); D.fill_stroke(ctx, (0.30, 0.56, 0.96), lw=5)
        ctx.rectangle(92, -116, 88, 10); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def snail_x(u):
    return -240 + 980 * _ease((u - ZOOM0) / (ZOOM1 - ZOOM0))


def bruno_x(u):
    return 290 + 150 * u


def garden(ctx, t):
    C.sun(ctx, t, 880, 380, r=90, col=(1.0, 0.70, 0.46))
    C.cloud(ctx, 260, 430, 0.8, col=(1.0, 0.97, 0.94))
    R.fence(ctx, GROUND_Y - 150, col=(0.94, 0.80, 0.62))
    for k, x in enumerate((90, 520)):
        R.bush(ctx, x, GROUND_Y - 40, 1.0, col=(0.36, 0.64, 0.38))
    for k, x in enumerate((200, 560)):
        C.flower(ctx, x, GROUND_Y - 20, 0.9, col=((0.98, 0.45, 0.55), (1.0, 0.82, 0.30), (0.60, 0.46, 0.96))[k], sway=math.sin(t * 2 + k))
    ctx.rectangle(0, GROUND_Y - 6, W, 150); ctx.set_source_rgb(*TRAIL); ctx.fill()          # the trail
    for x in range(30, W, 120):
        ctx.arc(x + 40 * math.sin(x), GROUND_Y + 60 + 30 * math.cos(x), 9, 0, 2 * math.pi)
        ctx.set_source_rgba(0.62, 0.48, 0.32, 0.6); ctx.fill()
    for x, s in ((150, 0.9), (520, 0.7)):                               # mushrooms
        ctx.rectangle(x - 16 * s, GROUND_Y - 80 * s, 32 * s, 80 * s); D.fill_stroke(ctx, (1.0, 0.96, 0.88), lw=5)
        ctx.arc(x, GROUND_Y - 80 * s, 62 * s, math.pi, 2 * math.pi); ctx.close_path(); D.fill_stroke(ctx, (0.92, 0.28, 0.30), lw=5)
        for dx in (-30, 6, 34):
            ctx.arc(x + dx * s, GROUND_Y - (104 - abs(dx) * 0.5) * s, 9 * s, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    for k in range(9):                                                  # dew drops on the grass
        a = 0.55 + 0.45 * math.sin(t * 3 + k)
        C.drop(ctx, 60 + 120 * k, GROUND_Y - 30 - 18 * (k % 2), 0.45, col=(0.80, 0.94, 1.0), a=a)
    ctx.rectangle(FINISH_X - 6, GROUND_Y - 330, 12, 330); D.fill_stroke(ctx, (0.96, 0.96, 0.98), lw=4)   # FINISH post
    D.rrect(ctx, FINISH_X - 90, GROUND_Y - 360, 180, 64, 10); D.fill_stroke(ctx, WHITE, lw=5)
    D.text(ctx, "FINISH", FINISH_X, GROUND_Y - 330, 36, color=INK, sw=0)
    ctx.move_to(KIKI_AT - 80, GROUND_Y); ctx.line_to(KIKI_AT - 70, GROUND_Y - STUMP_H)    # the referee's tree stump
    ctx.line_to(KIKI_AT + 70, GROUND_Y - STUMP_H); ctx.line_to(KIKI_AT + 80, GROUND_Y); ctx.close_path(); D.fill_stroke(ctx, (0.62, 0.42, 0.28), lw=6)
    ctx.save(); ctx.translate(KIKI_AT, GROUND_Y - STUMP_H); ctx.scale(1.0, 0.25)
    ctx.arc(0, 0, 70, 0, 2 * math.pi); D.fill_stroke(ctx, (0.90, 0.74, 0.52), lw=6); ctx.restore()
    for j in range(5):                                                  # checkered finish line on the trail
        for i in range(2):
            ctx.rectangle(FINISH_X - 24 + 24 * i, GROUND_Y - 6 + 30 * j, 24, 30)
            ctx.set_source_rgb(*((INK, WHITE)[(i + j) % 2])); ctx.fill()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        garden(ctx, t)
        u = _u(t)
        bx = bruno_x(u)
        ctx.move_to(60, GROUND_Y + 10); ctx.line_to(bx, GROUND_Y + 10)  # his slime trail
        ctx.set_source_rgba(0.86, 0.96, 1.0, 0.8); ctx.set_line_width(16); ctx.set_line_cap(1); ctx.stroke()
        V.snail_shell(ctx, bx - 100, GROUND_Y - 250, 0.95, col=SHELL_B)  # the costume shell on his back
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: snail(ctx, x - 20 + 30 * math.sin(t * 2 * math.pi / beat + i), y + 60, 0.62, t), amp=120)
    elif act == "explain":
        C.sign(ctx, t, "VERY, VERY SLOW", (0.40, 0.66, 0.42))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 680); ctx.scale(a, a)           # a clock with lazy hands
            ctx.arc(0, 0, 130, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=9)
            for k in range(12):
                ang = k * math.pi / 6
                ctx.move_to(108 * math.cos(ang), 108 * math.sin(ang)); ctx.line_to(122 * math.cos(ang), 122 * math.sin(ang))
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            for L, ang in ((70, 1.9 + 0.04 * t), (100, 1.3 + 0.10 * t)):  # both hands droop and crawl
                ctx.move_to(0, 0); ctx.curve_to(0.5 * L * math.cos(ang - 0.4), 0.5 * L * math.sin(ang - 0.4) + 20,
                                                L * math.cos(ang), L * math.sin(ang), L * math.cos(ang), L * math.sin(ang) + 18)
                ctx.set_source_rgb(0.90, 0.30, 0.30); ctx.set_line_width(10); ctx.stroke()
            ctx.arc(0, 0, 12, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
            ctx.restore()
            ctx.save(); ctx.translate(540, 0); ctx.scale(a, 1); ctx.translate(-540, 0)    # the jam that barely moves
            ctx.rectangle(110, 900, 860, 120); ctx.set_source_rgb(0.40, 0.40, 0.46); ctx.fill()
            for k in range(6):
                ctx.rectangle(130 + 150 * k, 956, 70, 10); ctx.set_source_rgb(1, 1, 1); ctx.fill()
            cols = ((0.92, 0.32, 0.34), (0.30, 0.56, 0.96), (0.98, 0.78, 0.26), (0.40, 0.76, 0.46), (0.70, 0.46, 0.90))
            for k in range(5):
                car(ctx, 200 + 170 * k + 6 * math.sin(t * 0.8) + 3 * t, 960, 0.8, cols[k])
            ctx.restore()
    else:
        h0 = E._TL.act_start("payoff") or t
        ctx.rectangle(810, 1190, 270, 110); ctx.set_source_rgb(0.40, 0.40, 0.46); ctx.fill()   # a road on the right
        for k in range(3):
            ctx.rectangle(820 + 100 * k, 1242, 50, 8); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        for k in range(2):
            car(ctx, 905 + 112 * k + 2 * (t - h0), 1236, 0.66, ((0.92, 0.32, 0.34), (0.30, 0.56, 0.96))[k])
        snail(ctx, 840 + 18 * (t - h0), 1352, 0.5, t)                   # ...and a snail overtakes them


def car(ctx, x, y, s, col):
    """Side view car, (x, y) = middle of the wheels."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -80, -60, 160, 50, 16); D.fill_stroke(ctx, col, lw=5)
    D.rrect(ctx, -46, -98, 92, 44, 14); D.fill_stroke(ctx, col, lw=5)
    D.rrect(ctx, -36, -90, 32, 28, 6); D.fill_stroke(ctx, (0.80, 0.92, 1.0), lw=3)
    D.rrect(ctx, 4, -90, 32, 28, 6); D.fill_stroke(ctx, (0.80, 0.92, 1.0), lw=3)
    for wx in (-48, 48):
        ctx.arc(wx, -8, 20, 0, 2 * math.pi); D.fill_stroke(ctx, (0.20, 0.20, 0.24), lw=4)
    ctx.restore()


def checkered_flag(ctx, x, y, t):
    """Pole bottom at (x, y)."""
    ctx.rectangle(x - 5, y - 260, 10, 260); D.fill_stroke(ctx, (0.90, 0.90, 0.92), lw=3)
    for i in range(4):
        for j in range(3):
            wob = 8 * math.sin(t * 8 + i)
            ctx.rectangle(x + 6 + 26 * i, y - 258 + 24 * j + wob, 26, 24)
            ctx.set_source_rgb(*((INK, WHITE)[(i + j) % 2])); ctx.fill()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        done = u > ZOOM1
        E.kiki(ctx, t, "excited" if done else "wise", "both_up" if done else "rest", (-0.8, 0.0),
               dx=KIKI_AT - E.KIKI_X, dy=-STUMP_H, scale=0.62)
        checkered_flag(ctx, KIKI_AT - 70, GROUND_Y - STUMP_H - 40 - (60 * abs(math.sin(t * 6)) if done else 0), t)
        if 0.28 < u < ZOOM0:                                            # the referee dozes off waiting
            for k in range(3):
                ph = (t * 0.6 + k / 3) % 1.0
                D.text(ctx, "Z", KIKI_AT + 30 + 40 * ph, GROUND_Y - STUMP_H - 300 - 160 * ph, 40 + 20 * k, color=(0.40, 0.46, 0.80), sw=0, alpha=1 - ph)
        bx = bruno_x(u)
        gust = _ease((u - ZOOM0 - 0.03) / 0.03) * (1 - _ease((u - ZOOM1) / 0.06))
        mood = "shock" if u > HOW_U else ("panic" if gust > 0.2 else "happy")
        E.bruno(ctx, t, mood, "both_up" if u > HOW_U else "rest", (0.8, 0.0) if u > ZOOM0 else (0.4, 0.3),
                dx=bx - E.BRUNO_X, dy=4 * math.sin(t * 3), scale=0.92)
        hx, hy = bx, GROUND_Y - 318 * 0.92                                   # antennae on a headband
        for sx in (-1, 1):
            bend = 60 * gust
            tx, ty = hx + sx * 64 + bend, hy - 110 + 20 * gust
            ctx.move_to(hx + sx * 26, hy + 14); ctx.curve_to(hx + sx * 40, hy - 50, tx - sx * 10, ty + 30, tx, ty)
            ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
            ctx.arc(tx, ty, 17, 0, 2 * math.pi); D.fill_stroke(ctx, SHELL_B, lw=5)
        if 0.26 < u < ZOOM0 - 0.02:
            P.speech(ctx, bx + 150, GROUND_Y - 520, "ALMOST THERE...", 34)
        sx = snail_x(u)
        if sx > -190:
            moving = u < ZOOM1
            if moving:
                Q.speed_lines(ctx, sx - 170, GROUND_Y + 10, n=5, length=280, gap=32, a=0.7, dirn=-1)
            snail(ctx, sx, GROUND_Y + 130, 1.2, t, helmet=True, board=True)
            if ZOOM0 + 0.03 < u < ZOOM1 + 0.05:
                C.burst(ctx, sx + 150, GROUND_Y - 230, 80, "WHEE!", size=36, fill=(0.80, 0.94, 1.0))
        if done:
            F.confetti(ctx, t, x0=620, x1=1080, y0=560, y1=1240, n=16, speed=0.5)
        if u > HOW_U:
            P.speech(ctx, bx + 150, GROUND_Y - 520, "HOW?!", 66)
    elif act == "payoff":
        C.rest(ctx, t, act, beat)
    else:
        C.rest(ctx, t, act, beat)
