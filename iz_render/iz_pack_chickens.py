"""IZ-090 "don't count your chickens before they hatch" - gag: in the farmyard Bruno counts a basket of eggs as
twelve chickens and makes twelve name tags and tiny hats; then the eggs roll away. Explain: don't count on it yet
(a scoreboard: the game isn't over). Payoff: one chick hatches and wears a tiny hat."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.74, 0.88, 0.98), bot=(0.94, 0.97, 0.94), floor=(0.76, 0.62, 0.40), glow=0.0),
    "hook":    dict(top=(1.00, 0.84, 0.40), bot=(1.00, 0.94, 0.70), floor=(0.66, 0.54, 0.30), glow=1.0),
    "explain": dict(top=(0.44, 0.66, 0.44), bot=(0.70, 0.86, 0.62), floor=(0.34, 0.48, 0.30), glow=0.4),
    "payoff":  dict(top=(0.98, 0.76, 0.66), bot=(1.00, 0.92, 0.84), floor=(0.66, 0.54, 0.40), glow=0.9),
}
EGG = (0.99, 0.95, 0.86)
YEL = (1.0, 0.86, 0.30)


def egg(ctx, x, y, s=1.0, rot=0.0, crack=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.save(); ctx.scale(0.78, 1.0); ctx.arc(0, -50, 50, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, EGG, lw=5 / max(s, 0.4))
    if crack:
        ctx.move_to(-36, -56); ctx.line_to(-18, -40); ctx.line_to(-4, -60); ctx.line_to(12, -40); ctx.line_to(26, -58); ctx.line_to(38, -48)
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def tiny_hat(ctx, x, y, s=1.0, col=(0.95, 0.36, 0.46)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-26, 0); ctx.line_to(0, -60); ctx.line_to(26, 0); ctx.close_path(); D.fill_stroke(ctx, col, lw=4)
    C.disc(ctx, 0, -62, 8, YEL, lw=3); ctx.restore()


def chick(ctx, x, y, s=1.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    C.disc(ctx, 0, -50, 46, YEL, lw=5)
    for sx in (-1, 1):
        C.disc(ctx, sx * 16, -60, 6, INK, lw=0)
    ctx.move_to(-10, -46); ctx.line_to(10, -46); ctx.line_to(0, -34); ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.56, 0.20), lw=3)
    ctx.move_to(-50, -20); ctx.line_to(50, -20); ctx.line_to(40, 10); ctx.line_to(-40, 10); ctx.close_path()
    D.fill_stroke(ctx, EGG, lw=4)
    ctx.restore()


def basket(ctx, x, y, n_eggs, t):
    for k in range(n_eggs):
        egg(ctx, x - 90 + 45 * (k % 5), y - 70 - 30 * (k // 5), 0.6, 0.1 * math.sin(t * 3 + k))
    ctx.move_to(x - 140, y - 90); ctx.line_to(x + 140, y - 90); ctx.line_to(x + 110, y); ctx.line_to(x - 110, y); ctx.close_path()
    D.fill_stroke(ctx, (0.78, 0.56, 0.30), lw=6)
    for k in range(6):
        ctx.move_to(x - 130 + 50 * k, y - 86); ctx.line_to(x - 100 + 40 * k, y - 4)
    ctx.set_source_rgba(*INK, 0.4); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(x, y - 90, 130, math.pi, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke_preserve()
    ctx.set_source_rgb(0.78, 0.56, 0.30); ctx.set_line_width(8); ctx.stroke()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        D.rrect(ctx, 760, 700, 300, 420, 10); D.fill_stroke(ctx, (0.86, 0.36, 0.32), lw=7)   # barn
        ctx.move_to(740, 710); ctx.line_to(910, 560); ctx.line_to(1080, 710); ctx.close_path(); D.fill_stroke(ctx, (0.70, 0.26, 0.24), lw=7)
        ctx.move_to(820, 1120); ctx.line_to(820, 900); ctx.line_to(1000, 900); ctx.line_to(1000, 1120)
        ctx.move_to(820, 900); ctx.line_to(1000, 1120); ctx.move_to(1000, 900); ctx.line_to(820, 1120)
        ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(10); ctx.stroke()
        for x in range(0, W, 90):   # fence
            ctx.rectangle(x + 20, 1060, 16, 160)
        ctx.rectangle(0, 1100, W, 14); ctx.set_source_rgb(0.92, 0.88, 0.78); ctx.fill()
    elif act == "hook":
        for i in range(5):
            wob = 0.3 * math.sin((t / beat) * math.pi * 2 + i)
            egg(ctx, 140 + i * 200, 900, 1.3, wob, crack=int(t / beat + i) % 2 == 0)
    elif act == "explain":
        C.sign(ctx, t, "WAIT AND SEE", (0.24, 0.50, 0.26))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            D.rrect(ctx, -300, -170, 600, 300, 24); D.fill_stroke(ctx, (0.16, 0.18, 0.24), lw=8)
            D.text(ctx, "HOME  2 - 1  AWAY", 0, -70, 52, (1.0, 0.86, 0.30))
            blink = 0.5 + 0.5 * math.sin(t * 8)
            D.text(ctx, "NOT OVER YET!", 0, 40, 58, WHITE, alpha=blink)
            ctx.restore()
    else:
        for k in range(3):
            egg(ctx, 200 + 340 * k, 1220, 1.0, 0.1 * math.sin(t * 4 + k), crack=k == 1)
        a = C.pop(t, "payoff")
        if a > 0.05:
            chick(ctx, 880, 1150, 1.2 * a, t); tiny_hat(ctx, 880, 1150 - 100 * 1.2 * a, a)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        g0 = E._TL.act_start("gag") or 0.0
        u = ((t - g0) % 5.0) / 5.0
        E.bruno(ctx, t, "excited" if u < 0.7 else "shock", "point", (0.8, 0.3), dx=-160)
        basket(ctx, 470, GROUND_Y, 10 if u < 0.7 else 4, t)
        if u >= 0.7:   # the eggs roll away
            k = (u - 0.7) / 0.3
            for j in range(6):
                egg(ctx, 560 + 120 * j + 300 * k, GROUND_Y - 4, 0.6, k * 8 + j)
        for j in range(6):   # name tags and hats, ready too early
            tiny_hat(ctx, 640 + 70 * j, 860 + 18 * (j % 2), 0.8, col=[(0.95, 0.36, 0.46), (0.36, 0.60, 0.96)][j % 2])
        D.label(ctx, "12 CHICKENS!", 780, 760, 42, WHITE, (0.90, 0.40, 0.20))
        E.kiki(ctx, t, "sly", "chin", (0.6, 0.0), dx=-570, scale=0.62)
    else:
        C.rest(ctx, t, act, beat)
