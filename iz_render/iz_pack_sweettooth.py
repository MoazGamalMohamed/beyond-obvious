"""IZ-086 'have a sweet tooth' - gag: at the dentist Bruno opens wide and one tooth is a giant striped candy with
sprinkles; he licks it and can't stop. Explain: loves sweet treats (cupcakes and cookies with heart eyes).
Payoff: a birthday-style cake with candles for grandpa."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.82, 0.94, 0.96), bot=(0.94, 0.99, 1.00), floor=(0.62, 0.76, 0.80), glow=0.0),
    "hook":    dict(top=(0.98, 0.56, 0.74), bot=(1.00, 0.80, 0.86), floor=(0.62, 0.32, 0.46), glow=1.0),
    "explain": dict(top=(0.98, 0.84, 0.60), bot=(1.00, 0.94, 0.80), floor=(0.66, 0.52, 0.36), glow=0.4),
    "payoff":  dict(top=(0.80, 0.66, 0.98), bot=(0.94, 0.86, 1.00), floor=(0.54, 0.44, 0.70), glow=0.9),
}
CANDY = [(0.95, 0.30, 0.40), (1.0, 0.98, 0.98)]
SPR = [(0.30, 0.62, 0.96), (1.0, 0.84, 0.30), (0.46, 0.84, 0.50), (0.95, 0.40, 0.66)]


def candy_tooth(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, -80); ctx.line_to(60, -80); ctx.line_to(56, 40); ctx.curve_to(40, 90, 10, 60, 0, 40)
    ctx.curve_to(-10, 60, -40, 90, -56, 40); ctx.close_path()
    ctx.save(); ctx.clip_preserve()
    ctx.set_source_rgb(*CANDY[1]); ctx.fill_preserve()
    for k in range(-4, 6):
        ctx.move_to(-80 + 34 * k + (t * 40) % 34, -100); ctx.line_to(20 + 34 * k + (t * 40) % 34, 100)
    ctx.set_source_rgb(*CANDY[0]); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for k in range(8):
        ctx.save(); ctx.translate(-40 + 12 * k, -86 + 6 * (k % 2)); ctx.rotate(k)
        ctx.rectangle(-8, -3, 16, 6); ctx.set_source_rgb(*SPR[k % 4]); ctx.fill(); ctx.restore()
    for k in range(4):
        Q.sparkle(ctx, -90 + 60 * k, -120 - 20 * math.sin(t * 5 + k), 12 + 4 * math.sin(t * 7 + k))
    ctx.restore()


def lollipop(ctx, x, y, s=1.0, spin=0.0, col=CANDY[0]):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -6, 0, 12, 160, 6); D.fill_stroke(ctx, WHITE, lw=4)
    C.disc(ctx, 0, -10, 60, WHITE, lw=6)
    ctx.new_path()
    for i in range(80):
        th = i * 0.25 + spin; r = 56 * i / 80
        ctx.line_to(r * math.cos(th), -10 + r * math.sin(th))
    ctx.set_source_rgb(*col); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()


def cupcake(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, -60); ctx.line_to(60, -60); ctx.line_to(44, 0); ctx.line_to(-44, 0); ctx.close_path()
    D.fill_stroke(ctx, (0.40, 0.66, 0.96), lw=5)
    for dx, dy, r in ((-36, -70, 34), (36, -70, 34), (0, -100, 40)):
        C.disc(ctx, dx, dy, r, (0.98, 0.76, 0.86), lw=5)
    C.disc(ctx, 0, -146, 14, (0.92, 0.20, 0.30), lw=4)
    for sx in (-1, 1):
        C.heart(ctx, sx * 22, -80, 0.5)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act in ("gag", "payoff"))
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.disc(ctx, 540, 470, 120, (1.0, 0.96, 0.80), lw=7)   # dentist lamp
        ctx.move_to(540, 0); ctx.line_to(540, 350); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
        for k in range(5):
            ctx.move_to(540, 590); ctx.line_to(400 + 70 * k, 900)
        ctx.set_source_rgba(1.0, 0.96, 0.70, 0.3); ctx.set_line_width(30); ctx.stroke()
        D.rrect(ctx, 120, 1100, 600, 80, 30); D.fill_stroke(ctx, (0.40, 0.74, 0.80), lw=7)   # dentist chair
        D.text(ctx, "DENTIST", 880, 640, 44, (0.20, 0.50, 0.60), WHITE, sw=8)
    elif act == "hook":
        for i in range(5):
            lollipop(ctx, 140 + i * 200, 760 + 30 * math.sin((t / beat) * math.pi + i), 1.0, t * 3 + i, col=SPR[i % 4])
    elif act == "explain":
        C.sign(ctx, t, "LOVES SWEETS", (0.86, 0.30, 0.50))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 880); ctx.scale(a, a)
            cupcake(ctx, -220, 40, 1.4); cupcake(ctx, 220, 40, 1.4)
            for k in range(3):
                ctx.save(); ctx.translate(0, -60 - 70 * k); ctx.rotate(0.2 * math.sin(t * 4 + k))
                C.disc(ctx, 0, 0, 50, (0.86, 0.62, 0.36), lw=5)
                for j in range(4):
                    C.disc(ctx, -20 + 14 * j, -10 + 10 * (j % 2), 6, (0.36, 0.22, 0.12), lw=0)
                ctx.restore()
            ctx.restore()
    else:
        a = C.pop(t, "payoff")
        if a > 0.05:
            for sx in (-1, 1):
                ctx.save(); ctx.translate(540 + sx * 400, 1160); ctx.scale(a, a)
                Q.cake_slice(ctx, 0, 0, 0.8); ctx.restore()
        for i in range(12):
            ph = (t * 0.4 + i / 12) % 1.0
            ctx.save(); ctx.translate((i * 173) % W, 560 + 600 * ph); ctx.rotate(t * 3 + i)
            ctx.rectangle(-10, -4, 20, 8); ctx.set_source_rgb(*SPR[i % 4]); ctx.fill(); ctx.restore()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "shock", "point", (0.0, -0.6), dx=-40)
        mx, my = C.bruno_at(t, 0, -192, dx=-40)   # the mouth: the candy tooth hangs from it
        candy_tooth(ctx, mx + 6, my + 52, 0.66 + 0.03 * math.sin(t * 6), t)
        P.arrow(ctx, mx + 260, my - 140, mx + 110, my - 60, col=(0.86, 0.30, 0.50))
        D.label(ctx, "LICK!", mx + 300, my - 180, 40, WHITE, (0.86, 0.30, 0.50))
        E.kiki(ctx, t, "shock", "both_up", (-0.6, -0.2), dx=310, scale=0.62)
    else:
        C.rest(ctx, t, act, beat)
