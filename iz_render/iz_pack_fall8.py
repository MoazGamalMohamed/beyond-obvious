"""IZ-044 'fall seven times, stand up eight' (world proverb, Japan) - gag: Bruno slips on the ice again
and again while a tally counts his falls; Kiki rolls in a Daruma doll that always wobbles back up."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.30, 0.42, 0.66), bot=(0.70, 0.82, 0.94), floor=(0.84, 0.92, 0.98), glow=0.0),
    "hook":    dict(top=(0.98, 0.56, 0.40), bot=(1.00, 0.82, 0.52), floor=(0.86, 0.36, 0.30), glow=1.0),
    "explain": dict(top=(0.98, 0.94, 0.84), bot=(0.94, 0.86, 0.70), floor=(0.66, 0.48, 0.34), glow=0.4),
    "payoff":  dict(top=(1.00, 0.70, 0.56), bot=(1.00, 0.90, 0.70), floor=(0.84, 0.92, 0.98), glow=0.9),
}
RED, GOLD = (0.86, 0.18, 0.18), (1.0, 0.80, 0.30)
FALL = 1.15   # s per slip cycle in the gag


def daruma(ctx, x, y, s=1.0, wob=0.0, eyes=0):
    """Round red Daruma doll; eyes = 0 (blank), 1 (goal set), 2 (goal reached). Pivot at its base."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(wob); ctx.scale(s, s)
    ctx.save(); ctx.scale(1.0, 1.12); ctx.arc(0, -100, 100, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, RED, lw=7)
    ctx.save(); ctx.scale(1.0, 0.86); ctx.arc(0, -150, 58, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, (1.0, 0.95, 0.88), lw=5)
    for i, ex in enumerate((-24, 24)):
        ctx.arc(ex, -132, 15, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=4)
        if i < eyes:
            ctx.arc(ex, -132, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(-22, -98); ctx.curve_to(-8, -88, 8, -88, 22, -98); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for sx in (-1, 1):   # gold belly swirls
        ctx.arc(sx * 40, -40, 18, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
    ctx.restore()


def snow(ctx, t, n=34):
    for i in range(n):
        x = (i * 263 + 40 * math.sin(t * 0.8 + i)) % W
        y = (i * 151 + t * (60 + (i % 4) * 25)) % (GROUND_Y - 80)
        ctx.arc(x, y, 4 + (i % 3) * 2, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()


def ice(ctx):
    for i in range(5):
        ctx.move_to(60 + i * 220, GROUND_Y + 40 + (i % 2) * 30); ctx.rel_line_to(120, -10)
        ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()


def tally(ctx, n):
    D.rrect(ctx, 600, 560, 380, 130, 26); D.fill_stroke(ctx, WHITE, lw=6)
    D.text(ctx, f"FALLS: {n}", 790, 648, 64, RED, WHITE, sw=0)


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        snow(ctx, t); ice(ctx)
    elif act == "hook":
        C.sun(ctx, t, 540, 420, 130, col=(1.0, 0.92, 0.70))
        for i, x in enumerate((190, 890)):
            wob = 0.42 * math.sin((t / beat) * math.pi + i * math.pi)
            daruma(ctx, x, 760, 0.7, wob, eyes=0)
    elif act == "explain":
        C.sign(ctx, t, "NANA KOROBI YA OKI", RED, w=760)
        a = C.pop(t)
        if a > 0.05:
            daruma(ctx, 540, 1020, 1.25 * a, 0.12 * math.sin(t * 2.4), eyes=1)
            D.text(ctx, "JAPAN", 540, 640, 54, INK, WHITE, sw=0, alpha=min(1, a))
    else:
        C.sun(ctx, t, 860, 330, 110)
        daruma(ctx, 900, 1060, 0.8, 0.10 * math.sin(t * 2.0), eyes=2)
        snow(ctx, t, n=14)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        g0 = E._TL.act_start("gag") or 0.0
        u = max(0.0, t - g0 + 0.55 * FALL)            # frame 0 lands mid-fall (the cover)
        ph = (u / FALL) % 1.0
        n = min(7, 3 + int(u / FALL))
        # slip down over 0.55 of the cycle, lie flat, then scramble back up fast
        lean = -1.25 * math.sin(0.5 * math.pi * min(1.0, ph / 0.35)) if ph < 0.75 else -1.25 * (1 - (ph - 0.75) / 0.25)
        mood = "panic" if ph < 0.6 else "sad"
        C.tilted(ctx, lean, E.BRUNO_X - 40, GROUND_Y,
                 lambda: E.bruno(ctx, t, mood, "both_up", (0.2, -0.4), dx=-20))
        tally(ctx, n)
        E.kiki(ctx, t, "shock", "point", (-0.7, 0.0), dx=140, scale=0.82)
        if t > 2.2:
            r = min(1.0, (t - 2.2) / 0.5)
            daruma(ctx, 760, GROUND_Y + 10, 0.55 * r, 0.5 * math.sin(t * 5.0), eyes=0)
    else:
        C.rest(ctx, t, act, beat)
