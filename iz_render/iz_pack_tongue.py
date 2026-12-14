"""IZ-087 'hold your tongue' - gag: on stage Bruno pulls his tongue out long and holds it in both paws while he
tries to sing, BLAH BLAH; it reaches the ground. Explain: don't say it (a secret box with a lock, a zipped
mouth). Payoff: shh."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.36, 0.24, 0.50), bot=(0.56, 0.36, 0.66), floor=(0.56, 0.36, 0.24), glow=0.0),
    "hook":    dict(top=(0.40, 0.76, 0.86), bot=(0.70, 0.92, 0.96), floor=(0.30, 0.52, 0.60), glow=1.0),
    "explain": dict(top=(0.96, 0.74, 0.56), bot=(1.00, 0.90, 0.76), floor=(0.62, 0.46, 0.36), glow=0.4),
    "payoff":  dict(top=(0.72, 0.62, 0.96), bot=(0.90, 0.86, 1.00), floor=(0.50, 0.44, 0.70), glow=0.9),
}
PINK = (0.96, 0.46, 0.56)


def zipper(ctx, x, y, w, k):
    ctx.move_to(x - w / 2, y); ctx.line_to(x + w / 2, y); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    for i in range(int(w / 20)):
        xx = x - w / 2 + 10 + 20 * i
        if xx < x - w / 2 + w * k:
            ctx.move_to(xx, y - 10); ctx.line_to(xx, y + 10)
    ctx.set_source_rgb(0.80, 0.82, 0.88); ctx.set_line_width(6); ctx.stroke()
    D.rrect(ctx, x - w / 2 + w * k - 14, y - 22, 28, 44, 8); D.fill_stroke(ctx, (1.0, 0.82, 0.26), lw=5)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for sx in (-1, 1):   # stage curtains
            x0 = 0 if sx < 0 else W - 200
            ctx.rectangle(x0, 0, 200, GROUND_Y); ctx.set_source_rgb(0.80, 0.16, 0.24); ctx.fill()
            for k in range(4):
                ctx.move_to(x0 + 30 + 45 * k, 0); ctx.line_to(x0 + 30 + 45 * k, GROUND_Y)
            ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(4); ctx.stroke()
        ctx.move_to(540, 0); ctx.line_to(330, GROUND_Y); ctx.line_to(750, GROUND_Y); ctx.close_path()
        ctx.set_source_rgba(1.0, 0.96, 0.70, 0.22); ctx.fill()
        ctx.move_to(240, 920); ctx.line_to(240, GROUND_Y); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        D.rrect(ctx, 222, 880, 36, 60, 14); D.fill_stroke(ctx, (0.30, 0.30, 0.36), lw=5)   # mic
    elif act == "hook":
        for i in range(4):
            k = (t / beat * 0.5 + i * 0.25) % 1.0
            zipper(ctx, 540, 640 + 120 * i, 640, k)
    elif act == "explain":
        C.sign(ctx, t, "DON'T SAY IT", (0.80, 0.36, 0.24))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 840); ctx.scale(a, a)
            Q.box(ctx, -170, 110, 260, 200, col=(0.62, 0.42, 0.86), tape=False)
            D.text(ctx, "SECRET", -170, 10, 44, WHITE, INK, sw=6)
            D.rrect(ctx, -200, 40, 60, 50, 8); D.fill_stroke(ctx, (1.0, 0.82, 0.26), lw=5)
            ctx.arc(-170, 40, 22, math.pi, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
            C.disc(ctx, 200, -10, 120, (1.0, 0.86, 0.36), lw=7)   # a zipped-mouth face
            for sx in (-1, 1):
                C.disc(ctx, 200 + sx * 40, -40, 12, INK, lw=0)
            zipper(ctx, 200, 40, 140, 1.0)
            ctx.restore()
    else:
        for i in range(8):
            ph = (t * 0.4 + i / 8) % 1.0
            D.text(ctx, "shh", (i * 197) % W, 1000 - 400 * ph, 50, WHITE, INK, sw=6, alpha=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "excited", "present", (0.0, 0.0), dx=0)
        mx, my = C.bruno_at(t, 0, -300)
        px, py = C.bruno_paw(t, "present", 1)
        wig = 20 * math.sin(t * 7)
        ctx.move_to(mx, my); ctx.curve_to(mx + 90, my + 40, px - 40 + wig, py - 40, px, py)
        ctx.curve_to(px + 60, py + 40, px + 40 - wig, GROUND_Y - 60, px + 120, GROUND_Y - 6)
        ctx.set_source_rgb(*INK); ctx.set_line_width(52); ctx.set_line_cap(1); ctx.stroke_preserve()
        ctx.set_source_rgb(*PINK); ctx.set_line_width(40); ctx.stroke()
        for side in (-1, 1):
            C.disc(ctx, px + 20 * side, py, 26, (0.86, 0.66, 0.44), lw=5)
        for k in range(2):
            ph = (t * 0.7 + k / 2) % 1.0
            D.label(ctx, "BLAH", 760 + 60 * k, 820 - 200 * ph, 44, INK, WHITE, alpha=1 - ph)
        E.kiki(ctx, t, "shock", "chin", (-0.8, 0.0), dx=330, scale=0.62)
    else:
        C.rest(ctx, t, act, beat)
