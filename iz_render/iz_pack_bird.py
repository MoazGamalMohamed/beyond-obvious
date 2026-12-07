"""IZ-007 'the early bird catches the worm' — scene pack (sunrise meadow).

gag    = Bruno recoils at the idea of eating a worm; Kiki laughs; a worm wriggles
hook   = sunrise; a little early bird nabs the worm; both cheer
explain= Kiki by an alarm clock at dawn: start early, win the prize
payoff = a glorious sunrise over the hills; rise and shine; recap card
"""
import math, cairo
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X, KIKI_X, prog, ease, ease_out_back, lerp
import draw as D
import idiomzoo as IZ
from draw import INK, WHITE

SUN = (1.0, 0.86, 0.36)
ROBIN = (0.60, 0.44, 0.32)
BREAST = (0.96, 0.52, 0.30)
WORM = (0.94, 0.56, 0.60)

PALETTE = {
    "gag":     dict(top=(0.42, 0.46, 0.66), bot=(0.72, 0.60, 0.62), floor=(0.46, 0.56, 0.40), sun=0.2),
    "hook":    dict(top=(0.99, 0.66, 0.44), bot=(1.00, 0.84, 0.54), floor=(0.52, 0.62, 0.40), sun=1.0),
    "explain": dict(top=(0.74, 0.82, 0.92), bot=(0.94, 0.90, 0.78), floor=(0.52, 0.64, 0.42), sun=0.5),
    "payoff":  dict(top=(1.00, 0.70, 0.40), bot=(1.00, 0.88, 0.56), floor=(0.54, 0.64, 0.40), sun=1.0),
}


def _sun(ctx, cx, cy, s, t, glow=1.0):
    if glow <= 0:
        return
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.save(); ctx.rotate(t * 0.25)
    for i in range(12):
        ctx.rotate(math.pi / 6)
        ctx.move_to(118, 0); ctx.line_to(170 + 14 * math.sin(t * 2 + i), 0)
        ctx.set_source_rgba(*SUN, 0.8 * glow); ctx.set_line_width(12); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()
    ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.set_source_rgba(*SUN, 0.22 * glow); ctx.fill()
    ctx.arc(0, 0, 108, 0, 2 * math.pi); D.fill_stroke(ctx, SUN, lw=0)
    ctx.restore()


def _hills(ctx, col):
    for hy, c, a in ((1130, (0.40, 0.56, 0.34), 0.6), (1200, (0.34, 0.50, 0.30), 0.8)):
        ctx.move_to(0, hy)
        for x in range(0, W + 60, 60):
            ctx.line_to(x, hy - 70 * abs(math.sin(x / 300.0 + 1)))
        ctx.line_to(W, GROUND_Y); ctx.line_to(0, GROUND_Y); ctx.close_path()
        ctx.set_source_rgba(*c, a); ctx.fill()


def _worm(ctx, cx, cy, s, t, face=1):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s * face, s)
    ctx.move_to(-46, 6)
    for k in range(5):
        x = -46 + k * 23
        ctx.line_to(x, 6 + 10 * math.sin(t * 6 + k * 1.1))
    ctx.set_source_rgb(*WORM); ctx.set_line_width(20); ctx.set_line_cap(1); ctx.stroke()
    # head
    hx = 46; hy = 6 + 10 * math.sin(t * 6 + 4 * 1.1)
    ctx.arc(hx, hy, 15, 0, 2 * math.pi); D.fill_stroke(ctx, WORM, lw=4)
    for ex in (-4, 6):
        ctx.arc(hx + ex, hy - 4, 2.6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(hx + 2, hy + 5, 5, 0.1, math.pi - 0.1); ctx.set_source_rgb(*INK); ctx.set_line_width(2.4); ctx.stroke()
    ctx.restore()


def _bird(ctx, cx, cy, s, t, worm=False):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    flap = 0.5 + 0.5 * math.sin(t * 10)
    # tail
    ctx.move_to(-34, 2); ctx.line_to(-66, -8); ctx.line_to(-60, 14); ctx.close_path()
    D.fill_stroke(ctx, ROBIN, lw=4)
    # body
    ctx.save(); ctx.scale(1.15, 1.0); ctx.arc(0, 0, 34, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, ROBIN, lw=5)
    # breast
    ctx.save(); ctx.translate(10, 6); ctx.scale(0.8, 1.0); ctx.arc(0, 0, 24, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, BREAST, lw=0)
    # wing
    ctx.save(); ctx.translate(-4, -4); ctx.rotate(-0.3 * flap)
    ctx.scale(1.0, 0.6); ctx.arc(0, 0, 22, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, tuple(c * 0.86 for c in ROBIN), lw=3)
    # head
    ctx.arc(22, -26, 20, 0, 2 * math.pi); D.fill_stroke(ctx, ROBIN, lw=4)
    # beak
    ctx.move_to(40, -28); ctx.line_to(58, -24); ctx.line_to(40, -20); ctx.close_path()
    D.fill_stroke(ctx, (0.98, 0.76, 0.26), lw=3)
    # eye
    ctx.arc(26, -30, 4, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    # legs
    for lx in (-4, 8):
        ctx.move_to(lx, 30); ctx.line_to(lx, 44)
        ctx.set_source_rgb(0.90, 0.66, 0.24); ctx.set_line_width(4); ctx.set_line_cap(1); ctx.stroke()
    if worm:
        ctx.save(); ctx.translate(56, -22); ctx.rotate(0.2)
        _worm(ctx, 0, 0, 0.42, t); ctx.restore()
    ctx.restore()


def _clock(ctx, cx, cy, s, t):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ring = 2 * (t % 0.5 < 0.25) - 1
    for bx in (-70, 70):
        ctx.save(); ctx.translate(bx, -92); ctx.rotate(0.3 * bx / 70 + 0.12 * ring)
        ctx.arc(0, 0, 26, math.pi, 2 * math.pi); D.fill_stroke(ctx, (0.96, 0.52, 0.30), lw=6); ctx.restore()
    ctx.arc(0, 0, 90, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.94, 0.86), lw=8)
    ctx.arc(0, 0, 90, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 1.0, 0.98), lw=0)
    for i in range(12):
        a = i * math.pi / 6
        ctx.move_to(74 * math.cos(a), 74 * math.sin(a)); ctx.line_to(84 * math.cos(a), 84 * math.sin(a))
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for ln, sp, wid in ((46, 1.0, 7), (66, 12.0, 5)):
        a = -math.pi / 2 + (t * sp * 0.4) % (2 * math.pi)
        ctx.move_to(0, 0); ctx.line_to(ln * math.cos(a), ln * math.sin(a))
        ctx.set_source_rgb(*INK); ctx.set_line_width(wid); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(0, 0, 8, 0, 2 * math.pi); ctx.set_source_rgb(0.92, 0.30, 0.28); ctx.fill()
    ctx.restore()


def paint_back(ctx, t, act, P):
    D.vgrad(ctx, P["top"], P["bot"], 0, H)
    sy = P["sun"]
    if act in ("hook", "payoff"):
        _sun(ctx, W / 2, 470, 1.0, t, sy)
    elif act == "gag":
        _sun(ctx, 880, 300, 0.55, t, sy)
    _hills(ctx, P["floor"])
    E.ground(ctx, P["floor"])
    if act == "hook":
        _bird(ctx, 850, 760, 1.1 + 0.05 * math.sin(t * 3), t, worm=True)
    elif act == "explain":
        h0 = E._TL.act_start("explain") or t
        _clock(ctx, W / 2, 520, 1.0 * ease_out_back(prog(t, h0 - 0.1, h0 + 0.9)), t)


def stage_duo(ctx, t, act, beat):
    bounce = -abs(math.sin((t / beat) % 1.0 * math.pi))
    if act == "gag":
        _worm(ctx, W / 2, GROUND_Y + 46, 1.1, t)                 # a worm, wriggling in front
        E.bruno(ctx, t, "sad", "present", (0.2, 0.5), dx=-20)    # recoiling, looking down
        E.kiki(ctx, t, "excited", "wave", (-0.3, 0.1))          # laughing
    elif act == "hook":
        sway = 15 * math.sin(t * 1.7)
        E.bruno(ctx, t, "excited", "up", (0.2, -0.2), dy=bounce * 16, dx=-sway)
        E.kiki(ctx, t, "excited", "wave", (-0.1, -0.2), dy=bounce * 16, dx=sway)
    elif act == "explain":
        E.bruno(ctx, t, "happy", "chin", (0.3, 0), scale=0.92, dx=-150, dy=12)
        E.kiki(ctx, t, "wise", "point", (0.35, -0.1), scale=0.92, dx=150, dy=12)
    else:  # payoff
        _bird(ctx, 240, GROUND_Y - 150, 0.9, t, worm=False)      # the early bird, perched & happy
        sway = 8 * math.sin(t * 1.3)
        E.bruno(ctx, t, "happy", "up", (0.1, -0.2), dy=bounce * 9, dx=-sway)
        E.kiki(ctx, t, "happy", "wave", (-0.1, -0.2), dy=bounce * 10, dx=sway)
