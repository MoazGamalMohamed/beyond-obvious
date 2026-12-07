"""IZ-062 'a penny for your thoughts' - gag: Kiki is lost in thought; Bruno drops a penny into the top of her
thought bubble like a piggy bank - ka-ching. Explain: a kind way to ask what someone is thinking. Payoff:
two friendly speech bubbles and hearts."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, prog
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P

PALETTE = {
    "gag":     dict(top=(0.88, 0.92, 0.98), bot=(0.97, 0.98, 1.00), floor=(0.52, 0.58, 0.70), glow=0.0),
    "hook":    dict(top=(0.98, 0.66, 0.30), bot=(1.00, 0.86, 0.56), floor=(0.62, 0.40, 0.24), glow=1.0),
    "explain": dict(top=(0.98, 0.92, 0.96), bot=(0.96, 0.86, 0.92), floor=(0.62, 0.46, 0.56), glow=0.4),
    "payoff":  dict(top=(0.98, 0.84, 0.90), bot=(1.00, 0.95, 0.97), floor=(0.62, 0.44, 0.52), glow=0.9),
}


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 120, 400, 300, 240)
    elif act == "hook":
        for k in range(16):
            ph = (t * 0.35 + k / 16) % 1.0
            P.penny(ctx, 60 + (k * 173) % 960, 300 + 900 * ph, 1.0, spin=t * 5 + k)
    elif act == "explain":
        C.sign(ctx, t, "WHAT ARE YOU THINKING?", (0.86, 0.38, 0.60), w=820)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            P.thought(ctx, 0, 0, 380, 200)
            for k in range(3):
                C.disc(ctx, -70 + 70 * k, 10, 14, (0.62, 0.40, 0.56), lw=0)
            P.penny(ctx, 0, -190 + 20 * math.sin(t * 3), 1.0, spin=t * 4)
            ctx.restore()
    else:
        a = C.pop(t, "payoff")
        for k, (x, y) in enumerate(((120, 900), (960, 880), (180, 1080), (900, 1100))):
            C.heart(ctx, x, y + 12 * math.sin(t * 3 + k), 1.1, a=a)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        g0 = E._TL.act_start("gag") or 0.0
        E.kiki(ctx, t, "wise", "chin", (-0.2, -0.8), dx=120)
        kx, ky = C.kiki_at(t, 0, -470, dx=120)
        P.thought(ctx, kx - 20, ky - 120, 360, 200, slot=True)
        for k in range(3):
            C.disc(ctx, kx + 30 - 25 * k, ky + 30 + 40 * k, 14 - 3 * k, (1.0, 0.86, 0.92), lw=4)
        u = ((t - g0) % 3.0) / 3.0   # the penny drops into the slot every 3 s
        py = ky - 360 + 220 * min(1.0, u * 1.6)
        if u < 0.62:
            P.penny(ctx, kx - 20, py, 1.0, spin=t * 6)
        else:
            C.burst(ctx, kx - 20, ky - 330, 120, "KA-CHING!", 30)
        E.bruno(ctx, t, "excited", "up", (0.8, -0.8), dx=-90)
    else:
        C.rest(ctx, t, act, beat)
