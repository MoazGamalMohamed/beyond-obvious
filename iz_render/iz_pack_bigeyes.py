"""IZ-107 'eyes bigger than your stomach' - gag: at a buffet Bruno's eyes grow as big as balloons while he
stacks pancakes and pizza to the sky; one bite later he is full. Explain: you take more food than you can eat
(big eyes outweigh a small tummy on a see-saw). Payoff: just the right amount."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q
import iz_pack_props3 as R

PALETTE = {
    "gag":     dict(top=(0.98, 0.84, 0.62), bot=(1.00, 0.94, 0.82), floor=(0.74, 0.54, 0.40), glow=0.0),
    "hook":    dict(top=(0.96, 0.56, 0.24), bot=(0.99, 0.78, 0.48), floor=(0.66, 0.36, 0.18), glow=1.0),
    "explain": dict(top=(0.84, 0.90, 0.98), bot=(0.95, 0.97, 1.00), floor=(0.58, 0.64, 0.76), glow=0.4),
    "payoff":  dict(top=(0.80, 0.92, 0.76), bot=(0.93, 0.98, 0.90), floor=(0.62, 0.70, 0.48), glow=0.9),
}


def tummy(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-40, -60); ctx.curve_to(-80, -60, -90, 10, -50, 30); ctx.curve_to(-10, 50, 50, 50, 60, 10)
    ctx.curve_to(70, -30, 40, -40, 30, -60); ctx.curve_to(10, -80, -20, -80, -40, -60); ctx.close_path()
    D.fill_stroke(ctx, (0.98, 0.66, 0.70), lw=6)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act == "gag")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        Q.bunting(ctx, 300, t)
        D.rrect(ctx, 600, GROUND_Y - 260, 460, 40, 10); D.fill_stroke(ctx, (0.98, 0.96, 0.92), lw=6)   # buffet table
        ctx.rectangle(620, GROUND_Y - 220, 420, 220); D.fill_stroke(ctx, (0.92, 0.36, 0.40), lw=6)
        for k in range(4):
            ctx.rectangle(620 + 105 * k, GROUND_Y - 220, 52, 220); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
        R.pancake_stack(ctx, 700, GROUND_Y - 260, n=3, w=120)
        R.pizza_slice(ctx, 960, GROUND_Y - 300, 0.8, 1.4)
    elif act == "hook":
        for i in range(5):
            b = abs(math.sin((t / beat) * math.pi + i * 0.6))
            x = 130 + i * 205
            ctx.save(); ctx.translate(x, 900 - 150 * b); ctx.rotate(2 * math.pi * b * (1 if i % 2 else -1) * 0.25)
            ctx.save(); ctx.scale(1, 0.34); ctx.arc(0, 0, 80, 0, 2 * math.pi); ctx.restore()
            D.fill_stroke(ctx, (0.94, 0.72, 0.40), lw=6); ctx.restore()
    elif act == "explain":
        C.sign(ctx, t, "TOO MUCH FOOD", (0.30, 0.46, 0.80))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 840); ctx.scale(a, a)
            ang = -0.30 + 0.04 * math.sin(t * 3)   # the big eyes are the heavy side
            R.seesaw(ctx, 0, 40, 620, ang)
            lx, ly = -230 * math.cos(ang), 40 - 230 * math.sin(ang)
            rx, ry = 230 * math.cos(ang), 40 + 230 * math.sin(ang)
            R.big_eye(ctx, lx - 50, ly - 95, 70); R.big_eye(ctx, lx + 80, ly - 95, 70)
            tummy(ctx, rx, ry - 70, 0.8)
            D.label(ctx, "EYES", lx + 10, ly - 210, 40, WHITE, (0.30, 0.46, 0.80))
            D.label(ctx, "TUMMY", rx, ry - 170, 40, WHITE, (0.86, 0.40, 0.50))
            ctx.restore()
    else:
        Q.plate(ctx, 540, 1060, 260)
        R.pancake_stack(ctx, 540, 1060, n=1, w=150, syrup=True)
        P.tick(ctx, 700, 980, 1.0)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "excited", "present", (0.6, -0.6), dx=-150)
        px, py = C.bruno_paw(t, "present", side=1, dx=-150)
        cx, cy = px + 60, py - 10
        Q.plate(ctx, cx, cy, 260)
        R.pancake_stack(ctx, cx - 30, cy - 6, n=8, w=140, syrup=False)
        for k in range(3):
            R.pizza_slice(ctx, cx + 70, cy - 70 - 110 * k, 0.6, 3.14 + 0.3 * k)
        R.pancake_stack(ctx, cx, cy - 300, n=4, w=120)
        grow = 1.0 + 0.12 * math.sin(t * 4)
        for ex in (-40, 40):                      # the balloon eyes, drawn over everything
            x, y = C.bruno_at(t, ex, -262, dx=-150)
            R.big_eye(ctx, x, y, 54 * grow, look=(0.7, -0.5))
        E.kiki(ctx, t, "shock", "both_up", (-0.5, -0.8), dx=200, scale=0.8)
        R.burst(ctx, 860, 760, "SO MUCH!", 36)
    else:
        C.rest(ctx, t, act, beat)
