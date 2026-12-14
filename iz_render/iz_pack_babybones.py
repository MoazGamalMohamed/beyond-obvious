"""IZ-070 body fact 'babies have more bones' - gag: Bruno proudly counts the 206 bones in his treasure chest,
then a baby with a 300 badge shows up and Bruno is jealous. Explain: a baby has nearly 300 bones; they join as
you grow, so grown-ups have 206 (two X-ray boards, small pieces sliding together). Payoff: bones confetti."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.96, 0.84, 0.66), bot=(1.00, 0.94, 0.82), floor=(0.66, 0.50, 0.38), glow=0.0),
    "hook":    dict(top=(0.52, 0.80, 0.96), bot=(0.80, 0.94, 1.00), floor=(0.40, 0.56, 0.70), glow=1.0),
    "explain": dict(top=(0.30, 0.36, 0.58), bot=(0.48, 0.56, 0.78), floor=(0.30, 0.34, 0.48), glow=0.4),
    "payoff":  dict(top=(0.98, 0.70, 0.80), bot=(1.00, 0.90, 0.74), floor=(0.60, 0.48, 0.44), glow=0.9),
}
XRAY = (0.10, 0.16, 0.30)


def chest(ctx, x, y, t):
    D.rrect(ctx, x - 130, y - 150, 260, 150, 14); D.fill_stroke(ctx, (0.66, 0.42, 0.24), lw=7)
    for k in range(6):   # bones spilling over the rim
        Q.bone(ctx, x - 100 + 40 * k, y - 160 - 18 * (k % 2) + 4 * math.sin(t * 3 + k), 0.62, 0.5 * (k - 2.5))
    ctx.rectangle(x - 130, y - 110, 260, 22); ctx.set_source_rgb(0.98, 0.80, 0.30); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    C.disc(ctx, x, y - 98, 18, (0.98, 0.80, 0.30), lw=5)


def counter(ctx, x, y, txt, col, a=1.0):
    D.label(ctx, txt, x, y, 72, WHITE, col, alpha=a)


def board(ctx, cx, cy, w, h, title, number, pieces, u):
    """X-ray board; pieces=True scatters many short bones that slide into longer ones as u goes 0->1."""
    D.rrect(ctx, cx - w / 2, cy - h / 2, w, h, 18); D.fill_stroke(ctx, XRAY, lw=7)
    D.text(ctx, title, cx, cy - h / 2 + 44, 40, WHITE)
    ctx.save(); ctx.translate(cx, cy + 20)
    if pieces:
        for k in range(14):
            row, col = divmod(k, 2)
            gap = 30 * (1 - u)
            x = (col - 0.5) * (70 + gap); y = -110 + row * 34
            Q.bone(ctx, x, y, 0.42, 0.0, col=(0.92, 0.96, 1.0))
    else:
        for k in range(7):
            Q.bone(ctx, 0, -110 + k * 34, 0.95, 0.0, col=(0.92, 0.96, 1.0))
    ctx.restore()
    D.label(ctx, number, cx, cy + h / 2 - 34, 46, INK, (1.0, 0.86, 0.30))


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 760, 560, 240, 220)
        ctx.rectangle(0, 1040, W, 20); ctx.set_source_rgba(*INK, 0.12); ctx.fill()
    elif act == "hook":
        for i in range(7):
            b = abs(math.sin((t / beat) * math.pi + i * 0.5))
            Q.bone(ctx, 100 + i * 147, 860 - 200 * b, 1.1, (t / beat) * math.pi * 0.5 + i)
    elif act == "explain":
        C.sign(ctx, t, "NEARLY 300 TURN INTO 206", (0.20, 0.30, 0.66), w=720)
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 0.6) / 2.0))
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            board(ctx, -180, 0, 300, 420, "BABY", "~300", True, u)
            board(ctx, 180, 0, 300, 420, "GROWN-UP", "206", False, u)
            P.arrow(ctx, -24, -20, 24, -20, col=(1.0, 0.86, 0.30), lw=12)
            ctx.restore()
    else:
        for i in range(16):
            ph = (t * 0.45 + i / 16) % 1.0
            Q.bone(ctx, (i * 173) % W, 560 + 640 * ph, 0.5, t * 2 + i)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        chest(ctx, 150, GROUND_Y, t)
        E.bruno(ctx, t, "sad", "point", (1.0, -0.2), dx=-10)
        counter(ctx, 150, 1000, "206", (0.62, 0.46, 0.30))
        Q.baby(ctx, 790, GROUND_Y, 1.0, t, badge="300")
        C.burst(ctx, 790, 760, 100, "300?!", 46)
        E.kiki(ctx, t, "shock", "both_up", (-0.6, -0.2), dx=320, scale=0.62)
    else:
        C.rest(ctx, t, act, beat)
