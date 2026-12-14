"""IZ-109 'bored vs boring' (word mix-up) - gag: on a rainy day Bruno shouts through a megaphone to the whole zoo
that he is SO BORING, and the lion and the zebra yawn and fall asleep. Explain: BORED is how you feel,
BORING is the thing that makes you feel it (British Council). Payoff: a boring snail show on TV."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q
import iz_pack_props3 as R

PALETTE = {
    "gag":     dict(top=(0.62, 0.66, 0.78), bot=(0.82, 0.85, 0.92), floor=(0.56, 0.62, 0.50), glow=0.0),
    "hook":    dict(top=(0.36, 0.30, 0.62), bot=(0.62, 0.56, 0.86), floor=(0.28, 0.24, 0.48), glow=1.0),
    "explain": dict(top=(0.96, 0.90, 0.78), bot=(1.00, 0.97, 0.90), floor=(0.70, 0.62, 0.50), glow=0.4),
    "payoff":  dict(top=(0.84, 0.80, 0.96), bot=(0.95, 0.93, 1.00), floor=(0.62, 0.58, 0.72), glow=0.9),
}


def card(ctx, x, y, word, note, col):
    D.rrect(ctx, x - 190, y - 150, 380, 300, 30); D.fill_stroke(ctx, (1.0, 0.97, 0.90), lw=7)
    D.text(ctx, word, x, y - 80, 56, col)
    D.text(ctx, note, x, y + 130, 32, INK)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        R.rain(ctx, t, n=30, a=0.35)
        C.cloud(ctx, 260, 300, 1.6, (0.56, 0.60, 0.70)); C.cloud(ctx, 820, 340, 1.3, (0.56, 0.60, 0.70))
        R.horse_head(ctx, 840, GROUND_Y - 150, 0.95, col=WHITE, mane=INK, stripes=True)
        R.fence(ctx, GROUND_Y - 60, 0, W)
        R.lion_head(ctx, 112, GROUND_Y - 250, 0.8, yawn=0.5 + 0.5 * math.sin(t * 2))
        C.zzz(ctx, t, 190, 960, size=70); C.zzz(ctx, t + 0.6, 960, 920, size=70)
    elif act == "hook":
        for i in range(6):
            ph = ((t / beat) * 0.25 + i / 6) % 1.0
            b = abs(math.sin((t / beat) * math.pi + i * 0.6))
            D.text(ctx, "Z", 100 + i * 176, 900 - 140 * b, 90 + 20 * b, WHITE, INK, sw=5)
    elif act == "explain":
        C.sign(ctx, t, "FEEL vs THING", (0.86, 0.46, 0.20))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 800); ctx.scale(a * 0.92, a * 0.92)
            card(ctx, -205, 0, "BORED", "how you feel", (0.30, 0.46, 0.80))
            ctx.arc(-205, 20, 56, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.86, 0.44), lw=6)
            for ex in (-20, 20):
                ctx.move_to(-205 + ex - 12, 8); ctx.line_to(-205 + ex + 12, 8)
            ctx.move_to(-225, 50); ctx.line_to(-185, 50); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            card(ctx, 205, 0, "BORING", "the thing", (0.86, 0.46, 0.20))
            R.tv(ctx, 205, 90, 0.5, t)
            ctx.restore()
    else:
        R.tv(ctx, 950, 1200, 0.62, t)
        R.tv(ctx, 130, 1200, 0.62, t + 3)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "excited", "present", (0.8, -0.3), dx=-90)
        mx, my = C.bruno_at(t, 40, -190, dx=-90)
        R.megaphone(ctx, mx, my, 0.9, rot=-0.15)
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1.0
            ctx.arc(mx + 150, my - 22, 60 + 120 * ph, -0.6, 0.4); ctx.set_source_rgba(*INK, 1 - ph); ctx.set_line_width(7); ctx.stroke()
        E.kiki(ctx, t, "sad", "rest", (0.0, 0.4), dx=150, scale=0.78)
        C.zzz(ctx, t + 0.3, 880, 960, size=64)
    else:
        C.rest(ctx, t, act, beat)
