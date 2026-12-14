"""IZ-099 'play it by ear' - gag: Bruno at a grand piano plays it with his floppy ear; crooked notes fly and
Kiki covers her ears. Explain: no plan, decide as you go (a crossed-out plan, then a path that branches).
Payoff: notes and signposts, a fun weekend."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props3 as R

PALETTE = {
    "gag":     dict(top=(0.30, 0.22, 0.42), bot=(0.56, 0.40, 0.66), floor=(0.62, 0.38, 0.30), glow=0.0),
    "hook":    dict(top=(0.20, 0.62, 0.72), bot=(0.52, 0.86, 0.88), floor=(0.18, 0.44, 0.52), glow=1.0),
    "explain": dict(top=(0.94, 0.88, 0.70), bot=(1.00, 0.97, 0.88), floor=(0.70, 0.62, 0.44), glow=0.4),
    "payoff":  dict(top=(0.70, 0.86, 0.98), bot=(0.90, 0.96, 1.00), floor=(0.50, 0.74, 0.42), glow=0.9),
}


def signpost(ctx, x, y, labels, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-10, -300, 20, 300); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=5)
    for k, (txt, dirn) in enumerate(labels):
        yy = -270 + 80 * k
        ctx.move_to(0, yy - 28); ctx.line_to(dirn * 150, yy - 28); ctx.line_to(dirn * 180, yy); ctx.line_to(dirn * 150, yy + 28)
        ctx.line_to(0, yy + 28); ctx.close_path(); D.fill_stroke(ctx, (0.98, 0.92, 0.74), lw=5)
        D.text(ctx, txt, dirn * 80, yy + 12, 32, INK)
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act == "gag")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for x in (120, 960):   # stage curtains
            ctx.move_to(x - 160, 0); ctx.line_to(x + 160 * (1 if x < 500 else -1) * 0.2, 0)
            ctx.curve_to(x, 500, x + (60 if x < 500 else -60), 900, x + (40 if x < 500 else -40), GROUND_Y)
            ctx.line_to(x - 160 * (1 if x < 500 else -1), GROUND_Y); ctx.close_path(); D.fill_stroke(ctx, (0.80, 0.18, 0.26), lw=6)
        for k in range(3):     # spotlight
            ctx.move_to(540 - 60 + 30 * k, 0); ctx.line_to(240 + 140 * k, GROUND_Y); ctx.line_to(360 + 140 * k, GROUND_Y)
            ctx.close_path(); ctx.set_source_rgba(1, 0.96, 0.80, 0.08); ctx.fill()
        R.grand_piano(ctx, 470, GROUND_Y, 1.0)
        R.keyboard(ctx, 560, GROUND_Y - 300, w=320, h=84, lit=int(t * 6) % 8, n=8)   # behind Bruno: his ear plays it
    elif act == "hook":
        n = 14; lit = int(t / beat * 2) % n
        R.keyboard(ctx, 540, 800, w=980, h=170, lit=lit, n=n)
        for k in range(5):
            ph = (t * 0.6 + k / 5) % 1.0
            P.note(ctx, 120 + k * 200, 760 - 200 * ph, 1.0, col=WHITE, a=1 - ph)
    elif act == "explain":
        C.sign(ctx, t, "NO PLAN, DECIDE AS YOU GO", (0.20, 0.56, 0.66))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            P.poster(ctx, -200, 0, [("PLAN", 54, (0.20, 0.56, 0.66)), ("9:00 PARK", 34, INK), ("10:00 ZOO", 34, INK), ("11:00 POOL", 34, INK)], w=260, h=320, rot=-0.06)
            P.cross(ctx, -200, 0, 1.3)
            ctx.move_to(40, 200); ctx.curve_to(80, 120, 120, 60, 170, 20)
            ctx.set_source_rgb(*INK); ctx.set_line_width(34); ctx.set_line_cap(1); ctx.stroke()
            ctx.move_to(40, 200); ctx.curve_to(80, 120, 120, 60, 170, 20)
            ctx.set_source_rgb(0.98, 0.88, 0.62); ctx.set_line_width(22); ctx.stroke()
            for x1, y1 in ((330, -110), (130, -190), (360, 60)):
                P.arrow(ctx, 170, 20, x1, y1, col=(0.20, 0.56, 0.66), lw=16, head=36)
            R.qmark(ctx, 260, -160, 96, col=(0.98, 0.56, 0.30))
            ctx.restore()
    else:
        signpost(ctx, 110, 1180, [("PARK", 1), ("ZOO", 1)], 0.8)
        signpost(ctx, 970, 1180, [("BEACH", -1), ("?", -1)], 0.8)
        for k in range(6):
            ph = (t * 0.4 + k / 6) % 1.0
            P.note(ctx, 220 + k * 130, 1060 - 220 * ph, 0.9, col=(0.20, 0.56, 0.66), a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        def b():
            E.bruno(ctx, t, "excited", "present", (0.8, 0.6), dx=-90)
        bx, by = C.bruno_at(t, 0, 0, dx=-90)
        C.tilted(ctx, 0.40 + 0.06 * math.sin(t * 7), bx, by, b)     # leaning so the ear flops on the keys
        for k in range(5):
            ph = (t * 0.8 + k / 5) % 1.0
            ctx.save(); ctx.translate(520 + 60 * k + 40 * math.sin(t * 3 + k), 1000 - 380 * ph); ctx.rotate(0.6 * math.sin(t * 4 + k))
            P.note(ctx, 0, 0, 1.1, col=(1.0, 0.86, 0.40), a=1 - ph); ctx.restore()
        E.kiki(ctx, t, "shock", "both_up", (-0.6, 0.2), dx=190, scale=0.82)
        R.burst(ctx, 880, 740, "PLINK!", 38)
    else:
        C.rest(ctx, t, act, beat)
