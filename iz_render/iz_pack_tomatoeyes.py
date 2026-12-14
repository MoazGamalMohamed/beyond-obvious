"""IZ-103 'tomatoes on your eyes' (German saying: Tomaten auf den Augen haben) - gag: Bruno searches the
bedroom for his red ball with two tomato slices over his eyes; the ball is right by his feet. Explain: you
miss what is right in front of you (DE flag; the tomatoes pop off and the eyes see the ball). Payoff: found!"""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q
import iz_pack_props3 as R

PALETTE = {
    "gag":     dict(top=(0.86, 0.80, 0.98), bot=(0.96, 0.93, 1.00), floor=(0.70, 0.52, 0.40), glow=0.0),
    "hook":    dict(top=(0.88, 0.24, 0.26), bot=(0.99, 0.56, 0.48), floor=(0.56, 0.18, 0.20), glow=1.0),
    "explain": dict(top=(0.96, 0.92, 0.80), bot=(1.00, 0.98, 0.92), floor=(0.70, 0.64, 0.50), glow=0.4),
    "payoff":  dict(top=(0.70, 0.88, 0.70), bot=(0.90, 0.97, 0.88), floor=(0.62, 0.50, 0.40), glow=0.9),
}
BALL = (0.92, 0.26, 0.28)


def bed(ctx, x, y):
    D.rrect(ctx, x - 200, y - 150, 400, 110, 20); D.fill_stroke(ctx, (0.36, 0.62, 0.94), lw=6)
    D.rrect(ctx, x - 210, y - 280, 40, 280, 14); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=6)
    D.rrect(ctx, x - 200, y - 190, 120, 60, 24); D.fill_stroke(ctx, WHITE, lw=5)
    for lx in (-190, 180):
        ctx.rectangle(x + lx, y - 40, 20, 40); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=5)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act in ("gag", "explain"))
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 760, 520, 220, 240, sky=(0.70, 0.84, 0.98))
        bed(ctx, 880, GROUND_Y)
        R.qmark(ctx, 200, 820, 110, col=(0.46, 0.36, 0.80))
        R.qmark(ctx, 620, 760, 90, col=(0.46, 0.36, 0.80))
    elif act == "hook":
        for i in range(5):
            b = abs(math.sin((t / beat) * math.pi + i * 0.6))
            R.tomato(ctx, 130 + i * 205, 880 - 140 * b, 62)
    elif act == "explain":
        C.sign(ctx, t, "YOU DON'T SEE IT", (0.86, 0.26, 0.26))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 1.4) / 0.4))
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            R.flag_de(ctx, -300, -150, 130, 84)
            for ex in (-90, 90):
                R.big_eye(ctx, ex, -20, 80, look=(0.2, 0.8), vein=False)
                if u < 1:
                    R.tomato_slice(ctx, ex + 200 * u * (1 if ex > 0 else -1), -20 - 160 * u, 84, rot=u * 3)
            ctx.arc(0, 170, 54, 0, 2 * math.pi); D.fill_stroke(ctx, BALL, lw=6)
            if u >= 1:
                P.arrow(ctx, 0, 70, 0, 108, col=INK)
                Q.sparkle(ctx, 70, 120, 20); Q.sparkle(ctx, -70, 140, 16)
            ctx.restore()
    else:
        R.keys(ctx, 120, 1040, 1.2, 0.3)
        ctx.arc(960, 1060, 56, 0, 2 * math.pi); D.fill_stroke(ctx, BALL, lw=6)
        for k in range(10):
            ph = (t * 0.4 + k / 10) % 1.0
            R.tomato_slice(ctx, (k * 173) % W, 1150 - 260 * ph, 22, rot=t + k)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "sad", "chin", (0.0, 0.0), dx=-40)
        for ex in (-34, 34):
            x, y = C.bruno_at(t, ex, -250, dx=-40)
            R.tomato_slice(ctx, x, y, 34, rot=ex * 0.01 + 0.2 * math.sin(t))
        bx, by = C.bruno_at(t, 150, -40, dx=-40)
        ctx.arc(bx, GROUND_Y - 40, 46, 0, 2 * math.pi); D.fill_stroke(ctx, BALL, lw=6)
        Q.sparkle(ctx, bx + 50, GROUND_Y - 100, 16, a=0.5 + 0.5 * math.sin(t * 6))
        E.kiki(ctx, t, "shock", "point", (-0.8, 0.4), dx=120, scale=0.86)
        R.burst(ctx, 860, 780, "RIGHT THERE!", 30)
    else:
        C.rest(ctx, t, act, beat)
