"""IZ-030 'a blessing in disguise' - gag: Bruno inspects a gift wearing fake glasses, looking for the 'disguise'."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.88, 0.90, 0.98), bot=(0.78, 0.82, 0.96), floor=(0.56, 0.56, 0.62), glow=0.0),
    "hook":    dict(top=(0.96, 0.88, 0.98), bot=(0.90, 0.78, 0.96), floor=(0.58, 0.54, 0.64), glow=1.0),
    "explain": dict(top=(0.92, 0.96, 0.90), bot=(0.84, 0.92, 0.82), floor=(0.54, 0.56, 0.52), glow=0.4),
    "payoff":  dict(top=(1.00, 0.94, 0.80), bot=(0.98, 0.86, 0.66), floor=(0.60, 0.54, 0.46), glow=0.9),
}
BOX = (0.40, 0.62, 0.94)
RIB = (0.98, 0.40, 0.46)


def gift(ctx, t, x, y, s=1.0, disguise=True, open_=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -110, -200, 220, 200, 14); D.fill_stroke(ctx, BOX, lw=7)
    ctx.rectangle(-18, -200, 36, 200); ctx.set_source_rgb(*RIB); ctx.fill()
    ctx.save(); ctx.translate(0, -200 - 160 * open_); ctx.rotate(-0.5 * open_)
    D.rrect(ctx, -126, -50, 252, 50, 12); D.fill_stroke(ctx, BOX, lw=7)
    ctx.rectangle(-18, -50, 36, 50); ctx.set_source_rgb(*RIB); ctx.fill()
    for sgn in (-1, 1):
        ctx.save(); ctx.translate(sgn * 34, -70); ctx.scale(1.4, 0.9); ctx.arc(0, 0, 30, 0, 2 * math.pi); ctx.restore()
        D.fill_stroke(ctx, RIB, lw=5)
    ctx.restore()
    if disguise:
        for sgn in (-1, 1):
            ctx.arc(sgn * 46, -120, 30, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
        ctx.move_to(-16, -120); ctx.line_to(16, -120); ctx.stroke()
        ctx.move_to(0, -110); ctx.curve_to(26, -80, 10, -60, -6, -66); ctx.set_source_rgb(0.98, 0.72, 0.60); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.move_to(-56, -44); ctx.curve_to(-30, -70, -4, -56, 0, -52); ctx.curve_to(4, -56, 30, -70, 56, -44); ctx.curve_to(20, -50, -20, -50, -56, -44)
        ctx.set_source_rgb(0.30, 0.20, 0.16); ctx.fill()
    if open_ > 0:
        for k in range(12):
            a = k * math.pi / 6 + t
            r = 140 + 60 * open_
            ctx.rectangle(r * math.cos(a) - 8, -260 + r * 0.6 * math.sin(a) - 8, 16, 16)
            ctx.set_source_rgb(*((1.0, 0.84, 0.30), (0.40, 0.80, 0.50), (0.98, 0.40, 0.46))[k % 3]); ctx.fill()
    ctx.restore()


def _glass(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(40, 40); ctx.line_to(110, 110); ctx.set_source_rgb(*INK); ctx.set_line_width(20); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(0, 0, 60, 0, 2 * math.pi); ctx.set_source_rgba(0.80, 0.94, 1.0, 0.6); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        gift(ctx, t, 820, GROUND_Y - 10, 1.0)
    elif act == "hook":
        sp = max(0.0, math.cos((t / beat) % 1.0 * 2 * math.pi))
        gift(ctx, t, W / 2, 900, 1.1, disguise=False)
        for k in range(8):
            a = k * math.pi / 4
            x, y = W / 2 + 230 * math.cos(a), 790 + 170 * math.sin(a)
            ctx.move_to(x - 20 * sp, y); ctx.line_to(x + 20 * sp, y); ctx.move_to(x, y - 20 * sp); ctx.line_to(x, y + 20 * sp)
            ctx.set_source_rgba(1.0, 0.84, 0.30, sp); ctx.set_line_width(7); ctx.stroke()
    elif act == "explain":
        C.sign(ctx, t, "BAD TURNS OUT GOOD", (0.36, 0.62, 0.36), w=700)
        a = C.pop(t)
        if a > 0.05:
            C.cloud(ctx, W / 2 - 200, 780, 1.1 * a, col=(0.56, 0.58, 0.66))
            D.text(ctx, "=", W / 2, 810, 90, (0.36, 0.62, 0.36), WHITE, sw=0)
            for k, col in enumerate(((0.98, 0.40, 0.46), (1.0, 0.70, 0.30), (1.0, 0.90, 0.36), (0.40, 0.80, 0.50), (0.40, 0.62, 0.94))):
                ctx.arc(W / 2 + 230, 880, (130 - 18 * k) * a, math.pi, 2 * math.pi)
                ctx.set_source_rgb(*col); ctx.set_line_width(18 * a); ctx.stroke()
    else:
        gift(ctx, t, 900, GROUND_Y - 10, 0.8, disguise=False, open_=1.0)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "sly", "present", (0.8, 0.2), dx=10)
        x, y = C.bruno_paw(t, "present", 1, dx=10)
        _glass(ctx, x + 70, y - 70 + 8 * math.sin(t * 3), 0.9)
        E.kiki(ctx, t, "excited", "wave", (-0.4, 0), dx=-480, scale=0.82)
    else:
        C.rest(ctx, t, act, beat)
