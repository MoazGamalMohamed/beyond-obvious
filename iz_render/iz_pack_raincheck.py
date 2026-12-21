"""IZ-146 'Take a rain check' - gag: on a rainy town street Bruno, in a yellow rain hat and boots, takes a clipboard
and literally checks the rain: every giant raindrop gets a green tick (big drop, check; little drop, check) until he
is soaked from his ears to his neck and the ink runs down the soggy page. Kiki waits under an umbrella with a ball.
Explain: not now, another day (a calendar with today crossed out and a later day circled). Payoff: a sunny day,
the two of them flying a kite together."""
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
    "gag":     dict(top=(0.36, 0.42, 0.54), bot=(0.62, 0.68, 0.78), floor=(0.30, 0.32, 0.38), glow=0.6),
    "hook":    dict(top=(0.30, 0.52, 0.80), bot=(0.64, 0.80, 0.96), floor=(0.18, 0.32, 0.56), glow=1.0),
    "explain": dict(top=(0.97, 0.98, 1.00), bot=(1.00, 1.00, 1.00), floor=(0.78, 0.82, 0.88), glow=0.4),
    "payoff":  dict(top=(0.48, 0.80, 0.98), bot=(0.86, 0.96, 1.00), floor=(0.44, 0.74, 0.34), glow=0.9),
}
YEL = (1.0, 0.82, 0.16)
GREEN = (0.20, 0.66, 0.32)
DROP = (0.56, 0.80, 1.0)
CHECKS = ((0.28, 580, 900, 1.6), (0.36, 760, 820, 1.3), (0.44, 660, 700, 1.1), (0.52, 600, 760, 3.0), (0.64, 770, 980, 0.9))
SOAK_U = 0.76
COVER_U = 0.56                                                        # cold open: the BIG drop gets its tick


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def tick(ctx, x, y, s=1.0, a=1.0):
    ctx.move_to(x - 30 * s, y); ctx.line_to(x - 8 * s, y + 24 * s); ctx.line_to(x + 34 * s, y - 28 * s)
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(18 * s); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke_preserve()
    ctx.set_source_rgba(*GREEN, a); ctx.set_line_width(10 * s); ctx.stroke()


def street(ctx, t):
    for i, (x, w, h, col) in enumerate(((60, 220, 640, (0.46, 0.50, 0.62)), (300, 200, 520, (0.52, 0.48, 0.58)),
                                        (520, 240, 700, (0.44, 0.52, 0.60)), (780, 260, 580, (0.50, 0.50, 0.60)))):
        ctx.rectangle(x, GROUND_Y - 120 - h, w, h); D.fill_stroke(ctx, col, lw=5)
        for r in range(int(h / 130)):
            for c in range(2):
                lit = (i + r + c) % 3 == 0
                ctx.rectangle(x + 30 + c * (w / 2), GROUND_Y - 120 - h + 40 + r * 130, w / 2 - 60, 70)
                ctx.set_source_rgba(*((1.0, 0.86, 0.40, 0.9) if lit else (0.24, 0.28, 0.38, 0.9)))
                ctx.fill()
    ctx.rectangle(0, GROUND_Y - 120, W, 30); D.fill_stroke(ctx, (0.56, 0.58, 0.64), lw=4)       # kerb
    for k, (px, pw) in enumerate(((240, 220), (760, 260))):                                      # puddles
        ctx.save(); ctx.translate(px, GROUND_Y + 60 + 40 * k); ctx.scale(1.0, 0.22)
        ctx.arc(0, 0, pw / 2, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(0.60, 0.74, 0.92, 0.7); ctx.fill()
        ph = (t * 0.9 + k * 0.5) % 1.0
        ctx.save(); ctx.translate(px, GROUND_Y + 60 + 40 * k); ctx.scale(1.0, 0.22)
        ctx.arc(0, 0, pw / 2 * ph, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - ph)); ctx.set_line_width(3); ctx.stroke()


def rain_hat(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-130, 10); ctx.curve_to(-120, -30, 120, -30, 130, 10); ctx.curve_to(80, 0, -80, 0, -130, 10)
    ctx.close_path(); D.fill_stroke(ctx, YEL, lw=6)
    ctx.move_to(-80, -6); ctx.curve_to(-70, -110, 70, -110, 80, -6); ctx.close_path(); D.fill_stroke(ctx, YEL, lw=6)
    ctx.restore()


def kite(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(0, -90); ctx.line_to(60, 0); ctx.line_to(0, 110); ctx.line_to(-60, 0); ctx.close_path()
    D.fill_stroke(ctx, YEL, lw=6)
    ctx.move_to(0, -90); ctx.line_to(0, 110); ctx.move_to(-60, 0); ctx.line_to(60, 0)
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(0, 110)
    for k in range(1, 7):
        ctx.line_to(14 * math.sin(k * 1.4), 110 + 32 * k)
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    for k in range(1, 4):
        ctx.save(); ctx.translate(14 * math.sin(k * 2 * 1.4), 110 + 64 * k); ctx.rotate(0.8)
        ctx.rectangle(-10, -6, 20, 12); D.fill_stroke(ctx, (0.95, 0.36, 0.46), lw=3); ctx.restore()
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        u = _u(t)
        street(ctx, t)
        P.lamppost(ctx, 470, GROUND_Y - 110, top=560)
        R.rain(ctx, t, 0, 1080, 140, GROUND_Y + 40, n=46, speed=1.8, a=0.55, lw=5)
    elif act == "hook":
        def checked_drop(x, y, i):
            C.drop(ctx, x, y + 20, 2.6, col=DROP)
            tick(ctx, x, y + 30, 0.8)
        F.bounce_row(ctx, t, beat, checked_drop, amp=150)
    elif act == "explain":
        C.sign(ctx, t, "NOT NOW, ANOTHER DAY", (0.30, 0.52, 0.80))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            sp = next(((ac, t0, t1) for ac, t0, t1 in E._TL.spans if ac == "explain"), None)
            mid = h0 + (0.5 * (sp[2] - sp[1]) if sp else 3.0)
            ctx.save(); ctx.translate(540, 790); ctx.scale(a, a)
            D.rrect(ctx, -380, -230, 760, 460, 24); D.fill_stroke(ctx, WHITE, lw=7)
            D.rrect(ctx, -380, -230, 760, 90, 24); D.fill_stroke(ctx, (0.30, 0.52, 0.80), lw=7)
            for k in range(14):
                cx = -324 + 108 * (k % 7)
                cy = -60 + 150 * (k // 7)
                D.text(ctx, str(k + 1), cx, cy, 52, color=INK, sw=0)
                if k == 2:                                               # today: crossed out (rainy)
                    P.cross(ctx, cx, cy, 0.9)
                if k == 9 and t > mid:                                   # another day: circled
                    ctx.arc(cx, cy, 52, 0, 2 * math.pi * min(1.0, (t - mid) / 0.6))
                    ctx.set_source_rgb(*GREEN); ctx.set_line_width(10); ctx.stroke()
            ctx.restore()
            C.drop(ctx, 480, 700, 0.9, col=DROP)
            if t > mid:
                C.sun(ctx, t, 484, 846, 24)
    else:
        C.sun(ctx, t, 160, 900, 70)
        kx = 860 + 40 * math.sin(t * 1.3)
        ky = 900 + 30 * math.sin(t * 1.9)
        hx, hy = C.kiki_at(t, -110, -170, s=1.02)
        ctx.move_to(hx, hy); ctx.curve_to(hx + 60, hy - 100, kx - 120, ky + 160, kx, ky + 100)
        ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        kite(ctx, kx, ky, 0.9, rot=0.25 * math.sin(t * 1.5))


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        # Kiki waits under an umbrella, ball in her wing
        E.kiki(ctx, t, "sad" if u > 0.2 else "happy", "present", (-0.6, 0.0), dx=900 - E.KIKI_X, dy=0, scale=0.80)
        P.umbrella(ctx, 975, GROUND_Y - 340, 1.0, col=(0.95, 0.36, 0.46))
        Q.striped_ball(ctx, 820, GROUND_Y - 130, 36)
        # the drops he checks, each gets a tick
        for (uc, x, y, s) in CHECKS:
            if u > uc - 0.06:
                k = _ease((u - (uc - 0.06)) / 0.06)
                yy = y - 200 * (1 - k)
                C.drop(ctx, x, yy, s * 1.6, col=DROP, a=0.95)
                if u > uc:
                    tick(ctx, x + 6, yy + 18 * s, 0.9 * s / 1.6 + 0.3)
                    if u < uc + 0.06:
                        C.burst(ctx, x + 150 * min(1.6, s) / 1.6 + 60, yy - 120, 70 + 10 * min(s, 2), "CHECK!", size=28 + 4 * min(s, 2))
        bx = 250 + 90 * _ease(u / 0.2)
        soak = _ease((u - SOAK_U) / 0.10)
        mood = "excited" if u < SOAK_U else "sad"
        E.bruno(ctx, t, mood, "point" if u < SOAK_U else "rest", (0.8, -0.6) if u < SOAK_U else (0.0, 0.3),
                dx=bx - E.BRUNO_X, dy=0, scale=0.96)
        hx, hy = C.bruno_at(t, 0, -318, dx=bx - E.BRUNO_X, s=0.96)
        rain_hat(ctx, hx, hy + 30 + 30 * soak, 0.85)                       # it sags down when he's soaked
        for sx in (-1, 1):                                                  # yellow boots
            D.rrect(ctx, bx + sx * 52 - 40, GROUND_Y - 60, 80, 66, 14); D.fill_stroke(ctx, YEL, lw=5)
        px, py = C.bruno_paw(t, "point" if u < SOAK_U else "rest", side=-1, dx=bx - E.BRUNO_X, s=0.96)
        V.clipboard(ctx, px + 10, py - 20, 0.8, rot=-0.15, ticks=min(4, sum(1 for c in CHECKS if u > c[0])), wet=soak)
        if soak > 0.05:                                                     # dripping from his ears to his neck
            for i in range(8):
                ph = (t * 1.6 + i / 8) % 1.0
                C.drop(ctx, bx - 110 + 30 * i, hy + 150 + 160 * ph, 0.6, col=DROP, a=soak * (1 - ph))
            if int(t * 2) % 2 == 0:
                C.burst(ctx, bx, hy - 150, 70, "DRIP!", size=28)
    else:
        C.rest(ctx, t, act, beat)
