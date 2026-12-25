"""IZ-129 'Keep your eyes peeled' - gag: on a jungle treasure hunt Bruno sticks banana peels over his eyes and walks
right past the glowing treasure chest behind him, map in paw, while Kiki points at it from a vine. Explain: watch
carefully (a big eye scanning left and right under a magnifying glass). Payoff: an ice cream truck rolls in."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props3 as R
import iz_pack_props4 as F
import iz_pack_props5 as V

PALETTE = {
    "gag":     dict(top=(0.44, 0.74, 0.46), bot=(0.80, 0.94, 0.62), floor=(0.66, 0.52, 0.32), glow=0.3),
    "hook":    dict(top=(0.98, 0.78, 0.20), bot=(1.00, 0.94, 0.56), floor=(0.84, 0.58, 0.16), glow=1.0),
    "explain": dict(top=(0.94, 0.98, 0.92), bot=(1.00, 1.00, 0.98), floor=(0.66, 0.74, 0.60), glow=0.4),
    "payoff":  dict(top=(0.40, 0.78, 0.92), bot=(0.80, 0.94, 1.00), floor=(0.62, 0.62, 0.66), glow=0.9),
}
JUNGLE = ((0.20, 0.56, 0.30), (0.30, 0.68, 0.34), (0.16, 0.46, 0.26))


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def big_leaf(ctx, x, y, s, rot, col):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.curve_to(60, -80, 60, -220, 0, -300); ctx.curve_to(-60, -220, -60, -80, 0, 0); ctx.close_path()
    D.fill_stroke(ctx, col, lw=6)
    ctx.move_to(0, -10); ctx.line_to(0, -280); ctx.set_source_rgba(*INK, 0.3); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def ice_cream_truck(ctx, x, y, t):
    ctx.save(); ctx.translate(x, y)
    D.rrect(ctx, -260, -300, 520, 250, 40); D.fill_stroke(ctx, (1.0, 0.86, 0.92), lw=8)
    D.rrect(ctx, -230, -270, 220, 120, 18); D.fill_stroke(ctx, (0.70, 0.88, 1.0), lw=6)
    ctx.rectangle(-260, -110, 520, 30); D.fill_stroke(ctx, (0.96, 0.46, 0.62), lw=6)
    F.ice_cream(ctx, 120, -170, 1.0)
    for wx in (-160, 160):
        ctx.arc(wx, -40, 48, 0, 2 * math.pi); D.fill_stroke(ctx, (0.24, 0.24, 0.28), lw=6)
        ctx.arc(wx, -40, 18, 0, 2 * math.pi); D.fill_stroke(ctx, (0.84, 0.84, 0.88), lw=4)
    for i in range(3):
        ph = (t * 0.8 + i / 3) % 1.0
        P.note(ctx, -300 - 60 * i, -330 - 160 * ph, 0.7, col=(0.96, 0.46, 0.62), a=1 - ph)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for x, s, r, c in ((40, 1.6, 0.5, 0), (160, 1.3, -0.3, 1), (960, 1.7, -0.5, 2), (1060, 1.3, 0.2, 0), (560, 1.0, 0.1, 1)):
            big_leaf(ctx, x, GROUND_Y - 40, s, r + 0.05 * math.sin(t * 1.5 + x), JUNGLE[c])
        for vx in (300, 700):                                                     # hanging vines
            ctx.move_to(vx, 140); ctx.curve_to(vx - 40, 400, vx + 40, 600, vx, 820)
            ctx.set_source_rgb(0.22, 0.48, 0.24); ctx.set_line_width(14); ctx.stroke()
        ctx.move_to(0, GROUND_Y + 60); ctx.curve_to(300, GROUND_Y + 20, 700, GROUND_Y + 90, W, GROUND_Y + 40)
        ctx.set_source_rgba(0.86, 0.72, 0.48, 0.8); ctx.set_line_width(60); ctx.stroke()            # the path
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: R.big_eye(ctx, x, y + 50, 50, look=(math.sin(t * 2.4 + i), 0.15), vein=False), amp=150)   # Dec 25: eyes, not yellow-on-yellow bananas
    elif act == "explain":
        C.sign(ctx, t, "WATCH CAREFULLY", (0.30, 0.62, 0.36))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 780); ctx.scale(a, a)
            sc = math.sin(t * 2.4)
            R.big_eye(ctx, 0, 0, 150, look=(sc, 0), vein=False)
            V.magnifier(ctx, 260 * sc, -20, 1.0, rot=0.2)
            for k in (-1, 1):
                P.arrow(ctx, k * 230, 230, k * 360, 230, col=(0.30, 0.62, 0.36))
            ctx.restore()
    else:
        C.sun(ctx, t, 880, 330, 90)
        k = min(1.0, max(0.0, (t - (E._TL.act_start("payoff") or 0.0)) / 1.6))
        ice_cream_truck(ctx, 1400 - 700 * k, GROUND_Y - 330, t)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _u(t)
        dx = 120 + 300 * u                                                       # walks right, away from the chest
        glow = 0.6 + 0.4 * math.sin(t * 4)
        V.chest(ctx, 190, GROUND_Y + 30, 1.0, glow=glow, open_k=0.15)
        for i in range(4):
            ph = (t * 0.7 + i / 4) % 1.0
            if ph < 0.8:
                F.coin(ctx, 130 + 50 * i, GROUND_Y - 140 - 120 * ph, 18, spin=t * 5 + i)
        E.bruno(ctx, t, "excited", "both_up", (0.6, -0.2), dx=dx, dy=-8 * abs(math.sin(t * 5)))
        hx, hy = C.bruno_at(t, 0, -262, dx=dx, dy=-8 * abs(math.sin(t * 5)))
        V.banana_peel(ctx, hx - 4, hy, 0.78, rot=0.15 * math.sin(t * 5))
        V.banana_peel(ctx, hx + 70, hy + 6, 0.74, rot=-0.1 + 0.15 * math.sin(t * 5 + 1))
        px, py = C.bruno_paw(t, "both_up", side=1, dx=dx)
        P.paper(ctx, px + 20, py - 30, 0.2 * math.sin(t * 3), 0.9)
        P.cross(ctx, px + 30, py - 30, 0.4)
        kx, ky = 250, 700 + 20 * math.sin(t * 2)
        ctx.move_to(kx, 140); ctx.line_to(kx, ky - 180); ctx.set_source_rgb(0.22, 0.48, 0.24); ctx.set_line_width(12); ctx.stroke()
        E.kiki(ctx, t, "panic", "point", (0.2, 0.9), dx=kx - E.KIKI_X, dy=ky - GROUND_Y + 300, scale=0.74)
        R.burst(ctx, 560, 560, "BEHIND YOU!", 34)
    elif act == "payoff":
        C.rest(ctx, t, act, beat)
    else:
        C.rest(ctx, t, act, beat)
