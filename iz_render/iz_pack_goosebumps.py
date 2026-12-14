"""IZ-091 body fact 'goosebumps' - gag: in the cold Bruno finds bumps on his arm, thinks a goose did it and hunts
the farm with a magnifying glass; a grumpy goose honks back. Explain: a tiny muscle at each hair pulls it upright
(skin close-up, COLD and SCARED). Payoff: bumps pop up to the music."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.76, 0.86, 0.96), bot=(0.92, 0.96, 1.00), floor=(0.88, 0.92, 0.96), glow=0.0),
    "hook":    dict(top=(0.36, 0.30, 0.62), bot=(0.60, 0.52, 0.86), floor=(0.30, 0.26, 0.50), glow=1.0),
    "explain": dict(top=(0.98, 0.84, 0.74), bot=(1.00, 0.94, 0.88), floor=(0.70, 0.56, 0.48), glow=0.4),
    "payoff":  dict(top=(0.56, 0.78, 0.98), bot=(0.82, 0.92, 1.00), floor=(0.44, 0.58, 0.76), glow=0.9),
}
SKIN = (0.98, 0.82, 0.68)


def magnifier(ctx, x, y, r, ang=0.6):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    D.rrect(ctx, r - 6, -14, 140, 28, 12); D.fill_stroke(ctx, (0.56, 0.36, 0.22), lw=6)
    ctx.restore()
    C.disc(ctx, x, y, r, (0.86, 0.94, 1.0), lw=9)
    ctx.arc(x - r * 0.35, y - r * 0.35, r * 0.2, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()


def bumps(ctx, x, y, w, h, t, k=1.0):
    for i in range(int(w / 40)):
        for j in range(int(h / 40)):
            bx = x - w / 2 + 20 + 40 * i + 10 * (j % 2); by = y - h / 2 + 20 + 40 * j
            r = 7 * k * (0.7 + 0.3 * math.sin(t * 8 + i + j))
            if r > 1:
                ctx.new_sub_path(); ctx.arc(bx, by, r, 0, 2 * math.pi)
    ctx.set_source_rgba(0.80, 0.46, 0.36, 0.9); ctx.fill()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for i in range(18):
            ph = (t * 0.25 + i / 18) % 1.0
            ctx.arc((i * 151 + 30 * math.sin(t + i)) % W, 200 + 1100 * ph, 8, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
        D.rrect(ctx, 40, 760, 260, 300, 10); D.fill_stroke(ctx, (0.86, 0.36, 0.32), lw=7)   # little barn
        ctx.move_to(20, 770); ctx.line_to(170, 640); ctx.line_to(320, 770); ctx.close_path(); D.fill_stroke(ctx, (0.96, 0.96, 1.0), lw=7)
    elif act == "hook":
        D.rrect(ctx, 140, 640, 800, 360, 60); D.fill_stroke(ctx, SKIN, lw=8)
        k = abs(math.sin((t / beat) * math.pi))
        bumps(ctx, 540, 820, 720, 300, t, k)
    elif act == "explain":
        C.sign(ctx, t, "TINY MUSCLES PULL HAIRS UP", (0.80, 0.40, 0.30), w=760)
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 0.6) / 1.2))
            ctx.save(); ctx.translate(540, 840); ctx.scale(a, a)
            ctx.rectangle(-320, 0, 640, 200); D.fill_stroke(ctx, SKIN, lw=7)   # a slice of skin
            ctx.move_to(-320, 0); ctx.curve_to(-120, -30 * u, 120, -30 * u, 320, 0)
            ctx.set_source_rgb(*SKIN); ctx.fill()
            ang = 1.0 - 1.0 * u   # the hair stands up as the muscle pulls
            ctx.move_to(0, 40 - 30 * u); ctx.line_to(220 * math.sin(ang), -200 * math.cos(ang) + 40)
            ctx.set_source_rgb(0.36, 0.24, 0.16); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()
            ctx.move_to(0, 120); ctx.curve_to(60, 110, 100, 80, 120 - 40 * u, 40 + 20 * u)
            ctx.set_source_rgb(0.86, 0.30, 0.36); ctx.set_line_width(18); ctx.stroke()
            D.label(ctx, "MUSCLE", 200, 150, 34, WHITE, (0.86, 0.30, 0.36))
            D.label(ctx, "COLD", -220, -150, 40, WHITE, (0.30, 0.56, 0.90))
            D.label(ctx, "SCARED", -220, -60, 40, WHITE, (0.50, 0.30, 0.70))
            ctx.restore()
    else:
        for i in range(10):
            ph = (t * 0.4 + i / 10) % 1.0
            P.note(ctx, (i * 197) % W, 1000 - 420 * ph, 0.9, a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "shock", "present", (0.8, 0.2), dx=-100)
        px, py = C.bruno_paw(t, "present", 1, dx=-100)
        ax, ay = C.bruno_at(t, 92 + 50, -150 + 10, dx=-100)
        bumps(ctx, (ax + px) / 2, (ay + py) / 2, 90, 50, t, 1.4)
        magnifier(ctx, px + 70, py - 60, 70)
        P.goose(ctx, 830, GROUND_Y - 120, 1.3, flip=-1, t=t)
        D.label(ctx, "HONK!", 880, 940, 46, WHITE, (0.90, 0.40, 0.20))
        C.burst(ctx, 470, 640, 124, "A GOOSE?!", 30)
    else:
        C.rest(ctx, t, act, beat)
