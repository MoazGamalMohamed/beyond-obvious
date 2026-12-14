"""IZ-083 'in a nutshell' - gag: Bruno tries to stuff a mile-long book into a walnut shell; pages fly everywhere
and a squirrel wants its shell back. Explain: keep it short (a long scroll shrinks to one card BIG IDEA).
Payoff: a walnut says AWESOME!"""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.80, 0.92, 0.80), bot=(0.94, 0.98, 0.90), floor=(0.52, 0.68, 0.36), glow=0.0),
    "hook":    dict(top=(0.86, 0.62, 0.40), bot=(0.98, 0.84, 0.62), floor=(0.56, 0.40, 0.26), glow=1.0),
    "explain": dict(top=(0.62, 0.74, 0.96), bot=(0.84, 0.90, 1.00), floor=(0.44, 0.52, 0.70), glow=0.4),
    "payoff":  dict(top=(0.98, 0.78, 0.50), bot=(1.00, 0.92, 0.74), floor=(0.56, 0.62, 0.36), glow=0.9),
}
SHELL = (0.76, 0.56, 0.32)


def walnut(ctx, x, y, s=1.0, open_k=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.0, 0.8); ctx.arc(0, 0, 80, 0, math.pi); ctx.restore(); ctx.close_path(); D.fill_stroke(ctx, SHELL, lw=6)
    ctx.save(); ctx.translate(-70, 0); ctx.rotate(-1.2 * open_k); ctx.translate(70, 0)
    ctx.save(); ctx.scale(1.0, 0.8); ctx.arc(0, 0, 80, math.pi, 2 * math.pi); ctx.restore(); ctx.close_path(); D.fill_stroke(ctx, SHELL, lw=6)
    for k in range(3):
        ctx.move_to(-50 + 50 * k, -50); ctx.curve_to(-40 + 50 * k, -30, -60 + 50 * k, -20, -50 + 50 * k, -6)
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore(); ctx.restore()


def book(ctx, x, y, w, h, rot=0.0, col=(0.30, 0.52, 0.90)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    D.rrect(ctx, -w / 2, -h / 2, w, h, 10); D.fill_stroke(ctx, col, lw=7)
    ctx.rectangle(-w / 2 + 14, -h / 2 + 10, w - 20, h - 20); ctx.set_source_rgb(1.0, 0.98, 0.92); ctx.fill()
    for k in range(int(h / 30)):
        ctx.move_to(-w / 2 + 30, -h / 2 + 30 + 30 * k); ctx.line_to(w / 2 - 30, -h / 2 + 30 + 30 * k)
    ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def squirrel(ctx, x, y, t, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(40, -30); ctx.curve_to(150, -60, 160, -220, 60, -240); ctx.curve_to(110, -180, 100, -90, 30, -60)
    ctx.close_path(); D.fill_stroke(ctx, (0.80, 0.46, 0.24), lw=6)   # tail
    ctx.save(); ctx.scale(0.8, 1.0); ctx.arc(0, -60, 60, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, (0.86, 0.54, 0.30), lw=6)
    C.disc(ctx, -10, -150, 44, (0.86, 0.54, 0.30), lw=6)
    C.disc(ctx, -24, -158, 7, INK, lw=0)
    ctx.move_to(-40, -176); ctx.line_to(-6, -168); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()   # cross brow
    C.disc(ctx, 6, -196, 14, (0.86, 0.54, 0.30), lw=4)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        P.tree(ctx, 960, GROUND_Y, 1.3)
        D.rrect(ctx, 40, 1130, 360, 30, 8); D.fill_stroke(ctx, (0.70, 0.50, 0.32), lw=5)   # park bench
        for x in (70, 350):
            ctx.rectangle(x, 1160, 20, 140); ctx.set_source_rgb(*INK); ctx.fill()
    elif act == "hook":
        for i in range(6):
            b = abs(math.sin((t / beat) * math.pi + i * 0.6))
            walnut(ctx, 110 + i * 172, 860 - 200 * b, 0.9, 0.3 * b)
    elif act == "explain":
        C.sign(ctx, t, "KEEP IT SHORT", (0.30, 0.40, 0.80))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 0.6) / 1.6))
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            book(ctx, -200, 0, 200, 440 - 260 * u, col=(0.56, 0.60, 0.70))
            P.arrow(ctx, -60, 0, 60, 0, col=(0.30, 0.40, 0.80), lw=12)
            if u > 0.5:
                D.rrect(ctx, 100, -90, 260, 180, 20); D.fill_stroke(ctx, (1.0, 0.94, 0.60), lw=7)
                D.text(ctx, "BIG", 230, -30, 52, INK); D.text(ctx, "IDEA", 230, 40, 52, INK)
            ctx.restore()
    else:
        a = C.pop(t, "payoff")
        if a > 0.05:
            walnut(ctx, 150, 1180, 1.0 * a, 0.4)
            P.speech(ctx, 230, 860, "AWESOME!", size=46)
            walnut(ctx, 930, 1180, 1.0 * a, 0.2)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "excited", "both_up", (0.6, 0.2), dx=-60)
        px, py = C.bruno_paw(t, "both_up", 1, dx=-60)
        book(ctx, px + 60, py - 160, 250, 360, 0.3 + 0.1 * math.sin(t * 6))
        walnut(ctx, px + 150, GROUND_Y - 40, 0.9, 0.9)
        for k in range(7):   # pages flying out
            ph = (t * 0.6 + k / 7) % 1.0
            P.paper(ctx, px + 100 + 300 * ph * math.cos(k * 0.9), py - 160 - 300 * ph + 160 * ph * ph,
                    t * 3 + k, 0.7, a=1 - ph)
        squirrel(ctx, 900, GROUND_Y, t, 1.0)
        P.speech(ctx, 880, 920, "MY SHELL!", size=40, tail=-1)
        E.kiki(ctx, t, "shock", "both_up", (0.6, -0.2), dx=-560, scale=0.62)
    else:
        C.rest(ctx, t, act, beat)
