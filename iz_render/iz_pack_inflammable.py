"""IZ-059 'flammable vs inflammable' (confusable) - gag: Bruno reads INFLAMMABLE, decides in- means not,
and strolls to the campfire with the can; Kiki grabs it. Explain: the in- is 'into' (inflame = set on fire),
so both words mean it burns easily; safety signs now say FLAMMABLE, and NONFLAMMABLE is the safe one."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, prog
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P

PALETTE = {
    "gag":     dict(top=(0.18, 0.20, 0.40), bot=(0.38, 0.30, 0.52), floor=(0.30, 0.40, 0.30), glow=0.0),
    "hook":    dict(top=(0.96, 0.46, 0.24), bot=(1.00, 0.76, 0.40), floor=(0.56, 0.30, 0.20), glow=1.0),
    "explain": dict(top=(0.98, 0.95, 0.86), bot=(0.94, 0.88, 0.74), floor=(0.60, 0.50, 0.38), glow=0.4),
    "payoff":  dict(top=(0.62, 0.84, 0.98), bot=(0.90, 0.97, 1.00), floor=(0.40, 0.58, 0.42), glow=0.9),
}


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.stars(ctx, t, beat, n=24, y1=800, seed=5)
        for x in (90, 990):   # pine trees
            ctx.move_to(x, 760); ctx.line_to(x - 110, GROUND_Y - 20); ctx.line_to(x + 110, GROUND_Y - 20); ctx.close_path()
            D.fill_stroke(ctx, (0.20, 0.44, 0.30), lw=6)
        P.campfire(ctx, 700, GROUND_Y + 30, t, 1.1)
    elif act == "hook":
        b = abs(math.sin((t / beat) * math.pi))
        P.can(ctx, 250, 880 - 30 * b, 1.1, "FLAMMABLE")
        P.can(ctx, 830, 880 - 30 * (1 - b), 1.1, "INFLAMMABLE")
        D.text(ctx, "=", 540, 820, 150, WHITE, INK, sw=8)
        for x in (250, 830):
            P.flame(ctx, x, 1060, 0.6, t)
    elif act == "explain":
        C.sign(ctx, t, "IN- MEANS INTO, NOT NOT", (0.86, 0.38, 0.44), w=860)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            for x, word, ok in ((-290, "FLAMMABLE", False), (0, "INFLAMMABLE", False), (290, "NONFLAMMABLE", True)):
                P.can(ctx, x, 110, 0.9, word, word_col=(0.30, 0.66, 0.40) if ok else P.RED_NO,
                      body=(0.40, 0.72, 0.50) if ok else (0.90, 0.30, 0.26))
                if ok:
                    P.tick(ctx, x, -160, 0.9)
                else:
                    P.flame(ctx, x, -110, 0.45, t)
            ctx.restore()
    else:
        a = C.pop(t, "payoff")
        P.campfire(ctx, 130, GROUND_Y + 30, t, 0.7)
        P.can(ctx, 960, GROUND_Y + 10, 0.7, "FLAMMABLE")
        if a > 0.05:
            ctx.move_to(270, GROUND_Y + 40); ctx.line_to(850, GROUND_Y + 40)
            ctx.set_source_rgba(*INK, 0.6 * a); ctx.set_line_width(6); ctx.set_dash([18, 14]); ctx.stroke(); ctx.set_dash([])


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        g0 = E._TL.act_start("gag") or 0.0
        walk = prog(t, g0, g0 + 6.0)
        dx = -230 + 160 * walk
        E.bruno(ctx, t, "happy", "present", (1.0, 0.0), dx=dx)
        px, py = C.bruno_paw(t, "present", 1, dx=dx)
        P.can(ctx, px + 40, py + 70, 0.85, "INFLAMMABLE")
        E.kiki(ctx, t, "panic", "both_up", (-1.0, -0.2), dx=260, scale=0.80)
        C.burst(ctx, 820, 700, 140, "NO, NO!", 36)
    else:
        C.rest(ctx, t, act, beat)
