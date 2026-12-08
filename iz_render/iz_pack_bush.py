"""IZ-050 'beat around the bush' - gag: Bruno marches round and round a garden bush beating a big
bass drum while Kiki waits for him to just say what he means."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.62, 0.86, 0.98), bot=(0.88, 0.97, 0.90), floor=(0.50, 0.76, 0.40), glow=0.0),
    "hook":    dict(top=(0.98, 0.70, 0.30), bot=(1.00, 0.88, 0.52), floor=(0.42, 0.66, 0.34), glow=1.0),
    "explain": dict(top=(0.95, 0.97, 0.90), bot=(0.86, 0.93, 0.80), floor=(0.52, 0.62, 0.40), glow=0.4),
    "payoff":  dict(top=(0.70, 0.90, 1.00), bot=(0.94, 1.00, 0.90), floor=(0.46, 0.74, 0.38), glow=0.9),
}
LEAF, LEAF2 = (0.30, 0.66, 0.34), (0.42, 0.78, 0.40)
BX, BY = 560, GROUND_Y - 40          # bush centre (base)
DRUM = (0.92, 0.30, 0.30)


def bush(ctx, x, y, s=1.0, face=False, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for dx, dy, r, col in ((-120, -90, 100, LEAF), (120, -90, 100, LEAF), (0, -170, 130, LEAF2),
                           (-60, -60, 90, LEAF2), (70, -50, 90, LEAF)):
        ctx.arc(dx, dy, r, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=6)
    for k in range(7):
        ctx.arc(-150 + k * 50, -110 - 60 * math.sin(k * 1.7) ** 2, 10, 0, 2 * math.pi)
        ctx.set_source_rgb(0.96, 0.36, 0.44); ctx.fill()
    if face:
        for sx in (-1, 1):
            ctx.arc(sx * 40, -150, 12, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.arc(0, -120, 34, 0.2, math.pi - 0.2); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def bass_drum(ctx, x, y, s=1.0, hit=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -20, -96, 70, 192, 30); D.fill_stroke(ctx, DRUM, lw=6)      # drum shell (side)
    C.disc(ctx, 0, 0, 96, (0.98, 0.96, 0.90), lw=7)                            # drum head facing us
    ctx.arc(0, 0, 70, 0, 2 * math.pi); ctx.set_source_rgba(*DRUM, 0.35); ctx.set_line_width(8); ctx.stroke()
    if hit > 0.5:
        for k in range(3):
            ctx.arc(0, 0, 110 + k * 26, -0.6, 0.6); ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def path_ring(ctx, t):
    """Dashed oval track worn round the bush, with arrows showing the loop."""
    ctx.save(); ctx.translate(BX, BY - 10); ctx.scale(1.0, 0.22); ctx.arc(0, 0, 330, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0.40, 0.30, 0.20, 0.55); ctx.set_line_width(10); ctx.set_dash([28, 22], -t * 80); ctx.stroke(); ctx.set_dash([])


def loop_arrow(ctx, x, y, r, a0, a1, col, lw=12):
    ctx.arc(x, y, r, a0, a1); ctx.set_source_rgb(*col); ctx.set_line_width(lw); ctx.set_line_cap(1); ctx.stroke()
    ex, ey = x + r * math.cos(a1), y + r * math.sin(a1)
    tx, ty = -math.sin(a1), math.cos(a1)
    ctx.move_to(ex + 30 * tx, ey + 30 * ty); ctx.line_to(ex - 24 * ty, ey + 24 * tx); ctx.line_to(ex + 24 * ty, ey - 24 * tx); ctx.close_path()
    ctx.set_source_rgb(*col); ctx.fill()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for x in (90, 990):
            bush(ctx, x, GROUND_Y - 260, 0.55)
        path_ring(ctx, t)
        bush(ctx, BX, BY, 1.0)
    elif act == "hook":
        b = abs(math.sin((t / beat) * math.pi))
        for k in range(4):   # sound rings from the drum, on the beat
            r = 120 + ((t / beat + k / 4) % 1.0) * 520
            ctx.arc(540, 760, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - r / 640)); ctx.set_line_width(14); ctx.stroke()
        for i, x in enumerate((150, 930)):
            bush(ctx, x, 980 - 30 * (b if i else 1 - b), 0.6)
    elif act == "explain":
        C.sign(ctx, t, "SAY IT STRAIGHT", (0.30, 0.56, 0.32), w=700)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 760); ctx.scale(a, a)
            ctx.move_to(-330, 60)   # the long way round (crossed out)
            for k in range(60):
                u = k / 59
                ctx.line_to(-330 + 300 * u + 60 * math.cos(u * 6 * math.pi), 60 - 120 * u + 60 * math.sin(u * 6 * math.pi))
            ctx.set_source_rgb(0.62, 0.62, 0.66); ctx.set_line_width(10); ctx.stroke()
            ctx.move_to(-330, -120); ctx.line_to(-30, 120); ctx.move_to(-30, -120); ctx.line_to(-330, 120)
            ctx.set_source_rgb(0.92, 0.22, 0.26); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()
            ctx.move_to(60, 60); ctx.line_to(300, -60); ctx.set_source_rgb(0.30, 0.66, 0.40); ctx.set_line_width(16); ctx.stroke()
            ctx.move_to(330, -76); ctx.line_to(270, -90); ctx.line_to(300, -34); ctx.close_path(); ctx.fill()
            ctx.restore()
    else:
        for i, x in enumerate((110, 300, 780, 970)):
            C.flower(ctx, x, GROUND_Y - 200 - 40 * (i % 2), 0.9, col=((0.98, 0.45, 0.55), (1.0, 0.70, 0.30))[i % 2], sway=0.12 * math.sin(t * 2 + i))
        bush(ctx, 540, GROUND_Y - 260, 0.6, face=True, t=t)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        w = 2 * math.pi / 5.0
        g0 = E._TL.act_start("gag") or 0.0
        ph = w * (t - g0 - 1.0) + 2.0           # cover frame (gag start + 1 s): in front of the bush
        x = BX + 300 * math.cos(ph) - E.BRUNO_X
        depth = math.sin(ph)                    # >0 in front, <0 behind
        s = 0.86 + 0.14 * (0.5 + 0.5 * depth)
        step = 10 * abs(math.sin(t * 6))
        hit = (t / beat) % 1.0 < 0.3
        E.kiki(ctx, t, "meh", "chin", (-0.8, -0.2), dx=190, scale=0.9)
        bx0, by0 = E.BRUNO_X + x, GROUND_Y - 40 * (1 - depth) - step
        E.bruno(ctx, t, "excited", "present", (math.copysign(1.0, -math.sin(ph)), -0.1), scale=1.06 * s, dx=x, dy=-40 * (1 - depth) - step)
        bass_drum(ctx, bx0 + 95 * s, by0 - 95 * s, 0.68 * s, 1.0 if hit else 0.0)
        if depth < 0:
            bush(ctx, BX, BY, 1.0)              # he disappears behind it on the far side
        loop_arrow(ctx, BX, 640, 150, -2.6, 0.3, (0.98, 0.98, 1.0))
        C.burst(ctx, 880, 600, 116, "SAY IT?!", 36)
    else:
        C.rest(ctx, t, act, beat)
