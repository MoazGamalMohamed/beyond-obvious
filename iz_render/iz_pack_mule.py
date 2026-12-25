"""IZ-132 'Stubborn as a mule' - gag: a grey mule sits in the middle of a little wooden bridge; Bruno pulls the rope,
waves a carrot (the mule just yawns), pulls with everything he has, and the rope snaps and launches him into a
haystack. Explain: won't give in (two arrows pushing at a NO block that never moves). Payoff: bedtime, a pillow fort
with a NOT SLEEPY sign."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props3 as R
import iz_pack_props4 as F
import iz_pack_props5 as V

PALETTE = {
    "gag":     dict(top=(0.96, 0.82, 0.52), bot=(0.98, 0.94, 0.80), floor=(0.62, 0.72, 0.48), glow=0.3),
    "hook":    dict(top=(0.98, 0.52, 0.18), bot=(1.00, 0.78, 0.46), floor=(0.74, 0.36, 0.14), glow=1.0),
    "explain": dict(top=(0.97, 0.96, 0.90), bot=(1.00, 1.00, 0.97), floor=(0.74, 0.72, 0.62), glow=0.4),
    "payoff":  dict(top=(0.26, 0.30, 0.56), bot=(0.50, 0.54, 0.80), floor=(0.52, 0.40, 0.46), glow=0.9),
}
WOOD = (0.72, 0.50, 0.30)


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def carrot(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for k in (-0.5, 0.0, 0.5):
        ctx.save(); ctx.rotate(k); ctx.move_to(0, -60); ctx.curve_to(-20, -110, 20, -110, 0, -60); ctx.restore()
        ctx.save(); ctx.rotate(k); ctx.move_to(0, -56); ctx.line_to(0, -120); ctx.set_source_rgb(0.30, 0.66, 0.30)
        ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke(); ctx.restore()
    ctx.move_to(-34, -56); ctx.line_to(34, -56); ctx.line_to(0, 110); ctx.close_path(); D.fill_stroke(ctx, (0.98, 0.56, 0.18), lw=6)
    for k in range(3):
        ctx.move_to(-20 + 6 * k, -20 + 34 * k); ctx.line_to(4 + 4 * k, -14 + 34 * k); ctx.set_source_rgba(*INK, 0.4); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def bridge(ctx, t):
    ctx.rectangle(0, GROUND_Y + 40, W, 260); ctx.set_source_rgb(0.42, 0.70, 0.90); ctx.fill()      # the stream
    for i in range(6):
        x = (i * 211 + t * 60) % W
        ctx.move_to(x, GROUND_Y + 120 + 30 * (i % 3)); ctx.line_to(x + 80, GROUND_Y + 120 + 30 * (i % 3))
        ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(180, GROUND_Y - 10, 880, 50); D.fill_stroke(ctx, WOOD, lw=7)
    for k in range(12):
        ctx.move_to(180 + 73 * k, GROUND_Y - 10); ctx.line_to(180 + 73 * k, GROUND_Y + 40); ctx.set_source_rgba(*INK, 0.4); ctx.set_line_width(4); ctx.stroke()
    for px in (200, 480, 760, 1040):
        ctx.rectangle(px - 10, GROUND_Y - 150, 20, 140); D.fill_stroke(ctx, WOOD, lw=5)
    ctx.rectangle(190, GROUND_Y - 160, 860, 20); D.fill_stroke(ctx, WOOD, lw=5)


def haystack(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-150, 0); ctx.curve_to(-140, -170, 140, -170, 150, 0); ctx.close_path(); D.fill_stroke(ctx, (0.98, 0.84, 0.40), lw=7)
    for k in range(9):
        ctx.move_to(-110 + 28 * k, -20); ctx.line_to(-100 + 26 * k, -90 - 20 * math.sin(k)); ctx.set_source_rgba(0.70, 0.54, 0.16, 0.8); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for hx, hy, s in ((200, 760, 1.6), (700, 720, 2.0)):                    # rolling hills
            ctx.arc(hx, hy + 300 * s, 300 * s, math.pi, 2 * math.pi); ctx.set_source_rgb(0.70, 0.80, 0.56); ctx.fill()
        bridge(ctx, t)
        haystack(ctx, 170, GROUND_Y - 10, 1.0)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: carrot(ctx, x, y + 30, 0.9, rot=0.4 * math.sin(t * 3 + i)), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "WON'T GIVE IN", (0.40, 0.38, 0.60))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 790); ctx.scale(a, a)
            push = 30 * abs(math.sin(t * 5))
            P.arrow(ctx, -420 + push, 0, -200 + push, 0, col=(0.36, 0.62, 0.94), lw=18, head=40)
            P.arrow(ctx, 420 - push, 0, 200 - push, 0, col=(0.92, 0.36, 0.40), lw=18, head=40)
            D.rrect(ctx, -170, -150, 340, 300, 30); D.fill_stroke(ctx, (0.62, 0.60, 0.66), lw=8)
            D.text(ctx, "NO", 0, 50, 150, WHITE, stroke=INK, sw=10)
            ctx.restore()
    else:
        # Dec 25: the night window and the 20 s clock sat under the recap card (only a dark tab peeked out at its edge)
        D.rrect(ctx, 60, GROUND_Y - 260, 360, 120, 30); D.fill_stroke(ctx, (0.70, 0.80, 0.98), lw=7)      # the bed
        for k in range(3):
            R.pillow(ctx, 130 + 110 * k, GROUND_Y - 300 - 30 * (k % 2), 0.8, rot=0.2 * (k - 1))
        # Dec 25: a one-line board either touched the right edge (x 930, payoff push-in) or hid behind Kiki's arm
        # (x 885), so the sign is a narrow two-line board right of Kiki
        ctx.save(); ctx.translate(975, GROUND_Y - 10)
        ctx.rectangle(-8, -250, 16, 250); D.fill_stroke(ctx, (0.74, 0.54, 0.30), lw=5)
        D.rrect(ctx, -76, -262, 152, 136, 14); D.fill_stroke(ctx, WHITE, lw=6)
        D.text(ctx, "NOT", 0, -208, 38, color=INK, sw=0)
        D.text(ctx, "SLEEPY", 0, -152, 34, color=INK, sw=0)
        ctx.restore()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        yawn = max(0.0, math.sin(min(1.0, max(0.0, (u - 0.33) / 0.27)) * math.pi))
        V.mule(ctx, 790, GROUND_Y - 10, 1.05, t=t, yawn=yawn, flip=1)
        nx, ny = 790 - 63 * 1.05, GROUND_Y - 10 - 200 * 1.05                    # the mule's neck
        E.kiki(ctx, t, "happy", "chin", (-0.5, 0), dx=300, dy=-160, scale=0.6)
        snap = u > 0.74
        if not snap:
            strain = 0.0 if 0.33 < u < 0.6 else 1.0
            lean = -30 * strain + 6 * strain * math.sin(t * 20)
            E.bruno(ctx, t, "panic" if strain else "happy", "present", (0.8, 0.0), dx=-90 + lean, dy=0)
            px, py = C.bruno_paw(t, "present", side=1, dx=-90 + lean)
            if strain:
                ctx.move_to(px, py); ctx.line_to(nx, ny)
                ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
                ctx.move_to(px, py); ctx.line_to(nx, ny); ctx.set_source_rgb(0.86, 0.70, 0.44); ctx.set_line_width(6); ctx.stroke()
                R.burst(ctx, 520, 820, "PULL!", 40)
            else:
                ctx.move_to(px, py); ctx.curve_to(px + 80, py + 160, nx - 80, ny + 160, nx, ny)
                ctx.set_source_rgb(0.86, 0.70, 0.44); ctx.set_line_width(8); ctx.stroke()
                carrot(ctx, px + 40, py - 120, 0.9, rot=0.6 * math.sin(t * 6))
                P.speech(ctx, 820, 700, "YAWN...", 36)
        else:
            f = min(1.0, (u - 0.74) / 0.16)
            fx = -90 - 140 * f
            fy = -460 * math.sin(f * math.pi) + 30 * f
            ctx.save(); ctx.translate(E.BRUNO_X + fx, GROUND_Y + fy - 150); ctx.rotate(-math.pi * f); ctx.translate(-(E.BRUNO_X + fx), -(GROUND_Y + fy - 150))
            E.bruno(ctx, t, "panic", "both_up", (-0.5, -0.5), dx=fx, dy=fy)
            ctx.restore()
            ctx.move_to(nx, ny); ctx.curve_to(nx - 40, ny + 60, nx - 80, ny + 80, nx - 110, ny + 140)
            ctx.set_source_rgb(0.86, 0.70, 0.44); ctx.set_line_width(8); ctx.stroke()
            R.burst(ctx, 640, 700, "SNAP!", 46)
            if f >= 0.85:
                haystack(ctx, 170, GROUND_Y + 30, 1.15)                          # Bruno lands head first in the hay
                for i in range(8):                                              # straw bursting out of the haystack
                    a = i * 0.8 + 1.0
                    ctx.move_to(170 + 40 * math.cos(a), GROUND_Y - 150); ctx.line_to(170 + 150 * math.cos(a), GROUND_Y - 150 - 150 * abs(math.sin(a)))
                    ctx.set_source_rgb(0.86, 0.68, 0.20); ctx.set_line_width(6); ctx.stroke()
    else:
        C.rest(ctx, t, act, beat)
