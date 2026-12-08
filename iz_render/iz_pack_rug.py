"""IZ-055 'sweep it under the rug' - gag: Bruno sweeps his mess under the hall rug and the lump grows into
a mountain. Explain: hiding a problem instead of fixing it; hidden problems grow. Payoff: rug lifted, floor clean."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, prog
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P

PALETTE = {
    "gag":     dict(top=(0.96, 0.90, 0.78), bot=(1.00, 0.96, 0.88), floor=(0.62, 0.46, 0.34), glow=0.0),
    "hook":    dict(top=(0.98, 0.62, 0.36), bot=(1.00, 0.84, 0.56), floor=(0.62, 0.40, 0.30), glow=1.0),
    "explain": dict(top=(0.94, 0.96, 1.00), bot=(0.84, 0.90, 0.98), floor=(0.50, 0.58, 0.72), glow=0.4),
    "payoff":  dict(top=(0.62, 0.88, 0.74), bot=(0.90, 0.98, 0.92), floor=(0.40, 0.60, 0.48), glow=0.9),
}


def lump_h(t):
    g0 = E._TL.act_start("gag") or 0.0
    return 170 + 260 * prog(t, g0 + 0.5, g0 + 7.0)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for x in (150, 930):   # hall picture frames
            D.rrect(ctx, x - 80, 420, 160, 120, 10); D.fill_stroke(ctx, (0.80, 0.90, 0.98), lw=6)
        P.rug(ctx, 600, GROUND_Y - 40, 560, lump_h(t))
        P.dust(ctx, t, 470, GROUND_Y - 30, 1.0)
    elif act == "hook":
        b = abs(math.sin((t / beat) * math.pi))
        for i, x in enumerate((170, 910)):
            P.broom(ctx, x, 560, (0.35 if i == 0 else -0.35) * (1 if b > 0.5 else -1) * 0.8, 0.9)
            P.dust(ctx, t + i * 0.4, x, 1000, 1.2)
    elif act == "explain":
        C.sign(ctx, t, "HIDDEN PROBLEMS GROW", (0.86, 0.38, 0.44), w=820)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a); ctx.translate(-540, -820)
            for i, (x, h) in enumerate(((250, 50), (540, 140), (830, 260))):
                ctx.save(); ctx.translate(x, 900); ctx.scale(0.42, 0.42); ctx.translate(-x, -900)
                P.rug(ctx, x, 900, 560, h * 1.6)
                ctx.restore()
                if i < 2:
                    P.arrow(ctx, x + 90, 820, x + 200, 820, col=(0.86, 0.38, 0.44), lw=8, head=24)
            ctx.restore()
    else:
        C.sun(ctx, t, 900, 330, 70, rays=10)
        a = C.pop(t, "payoff")
        P.rug(ctx, 540, GROUND_Y - 40, 700, 4)
        for k in range(6):   # sparkles on the clean floor
            x = 160 + 150 * k; y = GROUND_Y + 90 + 20 * math.sin(t * 3 + k)
            ctx.move_to(x, y - 22); ctx.line_to(x + 6, y - 6); ctx.line_to(x + 22, y); ctx.line_to(x + 6, y + 6)
            ctx.line_to(x, y + 22); ctx.line_to(x - 6, y + 6); ctx.line_to(x - 22, y); ctx.line_to(x - 6, y - 6); ctx.close_path()
            ctx.set_source_rgba(1.0, 0.92, 0.40, a); ctx.fill()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "sly", "point", (0.8, 0.2), dx=-150)
        px, py = C.bruno_paw(t, "point", 1, dx=-150)
        P.broom(ctx, px - 10, py - 40, -0.55 + 0.25 * math.sin(t * 7), 0.85)
        E.kiki(ctx, t, "shock", "both_up", (-0.6, 0.1), dx=250, scale=0.80)
        C.burst(ctx, 600, GROUND_Y - lump_h(t) - 190, 150, "MOUNTAIN?!", 32)
    else:
        C.rest(ctx, t, act, beat)
