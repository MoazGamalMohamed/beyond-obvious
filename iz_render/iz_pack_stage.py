"""IZ-004 'break a leg' — scene pack (theater stage).

gag    = Bruno panics, picturing a real broken leg (thought bubble, bandaged limb)
hook   = spotlights blaze, curtains part, a star bursts; both perform
explain= Kiki under a single spotlight, a GOOD LUCK banner from 'days of old'
payoff = curtain call: bouquet, falling stars, a bow; recap card
"""
import math, cairo
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X, KIKI_X, prog, ease, ease_out_back, lerp
import draw as D
import idiomzoo as IZ
from draw import INK, WHITE

VELVET = (0.62, 0.10, 0.16)
VELVET_D = (0.44, 0.06, 0.12)
GOLD = (0.95, 0.76, 0.30)

PALETTE = {
    "gag":     dict(top=(0.22, 0.10, 0.20), bot=(0.14, 0.07, 0.15), floor=(0.40, 0.26, 0.18), glow=0.15),
    "hook":    dict(top=(0.34, 0.12, 0.26), bot=(0.20, 0.08, 0.18), floor=(0.52, 0.34, 0.22), glow=1.0),
    "explain": dict(top=(0.26, 0.12, 0.24), bot=(0.16, 0.08, 0.16), floor=(0.46, 0.30, 0.20), glow=0.55),
    "payoff":  dict(top=(0.40, 0.16, 0.30), bot=(0.24, 0.10, 0.20), floor=(0.56, 0.38, 0.24), glow=0.85),
}


def _stage_floor(ctx, col):
    ctx.rectangle(0, GROUND_Y, W, H - GROUND_Y); ctx.set_source_rgb(*col); ctx.fill()
    ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(3)
    for x in range(0, W + 1, 120):
        ctx.move_to(x, GROUND_Y); ctx.line_to(W / 2 + (x - W / 2) * 2.4, H); ctx.stroke()
    ctx.move_to(0, GROUND_Y + 6); ctx.line_to(W, GROUND_Y + 6); ctx.set_line_width(5); ctx.stroke()


def _curtains(ctx, open_amt):
    # gold valance across the top
    D.rrect(ctx, -20, -20, W + 40, 120, 20); D.fill_stroke(ctx, GOLD, lw=6)
    for i in range(0, W + 60, 70):
        ctx.arc(i, 100, 34, 0, math.pi); ctx.set_source_rgb(*VELVET_D); ctx.fill()
    # side drapes; open_amt 0=closed .. 1=wide
    halfgap = lerp(120, 430, open_amt)
    for side in (-1, 1):
        x0 = W / 2 + side * halfgap
        outer = 0 if side < 0 else W
        ctx.move_to(outer, 60)
        for k in range(0, 9):
            yy = 60 + k * (H / 8)
            bow = 46 * math.sin(k * 0.9) * (1 - open_amt * 0.4)
            ctx.line_to(x0 + side * bow, yy)
        ctx.line_to(outer, H); ctx.close_path()
        g = cairo.LinearGradient(outer, 0, x0, 0)
        g.add_color_stop_rgb(0, *VELVET_D); g.add_color_stop_rgb(1, *VELVET)
        ctx.set_source(g); ctx.fill()
        # vertical pleats
        for k in range(1, 6):
            px = lerp(outer, x0, k / 6.0)
            ctx.move_to(px, 70)
            for j in range(0, 9):
                ctx.line_to(px + 10 * math.sin(j * 1.3 + k), 70 + j * (H / 8))
            ctx.set_source_rgba(*INK, 0.18); ctx.set_line_width(5); ctx.stroke()


def _spotlight(ctx, x, top_y, glow):
    if glow <= 0:
        return
    g = cairo.LinearGradient(x, top_y, x, GROUND_Y + 40)
    g.add_color_stop_rgba(0, 1.0, 0.96, 0.75, 0.0)
    g.add_color_stop_rgba(1, 1.0, 0.95, 0.70, 0.22 * glow)
    ctx.move_to(x, top_y); ctx.line_to(x - 150, GROUND_Y + 40); ctx.line_to(x + 150, GROUND_Y + 40); ctx.close_path()
    ctx.set_source(g); ctx.fill()
    ctx.arc(x, GROUND_Y - 30, 180, 0, 2 * math.pi)
    ctx.set_source_rgba(1.0, 0.95, 0.72, 0.10 * glow); ctx.fill()


def _footlights(ctx, glow):
    for i in range(70, W, 95):
        ctx.arc(i, GROUND_Y + 4, 13, 0, 2 * math.pi)
        ctx.set_source_rgb(*GOLD); ctx.fill()
        ctx.arc(i, GROUND_Y + 4, 24, 0, 2 * math.pi)
        ctx.set_source_rgba(1.0, 0.9, 0.5, 0.25 * max(glow, 0.3)); ctx.fill()


def _star(ctx, cx, cy, s, rot=0.0, col=GOLD):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    for i in range(10):
        a = i * math.pi / 5 - math.pi / 2
        r = 40 if i % 2 == 0 else 17
        (ctx.move_to if i == 0 else ctx.line_to)(r * math.cos(a), r * math.sin(a))
    ctx.close_path(); D.fill_stroke(ctx, col, lw=5); ctx.restore()


def _bouquet(ctx, cx, cy, s):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    for a, L in ((-0.5, 70), (0, 80), (0.5, 70)):
        ctx.move_to(0, 60); ctx.line_to(math.sin(a) * L, 60 - math.cos(a) * L)
        ctx.set_source_rgb(0.30, 0.52, 0.26); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()
    for a, L, col in ((-0.5, 70, (0.95, 0.42, 0.52)), (0, 82, (0.98, 0.72, 0.30)), (0.5, 70, (0.86, 0.46, 0.80))):
        fx, fy = math.sin(a) * L, 60 - math.cos(a) * L
        for k in range(5):
            ang = k * 2 * math.pi / 5
            ctx.arc(fx + 12 * math.cos(ang), fy + 12 * math.sin(ang), 11, 0, 2 * math.pi)
            D.fill_stroke(ctx, col, lw=3)
        ctx.arc(fx, fy, 8, 0, 2 * math.pi); D.fill_stroke(ctx, (0.99, 0.85, 0.42), lw=2)
    ctx.restore()


def _thought_leg(ctx, cx, cy, a):
    if a <= 0:
        return
    ctx.save(); ctx.translate(cx, cy); ctx.scale(a, a)
    for r, ox, oy in ((70, 0, 0), (26, -78, 58), (16, -104, 96)):
        ctx.arc(ox, oy, r, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.99, 0.96), lw=5)
    # bandaged limb inside the bubble
    ctx.save(); ctx.translate(0, -2); ctx.rotate(0.3)
    D.rrect(ctx, -16, -40, 32, 80, 14); D.fill_stroke(ctx, (0.95, 0.90, 0.80), lw=5)
    ctx.set_source_rgba(*INK, 0.55); ctx.set_line_width(5)
    for yy in (-26, -10, 6, 22):
        ctx.move_to(-16, yy); ctx.line_to(16, yy + 10); ctx.stroke()
    ctx.restore()
    # little pain sparks
    ctx.set_source_rgb(0.95, 0.36, 0.30); ctx.set_line_width(6); ctx.set_line_cap(1)
    for ax in (-46, 46):
        ctx.move_to(ax, -34); ctx.line_to(ax + (6 if ax < 0 else -6), -54); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, P):
    D.vgrad(ctx, P["top"], P["bot"], 0, H)
    _stage_floor(ctx, P["floor"])
    g = P["glow"]
    if act == "gag":
        _curtains(ctx, 0.08)
        _spotlight(ctx, W / 2, -10, g)
    elif act == "hook":
        _spotlight(ctx, BRUNO_X, -10, g); _spotlight(ctx, KIKI_X, -10, g)
        _curtains(ctx, 1.0)
        _footlights(ctx, g)
        _star(ctx, 150, 360, 0.9 + 0.3 * math.sin(t * 4), t * 1.2)
        _star(ctx, W - 160, 300, 0.7 + 0.25 * math.sin(t * 4 + 1), -t)
    elif act == "explain":
        _curtains(ctx, 0.65)
        _spotlight(ctx, W / 2, -10, g)
        h0 = E._TL.act_start("explain") or t
        aa = ease_out_back(prog(t, h0 - 0.1, h0 + 0.9))
        E.signboard(ctx, W / 2, 520, [("GOOD LUCK!", 58, VELVET)], a=aa, w=520, bg=(1.0, 0.96, 0.84))
        _star(ctx, W / 2 - 300, 520, 0.6 * aa, t); _star(ctx, W / 2 + 300, 520, 0.6 * aa, -t)
    else:  # payoff
        _curtains(ctx, 1.0)
        _spotlight(ctx, W / 2, -10, g)
        _footlights(ctx, g)
        for i in range(6):
            ph = (t * 0.5 + i / 6.0) % 1.0
            _star(ctx, 120 + i * 150, 120 + ph * 520, 0.34 + 0.06 * (i % 3), t + i)


def stage_duo(ctx, t, act, beat):
    bounce = -abs(math.sin((t / beat) % 1.0 * math.pi))
    if act == "gag":
        E.bruno(ctx, t, "panic", "both_up", (0.3, -0.2), dx=-20)
        _thought_leg(ctx, BRUNO_X + 70, GROUND_Y - 430, ease_out_back(prog(t, 0.4, 1.4)))
        E.kiki(ctx, t, "meh", "present", (-0.3, 0.0))
    elif act == "hook":
        sway = 16 * math.sin(t * 1.8)
        E.bruno(ctx, t, "excited", "both_up", (0, -0.1), dy=bounce * 18, dx=-sway)
        E.kiki(ctx, t, "excited", "wave", (0, -0.1), dy=bounce * 18, dx=sway)
    elif act == "explain":
        E.bruno(ctx, t, "happy", "chin", (0.3, 0), scale=0.92, dx=-150, dy=12)
        E.kiki(ctx, t, "wise", "point", (0.35, -0.1), scale=0.92, dx=150, dy=12)
    else:  # payoff
        _bouquet(ctx, 235, GROUND_Y + 30, 0.72 + 0.04 * math.sin(t * 3))
        sway = 8 * math.sin(t * 1.3)
        E.bruno(ctx, t, "happy", "wave", (0.2, 0), dy=bounce * 9, dx=-sway)
        E.kiki(ctx, t, "excited", "both_up", (0, 0), dy=bounce * 11, dx=sway)
