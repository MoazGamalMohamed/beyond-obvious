"""IZ-038 'spill the beans' - gag: Bruno tips a giant jar and beans flood the pantry floor."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.96, 0.90, 0.80), bot=(0.90, 0.82, 0.70), floor=(0.60, 0.44, 0.32), glow=0.0),
    "hook":    dict(top=(0.98, 0.78, 0.56), bot=(0.94, 0.62, 0.42), floor=(0.56, 0.38, 0.26), glow=1.0),
    "explain": dict(top=(0.90, 0.86, 0.98), bot=(0.80, 0.74, 0.94), floor=(0.50, 0.44, 0.60), glow=0.4),
    "payoff":  dict(top=(0.98, 0.86, 0.92), bot=(0.94, 0.74, 0.84), floor=(0.62, 0.46, 0.56), glow=0.9),
}
BEAN = (0.66, 0.30, 0.20)


def bean(ctx, x, y, s=1.0, ang=0.0, col=BEAN):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.save(); ctx.scale(22, 14); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, col, lw=3 / max(0.4, s))
    ctx.save(); ctx.scale(8, 4); ctx.arc(-1.2, -1.0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    ctx.restore()


def jar(ctx, x, y, ang, fill=0.6):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    D.rrect(ctx, -150, -360, 300, 360, 50); D.fill_stroke(ctx, (0.84, 0.94, 0.98), lw=8)
    ctx.save(); D.rrect(ctx, -142, -352, 284, 344, 44); ctx.clip()
    for i in range(70):
        bx, by = -120 + (i * 53) % 250, -20 - (i * 37) % int(330 * fill)
        bean(ctx, bx, by, 1.0, i)
    ctx.restore()
    D.rrect(ctx, -110, -400, 220, 50, 14); D.fill_stroke(ctx, (0.86, 0.32, 0.28), lw=7)
    D.text(ctx, "BEANS", 0, -150, 52, INK, WHITE, sw=0)
    ctx.restore()


def flood(ctx, t, x0, n=60, spread=520):
    for i in range(n):
        ph = ((t * 0.9 + i * 0.137) % 1.0)
        x = x0 - ph * spread * (0.5 + (i % 7) / 7)
        y = GROUND_Y - 16 - 40 * math.sin(ph * math.pi) * (i % 3 == 0) - (i % 5) * 6
        bean(ctx, x, y, 0.9, i + t * 3)
    for i in range(46):   # the settled pile
        bean(ctx, 120 + (i * 41) % 560, GROUND_Y - 12 - (i % 4) * 18, 0.95, i * 1.7)


def envelope(ctx, t, a):
    ctx.save(); ctx.translate(W / 2, 780); ctx.scale(a, a); ctx.rotate(-0.05)
    D.rrect(ctx, -200, -120, 400, 240, 18); D.fill_stroke(ctx, WHITE, lw=7)
    op = 0.5 + 0.5 * math.sin(t * 2.0)
    ctx.move_to(-200, -120); ctx.line_to(0, -120 + 150 * (1 - op) - 60 * op); ctx.line_to(200, -120)
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    D.label(ctx, "TOP SECRET", 0, 60, 40, WHITE, (0.86, 0.30, 0.30))
    ctx.restore()


def giftbox(ctx, t, x, y, open_):
    D.rrect(ctx, x - 120, y - 200, 240, 200, 16); D.fill_stroke(ctx, (0.40, 0.70, 0.96), lw=7)
    ctx.rectangle(x - 20, y - 200, 40, 200); ctx.set_source_rgb(1.0, 0.84, 0.30); ctx.fill()
    ctx.save(); ctx.translate(x - 130, y - 210); ctx.rotate(-0.9 * open_)
    D.rrect(ctx, 0, -40, 260, 44, 12); D.fill_stroke(ctx, (0.40, 0.70, 0.96), lw=7); ctx.restore()
    for k in range(12):
        a = -math.pi / 2 + (k - 5.5) * 0.18
        r = 90 + 220 * open_ * (0.6 + 0.4 * ((k * 7) % 5) / 5)
        ctx.rectangle(x + r * math.cos(a), y - 220 + r * math.sin(a), 16, 24)
        ctx.set_source_rgb(*[(1.0, 0.5, 0.6), (1.0, 0.84, 0.3), (0.4, 0.9, 0.8)][k % 3]); ctx.fill()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=True)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for yy in (420, 640):   # pantry shelves with small jars
            D.rrect(ctx, 40, yy, W - 80, 22, 6); D.fill_stroke(ctx, (0.62, 0.44, 0.30), lw=5)
            for k in range(5):
                D.rrect(ctx, 80 + k * 190, yy - 110, 100, 110, 20); D.fill_stroke(ctx, (0.88, 0.94, 0.98), lw=5)
    elif act == "hook":
        for i in range(14):
            b = abs(math.sin((t / beat) * math.pi + i * 0.5))
            bean(ctx, 60 + i * 72, 760 - 160 * b, 1.6, t * 2 + i)
    elif act == "explain":
        C.sign(ctx, t, "TELL A SECRET", (0.48, 0.32, 0.80))
        if C.pop(t) > 0.05:
            envelope(ctx, t, C.pop(t))
    else:
        giftbox(ctx, t, 880, GROUND_Y - 10, 0.5 + 0.5 * math.sin(t * 1.5))


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        g0 = E._TL.act_start("gag") or 0.0
        tip = min(1.0, 0.75 + 0.25 * math.sin(2.0 * (t - g0)))
        flood(ctx, t, 760)
        jar(ctx, 820, GROUND_Y - 20, -1.25 * tip)
        E.bruno(ctx, t, "shock", "both_up", (0.8, 0.2), dx=-70)
        C.burst(ctx, 640, 640, 96, "OOPS!", 40)
        E.kiki(ctx, t, "panic", "both_up", (-0.6, 0.2), dx=280, dy=-660, scale=0.6)
    else:
        C.rest(ctx, t, act, beat)
