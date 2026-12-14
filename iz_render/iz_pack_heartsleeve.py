"""IZ-081 'wear your heart on your sleeve' (Valentine's Day) - gag: Bruno sews red and pink hearts up his arms
and right up to his ear until he is a walking valentine. Explain: show how you feel (happy, sad, surprised faces
on a sleeve). Payoff: heart confetti."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.98, 0.84, 0.88), bot=(1.00, 0.94, 0.95), floor=(0.74, 0.50, 0.56), glow=0.0),
    "hook":    dict(top=(0.96, 0.36, 0.50), bot=(1.00, 0.66, 0.70), floor=(0.62, 0.24, 0.36), glow=1.0),
    "explain": dict(top=(0.70, 0.66, 0.96), bot=(0.88, 0.86, 1.00), floor=(0.48, 0.44, 0.70), glow=0.4),
    "payoff":  dict(top=(0.98, 0.56, 0.70), bot=(1.00, 0.84, 0.84), floor=(0.66, 0.40, 0.50), glow=0.9),
}
REDS = [(0.92, 0.22, 0.32), (0.98, 0.52, 0.66), (0.96, 0.36, 0.46)]


def face(ctx, x, y, r, kind):
    C.disc(ctx, x, y, r, (1.0, 0.88, 0.40), lw=6)
    for sx in (-1, 1):
        C.disc(ctx, x + sx * r * 0.35, y - r * 0.2, r * 0.1, INK, lw=0)
    if kind == "happy":
        ctx.arc(x, y + r * 0.1, r * 0.45, 0.15 * math.pi, 0.85 * math.pi)
    elif kind == "sad":
        ctx.arc(x, y + r * 0.6, r * 0.4, 1.15 * math.pi, 1.85 * math.pi)
    else:
        ctx.new_sub_path(); ctx.arc(x, y + r * 0.35, r * 0.18, 0, 2 * math.pi)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act in ("gag", "payoff"))
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for i in range(9):   # heart garland
            x = 70 + i * 118; y = 520 + 40 * math.sin(math.pi * i / 8)
            C.heart(ctx, x, y, 1.3, col=REDS[i % 3])
        D.rrect(ctx, 600, 1080, 460, 40, 10); D.fill_stroke(ctx, (0.86, 0.66, 0.50), lw=6)   # craft table
        for k in range(4):
            C.heart(ctx, 660 + 60 * k, 1060, 0.9, col=REDS[k % 3])
        C.disc(ctx, 960, 1040, 36, (0.98, 0.52, 0.66), lw=5)   # thread spool
    elif act == "hook":
        for i in range(5):
            on = int(t / beat + i) % 2
            C.heart(ctx, 140 + i * 200, 820, 2.8 if on else 2.2, col=REDS[i % 3])
    elif act == "explain":
        C.sign(ctx, t, "SHOW HOW YOU FEEL", (0.40, 0.30, 0.80))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            D.rrect(ctx, -340, -120, 680, 240, 120); D.fill_stroke(ctx, (0.62, 0.80, 0.98), lw=8)   # a sleeve
            for k, kind in enumerate(("happy", "sad", "wow")):
                if t - h0 > 0.6 + 0.6 * k:
                    face(ctx, -200 + 200 * k, 0, 80, kind)
            ctx.restore()
    else:
        for i in range(20):
            ph = (t * 0.45 + i / 20) % 1.0
            C.heart(ctx, (i * 151) % W, 560 + 640 * ph, 0.9, col=REDS[i % 3], a=1.0)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "happy", "both_up", (0.4, -0.2), dx=-80)
        for side in (-1, 1):   # hearts sewn from the shoulder up to the paw
            sx, sy = C.bruno_at(t, side * 92, -150, dx=-80)
            px, py = C.bruno_paw(t, "both_up", side, dx=-80)
            for k in range(4):
                u = (k + 0.5) / 4
                C.heart(ctx, sx + (px - sx) * u, sy + (py - sy) * u, 1.0, col=REDS[(k + side) % 3])
        for k, (rx, ry) in enumerate(((-60, -60), (40, -110), (-20, -200), (110, -380), (-120, -400))):
            x, y = C.bruno_at(t, rx, ry, dx=-80)
            C.heart(ctx, x, y, 0.95, col=REDS[k % 3])
        px, py = C.bruno_paw(t, "both_up", 1, dx=-80)
        ctx.move_to(px, py); ctx.line_to(px + 60, py - 80); ctx.set_source_rgb(0.70, 0.72, 0.78); ctx.set_line_width(6); ctx.stroke()
        ctx.move_to(px + 60, py - 80); ctx.curve_to(px + 140, py - 40, px + 120, py + 120, 960, 1040)
        ctx.set_source_rgb(0.98, 0.52, 0.66); ctx.set_line_width(4); ctx.stroke()
        E.kiki(ctx, t, "excited", "both_up", (-0.6, -0.2), dx=230, scale=0.78)
        C.burst(ctx, 860, 700, 100, "AWW!", 46, fill=(1.0, 0.86, 0.90), col=(0.86, 0.22, 0.36))
    else:
        C.rest(ctx, t, act, beat)
