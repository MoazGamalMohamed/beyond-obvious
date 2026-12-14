"""IZ-076 word mix-up 'desert vs dessert' - gag: at a diner Bruno writes DESERT (one S) on his order and gets a
plate of sand with a cactus, and bites it. Explain: one S = the dry, sandy desert; two S's = the sweet dessert.
Payoff: a big slice of cake with two S candles (two S's because you want seconds)."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.98, 0.84, 0.86), bot=(1.00, 0.95, 0.92), floor=(0.36, 0.40, 0.52), glow=0.0),
    "hook":    dict(top=(0.98, 0.78, 0.40), bot=(1.00, 0.92, 0.66), floor=(0.78, 0.60, 0.34), glow=1.0),
    "explain": dict(top=(0.60, 0.80, 0.98), bot=(0.86, 0.94, 1.00), floor=(0.46, 0.56, 0.70), glow=0.4),
    "payoff":  dict(top=(0.98, 0.66, 0.78), bot=(1.00, 0.88, 0.82), floor=(0.56, 0.42, 0.56), glow=0.9),
}
SAND = (0.96, 0.82, 0.52)
RED = (0.90, 0.24, 0.28)


def sand_plate(ctx, x, y, t):
    Q.plate(ctx, x, y, 300)
    ctx.move_to(x - 120, y - 6); ctx.curve_to(x - 60, y - 90, x + 60, y - 90, x + 120, y - 6); ctx.close_path()
    D.fill_stroke(ctx, SAND, lw=5)
    for k in range(9):
        ctx.arc(x - 80 + 20 * k, y - 30 - 18 * math.sin(k), 3, 0, 2 * math.pi)
    ctx.set_source_rgba(0.70, 0.52, 0.24, 0.8); ctx.fill()
    Q.cactus(ctx, x + 20, y - 50, 0.55)


def order_pad(ctx, x, y, rot=-0.06):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    D.rrect(ctx, -150, -100, 300, 200, 10); D.fill_stroke(ctx, (1.0, 0.98, 0.86), lw=6)
    D.text(ctx, "ORDER:", 0, -50, 36, INK)
    D.text(ctx, "DESERT", 0, 26, 62, (0.20, 0.36, 0.80))
    ctx.arc(-40, 26, 40, 0, 2 * math.pi); ctx.set_source_rgb(*RED); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def panel(ctx, cx, cy, word, ss, painter):
    D.rrect(ctx, cx - 170, cy - 210, 340, 420, 24); D.fill_stroke(ctx, WHITE, lw=7)
    painter(cx, cy + 40)
    D.text(ctx, word, cx, cy - 150, 54, INK)
    D.label(ctx, ss, cx, cy + 170, 34, WHITE, RED)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act in ("gag", "payoff"))
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for r in range(4):   # checkered diner floor strip
            for c in range(10):
                if (r + c) % 2:
                    ctx.rectangle(c * 108, GROUND_Y + r * 70, 108, 70)
        ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
        D.rrect(ctx, 300, 470, 480, 170, 16); D.fill_stroke(ctx, (0.22, 0.24, 0.30), lw=7)
        D.text(ctx, "MENU", 540, 520, 44, (1.0, 0.86, 0.36))
        D.text(ctx, "DESSERT", 540, 590, 50, WHITE)
        D.rrect(ctx, 40, 1080, 1000, 50, 12); D.fill_stroke(ctx, (0.92, 0.36, 0.40), lw=7)   # counter
        ctx.rectangle(80, 1130, 920, 170); ctx.set_source_rgb(0.98, 0.92, 0.86); ctx.fill()
    elif act == "hook":
        cake = int(t / beat) % 2 == 0
        for i in range(4):
            x = 180 + i * 240; y = 860 + 20 * math.sin(t * 4 + i)
            if (i % 2 == 0) == cake:
                Q.cake_slice(ctx, x, y, 0.8)
            else:
                Q.cactus(ctx, x, y, 0.9)
    elif act == "explain":
        C.sign(ctx, t, "ONE S OR TWO?", (0.20, 0.36, 0.80))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            def dry(x, y):
                ctx.move_to(x - 140, y + 90); ctx.curve_to(x - 60, y - 10, x + 60, y - 10, x + 140, y + 90); ctx.close_path()
                D.fill_stroke(ctx, SAND, lw=5); Q.cactus(ctx, x + 30, y + 50, 0.6); C.sun(ctx, t, x - 80, y - 60, 30, rays=8)
            def sweet(x, y):
                Q.cake_slice(ctx, x, y + 80, 0.95)
            panel(ctx, -190, 0, "DESERT", "1 S = DRY", dry)
            panel(ctx, 190, 0, "DESSERT", "2 S = SWEET", sweet)
            ctx.restore()
    else:
        a = C.pop(t, "payoff")
        if a > 0.05:
            for sx in (-1, 1):   # two slices, two S candles: you want seconds
                x = 540 + sx * 400
                ctx.save(); ctx.translate(x, 1160); ctx.scale(a, a)
                Q.cake_slice(ctx, 0, 0, 0.8)
                D.rrect(ctx, -10, -200, 20, 80, 6); D.fill_stroke(ctx, (0.60, 0.80, 0.98), lw=4)
                D.text(ctx, "S", 0, -240, 60, RED, WHITE, sw=6)
                ctx.restore()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        chew = abs(math.sin(t * 10))
        E.bruno(ctx, t, "shock", "both_up", (0.6, 0.2), dx=-60, dy=-4 * chew)
        sand_plate(ctx, 560, 1080, t)
        for k in range(6):   # sand spraying from the bite
            ph = (t * 1.6 + k / 6) % 1.0
            ctx.arc(380 + 160 * ph * math.cos(k), 900 - 120 * ph + 200 * ph * ph, 6, 0, 2 * math.pi)
            ctx.set_source_rgba(*SAND, 1 - ph); ctx.fill()
        order_pad(ctx, 870, 900)
        C.burst(ctx, 200, 700, 120, "CRUNCH!", 30)
        E.kiki(ctx, t, "sly", "chin", (-0.8, 0.0), dx=330, scale=0.62)
    else:
        C.rest(ctx, t, act, beat)
