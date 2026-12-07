"""IZ-032 'the ball is in your court' - gag: a giant tennis ball rolls onto Bruno's side; he stares, unsure."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.70, 0.86, 1.00), bot=(0.82, 0.92, 1.00), floor=(0.28, 0.58, 0.46), glow=0.0),
    "hook":    dict(top=(0.66, 0.84, 1.00), bot=(0.80, 0.92, 1.00), floor=(0.26, 0.56, 0.44), glow=1.0),
    "explain": dict(top=(0.96, 0.94, 0.86), bot=(0.90, 0.88, 0.76), floor=(0.32, 0.56, 0.44), glow=0.4),
    "payoff":  dict(top=(1.00, 0.94, 0.80), bot=(0.98, 0.86, 0.66), floor=(0.28, 0.58, 0.46), glow=0.9),
}
BALL = (0.86, 0.94, 0.30)


def ball(ctx, x, y, r, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    C.disc(ctx, 0, 0, r, BALL, lw=7)
    ctx.arc(-r * 1.25, 0, r * 0.85, -0.85, 0.85); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(r * 0.09); ctx.stroke()
    ctx.arc(r * 1.25, 0, r * 0.85, math.pi - 0.85, math.pi + 0.85); ctx.stroke()
    ctx.restore()


def _net(ctx):
    ctx.rectangle(40, 860, W - 80, 130); ctx.set_source_rgba(1, 1, 1, 0.20); ctx.fill()
    for x in range(40, W - 40, 30):
        ctx.move_to(x, 860); ctx.line_to(x, 990)
    for y in range(860, 1000, 30):
        ctx.move_to(40, y); ctx.line_to(W - 40, y)
    ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(2); ctx.stroke()
    D.rrect(ctx, 30, 846, W - 60, 22, 6); D.fill_stroke(ctx, WHITE, lw=5)
    for x in (30, W - 50):
        D.rrect(ctx, x, 846, 20, 160, 6); D.fill_stroke(ctx, (0.86, 0.88, 0.92), lw=5)


def racket(ctx, x, y, ang=0.4, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    D.rrect(ctx, -10, 0, 20, 120, 8); D.fill_stroke(ctx, (0.30, 0.30, 0.36), lw=4)
    ctx.save(); ctx.translate(0, -70); ctx.scale(0.8, 1.0); ctx.arc(0, 0, 70, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill_preserve(); ctx.set_source_rgb(0.92, 0.36, 0.36); ctx.set_line_width(12); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "explain":
        C.sign(ctx, t, "YOUR TURN TO DECIDE", (0.30, 0.56, 0.44), w=700)
        if C.pop(t) > 0.05:
            ball(ctx, W / 2, 820, 110 * C.pop(t), t)
        return
    _net(ctx)
    if act == "hook":
        ph = (t / beat) % 1.0
        ball(ctx, W / 2, 760 - 300 * math.sin(ph * math.pi), 90, t * 3)
    elif act == "payoff":
        ball(ctx, 300 + 500 * ((t * 0.5) % 1.0), 700 - 200 * math.sin(((t * 0.5) % 1.0) * math.pi), 50, t * 4)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        roll = min(1.0, ((t % 6.0) / 1.2))
        bx = 1200 - 420 * (1 - (1 - roll) ** 3)
        E.bruno(ctx, t, "shock", "chin", (0.9, 0.4), dx=-60)
        ball(ctx, bx - 160, GROUND_Y - 140, 140, -bx / 140)
        D.text(ctx, "MY TURN?", BRUNO_X - 60, 790, 52, WHITE, INK, sw=6)
        E.kiki(ctx, t, "excited", "point", (-0.6, 0.2), dx=250, scale=0.8)
    elif act == "payoff":
        E.bruno(ctx, t, "excited", "up", (0.4, -0.6))
        x, y = C.bruno_paw(t, "up", 1)
        racket(ctx, x, y + 40, 0.35)
        E.kiki(ctx, t, "happy", "both_up", (-0.3, 0))
    else:
        C.rest(ctx, t, act, beat)
