"""IZ-115 'your heart beats about 100,000 times a day' (body fact) - gag: Bruno tries to count every heartbeat
with a stethoscope and a clicker; tally marks cover the wall and by bedtime he is falling asleep. Explain: a
pumping heart and a counter rolling up to 100,000 over one day (Cleveland Clinic; PBS NOVA). Payoff: hearts."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props3 as R
import iz_pack_props4 as F

PALETTE = {
    "gag":     dict(top=(0.30, 0.28, 0.52), bot=(0.56, 0.50, 0.76), floor=(0.46, 0.38, 0.52), glow=0.0),
    "hook":    dict(top=(0.90, 0.26, 0.36), bot=(0.99, 0.56, 0.60), floor=(0.60, 0.18, 0.26), glow=1.0),
    "explain": dict(top=(0.98, 0.88, 0.90), bot=(1.00, 0.96, 0.97), floor=(0.74, 0.60, 0.64), glow=0.4),
    "payoff":  dict(top=(0.98, 0.76, 0.62), bot=(1.00, 0.92, 0.84), floor=(0.66, 0.50, 0.46), glow=0.9),
}


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act == "gag")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 760, 470, 240, 260, sky=(0.20, 0.22, 0.42))
        ctx.arc(900, 560, 40, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.96, 0.80); ctx.fill()   # the moon
        F.tally(ctx, 70, 480, 18, 0.9, col=(1.0, 1.0, 1.0))
        F.tally(ctx, 70, 760, 10, 0.9, col=(1.0, 1.0, 1.0))
    elif act == "hook":
        def h(x, y, i):
            k = 1.0 + 0.25 * abs(math.sin((t / beat) * math.pi))
            C.heart(ctx, x, y, 1.6 * k)
        F.bounce_row(ctx, t, beat, h, amp=60)
    elif act == "explain":
        C.sign(ctx, t, "ABOUT 100,000 A DAY", (0.88, 0.28, 0.36))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 0.2) / 2.0))
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            k = 1.0 + 0.15 * abs(math.sin(t * math.pi * 2.4))
            C.heart(ctx, -200, -20, 3.2 * k)
            n = int(100000 * (u ** 2))
            D.rrect(ctx, 20, -90, 320, 120, 24); D.fill_stroke(ctx, WHITE, lw=7)
            D.text(ctx, f"{n:,}", 180, -10, 64, (0.88, 0.28, 0.36))
            C.sun(ctx, t, 90, 130, 36, rays=8)
            P.arrow(ctx, 140, 130, 230, 130, col=INK, lw=8, head=22)
            ctx.arc(280, 130, 34, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.96, 0.80); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            ctx.restore()
    else:
        for i in range(12):
            ph = (t * 0.35 + i / 12) % 1.0
            C.heart(ctx, (i * 151 + 60) % W, 1150 - 300 * ph, 0.8, a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "wise", "chin", (0.3, 0.4), dx=-60)
        ex, ey = C.bruno_at(t, 0, -225, dx=-60)
        cx, cy = C.bruno_at(t, 0, -100, dx=-60)
        F.stethoscope(ctx, ex, ey, cx, cy, spread=92)
        ey -= 75
        px, py = C.bruno_paw(t, "chin", side=1, dx=-60)
        F.counter(ctx, px + 90, py + 10, 3000 + int(t * 7) % 999, 0.8)
        C.zzz(ctx, t, ex + 80, ey - 30, size=60)
        k = 1.0 + 0.2 * abs(math.sin(t * math.pi * 2.4))
        C.heart(ctx, cx + 4, cy - 10, 0.5 * k)
        E.kiki(ctx, t, "happy", "rest", (-0.6, 0.0), dx=170, scale=0.78)
        R.burst(ctx, 845, 860, "BA-BOOM!", 34, fill=(1.0, 0.86, 0.88), col=(0.86, 0.20, 0.30))
    else:
        C.rest(ctx, t, act, beat)
