"""IZ-064 'monkey business' - gag: Bruno comes back from lunch to find monkeys in ties at his desk, typing,
swinging, throwing papers. Explain: silly or sneaky behaviour, like tricks when the teacher's away; 'no
monkey business'. Payoff: a tidy desk, the monkeys waving goodbye."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, prog
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P

PALETTE = {
    "gag":     dict(top=(0.86, 0.92, 0.96), bot=(0.96, 0.98, 1.00), floor=(0.50, 0.56, 0.64), glow=0.0),
    "hook":    dict(top=(0.98, 0.78, 0.30), bot=(1.00, 0.92, 0.56), floor=(0.60, 0.46, 0.22), glow=1.0),
    "explain": dict(top=(0.88, 0.96, 0.88), bot=(0.96, 1.00, 0.94), floor=(0.42, 0.56, 0.42), glow=0.4),
    "payoff":  dict(top=(0.62, 0.84, 0.98), bot=(0.90, 0.97, 1.00), floor=(0.40, 0.50, 0.62), glow=0.9),
}
TIES = ((0.90, 0.30, 0.34), (0.30, 0.56, 0.92), (0.40, 0.72, 0.40))


def flying_papers(ctx, t, x0, y0, n=6, spread=420):
    for k in range(n):
        ph = (t * 0.45 + k / n) % 1.0
        P.paper(ctx, x0 + (k - n / 2) * spread / n + 120 * ph * math.sin(k), y0 - 380 * ph + 200 * ph * ph,
                t * 3 + k, 0.7, a=1 - ph * 0.6)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 640, 360, 300, 230)
        ctx.move_to(520, 640); ctx.line_to(1060, 640); ctx.set_source_rgb(0.60, 0.42, 0.28); ctx.set_line_width(8); ctx.stroke()
        for k in range(3):   # bananas hanging from the light
            P.banana(ctx, 600 + 160 * k, 690 + 10 * math.sin(t * 3 + k), 0.8, 1.2 + 0.2 * math.sin(t * 2 + k))
        P.desk(ctx, 760, 1040, 560)
        P.laptop(ctx, 690, 1040, 1.0)
        flying_papers(ctx, t, 780, 900)
    elif act == "hook":
        b = abs(math.sin((t / beat) * math.pi))
        for i, x in enumerate((200, 880)):
            P.monkey(ctx, x, 900 - 60 * (b if i else 1 - b), 1.0, t, arms_up=b, tie=TIES[i])
        flying_papers(ctx, t, 540, 760, n=8, spread=900)
    elif act == "explain":
        C.sign(ctx, t, "SILLY, SNEAKY TRICKS", (0.40, 0.72, 0.40), w=780)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            ctx.rectangle(-300, -170, 600, 300); D.fill_stroke(ctx, (0.24, 0.40, 0.32), lw=8)      # chalkboard
            D.text(ctx, "NO MONKEY", 0, -60, 52, WHITE, INK, sw=0)
            D.text(ctx, "BUSINESS!", 0, 20, 52, WHITE, INK, sw=0)
            for k in range(3):   # paper planes over the board
                ph = (t * 0.5 + k / 3) % 1.0
                ctx.save(); ctx.translate(-340 + 680 * ph, 200 - 40 * math.sin(ph * math.pi) + 30 * k); ctx.rotate(0.15)
                ctx.move_to(0, 0); ctx.line_to(-60, -18); ctx.line_to(-44, 0); ctx.line_to(-60, 18); ctx.close_path()
                D.fill_stroke(ctx, WHITE, lw=4); ctx.restore()
            ctx.restore()
    else:
        P.desk(ctx, 540, 1160, 420)
        P.laptop(ctx, 540, 1160, 0.8)
        for i, x in enumerate((90, 990)):
            P.monkey(ctx, x, 1180, 0.6, t + i, arms_up=0.9, tie=TIES[i])


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "shock", "both_up", (1.0, -0.2), dx=-220)
        for i, (x, y, up) in enumerate(((620, 1030, 0.2), (880, 1030, 1.0))):   # monkeys at the desk
            P.monkey(ctx, x, y + 6 * math.sin(t * 10 + i), 0.85, t + i, arms_up=up, tie=TIES[i])
        P.monkey(ctx, 760, 820 + 20 * math.sin(t * 3), 0.7, t, arms_up=1.0, tie=TIES[2])   # swinging from the cord
        E.kiki(ctx, t, "sly", "chin", (-0.8, 0.0), dx=310, scale=0.70)
        C.burst(ctx, 220, 640, 140, "MY DESK?!", 34)
    else:
        C.rest(ctx, t, act, beat)
