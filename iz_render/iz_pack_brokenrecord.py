"""IZ-133 'Like a broken record' - gag: a retro living-room dance party; the cracked record on the turntable skips and
Bruno gets stuck in a loop, the same flip-and-point move again and again (ghost copies trail him) while his "CAN I
HAVE A TREAT?" bubbles pile up and a REPEAT counter climbs. Explain: the same thing again (one speech bubble copied
five times). Payoff: one treat, the record plays smoothly."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q
import iz_pack_props4 as F
import iz_pack_props5 as V
import idiomzoo as IZ

PALETTE = {
    "gag":     dict(top=(0.36, 0.14, 0.42), bot=(0.66, 0.26, 0.60), floor=(0.30, 0.16, 0.34), glow=0.5),
    "hook":    dict(top=(0.90, 0.24, 0.56), bot=(1.00, 0.56, 0.74), floor=(0.62, 0.14, 0.40), glow=1.0),
    "explain": dict(top=(0.98, 0.94, 0.98), bot=(1.00, 1.00, 1.00), floor=(0.78, 0.70, 0.80), glow=0.4),
    "payoff":  dict(top=(0.42, 0.30, 0.78), bot=(0.74, 0.64, 0.96), floor=(0.36, 0.26, 0.52), glow=0.9),
}
LOOP = 0.62                                                           # s: the one move he is stuck on
LIGHTS = ((1.0, 0.36, 0.56), (0.36, 0.86, 0.98), (1.0, 0.86, 0.30), (0.62, 0.98, 0.50))


def _u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def vinyl(ctx, x, y, r, spin, label=(0.95, 0.36, 0.46)):
    ctx.arc(x, y, r, 0, 2 * math.pi); D.fill_stroke(ctx, (0.10, 0.10, 0.12), lw=6)
    for k in (0.8, 0.62):
        ctx.arc(x, y, r * k, spin, spin + 4.0); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(x, y, r * 0.3, 0, 2 * math.pi); ctx.set_source_rgb(*label); ctx.fill()
    ctx.arc(x, y, r * 0.06, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()


def disco(ctx, t):
    bx, by = 880, 400                                                  # off to the side: the cover title owns the top centre
    ctx.move_to(bx, 0); ctx.line_to(bx, by - 60); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(bx, by, 60, 0, 2 * math.pi); D.fill_stroke(ctx, (0.82, 0.84, 0.90), lw=6)
    for i in range(5):
        for j in range(5):
            ctx.rectangle(bx - 42 + 17 * i, by - 42 + 17 * j, 13, 13); ctx.set_source_rgba(1, 1, 1, 0.35 + 0.35 * math.sin(t * 6 + i + j)); ctx.fill()
    for i, col in enumerate(LIGHTS):
        a = 1.3 + i * 0.45 + 0.4 * math.sin(t * 1.4 + i)
        ctx.move_to(bx, by + 10); ctx.line_to(bx + 1600 * math.cos(a) - 60, by + 1600 * math.sin(a)); ctx.line_to(bx + 1600 * math.cos(a) + 60, by + 1600 * math.sin(a))
        ctx.close_path(); ctx.set_source_rgba(*col, 0.12); ctx.fill()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act == "gag")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        disco(ctx, t)
        V.turntable(ctx, 860, GROUND_Y + 10, 0.9, t=t, crack=True, spin=0.4)
        u = _u(t)
        n = 1 + int(u * 11)
        D.font(ctx, 44); lx, ly = C.keep_in(ctx, 860, 900, D.text_w(ctx, "REPEAT x%d" % n) / 2 + 22, 32)   # Dec 22: counter stays whole in close-ups
        D.label(ctx, "REPEAT x%d" % n, lx, ly, 44, (1.0, 0.86, 0.30), INK)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: vinyl(ctx, x, y, 80, t * 4 + i, LIGHTS[i % 4]), amp=140)
    elif act == "explain":
        C.sign(ctx, t, "SAME THING, AGAIN!", (0.66, 0.26, 0.60))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            h0 = E._TL.act_start("explain") or 0.0
            n = min(5, 1 + int((t - h0) * 3))
            for k in range(n):
                P.speech(ctx, -150 + 70 * k, -200 + 90 * k, "TREAT PLEASE?", 40)
            ctx.restore()
    else:
        disco(ctx, t)
        V.turntable(ctx, 880, GROUND_Y + 10, 0.8, t=t, crack=False)
        for k in range(3):
            ph = (t * 0.7 + k / 3) % 1.0
            P.note(ctx, 840 + 50 * k, 1000 - 220 * ph, 0.8, col=WHITE, a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        p = (t % LOOP) / LOOP                                               # the same move, over and over
        jump = -90 * math.sin(p * math.pi)
        pose = "up" if p < 0.5 else "point"
        for k, al in ((2, 0.18), (1, 0.32)):                                # ghost copies of the same move
            ctx.push_group()
            IZ.dog(ctx, E.BRUNO_X - 150 - 70 * k, GROUND_Y + jump, 1.0, t, 0.0, "excited", (0.6, -0.2), pose)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(al)
        E.bruno(ctx, t, "excited", pose, (0.6, -0.2), dx=-150, dy=jump)
        u = _u(t)
        nb = 1 + int(u * 4.5)
        for k in range(min(nb, 4)):
            P.speech(ctx, 560 + 14 * (k % 2), 800 - 88 * k, "CAN I HAVE A TREAT?", 32)
        E.kiki(ctx, t, "panic", "both_up", (-0.6, 0), dx=-40, dy=-10, scale=0.78)
    elif act == "payoff":
        C.rest(ctx, t, act, beat)
        px, py = C.bruno_paw(t, "wave", side=1)
        Q.bone(ctx, px + 10, py - 20, 0.7, rot=0.5)
    else:
        C.rest(ctx, t, act, beat)
