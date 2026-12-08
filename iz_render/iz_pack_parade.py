"""IZ-048 'rain on my parade' - gag: Kiki marches in a street parade with a drum and a flag while
Bruno, taking it literally, pours a watering can over her."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.56, 0.80, 0.98), bot=(0.86, 0.94, 1.00), floor=(0.66, 0.64, 0.70), glow=0.0),
    "hook":    dict(top=(0.98, 0.46, 0.56), bot=(1.00, 0.78, 0.56), floor=(0.62, 0.40, 0.66), glow=1.0),
    "explain": dict(top=(0.96, 0.92, 0.80), bot=(0.92, 0.84, 0.68), floor=(0.60, 0.50, 0.42), glow=0.4),
    "payoff":  dict(top=(0.52, 0.82, 1.00), bot=(0.90, 0.97, 1.00), floor=(0.56, 0.74, 0.46), glow=0.9),
}
FLAGS = [(0.95, 0.30, 0.34), (1.0, 0.80, 0.26), (0.30, 0.70, 0.96), (0.40, 0.80, 0.46), (0.78, 0.44, 0.92)]
CAN = (0.36, 0.70, 0.50)


def bunting(ctx, t, y=330, sag=70):
    ctx.move_to(-20, y); ctx.curve_to(W * 0.3, y + sag, W * 0.7, y + sag, W + 20, y)
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for i in range(11):
        u = (i + 0.5) / 11
        x = -20 + u * (W + 40); yy = y + 4 * sag * 0.75 * u * (1 - u)
        sw = 0.08 * math.sin(t * 3 + i)
        ctx.save(); ctx.translate(x, yy); ctx.rotate(sw)
        ctx.move_to(-34, 0); ctx.line_to(34, 0); ctx.line_to(0, 70); ctx.close_path()
        D.fill_stroke(ctx, FLAGS[i % 5], lw=4); ctx.restore()


def houses(ctx):
    for i, (x, w, h, col) in enumerate(((-20, 300, 520, (0.98, 0.84, 0.66)), (290, 260, 600, (0.86, 0.66, 0.84)),
                                        (560, 280, 480, (0.68, 0.84, 0.96)), (850, 260, 560, (0.98, 0.76, 0.62)))):
        D.rrect(ctx, x, GROUND_Y - h, w, h + 20, 10); D.fill_stroke(ctx, col, lw=6)
        for r in range(2):
            for c in range(2):
                D.rrect(ctx, x + 40 + c * (w / 2 - 10), GROUND_Y - h + 60 + r * 150, w / 2 - 90, 100, 10)
                D.fill_stroke(ctx, (0.96, 0.98, 1.0), lw=5)


def confetti(ctx, t, n=30, seed=1):
    for i in range(n):
        x = (i * 211 + seed * 97) % W
        y = (i * 137 + t * (120 + i % 5 * 30)) % (GROUND_Y - 100)
        ctx.save(); ctx.translate(x, y); ctx.rotate(t * 3 + i)
        ctx.rectangle(-9, -5, 18, 10); ctx.set_source_rgb(*FLAGS[i % 5]); ctx.fill(); ctx.restore()


def watering_can(ctx, hx, hy, s=1.0, tip=0.3):
    """Can held by its top handle at (hx, hy), tipped forward by `tip`. Returns the rose (spout head) position."""
    c, sn = math.cos(tip), math.sin(tip)
    ox, oy = hx + s * (60 * c - 70 * sn), hy + s * (60 * sn + 70 * c)     # body centre sits under the handle
    ctx.save(); ctx.translate(ox, oy); ctx.rotate(tip); ctx.scale(s, s)
    ctx.arc(-10, -70, 46, math.pi, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()   # handle
    ctx.move_to(-80, -60); ctx.line_to(60, -60); ctx.line_to(76, 60); ctx.line_to(-96, 60); ctx.close_path()
    D.fill_stroke(ctx, CAN, lw=6)
    ctx.move_to(60, 30); ctx.line_to(200, -30); ctx.line_to(208, -14); ctx.line_to(70, 56); ctx.close_path(); D.fill_stroke(ctx, CAN, lw=5)
    ctx.save(); ctx.translate(214, -24); ctx.rotate(0.5); D.rrect(ctx, -10, -34, 30, 68, 8); D.fill_stroke(ctx, (0.30, 0.58, 0.42), lw=5); ctx.restore()
    ctx.restore()
    rx, ry = 230 * s, -20 * s
    return ox + rx * c - ry * sn, oy + rx * sn + ry * c


def crate(ctx, x, w=300, h=190):
    D.rrect(ctx, x - w / 2, GROUND_Y - h, w, h + 10, 8); D.fill_stroke(ctx, (0.80, 0.58, 0.36), lw=7)
    ctx.move_to(x - w / 2 + 14, GROUND_Y - h + 14); ctx.line_to(x + w / 2 - 14, GROUND_Y - 4)
    ctx.move_to(x + w / 2 - 14, GROUND_Y - h + 14); ctx.line_to(x - w / 2 + 14, GROUND_Y - 4)
    ctx.set_source_rgba(*INK, 0.55); ctx.set_line_width(6); ctx.stroke()


def drum(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -70, -40, 140, 90, 14); D.fill_stroke(ctx, (0.92, 0.28, 0.32), lw=6)
    ctx.save(); ctx.scale(1, 0.32); ctx.arc(0, -125, 70, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, (0.98, 0.96, 0.90), lw=5)
    for k in range(5):
        ctx.move_to(-70 + k * 35, -30); ctx.line_to(-52 + k * 35, 40)
    ctx.set_source_rgb(1.0, 0.86, 0.30); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        houses(ctx)
        bunting(ctx, t)
        C.cloud(ctx, 300, 520, 1.3, col=(0.62, 0.66, 0.74))   # the one grey cloud in a blue sky
    elif act == "hook":
        confetti(ctx, t, 40)
        bunting(ctx, t, y=300)
        for i, x in enumerate((180, 900)):   # drums thumping to the beat
            b = abs(math.sin((t / beat) * math.pi + i))
            drum(ctx, x, 640 - 40 * b, 1.3)
    elif act == "explain":
        C.sign(ctx, t, "DON'T SPOIL THE FUN", (0.30, 0.56, 0.92), w=760)
        a = C.pop(t)
        if a > 0.05:   # a gloomy cloud sliding off a smiling sun
            ctx.save(); ctx.translate(540, 760); ctx.scale(a, a)
            C.sun(ctx, t, 0, 0, 90)
            C.cloud(ctx, 120 + 60 * math.sin(t * 1.2), 40, 1.2, col=(0.56, 0.60, 0.68))
            ctx.restore()
    else:
        for k, col in enumerate(((0.95, 0.30, 0.34), (1.0, 0.62, 0.24), (1.0, 0.86, 0.30), (0.40, 0.80, 0.46), (0.30, 0.62, 0.96))):
            ctx.arc(540, 1000, 560 - k * 40, math.pi, 2 * math.pi); ctx.set_source_rgb(*col); ctx.set_line_width(40); ctx.stroke()
        confetti(ctx, t, 26, seed=4)
        bunting(ctx, t, y=280)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        march = 10 * abs(math.sin(t * 5))
        BX, BDY, KX = -200, -190, -30
        crate(ctx, E.BRUNO_X + BX)
        E.bruno(ctx, t, "sly", "up", (1.0, 0.4), dx=BX, dy=BDY)
        E.kiki(ctx, t, "shock", "both_up", (-0.6, -0.6), dx=KX, dy=-march, scale=0.84)
        drum(ctx, E.KIKI_X + KX + 10, GROUND_Y - 100 - march, 0.72)
        kx, ky = C.kiki_at(t, -150, -380, dx=KX, dy=-march, s=0.84)     # flag on her far side
        ctx.move_to(kx, ky + 300); ctx.line_to(kx, ky); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
        ctx.move_to(kx, ky); ctx.line_to(kx + 110, ky + 30); ctx.line_to(kx, ky + 62); ctx.close_path()
        D.fill_stroke(ctx, FLAGS[1], lw=5)
        px, py = C.bruno_paw(t, "up", 1, dx=BX, dy=BDY)
        rx, ry = watering_can(ctx, px - 10, py - 10, 1.0, 0.6)
        hx, hy = C.kiki_at(t, 0, -300, dx=KX, dy=-march, s=0.84)           # top of Kiki's head
        for i in range(10):   # the "rain" pouring from the rose onto Kiki
            ph = (t * 1.8 + i / 10) % 1.0
            x = rx + (hx - rx) * ph + 26 * math.sin(i * 2.1)
            C.drop(ctx, x, ry + (hy + 40 - ry) * ph, 1.0, a=0.95)
        for sx in (-1, 1):   # splashes off her head
            ph = (t * 2.2 + (sx + 1) / 4) % 1.0
            C.drop(ctx, hx + sx * (40 + 70 * ph), hy + 20 - 60 * ph * (1 - ph) * 4, 0.7, a=1 - ph)
        C.burst(ctx, 880, 560, 100, "HEY?!", 44)
    else:
        C.rest(ctx, t, act, beat)
