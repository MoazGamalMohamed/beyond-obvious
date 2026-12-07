"""IZ-006 'cat out of the bag' — scene pack (cozy room, a secret escapes).

gag    = Bruno 'rescues' a cat he thinks is trapped; a sack with a cat peeking out
hook   = the cat leaps free; secret bubbles scatter everywhere
explain= Kiki by a SECRET'S OUT! sign; the cat sits out, whispers spread
payoff = the cat lounges free beside the empty sack; recap card
"""
import math, cairo
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X, KIKI_X, prog, ease, ease_out_back, lerp
import draw as D
import idiomzoo as IZ
from draw import INK, WHITE

BURLAP = (0.80, 0.68, 0.44)
BURLAP_D = (0.62, 0.50, 0.30)

PALETTE = {
    "gag":     dict(top=(0.98, 0.92, 0.80), bot=(0.93, 0.83, 0.66), floor=(0.74, 0.56, 0.36), buzz=0.0),
    "hook":    dict(top=(1.00, 0.90, 0.72), bot=(0.99, 0.80, 0.60), floor=(0.78, 0.58, 0.36), buzz=1.0),
    "explain": dict(top=(0.88, 0.92, 0.86), bot=(0.80, 0.86, 0.80), floor=(0.72, 0.58, 0.40), buzz=0.5),
    "payoff":  dict(top=(1.00, 0.86, 0.66), bot=(0.99, 0.76, 0.56), floor=(0.76, 0.56, 0.34), buzz=0.3),
}


def _bag(ctx, cx, cy, s, gape=1.0):
    """Burlap sack; gape 0=cinched shut .. 1=wide open mouth."""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    def _body():
        ctx.move_to(-70, -60)
        ctx.curve_to(-96, 20, -70, 110, 0, 110)
        ctx.curve_to(70, 110, 96, 20, 70, -60)
        ctx.curve_to(40, -70, -40, -70, -70, -60); ctx.close_path()
    # body
    _body(); D.fill_stroke(ctx, BURLAP, lw=7)
    # burlap weave, clipped to the sack
    ctx.save(); _body(); ctx.clip()
    ctx.set_source_rgba(*BURLAP_D, 0.5); ctx.set_line_width(2)
    for i in range(-10, 11):
        ctx.move_to(i * 16, -70); ctx.line_to(i * 16, 115); ctx.stroke()
        ctx.move_to(-96, i * 16 + 20); ctx.line_to(96, i * 16 + 20); ctx.stroke()
    ctx.restore()
    # gathered neck + drawstring
    w = lerp(22, 66, gape)
    ctx.move_to(-70, -60); ctx.curve_to(-30, -92, 30, -92, 70, -60)
    ctx.curve_to(w, -70, -w, -70, -70, -60); ctx.close_path()
    D.fill_stroke(ctx, BURLAP_D, lw=6)
    ctx.save(); ctx.translate(0, -66); ctx.scale(1.0, 0.4)
    ctx.arc(0, 0, w, 0, 2 * math.pi); D.fill_stroke(ctx, (0.30, 0.22, 0.16), lw=5); ctx.restore()
    for sgn in (-1, 1):
        ctx.move_to(sgn * (w - 6), -66); ctx.curve_to(sgn * 70, -58, sgn * 78, -30, sgn * 60, -18)
        ctx.set_source_rgb(0.42, 0.30, 0.20); ctx.set_line_width(6); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def _cat(ctx, cx, cy, s, rot=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    E.mini_pet(ctx, "cat", 1.0, s)
    ctx.restore()


def _bubble(ctx, cx, cy, s, txt="!"):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    D.rrect(ctx, -44, -34, 88, 60, 24); D.fill_stroke(ctx, (1.0, 0.99, 0.96), lw=5)
    ctx.move_to(-10, 22); ctx.line_to(2, 44); ctx.line_to(12, 22); ctx.close_path()
    D.fill_stroke(ctx, (1.0, 0.99, 0.96), lw=5)
    D.text(ctx, txt, 0, 10, 40, (0.95, 0.44, 0.40), WHITE, sw=0)
    ctx.restore()


def _secrets(ctx, t, cx, cy, n, buzz):
    if buzz <= 0:
        return
    for i in range(n):
        ph = (t * 0.7 + i / float(n)) % 1.0
        a = i * 2.4
        x = cx + math.cos(a) * (120 + 150 * ph)
        y = cy - 40 - 150 * ph
        sc = (0.5 + 0.4 * (1 - ph)) * buzz
        if sc > 0.08:
            _bubble(ctx, x, y, sc, "!" if i % 2 else "?")


def paint_back(ctx, t, act, P):
    D.vgrad(ctx, P["top"], P["bot"], 0, H)
    E.ground(ctx, P["floor"])
    # baseboard line for a room feel
    ctx.move_to(0, GROUND_Y); ctx.line_to(W, GROUND_Y)
    ctx.set_source_rgba(*INK, 0.18); ctx.set_line_width(5); ctx.stroke()
    if act == "gag":
        _cat(ctx, W / 2, 628, 2.2)                 # cat peeking...
        _bag(ctx, W / 2, 762, 1.25, gape=0.45)     # ...out of the sack
    elif act == "hook":
        _bag(ctx, W / 2, 870, 0.95, gape=1.0)
        leap = 170 + 40 * math.sin(t * 3)
        _cat(ctx, W / 2, 870 - leap, 1.7, rot=0.15 * math.sin(t * 4))
        _secrets(ctx, t, W / 2, 850, 6, P["buzz"])
    elif act == "explain":
        h0 = E._TL.act_start("explain") or t
        aa = ease_out_back(prog(t, h0 - 0.1, h0 + 0.9))
        E.signboard(ctx, W / 2, 500, [("SECRET'S OUT!", 50, (0.92, 0.46, 0.42))], a=aa, w=560)
        _secrets(ctx, t, W / 2, 640, 5, P["buzz"] * aa)


def stage_duo(ctx, t, act, beat):
    bounce = -abs(math.sin((t / beat) % 1.0 * math.pi))
    if act == "gag":
        E.bruno(ctx, t, "shock", "both_up", (0.3, -0.4), dx=-10)
        E.kiki(ctx, t, "meh", "present", (-0.3, 0.0))
    elif act == "hook":
        sway = 15 * math.sin(t * 1.8)
        E.bruno(ctx, t, "excited", "wave", (0, -0.1), dy=bounce * 16, dx=-sway)
        E.kiki(ctx, t, "excited", "both_up", (0, -0.1), dy=bounce * 16, dx=sway)
    elif act == "explain":
        E.bruno(ctx, t, "happy", "chin", (0.3, 0), scale=0.92, dx=-150, dy=12)
        E.kiki(ctx, t, "wise", "point", (0.35, -0.1), scale=0.92, dx=150, dy=12)
    else:  # payoff
        _bag(ctx, 110, GROUND_Y - 2, 0.42, gape=1.0)           # empty sack, left behind
        _cat(ctx, 215, GROUND_Y - 24, 1.18, rot=0.0)           # cat, free and content
        sway = 8 * math.sin(t * 1.3)
        E.bruno(ctx, t, "happy", "wave", (0.2, 0), dy=bounce * 9, dx=-sway)
        E.kiki(ctx, t, "happy", "up", (0, 0), dy=bounce * 10, dx=sway)
