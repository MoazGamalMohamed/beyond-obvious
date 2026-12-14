"""IZ-096 'time flies' - gag: an alarm clock with wings flaps around the living room and Bruno swings a
butterfly net at it, missing every time. Explain: time seems to go fast when you're having fun (calendar
pages flying off). Payoff: little winged clocks flutter low while the duo plays."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props3 as R

PALETTE = {
    "gag":     dict(top=(0.98, 0.86, 0.66), bot=(1.00, 0.95, 0.84), floor=(0.78, 0.58, 0.40), glow=0.0),
    "hook":    dict(top=(0.36, 0.56, 0.92), bot=(0.64, 0.80, 0.99), floor=(0.34, 0.46, 0.74), glow=1.0),
    "explain": dict(top=(0.82, 0.90, 0.99), bot=(0.94, 0.97, 1.00), floor=(0.56, 0.64, 0.78), glow=0.4),
    "payoff":  dict(top=(0.98, 0.74, 0.56), bot=(1.00, 0.91, 0.78), floor=(0.66, 0.54, 0.42), glow=0.9),
}


def clock_path(t):
    """The runaway clock's loop around the top of the room."""
    return 640 + 210 * math.sin(t * 1.3), 640 + 90 * math.sin(t * 2.6)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act in ("gag", "explain"))
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 150, 560, 220, 260)
        ctx.save(); ctx.translate(930, 470); ctx.rotate(0.18)
        D.rrect(ctx, -70, -60, 140, 120, 10); D.fill_stroke(ctx, (0.98, 0.96, 0.92), lw=6)
        C.sun(ctx, t, 0, 0, 26, rays=8); ctx.restore()
        for i in range(5):    # feathers drifting down from the clock's wings
            ph = (t * 0.35 + i / 5) % 1.0
            ctx.save(); ctx.translate(300 + i * 140 + 30 * math.sin(t * 2 + i), 720 + 480 * ph); ctx.rotate(math.sin(t * 3 + i))
            ctx.move_to(-22, 0); ctx.curve_to(-6, -12, 10, -12, 22, 0); ctx.curve_to(10, 10, -6, 10, -22, 0)
            ctx.set_source_rgba(1, 1, 1, 1 - ph); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.6 * (1 - ph)); ctx.set_line_width(3); ctx.stroke()
            ctx.restore()
    elif act == "hook":
        for i in range(4):
            b = abs(math.sin((t / beat) * math.pi + i * 0.8))
            R.winged_clock(ctx, 150 + i * 260, 860 - 130 * b, 0.62, t + i)
    elif act == "explain":
        C.sign(ctx, t, "FUN = FAST", (0.90, 0.36, 0.30))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            days = ("MON", "TUE", "WED", "THU", "FRI")
            for k in range(4):   # pages flying off the calendar
                ph = (t * 0.9 + k / 4) % 1.0
                ctx.save(); ctx.translate(-80 + 330 * ph, -40 - 220 * ph + 120 * ph * ph); ctx.rotate(1.6 * ph)
                R.calendar(ctx, 0, 0, 0.6 * (1 - 0.4 * ph), days[k], a=1 - ph); ctx.restore()
            R.calendar(ctx, -130, 40, 1.05, "SAT")
            P.arrow(ctx, 20, 40, 230, -60, col=(0.90, 0.36, 0.30))
            ctx.restore()
    else:
        for i in range(6):
            ph = (t * 0.22 + i / 6) % 1.0
            R.winged_clock(ctx, -80 + (W + 160) * ph, 1000 + 40 * math.sin(t * 3 + i) + (i % 2) * 120, 0.42, t + i)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        cx, cy = clock_path(t)
        E.bruno(ctx, t, "excited", "up", (0.6, -0.8), dx=-70)
        px, py = C.bruno_paw(t, "up", side=1, dx=-70)
        swing = -1.15 + 0.45 * math.sin(t * 3.4)            # the net always swings just behind the clock
        R.butterfly_net(ctx, px, py, swing, L=230, r=78)
        R.winged_clock(ctx, cx, cy, 0.9, t)
        E.kiki(ctx, t, "shock", "both_up", (-0.4, -0.8), dx=130, scale=0.86)
        R.burst(ctx, 870, 850, "TICK TOCK!", 32)
    else:
        C.rest(ctx, t, act, beat)
