"""IZ-111 'sit on the fence' - gag: at a game Bruno can't pick the red team or the blue team, so he sits on the
fence between them, wobbling, with a flag of each colour. Explain: not choosing a side (a crossroads with
PICK ONE). Payoff: pizza or tacos, one gets the tick."""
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

PALETTE = {
    "gag":     dict(top=(0.56, 0.80, 0.98), bot=(0.84, 0.94, 1.00), floor=(0.46, 0.74, 0.40), glow=0.0),
    "hook":    dict(top=(0.84, 0.40, 0.30), bot=(0.98, 0.66, 0.50), floor=(0.56, 0.30, 0.22), glow=1.0),
    "explain": dict(top=(0.88, 0.94, 0.86), bot=(0.96, 0.99, 0.95), floor=(0.60, 0.70, 0.56), glow=0.4),
    "payoff":  dict(top=(0.98, 0.84, 0.56), bot=(1.00, 0.94, 0.80), floor=(0.56, 0.70, 0.44), glow=0.9),
}
RED, BLUE = (0.92, 0.30, 0.32), (0.30, 0.52, 0.94)


def taco(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k, c in enumerate(((0.40, 0.76, 0.40), (0.92, 0.30, 0.30), (1.0, 0.84, 0.36))):
        ctx.arc(-50 + 50 * k, -50, 26, 0, 2 * math.pi); ctx.set_source_rgb(*c); ctx.fill()
    ctx.arc(0, 0, 90, math.pi, 2 * math.pi); ctx.close_path(); D.fill_stroke(ctx, (0.98, 0.80, 0.40), lw=6)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        ctx.rectangle(0, 0, W / 2, GROUND_Y); ctx.set_source_rgba(*RED, 0.12); ctx.fill()
        ctx.rectangle(W / 2, 0, W / 2, GROUND_Y); ctx.set_source_rgba(*BLUE, 0.12); ctx.fill()
        for k in range(3):
            F.fan(ctx, 70 + 110 * k, GROUND_Y - 10, 0.9, RED, t, k)
            F.fan(ctx, 790 + 110 * k, GROUND_Y - 10, 0.9, BLUE, t, k + 3)
        for x in range(450, 640, 60):          # the fence in the middle
            ctx.move_to(x, GROUND_Y); ctx.line_to(x, GROUND_Y - 330); ctx.line_to(x + 22, GROUND_Y - 360); ctx.line_to(x + 44, GROUND_Y - 330)
            ctx.line_to(x + 44, GROUND_Y); ctx.close_path(); D.fill_stroke(ctx, (0.84, 0.66, 0.44), lw=5)
        for yy in (GROUND_Y - 290, GROUND_Y - 120):
            ctx.rectangle(430, yy, 240, 28); D.fill_stroke(ctx, (0.84, 0.66, 0.44), lw=5)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: F.pennant(ctx, x - 40, y + 80, 1.0, RED if i % 2 else BLUE, math.sin(t * 6 + i)))
    elif act == "explain":
        C.sign(ctx, t, "WON'T PICK A SIDE", (0.40, 0.62, 0.36))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            P.arrow(ctx, -40, 0, -300, 0, col=RED, lw=18, head=40)
            P.arrow(ctx, 40, 0, 300, 0, col=BLUE, lw=18, head=40)
            ctx.arc(0, 0, 60, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.84, 0.70), lw=6)
            R.qmark(ctx, 0, -80, 80, col=(0.40, 0.62, 0.36))
            D.label(ctx, "PICK ONE!", 0, 150, 52, WHITE, (0.40, 0.62, 0.36))
            ctx.restore()
    else:
        Q.plate(ctx, 120, GROUND_Y - 20, 200)
        R.pizza_slice(ctx, 120, GROUND_Y - 80, 0.9, 3.14)
        taco(ctx, 960, GROUND_Y - 30, 0.9)
        Q.plate(ctx, 960, GROUND_Y - 20, 200)
        P.tick(ctx, 960, 1060, 1.0)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        wob = 0.18 * math.sin(t * 3.2)

        def b():
            E.bruno(ctx, t, "panic", "both_up", (0.0, -0.2), dx=152, dy=-300, scale=0.9)
            px, py = C.bruno_paw(t, "both_up", side=-1, dx=152, dy=-300, s=0.9)
            F.pennant(ctx, px, py + 40, 0.9, RED, math.sin(t * 6))
            qx, qy = C.bruno_paw(t, "both_up", side=1, dx=152, dy=-300, s=0.9)
            F.pennant(ctx, qx, qy + 40, 0.9, BLUE, math.sin(t * 6 + 1))
        C.tilted(ctx, wob, 550, GROUND_Y - 290, b)
        E.kiki(ctx, t, "shock", "both_up", (-0.6, -0.6), dx=150, dy=60, scale=0.7)
        R.burst(ctx, 300, 640, "WOBBLE!", 36)
    else:
        C.rest(ctx, t, act, beat)
