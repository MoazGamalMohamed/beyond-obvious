"""IZ-024 'a fish out of water' - gag: at a fancy party Bruno flops on the floor like a fish."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.36, 0.20, 0.32), bot=(0.52, 0.30, 0.42), floor=(0.76, 0.20, 0.26), glow=0.0),
    "hook":    dict(top=(0.30, 0.22, 0.42), bot=(0.46, 0.32, 0.56), floor=(0.74, 0.22, 0.30), glow=1.0),
    "explain": dict(top=(0.94, 0.90, 0.96), bot=(0.86, 0.80, 0.92), floor=(0.62, 0.40, 0.48), glow=0.4),
    "payoff":  dict(top=(1.00, 0.92, 0.80), bot=(0.98, 0.84, 0.66), floor=(0.76, 0.24, 0.28), glow=0.9),
}
GOLD = (0.98, 0.80, 0.36)


def _hall(ctx, t):
    for x in (70, 1010):
        D.rrect(ctx, x - 45, 360, 90, GROUND_Y - 360, 10); D.fill_stroke(ctx, (0.96, 0.92, 0.86), lw=6)
        D.rrect(ctx, x - 65, 340, 130, 40, 8); D.fill_stroke(ctx, (0.96, 0.92, 0.86), lw=6)
    ctx.move_to(W / 2, 0); ctx.line_to(W / 2, 360); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(W / 2 - 160, 400); ctx.curve_to(W / 2 - 120, 480, W / 2 + 120, 480, W / 2 + 160, 400); ctx.close_path()
    D.fill_stroke(ctx, GOLD, lw=6)
    for k in range(7):
        x = W / 2 - 150 + 50 * k
        sw = 0.6 + 0.4 * math.sin(t * 3 + k)
        C.drop(ctx, x, 470 + 10 * (k % 2), 0.7, (0.86, 0.94, 1.0), a=sw)


def _bowl(ctx, t, x, y, beat=None, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -26, 0, 52, 180, 8); D.fill_stroke(ctx, GOLD, lw=5)
    ctx.arc(0, -80, 110, 0, 2 * math.pi); ctx.set_source_rgba(0.70, 0.88, 1.0, 0.85); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    fx = 30 * math.sin(t * 1.6)
    ctx.save(); ctx.translate(fx, -70); ctx.scale(-1 if math.cos(t * 1.6) < 0 else 1, 1)
    ctx.save(); ctx.scale(1.4, 1.0); ctx.arc(0, 0, 26, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, (1.0, 0.56, 0.20), lw=4)
    ctx.move_to(-34, 0); ctx.line_to(-62, -20); ctx.line_to(-62, 20); ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.56, 0.20), lw=4)
    ctx.arc(18, -6, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()
    if beat:
        sp = max(0.0, math.cos((t / beat) % 1.0 * 2 * math.pi))
        for k in range(6):
            a = k * math.pi / 3 + t
            ctx.arc(140 * math.cos(a), -80 + 140 * math.sin(a), 8 * sp + 2, 0, 2 * math.pi)
            ctx.set_source_rgba(1.0, 0.96, 0.70, sp); ctx.fill()
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P)
    beat = 60.0 / E._TL.bpm
    if act == "explain":
        C.sign(ctx, t, "FEELING OUT OF PLACE", (0.62, 0.36, 0.70), w=740)
        if C.pop(t) > 0.05:
            _bowl(ctx, t, W / 2, 800, s=C.pop(t))
        return
    _hall(ctx, t)
    _bowl(ctx, t, 930, 1110, beat if act == "hook" else None, 0.75)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        flop = abs(math.sin(t * 4.5))
        px, py = BRUNO_X + 110, GROUND_Y - 30 * flop
        C.tilted(ctx, -1.35 + 0.12 * flop, px, py,
                 lambda: E.bruno(ctx, t, "panic", "both_up", (0.2, -0.8), dx=110, dy=-30 * flop))
        C.burst(ctx, 520, 860, 72, "FLOP!", 34, fill=(0.80, 0.92, 1.0), col=(0.20, 0.40, 0.80))
        E.kiki(ctx, t, "shock", "both_up", (-0.6, 0.4), dx=40)
    elif act == "payoff":
        E.bruno(ctx, t, "happy", "chin", (0.3, 0), dx=-20)
        E.kiki(ctx, t, "happy", "wave", (-0.3, 0))
    else:
        C.rest(ctx, t, act, beat)
