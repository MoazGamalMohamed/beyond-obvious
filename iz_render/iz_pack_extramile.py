"""IZ-045 'go the extra mile' - gag: Bruno breaks the finish tape and keeps sprinting toward a far
signpost that says EXTRA MILE while Kiki shouts that the race is over."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.46, 0.76, 0.98), bot=(0.80, 0.92, 1.00), floor=(0.86, 0.42, 0.32), glow=0.0),
    "hook":    dict(top=(0.42, 0.86, 0.66), bot=(0.80, 0.98, 0.76), floor=(0.40, 0.66, 0.34), glow=1.0),
    "explain": dict(top=(0.98, 0.92, 0.78), bot=(0.94, 0.84, 0.66), floor=(0.62, 0.48, 0.36), glow=0.4),
    "payoff":  dict(top=(1.00, 0.80, 0.46), bot=(1.00, 0.92, 0.70), floor=(0.86, 0.42, 0.32), glow=0.9),
}
TRACK = (0.86, 0.42, 0.32)


def lanes(ctx, t, speed=0.0):
    for i in range(4):   # lane lines
        y = GROUND_Y + 40 + i * 70
        ctx.move_to(0, y); ctx.line_to(W, y); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.set_line_width(6); ctx.stroke()
    for i in range(6):   # speed dashes scrolling left
        x = (W + 200 - ((t * speed + i * 230) % (W + 200)))
        ctx.move_to(x, GROUND_Y + 75 + (i % 3) * 70); ctx.rel_line_to(90, 0)
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(5); ctx.stroke()


def finish(ctx, x, broke=True):
    for px in (x - 210, x + 210):
        ctx.rectangle(px - 9, 760, 18, GROUND_Y - 760); D.fill_stroke(ctx, WHITE, lw=5)
    D.rrect(ctx, x - 250, 690, 500, 90, 16); D.fill_stroke(ctx, (0.18, 0.18, 0.24), lw=6)
    for k in range(10):   # checker strip
        ctx.rectangle(x - 240 + k * 48, 700, 24, 16); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    D.text(ctx, "FINISH", x, 762, 48, WHITE, INK, sw=0)
    if broke:   # snapped tape fluttering
        for sx in (-1, 1):
            ctx.move_to(x + sx * 210, 1040); ctx.curve_to(x + sx * 170, 1080, x + sx * 140, 1120, x + sx * 110, 1180)
            ctx.set_source_rgb(0.95, 0.26, 0.28); ctx.set_line_width(10); ctx.stroke()


def signpost(ctx, x, y, s=1.0, txt="EXTRA MILE"):
    ctx.rectangle(x - 10 * s, y, 20 * s, 260 * s); D.fill_stroke(ctx, (0.62, 0.44, 0.28), lw=5)
    D.rrect(ctx, x - 150 * s, y - 70 * s, 300 * s, 100 * s, 14 * s); D.fill_stroke(ctx, (0.30, 0.66, 0.40), lw=6)
    D.text(ctx, txt, x, y - 6 * s, 40 * s, WHITE, INK, sw=0)


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        lanes(ctx, t, speed=900)
        finish(ctx, 300)
        signpost(ctx, 890, 860, 0.9)
    elif act == "hook":
        C.sun(ctx, t, 540, 380, 120)
        for i in range(5):   # road to the horizon with mile markers sliding toward camera
            k = ((t / beat) * 0.25 + i / 5) % 1.0
            y = 760 + 520 * k * k
            signpost(ctx, 150 if i % 2 else 930, y - 120 * (1 - k), 0.35 + 0.65 * k, txt="+1 MILE")
    elif act == "explain":
        C.sign(ctx, t, "MORE THAN EXPECTED", (0.30, 0.66, 0.40), w=720)
        a = C.pop(t)
        if a > 0.05:   # broom + bucket: staying to help clean up
            ctx.save(); ctx.translate(560, 900); ctx.scale(a, a)
            ctx.rectangle(-60, -40, 120, 130); D.fill_stroke(ctx, (0.40, 0.62, 0.92), lw=6)
            ctx.move_to(-150, 90); ctx.line_to(-40, -240); ctx.set_source_rgb(0.62, 0.44, 0.28); ctx.set_line_width(14); ctx.stroke()
            ctx.restore()
    else:
        lanes(ctx, t)
        a = C.pop(t, "payoff")
        if a > 0.05:   # medal
            ctx.save(); ctx.translate(540, 560); ctx.scale(a, a)
            ctx.move_to(-50, -200); ctx.line_to(0, -60); ctx.line_to(50, -200); ctx.set_source_rgb(0.30, 0.50, 0.92); ctx.set_line_width(26); ctx.stroke()
            C.disc(ctx, 0, 0, 90, (1.0, 0.80, 0.26)); D.text(ctx, "+1", 0, 22, 70, INK, WHITE, sw=0)
            ctx.restore()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        run = 18 * math.sin(t * 14)   # running bob
        x = 60 + 160 * (0.5 + 0.5 * math.sin(t * 0.9 - 0.6))
        C.tilted(ctx, 0.22, E.BRUNO_X + x, GROUND_Y,
                 lambda: E.bruno(ctx, t, "excited", "both_up", (1.0, -0.1), dx=x, dy=-abs(run)))
        for i in range(3):   # speed lines behind him
            ctx.move_to(E.BRUNO_X + x - 200 - i * 30, 900 + i * 70); ctx.rel_line_to(-140, 0)
            ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()
        E.kiki(ctx, t, "shock", "both_up", (-0.6, -0.2), dx=-560, scale=0.78)
        C.burst(ctx, 230, 520, 100, "STOP?!", 40)
    else:
        C.rest(ctx, t, act, beat)
