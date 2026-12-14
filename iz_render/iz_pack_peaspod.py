"""IZ-080 'two peas in a pod' - gag: Bruno paints himself green and squeezes into a giant pea pod next to Kiki;
they wobble round the garden and a chef with a pot wants pea soup. Explain: two friends who are just the same,
always together (matching pair). Payoff: peas raining, the duo side by side."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.74, 0.90, 0.98), bot=(0.92, 0.98, 0.96), floor=(0.52, 0.40, 0.28), glow=0.0),
    "hook":    dict(top=(0.52, 0.84, 0.46), bot=(0.80, 0.96, 0.66), floor=(0.36, 0.60, 0.30), glow=1.0),
    "explain": dict(top=(0.98, 0.80, 0.56), bot=(1.00, 0.93, 0.78), floor=(0.60, 0.50, 0.36), glow=0.4),
    "payoff":  dict(top=(0.70, 0.90, 0.60), bot=(0.90, 0.98, 0.80), floor=(0.44, 0.62, 0.34), glow=0.9),
}
POD = (0.40, 0.72, 0.32)
GREEN = (0.56, 0.90, 0.44)


def pod_back(ctx, cx, y, w, h):
    ctx.move_to(cx - w / 2, y); ctx.curve_to(cx - w / 2 + 60, y - h * 1.3, cx + w / 2 - 60, y - h * 1.3, cx + w / 2, y)
    ctx.curve_to(cx + w / 3, y + h * 0.35, cx - w / 3, y + h * 0.35, cx - w / 2, y); ctx.close_path()
    D.fill_stroke(ctx, (0.62, 0.86, 0.50), lw=8)


def pod_front(ctx, cx, y, w, h):
    ctx.move_to(cx - w / 2 - 20, y - 20); ctx.curve_to(cx - w / 4, y + h * 0.15, cx + w / 4, y + h * 0.15, cx + w / 2 + 20, y - 20)
    ctx.curve_to(cx + w / 3, y + h * 0.55, cx - w / 3, y + h * 0.55, cx - w / 2 - 20, y - 20); ctx.close_path()
    D.fill_stroke(ctx, POD, lw=8)
    ctx.move_to(cx + w / 2 + 10, y - 20); ctx.curve_to(cx + w / 2 + 60, y - 60, cx + w / 2 + 40, y - 120, cx + w / 2 + 80, y - 150)
    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke_preserve()
    ctx.set_source_rgb(*POD); ctx.set_line_width(8); ctx.stroke()


def chef(ctx, x, y, t):
    D.rrect(ctx, x - 80, y - 330, 160, 300, 40); D.fill_stroke(ctx, WHITE, lw=6)   # chef's coat
    for k in range(3):
        C.disc(ctx, x, y - 280 + 60 * k, 8, INK, lw=0)
    C.disc(ctx, x, y - 380, 62, (0.98, 0.80, 0.64), lw=6)   # head
    for sx in (-1, 1):
        C.disc(ctx, x + sx * 22, y - 392, 7, INK, lw=0)
    ctx.move_to(x - 34, y - 356); ctx.curve_to(x - 14, y - 340, x + 14, y - 340, x + 34, y - 356)
    ctx.set_source_rgb(0.40, 0.26, 0.16); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()   # moustache
    ctx.save(); ctx.translate(x, y)
    D.rrect(ctx, -110, -60, 220, 120, 24); D.fill_stroke(ctx, (0.60, 0.62, 0.68), lw=6)   # soup pot
    D.rrect(ctx, -130, -76, 260, 30, 10); D.fill_stroke(ctx, (0.70, 0.72, 0.78), lw=6)
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1.0
        ctx.move_to(-50 + 50 * k, -90 - 100 * ph); ctx.curve_to(-30 + 50 * k, -110 - 100 * ph, -70 + 50 * k, -140 - 100 * ph, -50 + 50 * k, -160 - 100 * ph)
        ctx.set_source_rgba(1, 1, 1, 1 - ph); ctx.set_line_width(8); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()
    D.rrect(ctx, x - 50, y - 500, 100, 80, 16); D.fill_stroke(ctx, WHITE, lw=6)   # chef hat
    for dx in (-40, 0, 40):
        C.disc(ctx, x + dx, y - 520, 38, WHITE, lw=6)
    ctx.rectangle(x - 46, y - 480, 92, 50); ctx.set_source_rgb(*WHITE); ctx.fill()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for x in range(0, W, 70):   # garden fence
            D.rrect(ctx, x + 8, 880, 50, 220, 8); D.fill_stroke(ctx, (0.98, 0.96, 0.90), lw=5)
        ctx.rectangle(0, 940, W, 24); ctx.rectangle(0, 1040, W, 24); ctx.set_source_rgb(0.98, 0.96, 0.90); ctx.fill()
        for x in range(60, W, 160):
            for k in range(3):
                C.disc(ctx, x + 30 * k - 30, 1110 - 20 * (k % 2), 28, (0.40, 0.72, 0.34), lw=5)
    elif act == "hook":
        for i in range(7):
            b = abs(math.sin((t / beat) * math.pi + i * 0.5))
            Q.pea(ctx, 100 + i * 147, 860 - 200 * b, 44)
    elif act == "explain":
        C.sign(ctx, t, "ALWAYS TOGETHER", (0.30, 0.62, 0.26))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            ctx.move_to(-300, 60); ctx.curve_to(-200, -150, 200, -150, 300, 60); ctx.curve_to(200, 150, -200, 150, -300, 60)
            ctx.close_path(); D.fill_stroke(ctx, (0.62, 0.86, 0.50), lw=8)
            for sx in (-1, 1):
                Q.pea(ctx, sx * 110, 30, 90)
                for ex in (-28, 28):
                    C.disc(ctx, sx * 110 + ex, 10, 12, INK, lw=0)
                ctx.arc(sx * 110, 40, 30, 0.15 * math.pi, 0.85 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            C.heart(ctx, 0, -150, 1.6 + 0.2 * math.sin(t * 6))
            ctx.restore()
    else:
        for i in range(18):
            ph = (t * 0.45 + i / 18) % 1.0
            Q.pea(ctx, (i * 151) % W, 560 + 640 * ph, 18)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        wob = 0.05 * math.sin(t * 3)
        cx, y = 520, GROUND_Y - 40
        def inside():
            pod_back(ctx, cx, y, 820, 240)
            Q.tinted(ctx, lambda: E.bruno(ctx, t, "excited", "both_up", (0.6, -0.2), dx=-60, dy=-60), GREEN, 0.85)
            Q.tinted(ctx, lambda: E.kiki(ctx, t, "happy", "both_up", (-0.6, -0.2), dx=-80, dy=-60), GREEN, 0.5)
            pod_front(ctx, cx, y, 820, 240)
        C.tilted(ctx, wob, cx, y, inside)
        chef(ctx, 940, GROUND_Y - 20, t)
        P.speech(ctx, 860, 680, "PEA SOUP?", size=44, tail=1)
    else:
        C.rest(ctx, t, act, beat)
