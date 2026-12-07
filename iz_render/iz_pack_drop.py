"""IZ-066 'a drop in the ocean' - gag: Bruno walks to the sea with an eye-dropper, squeezes one drop in -
plip - and says the ocean is fuller now. Explain: a tiny amount next to what's needed; but drops add up.
Payoff: a bucket filling drop by drop."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, prog
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P

PALETTE = {
    "gag":     dict(top=(0.66, 0.86, 0.98), bot=(0.90, 0.97, 1.00), floor=(0.96, 0.86, 0.60), glow=0.0),
    "hook":    dict(top=(0.24, 0.52, 0.86), bot=(0.56, 0.80, 0.98), floor=(0.20, 0.42, 0.70), glow=1.0),
    "explain": dict(top=(0.94, 0.97, 1.00), bot=(0.84, 0.92, 0.98), floor=(0.50, 0.60, 0.74), glow=0.4),
    "payoff":  dict(top=(0.98, 0.84, 0.62), bot=(1.00, 0.95, 0.84), floor=(0.94, 0.80, 0.56), glow=0.9),
}


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 160, 400, 70, rays=10)
        P.sea(ctx, 1080, t)
        ctx.rectangle(0, 1080, W, 40); ctx.set_source_rgba(1, 1, 1, 0)
        ctx.move_to(0, GROUND_Y - 120); ctx.curve_to(300, GROUND_Y - 150, 700, GROUND_Y - 160, W, GROUND_Y - 150)
        ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgb(0.96, 0.86, 0.60); ctx.fill()   # sand
        P.sea(ctx, GROUND_Y + 90, t, amp=8)                                                                     # the water's edge
    elif act == "hook":
        P.sea(ctx, 1120, t, col=(0.18, 0.40, 0.76), amp=26)
        for k in range(10):
            ph = (t * 0.6 + k / 10) % 1.0
            C.drop(ctx, 70 + (k * 211) % 940, 360 + 760 * ph, 1.6, a=1 - 0.5 * ph)
    elif act == "explain":
        C.sign(ctx, t, "TINY NEXT TO WHAT'S NEEDED", (0.24, 0.52, 0.86), w=900)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 830); ctx.scale(a, a)
            C.drop(ctx, -260, 0, 2.0)
            D.label(ctx, "1 DROP", -260, 110, 36, fg=WHITE, bg=(0.24, 0.52, 0.86), pad=12)
            D.text(ctx, "vs", -60, 20, 54, INK, WHITE, sw=0)
            ctx.restore()
            ctx.save(); ctx.translate(540, 830); ctx.scale(a, a)
            D.rrect(ctx, 40, -150, 340, 220, 18); ctx.set_source_rgba(0.26, 0.56, 0.88, 1); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            for k in range(4):
                xx = 60 + 80 * k
                ctx.move_to(xx, -60 + 10 * math.sin(t * 2 + k)); ctx.rel_curve_to(20, -20, 40, -20, 60, 0)
            ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(5); ctx.stroke()
            D.label(ctx, "THE OCEAN", 210, 110, 36, fg=WHITE, bg=(0.18, 0.40, 0.76), pad=12)
            ctx.restore()
    else:
        C.sun(ctx, t, 920, 900, 60, rays=8)
        p0 = E._TL.act_start("payoff") or 0.0
        fill = prog(t, p0, p0 + 5.0)
        P.bucket(ctx, 540, GROUND_Y + 120, fill, 0.8)
        for k in range(4):
            ph = (t * 1.2 + k / 4) % 1.0
            C.drop(ctx, 540 + 30 * (k - 1.5), GROUND_Y - 160 + 120 * ph, 0.9, a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "happy", "present", (1.0, 0.2), dx=-100)
        px, py = C.bruno_paw(t, "present", 1, dx=-100)
        P.dropper(ctx, px + 30, py + 20, 0.9, rot=0.3)
        ph = (t % 2.0) / 2.0
        y0, y1 = py + 60, GROUND_Y + 100
        if ph < 0.8:
            C.drop(ctx, px + 40, y0 + (y1 - y0) * (ph / 0.8) ** 2, 1.0)
        else:   # plip: one little ripple on the sea
            k = (ph - 0.8) / 0.2
            ctx.save(); ctx.translate(px + 40, y1 + 10); ctx.scale(30 + 60 * k, 8 + 14 * k); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgba(1, 1, 1, 1 - k); ctx.set_line_width(4); ctx.stroke()
        E.kiki(ctx, t, "sly", "chin", (-0.8, 0.0), dx=270, scale=0.74)
        C.burst(ctx, 300, 700, 140, "FULLER?!", 36)
    else:
        C.rest(ctx, t, act, beat)
