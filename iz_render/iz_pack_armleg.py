"""IZ-014 'cost an arm and a leg' - gag: Bruno offers his own paw to pay for a toy."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.98, 0.90, 0.80), bot=(0.94, 0.80, 0.70), floor=(0.62, 0.46, 0.36), glow=0.0),
    "hook":    dict(top=(1.00, 0.86, 0.74), bot=(0.98, 0.74, 0.62), floor=(0.66, 0.48, 0.36), glow=1.0),
    "explain": dict(top=(0.90, 0.94, 0.86), bot=(0.82, 0.88, 0.78), floor=(0.60, 0.48, 0.36), glow=0.4),
    "payoff":  dict(top=(1.00, 0.92, 0.70), bot=(0.98, 0.82, 0.58), floor=(0.66, 0.50, 0.34), glow=0.8),
}


def _tag(ctx, t, x, y, txt, s=1.0, swing=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(swing * 0.25 * math.sin(t * 3 + x)); ctx.scale(s, s)
    ctx.move_to(0, -90); ctx.line_to(0, -40); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    D.rrect(ctx, -150, -40, 300, 110, 20); D.fill_stroke(ctx, (1.0, 0.96, 0.60), lw=6)
    D.text(ctx, txt, 0, 30, 42, (0.86, 0.22, 0.24), WHITE, sw=0)
    ctx.restore()


def _robot(ctx, t, x, y):
    D.rrect(ctx, x - 90, y - 120, 180, 160, 24); D.fill_stroke(ctx, (0.60, 0.72, 0.92), lw=7)
    D.rrect(ctx, x - 22, y - 160, 44, 50, 8); D.fill_stroke(ctx, (0.50, 0.60, 0.80), lw=6)
    D.rrect(ctx, x - 70, y - 280, 140, 130, 24); D.fill_stroke(ctx, (0.70, 0.80, 0.96), lw=7)
    for ex in (-30, 30):
        ctx.arc(x + ex, y - 220, 16, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(x, y - 310 + 6 * math.sin(t * 5), 14, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.40, 0.40), lw=4)


def _pig(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.3, 1.0); ctx.arc(0, 0, 90, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, (1.0, 0.70, 0.78), lw=7)
    D.rrect(ctx, -30, -100, 60, 14, 6); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(110, 0, 30, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.62, 0.72), lw=5)
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    D.rrect(ctx, 520, 860, 500, 120, 16); D.fill_stroke(ctx, (0.72, 0.52, 0.36), lw=7)   # shop counter
    if act in ("gag", "hook"):
        _robot(ctx, t, 770, 850)
        _tag(ctx, t, 770, 470, "1 ARM, 1 LEG", 1.0, swing=P["glow"] + 0.2)
    elif act == "explain":
        C.sign(ctx, t, "VERY EXPENSIVE", (0.86, 0.36, 0.36), y=500)
        if C.pop(t) > 0.05:
            _pig(ctx, 770, 760, 0.9)
    else:
        _robot(ctx, t, 770, 850)
        _pig(ctx, 330, 700, 0.8)


def stage_duo(ctx, t, act, beat):
    C.duo(ctx, t, act, beat, ("excited", "present", (0.6, 0), "shock", "both_up", (0.3, 0)), gag_dx=(-30, 60))
