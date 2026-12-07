"""IZ-003 'hold your horses' — scene pack (prairie).

gag    = Bruno literally chases galloping horses to 'hold' them; dust flies
hook   = the idiom; both bounce; horses trot in the back
explain= a calm 'WAIT' road sign; Kiki teaches it means slow down
payoff = Bruno waits calmly by a patient pony at golden-hour; recap card
"""
import math, cairo
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X, KIKI_X, prog, ease, ease_out_back, lerp
import draw as D
import idiomzoo as IZ
from draw import INK, WHITE

PALETTE = {
    "gag":     dict(top=(0.95, 0.82, 0.55), bot=(0.86, 0.66, 0.40), floor=(0.80, 0.62, 0.36), dust=1.0),
    "hook":    dict(top=(0.99, 0.80, 0.48), bot=(0.95, 0.60, 0.42), floor=(0.84, 0.62, 0.38), dust=0.4),
    "explain": dict(top=(0.74, 0.86, 0.72), bot=(0.52, 0.72, 0.54), floor=(0.50, 0.66, 0.40), dust=0.0),
    "payoff":  dict(top=(1.00, 0.78, 0.46), bot=(1.00, 0.56, 0.36), floor=(0.74, 0.54, 0.34), dust=0.0),
}
HIDE = (0.60, 0.42, 0.28)
MANE = (0.36, 0.25, 0.16)


def _horse(ctx, cx, cy, s, t, face=1, col=HIDE):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s * face, s)
    # tail
    ctx.save(); ctx.translate(-66, -44); ctx.rotate(0.3 + 0.18 * math.sin(t * 8))
    for k in range(3):
        ctx.move_to(0, 0); ctx.curve_to(-18, 22, -22, 52, -8 + k * 6, 74)
        ctx.set_source_rgb(*MANE); ctx.set_line_width(11 - k * 3); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()
    # legs (gallop)
    for bx, ph in ((-44, 0.0), (-30, math.pi), (40, math.pi), (54, 0.0)):
        ang = 0.55 * math.sin(t * 11 + ph)
        ctx.save(); ctx.translate(bx, -6); ctx.rotate(ang)
        ctx.move_to(0, 0); ctx.line_to(0, 58)
        ctx.set_source_rgb(*col); ctx.set_line_width(15); ctx.set_line_cap(1); ctx.stroke()
        ctx.move_to(-6, 58); ctx.line_to(8, 58)
        ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        ctx.restore()
    # body
    ctx.save(); ctx.translate(0, -34); ctx.scale(1.35, 1.0); ctx.arc(0, 0, 52, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, col, lw=7)
    # neck
    ctx.move_to(38, -64); ctx.line_to(74, -128); ctx.line_to(104, -116); ctx.line_to(66, -44); ctx.close_path()
    D.fill_stroke(ctx, col, lw=7)
    # head
    ctx.save(); ctx.translate(96, -128); ctx.rotate(-0.35)
    ctx.scale(1.25, 0.85); ctx.arc(0, 0, 30, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, col, lw=6)
    # muzzle
    ctx.save(); ctx.translate(120, -108); ctx.scale(1.1, 0.8); ctx.arc(0, 0, 18, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, tuple(min(1, c + 0.08) for c in col), lw=5)
    ctx.arc(126, -104, 3.4, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    # ears
    for ex in (78, 92):
        ctx.save(); ctx.translate(ex, -150); ctx.rotate(0.2)
        ctx.move_to(-7, 0); ctx.line_to(0, -22); ctx.line_to(8, 0); ctx.close_path()
        D.fill_stroke(ctx, col, lw=4); ctx.restore()
    # mane
    ctx.save(); ctx.set_source_rgb(*MANE); ctx.set_line_width(13); ctx.set_line_cap(1)
    for k in range(5):
        x0 = 52 - k * 12; y0 = -150 + k * 18
        ctx.move_to(x0, y0); ctx.line_to(x0 - 18, y0 + 20); ctx.stroke()
    ctx.restore()
    # eye
    ctx.arc(96, -132, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def _dust(ctx, x, y, t, k=1.0):
    if k <= 0:
        return
    for i in range(5):
        ph = (t * 1.2 + i / 5.0) % 1.0
        r = (14 + 30 * ph)
        ctx.arc(x - 40 * ph - i * 12, y - 8 * ph, r, 0, 2 * math.pi)
        ctx.set_source_rgba(0.82, 0.72, 0.52, (1 - ph) * 0.5 * k)
        ctx.fill()


def _hills(ctx, warm):
    for hy, col, a in ((1120, (0.60, 0.70, 0.42), 0.5), (1180, (0.52, 0.64, 0.36), 0.7)):
        ctx.move_to(0, hy)
        for x in range(0, W + 60, 60):
            ctx.line_to(x, hy - 60 * abs(math.sin(x / 260.0)))
        ctx.line_to(W, GROUND_Y); ctx.line_to(0, GROUND_Y); ctx.close_path()
        ctx.set_source_rgba(*col, a); ctx.fill()


def _wait_sign(ctx, t, a):
    if a <= 0:
        return
    ctx.save(); ctx.translate(W / 2, 760); ctx.scale(a, a)
    ctx.move_to(0, 150); ctx.line_to(0, 330)
    ctx.set_source_rgb(0.5, 0.36, 0.24); ctx.set_line_width(16); ctx.set_line_cap(1); ctx.stroke()
    for ang in (0, math.pi / 2):                         # octagon-ish WAIT sign
        pass
    D.rrect(ctx, -150, -70, 300, 150, 24); D.fill_stroke(ctx, (0.96, 0.52, 0.30), lw=9)
    D.text(ctx, "WAIT", 0, -16, 70, WHITE, INK, sw=4)
    D.text(ctx, "slow down", 0, 44, 36, WHITE, INK, sw=2)
    ctx.restore()


def _clock(ctx, cx, cy, s, t):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.arc(0, 0, 54, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.98, 0.90), lw=7)
    for i in range(12):
        a = i * math.pi / 6
        ctx.move_to(44 * math.cos(a), 44 * math.sin(a)); ctx.line_to(50 * math.cos(a), 50 * math.sin(a))
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    for ln, sp in ((30, 1.0), (42, 12.0)):
        a = -math.pi / 2 + (t * sp * 0.5) % (2 * math.pi)
        ctx.move_to(0, 0); ctx.line_to(ln * math.cos(a), ln * math.sin(a))
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, P):
    D.vgrad(ctx, P["top"], P["bot"], 0, H)
    # sun
    ctx.arc(840, 300, 70, 0, 2 * math.pi)
    ctx.set_source_rgba(1.0, 0.95, 0.72, 0.5 if act != "explain" else 0.2); ctx.fill()
    _hills(ctx, P.get("floor"))
    E.ground(ctx, P["floor"])
    if act == "gag":
        for hx, ph, sc in ((300, 0.0, 0.7), (760, 0.5, 0.62)):
            x = ((t * 230 + ph * W) % (W + 360)) - 180
            _dust(ctx, x + 70, GROUND_Y - 70, t, P["dust"])
            _horse(ctx, x, GROUND_Y - 120, sc, t, face=1)
    elif act == "hook":
        x = ((t * 150) % (W + 360)) - 180
        _dust(ctx, x + 60, 648, t, 0.5)
        _horse(ctx, x, 620, 0.46, t, face=1)          # trots across open sky
    elif act == "explain":
        h0 = E._TL.act_start("explain") or t
        _wait_sign(ctx, t, ease_out_back(prog(t, h0 - 0.1, h0 + 0.9)))
    else:  # payoff
        _clock(ctx, 250, 420, 1.1, t)


def stage_duo(ctx, t, act, beat):
    bounce = -abs(math.sin((t / beat) % 1.0 * math.pi))
    if act == "gag":
        jx = 10 * math.sin(t * 9)
        E.bruno(ctx, t, "shock", "both_up", (0.5, -0.1), dx=-30 + jx)
        E.kiki(ctx, t, "happy", "chin", (-0.4, 0.0))
    elif act == "hook":
        sway = 14 * math.sin(t * 1.7)
        E.bruno(ctx, t, "excited", "up", (0, 0), dy=bounce * 15, dx=-sway)
        E.kiki(ctx, t, "excited", "wave", (0, 0), dy=bounce * 15, dx=sway)
    elif act == "explain":
        E.bruno(ctx, t, "happy", "chin", (0.3, -0.1), scale=0.92, dx=-150, dy=12)
        E.kiki(ctx, t, "wise", "point", (0.4, -0.1), scale=0.92, dx=150, dy=12)
    else:  # payoff
        _horse(ctx, KIKI_X + 210, GROUND_Y - 80, 0.5, t * 0.15, face=-1)   # calm pony
        sway = 8 * math.sin(t * 1.2)
        E.bruno(ctx, t, "happy", "wave", (0.2, 0), dy=bounce * 8, dx=-sway)
        E.kiki(ctx, t, "happy", "up", (0, 0), dy=bounce * 10, dx=sway)
