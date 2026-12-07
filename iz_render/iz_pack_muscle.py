"""IZ-054 'muscle = little mouse' (word origin) - gag: in a gym Bruno flexes and a bump scurries under
his arm; he screams that a mouse is in his arm. Explain: Latin musculus, 'little mouse', because a
flexing muscle looked like a mouse running under the skin."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.80, 0.90, 0.98), bot=(0.94, 0.97, 1.00), floor=(0.40, 0.44, 0.56), glow=0.0),
    "hook":    dict(top=(0.96, 0.36, 0.42), bot=(1.00, 0.66, 0.50), floor=(0.52, 0.30, 0.40), glow=1.0),
    "explain": dict(top=(0.98, 0.94, 0.82), bot=(0.94, 0.88, 0.70), floor=(0.60, 0.50, 0.38), glow=0.4),
    "payoff":  dict(top=(0.56, 0.84, 0.98), bot=(0.90, 0.97, 1.00), floor=(0.40, 0.44, 0.56), glow=0.9),
}
MOUSE, PLATE, BAR = (0.66, 0.66, 0.72), (0.26, 0.28, 0.36), (0.70, 0.72, 0.78)
SCROLL = (0.98, 0.92, 0.74)


def mouse(ctx, x, y, s=1.0, flip=1, t=0.0, col=MOUSE):
    ctx.save(); ctx.translate(x, y); ctx.scale(flip * s, s)
    ctx.move_to(-60, 0); ctx.curve_to(-110, -6, -120, -40, -150, -30 + 8 * math.sin(t * 8))
    ctx.set_source_rgb(0.90, 0.60, 0.66); ctx.set_line_width(6); ctx.set_line_cap(1); ctx.stroke()   # tail
    ctx.save(); ctx.scale(70, 40); ctx.arc(0, 0, 1, math.pi, 2 * math.pi); ctx.restore()
    ctx.line_to(-70, 0); ctx.close_path(); D.fill_stroke(ctx, col, lw=5)
    ctx.move_to(40, -30); ctx.curve_to(70, -30, 86, -14, 90, 0); ctx.line_to(40, 0); ctx.close_path(); D.fill_stroke(ctx, col, lw=5)
    C.disc(ctx, 34, -46, 18, (0.92, 0.70, 0.76), lw=4)
    ctx.arc(62, -18, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    C.disc(ctx, 90, -2, 6, (0.92, 0.50, 0.60), lw=0)
    ctx.restore()


def dumbbell(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(-100, -10, 200, 20); D.fill_stroke(ctx, BAR, lw=5)
    for sx in (-1, 1):
        D.rrect(ctx, sx * 100 - 22, -56, 44, 112, 12); D.fill_stroke(ctx, PLATE, lw=5)
    ctx.restore()


def gym(ctx, t):
    for k in range(5):   # wall stripes
        ctx.rectangle(0, 520 + k * 34, W, 14); ctx.set_source_rgba(0.92, 0.30, 0.36, 0.18 + 0.06 * (k % 2)); ctx.fill()
    for sx in (-1, 1):   # barbell on its stand, behind Kiki
        ctx.rectangle(840 + sx * 150 - 10, 820, 20, GROUND_Y - 820); D.fill_stroke(ctx, BAR, lw=5)
    ctx.rectangle(620, 806, 440, 22); D.fill_stroke(ctx, BAR, lw=5)
    for x in (650, 1030):
        D.rrect(ctx, x - 26, 726, 52, 182, 14); D.fill_stroke(ctx, PLATE, lw=5)
    D.label(ctx, "GYM", 540, 440, 52, fg=WHITE, bg=(0.92, 0.30, 0.36), pad=16)


def flex_arm(ctx, t, sx, sy, u):
    """Big flexed arm from Bruno's shoulder; a bump (the 'mouse') runs along it at fraction u."""
    ex, ey = sx + 170, sy + 10            # elbow
    fx, fy = ex + 20, ey - 190            # fist
    ctx.move_to(sx - 10, sy); ctx.line_to(ex, ey); ctx.line_to(fx, fy)
    ctx.set_source_rgb(*INK); ctx.set_line_width(86); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke_preserve()
    ctx.set_source_rgb(*E.IZ.TAN); ctx.set_line_width(72); ctx.stroke()
    C.disc(ctx, fx, fy - 10, 48, E.IZ.TAN, lw=6)                                    # fist
    bx, by = sx + (ex - sx) * (0.35 + 0.5 * u), sy - 34 - 18 * math.sin(u * math.pi)
    ctx.arc(bx, by + 30, 52, math.pi, 2 * math.pi); ctx.close_path(); D.fill_stroke(ctx, E.IZ.TAN, lw=6)   # the bump
    for ox in (-26, 22):   # two little mouse ears poking up from the bump
        C.disc(ctx, bx + ox, by - 22, 15, (0.92, 0.70, 0.76), lw=4)
    ctx.move_to(bx + 52, by + 26); ctx.curve_to(bx + 90, by + 10, bx + 96, by - 30, bx + 74, by - 40 + 6 * math.sin(t * 9))
    ctx.set_source_rgb(0.90, 0.60, 0.66); ctx.set_line_width(7); ctx.stroke()            # tail
    return bx, by


def scroll(ctx, cx, cy, w, lines, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(a, a)
    D.rrect(ctx, -w / 2, -90, w, 180, 10); D.fill_stroke(ctx, SCROLL, lw=6)
    for sx in (-1, 1):
        C.disc(ctx, sx * w / 2, -90, 26, (0.84, 0.70, 0.46), lw=5); C.disc(ctx, sx * w / 2, 90, 26, (0.84, 0.70, 0.46), lw=5)
    for i, (txt, size, col) in enumerate(lines):
        D.text(ctx, txt, 0, -24 + i * 76, size, col, WHITE, sw=0)
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        gym(ctx, t)
    elif act == "hook":
        b = abs(math.sin((t / beat) * math.pi))
        for i, x in enumerate((180, 900)):
            dumbbell(ctx, x, 720 - 50 * (b if i else 1 - b), 1.0, 0.3 * (1 if i else -1))
        for k in range(2):   # mice scampering across the floor
            x = ((t * 260 + k * 600) % (W + 300)) - 150
            mouse(ctx, x, GROUND_Y + 120 + k * 90, 0.9, 1, t)
    elif act == "explain":
        a = C.pop(t)
        if a > 0.05:
            scroll(ctx, 540, 520, 820, [("MUSCULUS", 64, (0.60, 0.30, 0.20)), ("= LITTLE MOUSE", 46, INK)], a)
            mouse(ctx, 380, 880, 1.1 * a, 1, t)
            ctx.save(); ctx.translate(700, 860); ctx.scale(a, a); ctx.translate(-700, -860)   # flexed arm with the "mouse"
            flex_arm(ctx, t, 600, 900, 0.5 + 0.5 * math.sin(t * 4.0))
            ctx.restore()
    else:
        for i, x in enumerate((150, 930)):
            mouse(ctx, x, GROUND_Y - 30, 0.8, 1 if i == 0 else -1, t)
            dumbbell(ctx, x + (60 if i == 0 else -60), GROUND_Y - 120 - 20 * abs(math.sin(t * 4 + i)), 0.4, 0.0)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        BX = -170
        E.bruno(ctx, t, "panic", "rest", (1.0, -0.5), dx=BX)
        sx, sy = C.bruno_at(t, 96, -95, dx=BX)                   # right shoulder (chest height)
        u = 0.5 + 0.5 * math.sin(t * 4.0)                        # the bump scurries back and forth
        bx, by = flex_arm(ctx, t, sx, sy, u)
        for k in range(3):   # scurry lines
            ctx.move_to(bx - 70 - 14 * k, by - 10 + 16 * k); ctx.rel_line_to(-36, 0)
            ctx.set_source_rgba(*INK, 0.55); ctx.set_line_width(5); ctx.set_line_cap(1); ctx.stroke()
        E.kiki(ctx, t, "happy", "point", (-0.6, -0.2), dx=200, scale=0.84)
        C.burst(ctx, 270, 600, 124, "A MOUSE?!", 34)
    else:
        C.rest(ctx, t, act, beat)
