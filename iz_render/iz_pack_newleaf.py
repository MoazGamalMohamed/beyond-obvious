"""IZ-036 'turn over a new leaf' - gag: Bruno flips a giant autumn leaf over; the payoff is a New Year fresh start."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.98, 0.86, 0.66), bot=(0.96, 0.78, 0.56), floor=(0.56, 0.44, 0.30), glow=0.0),
    "hook":    dict(top=(1.00, 0.80, 0.58), bot=(0.98, 0.70, 0.50), floor=(0.58, 0.44, 0.30), glow=1.0),
    "explain": dict(top=(0.90, 0.96, 0.88), bot=(0.80, 0.92, 0.78), floor=(0.50, 0.46, 0.32), glow=0.4),
    "payoff":  dict(top=(0.12, 0.14, 0.34), bot=(0.24, 0.24, 0.48), floor=(0.30, 0.42, 0.30), glow=0.9),
}
AUTUMN = ((0.96, 0.52, 0.20), (0.92, 0.36, 0.24), (0.98, 0.74, 0.26))
FRESH = (0.42, 0.78, 0.36)


def leaf(ctx, x, y, s=1.0, ang=0.0, col=AUTUMN[0], flip=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s * flip, s)
    ctx.move_to(0, 60); ctx.curve_to(-120, 0, -100, -160, 0, -230); ctx.curve_to(100, -160, 120, 0, 0, 60); ctx.close_path()
    D.fill_stroke(ctx, col, lw=6 / max(0.3, s))
    ctx.move_to(0, 90); ctx.line_to(0, -200)
    for k in range(4):
        yy = -30 - 40 * k
        ctx.move_to(0, yy); ctx.line_to(-56 + 8 * k, yy - 40); ctx.move_to(0, yy); ctx.line_to(56 - 8 * k, yy - 40)
    ctx.set_source_rgba(*INK, 0.55); ctx.set_line_width(5 / max(0.3, s)); ctx.stroke()
    ctx.restore()


def _swirl(ctx, t, n=9, beat=None):
    for i in range(n):
        ph = (t * 0.25 + i / n) % 1.0
        x = (i * 173 + 120 * math.sin(t * 0.8 + i)) % W
        y = 200 + 1000 * ph
        spin = t * (2 * math.pi / beat if beat else 1.5) + i
        leaf(ctx, x, y, 0.22, spin, AUTUMN[i % 3], flip=math.cos(spin * 0.7))


def _calendar(ctx, a):
    ctx.save(); ctx.translate(W / 2, 800); ctx.scale(a, a)
    D.rrect(ctx, -190, -170, 380, 340, 24); D.fill_stroke(ctx, WHITE, lw=7)
    D.rrect(ctx, -190, -170, 380, 90, 24); D.fill_stroke(ctx, (0.30, 0.62, 0.36), lw=7)
    D.text(ctx, "JAN", 0, -110, 50, WHITE, INK, sw=0)
    D.text(ctx, "1", 0, 90, 170, (0.30, 0.62, 0.36), WHITE, sw=0)
    ctx.restore()


def _firework(ctx, t, x, y, col, ph0):
    ph = (t * 0.6 + ph0) % 1.0
    r = 160 * math.sqrt(ph)
    for k in range(14):
        a = k * 2 * math.pi / 14
        ctx.move_to(x + 0.6 * r * math.cos(a), y + 0.6 * r * math.sin(a)); ctx.line_to(x + r * math.cos(a), y + r * math.sin(a))
    ctx.set_source_rgba(*col, 1 - ph); ctx.set_line_width(8); ctx.set_line_cap(1); ctx.stroke()


def _sprout(ctx, t, x, y, s=1.0):
    ctx.move_to(x, y); ctx.curve_to(x - 10, y - 60, x + 10, y - 110, x, y - 150 * s)
    ctx.set_source_rgb(0.30, 0.62, 0.32); ctx.set_line_width(10); ctx.stroke()
    leaf(ctx, x, y - 140 * s, 0.35 * s, -0.9 + 0.1 * math.sin(t * 2), FRESH)
    leaf(ctx, x, y - 140 * s, 0.35 * s, 0.9 - 0.1 * math.sin(t * 2), FRESH)


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        _swirl(ctx, t, 7)
    elif act == "hook":
        _swirl(ctx, t, 11, beat)
    elif act == "explain":
        C.sign(ctx, t, "A FRESH START", (0.30, 0.62, 0.36))
        if C.pop(t) > 0.05:
            _calendar(ctx, C.pop(t))
    else:
        C.stars(ctx, t, None, n=24, y1=1100)
        for k, (x, y, col) in enumerate(((180, 900, (1.0, 0.84, 0.30)), (900, 880, (0.50, 0.90, 1.0)), (540, 980, (1.0, 0.50, 0.60)))):
            _firework(ctx, t, x, y, col, k / 3)
        _sprout(ctx, t, 980, GROUND_Y, 1.0)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        g0 = E._TL.act_start("gag") or 0.0
        f = math.cos(2.2 * (t - g0 - 1.0))   # full autumn side facing us on the cover frame
        col = AUTUMN[0] if f > 0 else FRESH
        E.bruno(ctx, t, "excited", "both_up", (0.7, -0.6), dx=-60)
        leaf(ctx, 640, GROUND_Y - 40, 1.6, 0.15, col, flip=max(0.06, abs(f)) * (1 if f > 0 else -1))
        C.burst(ctx, 860, 800, 70, "FLIP!", 36)
        E.kiki(ctx, t, "happy", "chin", (-0.6, 0.2), dx=250, scale=0.8)
    else:
        C.rest(ctx, t, act, beat)
