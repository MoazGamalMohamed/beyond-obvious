"""IZ-121 'a cat in your throat' (French saying, world_proverb) - gag: on stage at the mic Bruno opens his mouth
to sing and only meows come out; a kitten pops up in his song bubble. Explain: in France a croaky voice is a
cat in your throat, in English it is a frog (Academie francaise 9e 'chat'; Wiktionary). Payoff: cat and frog."""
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
import iz_pack_frogthroat as FT

PALETTE = {
    "gag":     dict(top=(0.30, 0.16, 0.32), bot=(0.50, 0.26, 0.44), floor=(0.52, 0.34, 0.26), glow=0.0),
    "hook":    dict(top=(0.98, 0.66, 0.36), bot=(1.00, 0.84, 0.60), floor=(0.70, 0.44, 0.24), glow=1.0),
    "explain": dict(top=(0.88, 0.92, 0.98), bot=(0.96, 0.98, 1.00), floor=(0.58, 0.64, 0.76), glow=0.4),
    "payoff":  dict(top=(0.58, 0.82, 0.62), bot=(0.84, 0.95, 0.84), floor=(0.40, 0.58, 0.40), glow=0.9),
}
FR = ((0.10, 0.30, 0.70), (1.0, 1.0, 1.0), (0.86, 0.16, 0.22))


def flag_fr(ctx, x, y, w=150, h=96):
    for k, col in enumerate(FR):
        ctx.rectangle(x - w / 2 + k * w / 3, y - h / 2, w / 3 + 0.5, h); ctx.set_source_rgb(*col); ctx.fill()
    ctx.rectangle(x - w / 2, y - h / 2, w, h); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()


def curtains(ctx):
    col = (0.74, 0.14, 0.22)
    for x0, sgn in ((0, 1), (W, -1)):
        ctx.move_to(x0, 0); ctx.line_to(x0 + sgn * 170, 0); ctx.curve_to(x0 + sgn * 120, 600, x0 + sgn * 200, 1000, x0 + sgn * 110, GROUND_Y)
        ctx.line_to(x0, GROUND_Y); ctx.close_path(); D.fill_stroke(ctx, col, lw=6)
        for k in (50, 100):
            ctx.move_to(x0 + sgn * k, 40); ctx.curve_to(x0 + sgn * (k - 20), 600, x0 + sgn * (k + 30), 1000, x0 + sgn * (k - 10), GROUND_Y - 20)
        ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(0, 0, W, 150); ctx.set_source_rgb(*col); ctx.fill()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        ctx.move_to(400, 150); ctx.line_to(560, 150); ctx.line_to(640, GROUND_Y); ctx.line_to(160, GROUND_Y); ctx.close_path()
        ctx.set_source_rgba(1.0, 0.96, 0.76, 0.22); ctx.fill()                          # spotlight
        curtains(ctx)
    elif act == "hook":
        def fn(x, y, i):
            if i % 2:
                P.note(ctx, x, y + 40, 1.3, col=WHITE)
            else:
                R.kitten(ctx, x, y, 0.9, t=t)
        F.bounce_row(ctx, t, beat, fn, amp=140)
    elif act == "explain":
        C.sign(ctx, t, "CROAKY VOICE", (0.40, 0.50, 0.78))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 2.0) / 0.5))       # the English side lands on line 2
            ctx.save(); ctx.translate(540, 790); ctx.scale(a, a)
            D.rrect(ctx, -320, -190, 300, 360, 30); D.fill_stroke(ctx, WHITE, lw=7)
            flag_fr(ctx, -170, -110, 150, 90)
            R.kitten(ctx, -170, 30, 0.95, t=t)
            D.label(ctx, "FRANCE", -170, 150, 36, WHITE, FR[0])
            if u > 0:
                ctx.save(); ctx.translate(170, 0); ctx.scale(u, u)
                D.rrect(ctx, -150, -190, 300, 360, 30); D.fill_stroke(ctx, WHITE, lw=7)
                FT.frog(ctx, 0, 0, 1.3, look=0.4 * math.sin(t * 2))
                D.label(ctx, "ENGLISH", 0, 150, 36, WHITE, (0.30, 0.62, 0.36))
                ctx.restore()
            ctx.restore()
    else:
        R.kitten(ctx, 130, 1080, 0.9, t=t)
        FT.frog(ctx, 950, 1220, 1.1, look=-0.6)
        for k in range(3):
            ph = (t * 0.5 + k / 3) % 1.0
            P.note(ctx, 220 + 300 * k, 1150 - 200 * ph, 0.8, col=WHITE, a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        dx = -80
        F.mic(ctx, 520, GROUND_Y, 0.62)
        E.bruno(ctx, t, "shock", "present", (0.6, -0.2), dx=dx)
        mx, my = C.bruno_at(t, 0, -176, dx=dx)
        bx, by = 610, 760                                     # song bubble with a kitten singing inside
        ctx.move_to(mx + 40, my - 30); ctx.line_to(bx - 60, by + 90); ctx.line_to(bx - 10, by + 110); ctx.close_path()
        D.fill_stroke(ctx, WHITE, lw=6)
        ctx.save(); ctx.translate(bx, by); ctx.scale(1.25, 1.0); ctx.arc(0, 0, 130, 0, 2 * math.pi); ctx.restore()
        D.fill_stroke(ctx, WHITE, lw=7)
        k = 1.0 + 0.08 * abs(math.sin((t / beat) * math.pi))
        R.kitten(ctx, bx - 40, by - 10, 0.9 * k, t=t)
        for i in range(2):
            P.note(ctx, bx + 70 + 40 * i, by + 10 - 50 * i, 0.7, col=(0.74, 0.14, 0.22))
        E.kiki(ctx, t, "shock", "both_up", (-0.8, -0.4), dx=230, scale=0.8)
    else:
        C.rest(ctx, t, act, beat)
