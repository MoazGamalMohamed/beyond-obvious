"""IZ-040 'walking on eggshells' - gag: Bruno tiptoes across a hallway carpeted with eggshells."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.86, 0.92, 0.88), bot=(0.76, 0.86, 0.80), floor=(0.66, 0.54, 0.44), glow=0.0),
    "hook":    dict(top=(0.98, 0.94, 0.70), bot=(0.96, 0.84, 0.56), floor=(0.64, 0.50, 0.40), glow=1.0),
    "explain": dict(top=(0.80, 0.84, 0.92), bot=(0.66, 0.70, 0.84), floor=(0.46, 0.48, 0.58), glow=0.4),
    "payoff":  dict(top=(0.70, 0.88, 1.00), bot=(0.86, 0.94, 1.00), floor=(0.52, 0.74, 0.44), glow=0.9),
}
SHELL = (0.99, 0.97, 0.92)


def shell(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(-34, 0); ctx.curve_to(-34, -40, 34, -40, 34, 0)
    for k in range(6):   # jagged broken rim
        ctx.line_to(34 - 68 * (k + 0.5) / 6, -10 if k % 2 == 0 else 0)
    ctx.close_path(); D.fill_stroke(ctx, SHELL, lw=4 / max(0.4, s))
    ctx.restore()


def floor_shells(ctx, t, n=34, y0=None, crunch_x=None):
    y0 = GROUND_Y + 30 if y0 is None else y0
    for i in range(n):
        x = 30 + (i * 97) % (W - 60)
        y = y0 + (i * 53) % 150
        shell(ctx, x, y, 0.9 + 0.3 * ((i * 7) % 3) / 3, (i * 1.3) % 3 - 1.5)


def frame_pic(ctx, x, y, w, h, col):
    D.rrect(ctx, x, y, w, h, 10); D.fill_stroke(ctx, (0.84, 0.62, 0.40), lw=7)
    D.rrect(ctx, x + 18, y + 18, w - 36, h - 36, 6); D.fill_stroke(ctx, col, lw=4)


def grumpy(ctx, t, a, x=W / 2, y=800, mood=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(a, a)
    C.cloud(ctx, 0, 0, 2.6, (0.48, 0.50, 0.60) if mood > 0.5 else (0.96, 0.96, 1.0))
    for sx in (-1, 1):
        ctx.arc(sx * 60, -10, 14, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.move_to(sx * 90, -50 - 20 * mood); ctx.line_to(sx * 30, -40); ctx.set_line_width(8); ctx.stroke()
    if mood > 0.5:
        ctx.arc(0, 90, 60, math.pi + 0.5, -0.5)
    else:
        ctx.arc(0, 30, 60, 0.5, math.pi - 0.5)
    ctx.set_line_width(9); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=True)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for k, col in enumerate(((0.96, 0.70, 0.60), (0.62, 0.80, 0.96), (0.98, 0.86, 0.50))):
            frame_pic(ctx, 110 + k * 320, 360 + 40 * (k % 2), 220, 170, col)
    elif act == "hook":
        for i in range(10):
            b = abs(math.sin((t / beat) * math.pi + i * 0.6))
            shell(ctx, 80 + i * 100, 820 - 120 * b, 1.6, t + i)
    elif act == "explain":
        C.sign(ctx, t, "BE CAREFUL", (0.40, 0.44, 0.70))
        if C.pop(t) > 0.05:
            grumpy(ctx, t, C.pop(t))
    else:
        C.sun(ctx, t, 820, 360, 100)
        grumpy(ctx, t, 0.6, 260, 360, mood=0.0)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        floor_shells(ctx, t, 30, GROUND_Y - 40)
        step = abs(math.sin(t * 2.4))
        E.bruno(ctx, t, "panic", "both_up", (0.5, 0.6), dy=-40 - 24 * step)
        for k in range(3):
            ph = (t * 0.9 + k / 3) % 1.0
            x, y = C.bruno_at(t, 170 + 30 * k, -320 + 160 * ph)
            C.drop(ctx, x, y, 1.1, a=1 - ph)
        if step < 0.25:
            C.burst(ctx, 330, 1180, 90, "CRUNCH!", 30)
        E.kiki(ctx, t, "panic", "chin", (-0.6, 0.3), dx=150, dy=-40)
    else:
        C.rest(ctx, t, act, beat)
