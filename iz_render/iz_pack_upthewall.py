"""IZ-126 'drive someone up the wall' - gag: Bruno drives a little open car round the room, up the wall and
across the ceiling, while Kiki rides upside down in the back. Explain: it means you bug me a lot, like humming
the same song nonstop (notes looping round a grumpy face). Payoff: the noisy drum and a car on the wall."""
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
import idiomzoo as IZ

PALETTE = {
    "gag":     dict(top=(0.94, 0.86, 0.72), bot=(0.99, 0.95, 0.86), floor=(0.62, 0.46, 0.34), glow=0.0),
    "hook":    dict(top=(0.30, 0.52, 0.86), bot=(0.58, 0.76, 0.98), floor=(0.24, 0.38, 0.66), glow=1.0),
    "explain": dict(top=(0.96, 0.90, 0.88), bot=(1.00, 0.97, 0.96), floor=(0.72, 0.62, 0.60), glow=0.4),
    "payoff":  dict(top=(0.86, 0.48, 0.40), bot=(0.98, 0.72, 0.62), floor=(0.56, 0.34, 0.30), glow=0.9),
}
X0, X1, Y0, Y1, RAD = 90, 990, 420, GROUND_Y, 220       # the loop the car drives: floor, wall, ceiling, wall
LAP = 6.0                                               # s per lap


def _path(p):
    """Point on the rounded-rectangle loop and the car's heading; p in [0, 1)."""
    L1, L2, A = X1 - X0 - 2 * RAD, Y1 - Y0 - 2 * RAD, math.pi * RAD / 2
    segs = [("line", (X0 + RAD, Y1), (1, 0), L1, 0.0), ("arc", (X1 - RAD, Y1 - RAD), math.pi / 2, A, None),
            ("line", (X1, Y1 - RAD), (0, -1), L2, -math.pi / 2), ("arc", (X1 - RAD, Y0 + RAD), 0.0, A, None),
            ("line", (X1 - RAD, Y0), (-1, 0), L1, -math.pi), ("arc", (X0 + RAD, Y0 + RAD), -math.pi / 2, A, None),
            ("line", (X0, Y0 + RAD), (0, 1), L2, -1.5 * math.pi), ("arc", (X0 + RAD, Y1 - RAD), -math.pi, A, None)]
    d = (p % 1.0) * sum(s[3] for s in segs)
    for kind, a, b, L, h in segs:
        if d <= L:
            if kind == "line":
                return a[0] + b[0] * d, a[1] + b[1] * d, h
            phi = b - d / RAD                                 # clockwise on screen
            return a[0] + RAD * math.cos(phi), a[1] + RAD * math.sin(phi), phi - math.pi / 2
        d -= L
    return X0 + RAD, Y1, 0.0


P0 = (X1 - X0 - 2 * RAD + math.pi * RAD / 2 + (Y1 - Y0 - 2 * RAD) / 2) / (2 * (X1 - X0 - 2 * RAD) + 2 * (Y1 - Y0 - 2 * RAD) + 2 * math.pi * RAD)


def open_car(ctx, t, s=1.0, col=(0.92, 0.30, 0.32)):
    """Convertible with Bruno driving and Kiki in the back; draw in the car's own frame, (0, 0) = road contact."""
    ctx.save(); ctx.scale(s, s)
    IZ.parrot(ctx, -90, -95, 0.5, t, E.mouth("kiki", t), "panic", (0.6, 0.0), "both_up", flip=False)
    IZ.dog(ctx, 60, -92, 0.52, t, E.mouth("bruno", t), "excited", (0.8, 0.0), "rest")
    ctx.move_to(100, -120); ctx.line_to(130, -175); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(100, -120); ctx.line_to(130, -175); ctx.set_source_rgba(0.80, 0.92, 1.0, 1.0); ctx.set_line_width(5); ctx.stroke()
    D.rrect(ctx, -175, -125, 350, 95, 34); D.fill_stroke(ctx, col, lw=7)
    for wx in (-105, 105):
        C.disc(ctx, wx, -30, 38, (0.22, 0.22, 0.26), lw=6); C.disc(ctx, wx, -30, 15, (0.80, 0.80, 0.84), lw=4)
        ctx.move_to(wx, -30); ctx.line_to(wx + 15 * math.cos(t * 14), -30 + 15 * math.sin(t * 14))
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    C.disc(ctx, 165, -92, 12, (1.0, 0.92, 0.50), lw=4)
    ctx.restore()


def car_at(ctx, t, p, s=1.0):
    x, y, h = _path(p)
    ctx.save(); ctx.translate(x, y); ctx.rotate(h)
    open_car(ctx, t, s)
    ctx.restore()
    return x, y, h


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act == "gag")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        F.brick_wall(ctx, X1, 140, W, GROUND_Y)
        F.brick_wall(ctx, 0, 140, X0, GROUND_Y)
        ctx.rectangle(0, 140, W, Y0 - 140); ctx.set_source_rgb(0.98, 0.98, 0.96); ctx.fill()        # ceiling
        ctx.move_to(0, Y0); ctx.line_to(W, Y0); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        for x in (X0, X1):
            ctx.move_to(x, Y0); ctx.line_to(x, GROUND_Y); ctx.stroke()
        C.wall_window(ctx, 250, 600, 220, 200)
        ctx.move_to(720, Y0); ctx.line_to(720, 560); ctx.set_line_width(4); ctx.stroke()          # ceiling lamp
        ctx.arc(720, 590, 36, math.pi, 2 * math.pi); ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.86, 0.40), lw=5)
    elif act == "hook":
        def fn(x, y, i):
            ctx.save(); ctx.translate(x, y + 60); ctx.rotate(-math.pi / 2 * abs(math.sin((t / beat) * math.pi / 2 + i)))
            Q.car(ctx, 0, 0, 0.42, t=t, col=((0.92, 0.30, 0.32), (0.30, 0.62, 0.96))[i % 2]); ctx.restore()
        F.bounce_row(ctx, t, beat, fn, amp=120)
    elif act == "explain":
        C.sign(ctx, t, "BUGS YOU A LOT", (0.86, 0.36, 0.30))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 770); ctx.scale(a, a)
            ctx.arc(0, 0, 210, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(8); ctx.set_dash([18, 16]); ctx.stroke()
            ctx.set_dash([])
            ctx.arc(0, 0, 110, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.84, 0.70), lw=7)
            for sg in (-1, 1):                                                   # a grumpy face
                ctx.arc(sg * 38, -10, 12, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
                ctx.move_to(sg * 62, -48); ctx.line_to(sg * 20, -32); ctx.set_line_width(8); ctx.stroke()
            ctx.arc(0, 60, 30, 1.15 * math.pi, 1.85 * math.pi); ctx.set_line_width(7); ctx.stroke()
            R.puff(ctx, -120, -120, 30); R.puff(ctx, 120, -126, 26)
            for k in range(4):                                                   # the song that never stops
                ang = t * 1.6 + k * math.pi / 2
                P.note(ctx, 210 * math.cos(ang), 210 * math.sin(ang) + 30, 0.8, col=(0.86, 0.30, 0.30))
            D.label(ctx, "NONSTOP", 0, 190, 36, WHITE, INK)
            ctx.restore()
    else:
        P.drum(ctx, 140, 1250, 0.8, t=t, hit=abs(math.sin(t * 6)))
        ctx.save(); ctx.translate(1030, 1120); ctx.rotate(-math.pi / 2); Q.car(ctx, 0, 0, 0.32, t=t, col=(0.92, 0.30, 0.32)); ctx.restore()
        for k in range(3):
            ph = (t * 0.6 + k / 3) % 1.0
            P.note(ctx, 240 + 60 * k, 1100 - 180 * ph, 0.7, col=WHITE, a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        g0 = E._TL.act_start("gag") or 0.0
        p = (t - g0 - 1.0) / LAP + P0                 # cover frame (gag + 1 s): halfway up the right wall
        x, y, h = car_at(ctx, t, p, 1.15)
        R.burst(ctx, 430, 1080, "BEEP BEEP!", 36)
    else:
        C.rest(ctx, t, act, beat)
