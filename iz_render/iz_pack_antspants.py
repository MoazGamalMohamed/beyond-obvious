"""IZ-026 'ants in your pants' - gag: at a picnic, Bruno hops and wiggles, sure real ants are in his shorts."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.80, 0.92, 1.00), bot=(0.74, 0.90, 0.84), floor=(0.48, 0.70, 0.38), glow=0.0),
    "hook":    dict(top=(0.86, 0.94, 1.00), bot=(0.76, 0.92, 0.74), floor=(0.46, 0.68, 0.36), glow=1.0),
    "explain": dict(top=(0.98, 0.94, 0.84), bot=(0.94, 0.88, 0.72), floor=(0.50, 0.68, 0.40), glow=0.4),
    "payoff":  dict(top=(1.00, 0.92, 0.78), bot=(0.98, 0.84, 0.64), floor=(0.48, 0.68, 0.38), glow=0.9),
}
SHORTS = (0.36, 0.52, 0.90)


def ant(ctx, x, y, s=1.0, ph=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in (-1, 0, 1):
        ctx.move_to(k * 10, 0); ctx.line_to(k * 10 + 10 * math.sin(ph * 12 + k), 14)
        ctx.move_to(k * 10, 0); ctx.line_to(k * 10 - 10 * math.sin(ph * 12 + k), -14)
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    for cx, r in ((-18, 9), (0, 8), (20, 11)):
        ctx.arc(cx, 0, r, 0, 2 * math.pi); ctx.set_source_rgb(0.20, 0.12, 0.10); ctx.fill()
    ctx.restore()


def _blanket(ctx):
    ctx.move_to(120, GROUND_Y + 40); ctx.line_to(960, GROUND_Y + 40); ctx.line_to(1060, GROUND_Y + 190); ctx.line_to(20, GROUND_Y + 190)
    ctx.close_path(); ctx.set_source_rgb(0.94, 0.36, 0.36); ctx.fill()
    for i in range(12):
        ctx.rectangle(40 + i * 84, GROUND_Y + 40 + (i % 2) * 75, 84, 75); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()


def _basket(ctx, x, y):
    ctx.arc(x, y - 120, 80, math.pi, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    D.rrect(ctx, x - 110, y - 130, 220, 130, 24); D.fill_stroke(ctx, (0.86, 0.62, 0.36), lw=7)
    for k in range(3):
        ctx.move_to(x - 100, y - 100 + k * 34); ctx.line_to(x + 100, y - 100 + k * 34)
    ctx.set_source_rgba(*INK, 0.3); ctx.set_line_width(4); ctx.stroke()


def _shorts(ctx, t, dx, dy):
    x, y = C.bruno_at(t, 0, 0, dx=dx, dy=dy)
    s = 1.06
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-122, -96); ctx.line_to(122, -96); ctx.line_to(112, -12); ctx.line_to(8, -12); ctx.line_to(0, -40)
    ctx.line_to(-8, -12); ctx.line_to(-112, -12); ctx.close_path(); D.fill_stroke(ctx, SHORTS, lw=6)
    ctx.move_to(-122, -86); ctx.line_to(122, -86); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    return x, y


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    C.sun(ctx, t, 900, 380, 80)
    beat = 60.0 / E._TL.bpm
    if act == "explain":
        C.sign(ctx, t, "CAN'T SIT STILL", (0.86, 0.40, 0.30))
        if C.pop(t) > 0.05:
            for k in range(4):
                ant(ctx, W / 2 - 255 + 170 * k, 800 + 24 * math.sin(t * 4 + k), 1.8, t + k)
        return
    _blanket(ctx)
    _basket(ctx, 930, GROUND_Y + 40)
    if act == "hook":
        for k in range(8):
            x = (k * 150 + t * 120) % (W + 150) - 75
            ant(ctx, x, GROUND_Y + 120 - 8 * abs(math.sin((t / beat + k * 0.25) * math.pi)), 1.5, t)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        hop = abs(math.sin(t * 6))
        wig = 0.12 * math.sin(t * 12)
        dy = -70 * hop
        def b():
            E.bruno(ctx, t, "panic", "both_up", (0.0, -0.6), dx=-20, dy=dy)
            x, y = _shorts(ctx, t, -20, dy)
            for k in range(2):
                ant(ctx, x - 50 + 100 * k, y - 58 + 8 * math.sin(t * 9 + k), 1.1, t + k)
        C.tilted(ctx, wig, BRUNO_X - 20, GROUND_Y + dy, b)
        for k in range(3):
            ant(ctx, BRUNO_X - 300 + 110 * k + (t * 50) % 110, GROUND_Y + 90, 1.4, t + k)
        C.burst(ctx, BRUNO_X - 230, 880, 72, "EEK!", 38)
        E.kiki(ctx, t, "sly", "chin", (-0.6, -0.2), dx=60)
    elif act == "payoff":
        ph = math.sin(t * 2 * math.pi / beat)
        C.tilted(ctx, 0.18 * ph, BRUNO_X, GROUND_Y, lambda: E.bruno(ctx, t, "excited", "both_up", (0, -0.2), dy=-24 * abs(ph)))
        E.kiki(ctx, t, "happy", "up", (-0.3, 0), dy=-14 * abs(ph))
    else:
        C.rest(ctx, t, act, beat)
