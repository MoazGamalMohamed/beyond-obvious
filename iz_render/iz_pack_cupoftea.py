"""IZ-117 'not my cup of tea' - gag: at a garden tea party every cup Bruno grabs has someone else's name on it:
DUCK, CAT, OWL. Not my cup! Explain: something you don't really like (thumbs down at a spooky movie, thumbs
up at a game). Payoff: Bruno's own cup."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q
import iz_pack_props3 as R
import iz_pack_props4 as F

PALETTE = {
    "gag":     dict(top=(0.80, 0.92, 0.80), bot=(0.94, 0.99, 0.92), floor=(0.52, 0.76, 0.44), glow=0.0),
    "hook":    dict(top=(0.86, 0.42, 0.58), bot=(0.98, 0.70, 0.80), floor=(0.56, 0.28, 0.40), glow=1.0),
    "explain": dict(top=(0.90, 0.88, 0.98), bot=(0.97, 0.96, 1.00), floor=(0.62, 0.60, 0.74), glow=0.4),
    "payoff":  dict(top=(0.98, 0.84, 0.62), bot=(1.00, 0.95, 0.84), floor=(0.56, 0.74, 0.46), glow=0.9),
}


def thumb(ctx, x, y, up=True, s=1.0, col=(0.98, 0.84, 0.70)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s if up else -s)
    D.rrect(ctx, -40, -20, 80, 90, 20); D.fill_stroke(ctx, col, lw=6)
    D.rrect(ctx, -40, -90, 34, 90, 16); D.fill_stroke(ctx, col, lw=6)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for x in (120, 960):
            C.flower(ctx, x, GROUND_Y, 1.2, col=(0.98, 0.45, 0.55)); C.flower(ctx, x + 60, GROUND_Y, 1.0, col=(1.0, 0.80, 0.30))
        ctx.rectangle(300, GROUND_Y - 230, 640, 30); D.fill_stroke(ctx, WHITE, lw=6)
        ctx.move_to(300, GROUND_Y - 200); ctx.line_to(940, GROUND_Y - 200); ctx.line_to(960, GROUND_Y - 120); ctx.line_to(280, GROUND_Y - 120); ctx.close_path()
        D.fill_stroke(ctx, (0.98, 0.82, 0.86), lw=5)
        for k, nm in enumerate(("DUCK", "OWL", "CAT")):
            F.cup(ctx, 600 + 150 * k, GROUND_Y - 236, 0.7, name=nm)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: F.cup(ctx, x, y + 60, 0.8, band=((0.96, 0.50, 0.60), (0.36, 0.62, 0.94), (0.40, 0.76, 0.46))[i % 3]))
    elif act == "explain":
        C.sign(ctx, t, "NOT YOUR THING", (0.50, 0.40, 0.80))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            D.rrect(ctx, -330, -140, 260, 190, 20); D.fill_stroke(ctx, (0.22, 0.20, 0.30), lw=6)
            ctx.arc(-200, -50, 50, math.pi, 2 * math.pi); ctx.line_to(-150, 20)
            for k in range(4):
                ctx.line_to(-150 - 25 * (k + 1), 20 - 14 * (k % 2))
            ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill()
            for ex in (-218, -182):
                ctx.arc(ex, -50, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
            thumb(ctx, -200, 160, up=False, s=0.8)
            D.rrect(ctx, 70, -140, 260, 190, 20); D.fill_stroke(ctx, (0.40, 0.76, 0.96), lw=6)
            Q.striped_ball(ctx, 200, -45, 60, spin=t * 2)
            thumb(ctx, 200, 160, up=True, s=0.8)
            ctx.restore()
    else:
        F.cup(ctx, 540, 1060, 0.8, name="BRUNO")
        for i in range(8):
            ph = (t * 0.35 + i / 8) % 1.0
            C.heart(ctx, (i * 151 + 60) % W, 1150 - 260 * ph, 0.6, a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "sad", "up", (0.6, -0.6), dx=-170)
        px, py = C.bruno_paw(t, "up", side=1, dx=-170)
        F.cup(ctx, px + 10, py + 20, 0.7, name="CAT", band=(0.36, 0.62, 0.94))
        E.kiki(ctx, t, "sly", "point", (-0.6, 0.0), dx=230, dy=0, scale=0.72)
        R.burst(ctx, 300, 640, "NOT MINE!", 36)
    else:
        C.rest(ctx, t, act, beat)
