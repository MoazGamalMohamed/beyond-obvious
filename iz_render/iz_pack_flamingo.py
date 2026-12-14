"""IZ-094 animal fact 'flamingos are pink from their food' - gag: by a sunset lagoon Bruno eats a whole bucket of
shrimp to turn pink, checks a mirror, still brown; a pink flamingo giggles. Explain: chicks hatch gray, then
shrimp and algae turn them pink. Payoff: a flock of flamingos."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.98, 0.70, 0.62), bot=(1.00, 0.88, 0.76), floor=(0.90, 0.80, 0.62), glow=0.0),
    "hook":    dict(top=(0.98, 0.50, 0.66), bot=(1.00, 0.78, 0.82), floor=(0.66, 0.30, 0.44), glow=1.0),
    "explain": dict(top=(0.50, 0.80, 0.86), bot=(0.78, 0.94, 0.96), floor=(0.36, 0.60, 0.66), glow=0.4),
    "payoff":  dict(top=(0.98, 0.62, 0.56), bot=(1.00, 0.84, 0.72), floor=(0.62, 0.74, 0.84), glow=0.9),
}
PINK = (0.98, 0.52, 0.64)
GRAY = (0.80, 0.80, 0.84)
SHRIMP = (0.98, 0.50, 0.40)


def flamingo(ctx, x, y, s=1.0, col=PINK, t=0.0, flip=1, one_leg=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(flip * s, s)
    ctx.move_to(0, 0); ctx.line_to(0, -200); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    if one_leg:
        ctx.move_to(0, -140); ctx.line_to(40, -110); ctx.line_to(4, -90); ctx.stroke()
    else:
        ctx.move_to(30, 0); ctx.line_to(30, -200); ctx.stroke()
    ctx.save(); ctx.translate(10, -250); ctx.scale(1.4, 0.9); ctx.arc(0, 0, 70, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, col, lw=6)
    ctx.move_to(70, -270); ctx.curve_to(150, -330, 40, -420, 90, -480)
    ctx.set_source_rgb(*INK); ctx.set_line_width(30); ctx.set_line_cap(1); ctx.stroke_preserve()
    ctx.set_source_rgb(*col); ctx.set_line_width(20); ctx.stroke()
    C.disc(ctx, 96, -496, 34, col, lw=6)
    C.disc(ctx, 104, -506, 7, INK, lw=0)
    ctx.move_to(124, -500); ctx.curve_to(160, -490, 166, -470, 150, -450); ctx.line_to(126, -478); ctx.close_path()
    D.fill_stroke(ctx, (0.24, 0.24, 0.26), lw=4)
    ctx.restore()


def shrimp(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.arc(0, 0, 30, math.pi * 0.1, math.pi * 1.3); ctx.set_source_rgb(*INK); ctx.set_line_width(24); ctx.set_line_cap(1); ctx.stroke_preserve()
    ctx.set_source_rgb(*SHRIMP); ctx.set_line_width(16); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 540, 980, 110, col=(1.0, 0.70, 0.40), rays=12)
        ctx.rectangle(0, 1000, W, 160); ctx.set_source_rgb(0.56, 0.74, 0.92); ctx.fill()
        for k in range(4):
            ctx.move_to(100 + 240 * k, 1060 + 6 * math.sin(t * 2 + k)); ctx.rel_line_to(90, 0)
        ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(6); ctx.stroke()
    elif act == "hook":
        for i in range(4):
            hop = abs(math.sin((t / beat) * math.pi + i * 0.7))
            flamingo(ctx, 150 + i * 260, 1080 - 60 * hop, 0.75, t=t)
    elif act == "explain":
        C.sign(ctx, t, "FOOD TURNS THEM PINK", (0.20, 0.50, 0.60), w=700)
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 0.8) / 2.0))
            ctx.save(); ctx.translate(540, 1000); ctx.scale(a, a)
            col = tuple(g + (p - g) * u for g, p in zip(GRAY, PINK))
            flamingo(ctx, 150, 60, 0.7, col=col, t=t)
            for k in range(4):
                shrimp(ctx, -170 + 60 * (k % 2), -420 + 70 * k, 0.9, k)
            C.disc(ctx, -60, -150, 30, (0.40, 0.72, 0.36), lw=4); C.disc(ctx, -20, -96, 22, (0.40, 0.72, 0.36), lw=4)
            D.label(ctx, "SHRIMP + ALGAE", -100, -510, 38, WHITE, (0.20, 0.50, 0.60))
            D.label(ctx, "GRAY", 150, -470, 34, INK, GRAY); D.label(ctx, "PINK", 150, -400, 34, WHITE, PINK)
            P.arrow(ctx, 0, -260, 90, -300, col=(0.20, 0.50, 0.60))
            ctx.restore()
    else:
        ctx.rectangle(0, 1060, W, 140); ctx.set_source_rgb(0.56, 0.74, 0.92); ctx.fill()
        for i in range(5):
            flamingo(ctx, 80 + i * 230, 1180, 0.55, t=t + i, flip=1 if i % 2 else -1)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "sad", "present", (0.8, -0.2), dx=-150)
        px, py = C.bruno_paw(t, "present", 1, dx=-150)
        P.bucket(ctx, 150, GROUND_Y, 0.3, 1.0)
        for k in range(5):
            shrimp(ctx, 110 + 30 * k, GROUND_Y - 170 - 8 * (k % 2), 0.6, k)
        D.rrect(ctx, px - 10, py - 140, 100, 140, 50); D.fill_stroke(ctx, (0.80, 0.90, 1.0), lw=6)   # hand mirror
        D.rrect(ctx, px + 30, py, 20, 80, 8); D.fill_stroke(ctx, (0.70, 0.50, 0.30), lw=4)
        D.label(ctx, "STILL BROWN", px + 40, py - 210, 36, WHITE, (0.56, 0.38, 0.24))
        flamingo(ctx, 840, GROUND_Y, 1.0, t=t, flip=-1)
        D.text(ctx, "hee hee!", 840, 640 + 10 * math.sin(t * 8), 60, PINK, WHITE, sw=10)
    else:
        C.rest(ctx, t, act, beat)
