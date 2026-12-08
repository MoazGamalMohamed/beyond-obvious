"""IZ-005 'when pigs fly' — scene pack (bright sky).

gag    = Bruno dodges chores, scanning the sky for the flying pigs he promised
hook   = a squadron of winged pigs sails over fluffy clouds
explain= Kiki by a NEVER sign; one pig stays stuck on the ground, wings and all
payoff = a single pig drifts off into the sunset; both shrug and wave; recap card
"""
import math, cairo
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X, KIKI_X, prog, ease, ease_out_back, lerp
import draw as D
import idiomzoo as IZ
from draw import INK, WHITE

PINK = (0.97, 0.70, 0.76)
PINK_D = (0.90, 0.56, 0.64)
SNOUT = (0.99, 0.80, 0.84)

PALETTE = {
    "gag":     dict(top=(0.55, 0.80, 0.96), bot=(0.80, 0.92, 0.99), floor=(0.55, 0.74, 0.44), fly=0.6),
    "hook":    dict(top=(0.46, 0.76, 0.98), bot=(0.74, 0.90, 1.00), floor=(0.58, 0.78, 0.46), fly=1.0),
    "explain": dict(top=(0.62, 0.70, 0.82), bot=(0.80, 0.84, 0.90), floor=(0.56, 0.68, 0.46), fly=0.0),
    "payoff":  dict(top=(0.98, 0.74, 0.52), bot=(1.00, 0.88, 0.66), floor=(0.60, 0.70, 0.44), fly=0.5),
}


def _cloud(ctx, cx, cy, s, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    for dx, dy, r in ((-40, 6, 34), (0, -10, 46), (42, 4, 36), (12, 14, 40)):
        ctx.arc(dx, dy, r, 0, 2 * math.pi)
    ctx.set_source_rgba(1, 1, 1, 0.92 * a); ctx.fill()
    ctx.restore()


def _pig(ctx, cx, cy, s, t, flap=True, face=1):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s * face, s)
    wa = (0.5 + 0.5 * math.sin(t * 9)) if flap else 0.0
    # wings (behind body)
    if flap:
        for side in (-1, 1):
            ctx.save(); ctx.translate(-6, -34); ctx.rotate(side * (0.5 + 0.6 * wa))
            ctx.scale(1, side)
            ctx.move_to(0, 0); ctx.curve_to(-30, -30, -70, -26, -78, 2)
            ctx.curve_to(-54, 0, -26, 8, 0, 0); ctx.close_path()
            D.fill_stroke(ctx, (1.0, 0.99, 0.96), lw=4); ctx.restore()
    # curly tail
    ctx.save(); ctx.translate(-52, -6)
    ctx.arc(0, 0, 10, -1.2, 4.0); ctx.set_source_rgb(*PINK_D); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()
    # legs
    for bx in (-30, -12, 12, 30):
        ctx.move_to(bx, 24); ctx.line_to(bx, 42)
        ctx.set_source_rgb(*PINK_D); ctx.set_line_width(12); ctx.set_line_cap(1); ctx.stroke()
    # body
    ctx.save(); ctx.scale(1.3, 1.0); ctx.arc(0, 0, 44, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, PINK, lw=6)
    # head
    ctx.arc(52, -8, 32, 0, 2 * math.pi); D.fill_stroke(ctx, PINK, lw=6)
    # ears
    for ex, r in ((40, 0.2), (64, -0.2)):
        ctx.save(); ctx.translate(ex, -36); ctx.rotate(r)
        ctx.move_to(-10, 6); ctx.line_to(0, -20); ctx.line_to(12, 4); ctx.close_path()
        D.fill_stroke(ctx, PINK_D, lw=4); ctx.restore()
    # snout
    ctx.save(); ctx.translate(74, -4); ctx.scale(1.0, 0.82); ctx.arc(0, 0, 15, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, SNOUT, lw=4)
    for nx in (-5, 5):
        ctx.arc(74 + nx, -4, 3, 0, 2 * math.pi); ctx.set_source_rgb(*PINK_D); ctx.fill()
    # eye
    ctx.arc(54, -16, 5.5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(56, -18, 1.8, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()


def _broom(ctx, cx, cy, s):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.move_to(0, -120); ctx.line_to(0, 60)
    ctx.set_source_rgb(0.62, 0.44, 0.26); ctx.set_line_width(12); ctx.set_line_cap(1); ctx.stroke()
    for a in (-0.5, -0.2, 0, 0.2, 0.5):
        ctx.move_to(0, 60); ctx.line_to(math.sin(a) * 60, 120)
        ctx.set_source_rgb(0.86, 0.68, 0.34); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()


def _never_sign(ctx, t, a):
    if a <= 0:
        return
    ctx.save(); ctx.translate(W / 2, 560); ctx.scale(a, a)
    ctx.arc(0, 0, 118, 0, 2 * math.pi); D.fill_stroke(ctx, (0.90, 0.26, 0.28), lw=12)
    ctx.arc(0, 0, 86, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.98, 0.96), lw=0)
    D.text(ctx, "NEVER", 0, 16, 46, (0.86, 0.22, 0.24), WHITE, sw=0)
    ctx.save(); ctx.rotate(-math.pi / 4)
    D.rrect(ctx, -118, -13, 236, 26, 13); D.fill_stroke(ctx, (0.90, 0.26, 0.28), lw=0); ctx.restore()
    ctx.restore()


def paint_back(ctx, t, act, P):
    D.vgrad(ctx, P["top"], P["bot"], 0, H)
    if act == "payoff":
        ctx.arc(250, 360, 96, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.95, 0.70, 0.7); ctx.fill()
    for cx, cy, s, sp in ((200, 300, 1.0, 26), (760, 230, 0.8, 18), (520, 470, 0.7, 34), (900, 430, 0.9, 22)):
        x = (cx + t * sp) % (W + 220) - 110
        _cloud(ctx, x, cy, s, 0.9 if act != "explain" else 0.6)
    E.ground(ctx, P["floor"])
    f = P["fly"]
    if act == "gag" and f > 0:
        for px, py, sc, ph in ((830, 360, 0.5, 0), (620, 520, 0.4, 2.1)):
            x = px - ((t * 40 + ph * 50) % 120)
            _pig(ctx, x, py, sc, t, flap=True, face=-1)
    elif act == "hook":
        for i, (py, sc, sp) in enumerate(((330, 0.62, 150), (520, 0.5, 115), (680, 0.42, 190))):
            x = ((t * sp + i * 420) % (W + 460)) - 230
            _pig(ctx, x, py + 14 * math.sin(t * 2 + i), sc, t, flap=True, face=1)
    elif act == "explain":
        h0 = E._TL.act_start("explain") or t
        _never_sign(ctx, t, ease_out_back(prog(t, h0 - 0.1, h0 + 0.9)))
        _pig(ctx, W / 2, GROUND_Y - 20, 0.46, t, flap=True, face=1)   # grounded, flapping in vain


def stage_duo(ctx, t, act, beat):
    bounce = -abs(math.sin((t / beat) % 1.0 * math.pi))
    if act == "gag":
        _broom(ctx, BRUNO_X - 150, GROUND_Y - 150, 0.8)
        E.bruno(ctx, t, "excited", "up", (0.4, -0.5), dx=-10)      # scanning the sky
        E.kiki(ctx, t, "meh", "present", (-0.3, 0.0))
    elif act == "hook":
        sway = 15 * math.sin(t * 1.7)
        E.bruno(ctx, t, "excited", "up", (0, -0.2), dy=bounce * 16, dx=-sway)
        E.kiki(ctx, t, "excited", "wave", (0, -0.2), dy=bounce * 16, dx=sway)
    elif act == "explain":
        E.bruno(ctx, t, "happy", "chin", (0.3, 0), scale=0.92, dx=-150, dy=12)
        E.kiki(ctx, t, "wise", "point", (0.35, -0.1), scale=0.92, dx=150, dy=12)
    else:  # payoff
        px = 930 + 26 * math.sin(t * 0.6)
        _pig(ctx, px, 1050 + 24 * math.sin(t * 1.4), 0.42, t, flap=True, face=1)  # the one pig, drifting off
        sway = 8 * math.sin(t * 1.3)
        E.bruno(ctx, t, "happy", "wave", (0.3, -0.2), dy=bounce * 9, dx=-sway)
        E.kiki(ctx, t, "happy", "wave", (0.3, -0.2), dy=bounce * 10, dx=sway)
