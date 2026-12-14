"""IZ-068 'get the ball rolling' - gag: Bruno pushes a ball as big as a house; it rolls past a mouse, down the
hill and into town, and he can't catch it. Explain: start something new (a row of dominoes tips from one push).
Payoff: the science project gets going."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.56, 0.80, 0.98), bot=(0.84, 0.94, 1.00), floor=(0.46, 0.72, 0.36), glow=0.0),
    "hook":    dict(top=(1.00, 0.70, 0.36), bot=(1.00, 0.88, 0.56), floor=(0.66, 0.50, 0.28), glow=1.0),
    "explain": dict(top=(0.58, 0.50, 0.90), bot=(0.80, 0.76, 0.98), floor=(0.40, 0.56, 0.40), glow=0.4),
    "payoff":  dict(top=(0.98, 0.66, 0.80), bot=(1.00, 0.88, 0.70), floor=(0.52, 0.70, 0.40), glow=0.9),
}
BALL_X, BALL_R = 790, 250


def hill(ctx):
    ctx.move_to(0, 820); ctx.curve_to(300, 760, 620, 980, W, 1060); ctx.line_to(W, GROUND_Y); ctx.line_to(0, GROUND_Y)
    ctx.close_path(); D.fill_stroke(ctx, (0.58, 0.80, 0.44), lw=6)
    for x, y, c in ((760, 1040, (0.96, 0.88, 0.76)), (880, 1064, (0.86, 0.90, 0.98)), (1000, 1080, (0.98, 0.80, 0.70))):
        Q.house(ctx, x, y, 90, 80, wall=c)


def mouse(ctx, x, y, t):
    hop = abs(math.sin(t * 9)) * 14
    ctx.save(); ctx.translate(x, y - hop)
    ctx.save(); ctx.scale(1.3, 0.9); ctx.arc(0, -30, 32, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, (0.76, 0.76, 0.80), lw=5)
    C.disc(ctx, 20, -64, 16, (0.98, 0.76, 0.80), lw=4); C.disc(ctx, 42, -36, 5, INK, lw=0)
    ctx.move_to(-40, -24); ctx.curve_to(-80, -40, -90, 0, -120, -20); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 150, 300, 70, rays=10)
        C.cloud(ctx, 760, 330, 1.1, (1, 1, 1)); C.cloud(ctx, 420, 420, 0.8, (1, 1, 1))
        hill(ctx)
    elif act == "hook":
        for i in range(6):
            b = abs(math.sin((t / beat) * math.pi + i * 0.6))
            Q.striped_ball(ctx, 110 + i * 172, 860 - 220 * b, 70, spin=t * 2 + i)
    elif act == "explain":
        C.sign(ctx, t, "START SOMETHING", (0.44, 0.32, 0.80))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 900); ctx.scale(a, a)
            h0 = E._TL.act_start("explain") or 0.0
            u = max(0.0, t - h0 - 0.8)
            for k in range(8):   # each domino falls a little after the one before it
                ang = min(1.25, max(0.0, (u - 0.22 * k) * 3.0))
                Q.domino(ctx, -250 + 70 * k, 0, ang)
            P.arrow(ctx, -300, -250, -240, -170, col=(0.44, 0.32, 0.80))
            D.text(ctx, "PUSH!", -250, -290, 48, (0.44, 0.32, 0.80), WHITE, sw=0)
            ctx.restore()
    else:
        for k in range(3):   # balls keep rolling along the hill line behind the duo
            x = (t * 220 + k * 380) % (W + 200) - 100
            Q.striped_ball(ctx, x, 1010 + 12 * math.sin(x / 90), 46, spin=t * 5 + k)
        C.stars(ctx, t, beat, n=14, y1=880, seed=5)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        spin = t * 3.0
        sx = 18 * math.sin(t * 6)   # the ball keeps lurching ahead
        Q.speed_lines(ctx, BALL_X - BALL_R - 10 + sx, 1000, n=5, length=150, dirn=-1)
        Q.striped_ball(ctx, BALL_X + sx, GROUND_Y - BALL_R + 10, BALL_R, spin=spin)
        mouse(ctx, 1000, GROUND_Y - 4, t)
        E.bruno(ctx, t, "excited", "both_up", (0.8, -0.3), dx=-60, dy=-14 * abs(math.sin(t * 9)))
        C.burst(ctx, 640, 600, 96, "STOP!", 46)
        E.kiki(ctx, t, "panic", "both_up", (0.8, -0.4), dx=-560, scale=0.66)
    else:
        C.rest(ctx, t, act, beat)
