"""IZ-088 word origin 'robot' - gag: Bruno builds a cardboard robot to do his chores; it beeps and hands Bruno the
mop instead. Explain: robota means hard work in Czech; a play from 1920 (R.U.R.) gave us the word. Payoff:
robot and Bruno cleaning together."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.90, 0.88, 0.80), bot=(0.98, 0.96, 0.90), floor=(0.62, 0.52, 0.42), glow=0.0),
    "hook":    dict(top=(0.30, 0.72, 0.90), bot=(0.62, 0.90, 0.98), floor=(0.26, 0.46, 0.60), glow=1.0),
    "explain": dict(top=(0.56, 0.22, 0.30), bot=(0.76, 0.36, 0.40), floor=(0.40, 0.20, 0.24), glow=0.4),
    "payoff":  dict(top=(0.70, 0.90, 0.80), bot=(0.88, 0.98, 0.92), floor=(0.48, 0.66, 0.56), glow=0.9),
}
CARD = (0.84, 0.66, 0.44)


def robot(ctx, x, y, s=1.0, t=0.0, arm=0.0):
    """Cardboard robot standing at (x, y); arm in radians lifts its right arm."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sx in (-1, 1):
        D.rrect(ctx, sx * 50 - 22, -120, 44, 120, 8); D.fill_stroke(ctx, CARD, lw=6)
    D.rrect(ctx, -110, -330, 220, 220, 14); D.fill_stroke(ctx, CARD, lw=7)
    C.disc(ctx, 0, -230, 30, (0.95, 0.36, 0.40) if int(t * 4) % 2 else (0.40, 0.80, 0.46), lw=5)
    D.rrect(ctx, -90, -470, 180, 140, 14); D.fill_stroke(ctx, CARD, lw=7)
    for sx in (-1, 1):
        C.disc(ctx, sx * 40, -410, 24, (0.80, 0.82, 0.88), lw=5); C.disc(ctx, sx * 40, -410, 9, INK, lw=0)
    ctx.rectangle(-40, -370, 80, 12); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(0, -470); ctx.line_to(0, -520); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    C.disc(ctx, 0, -530, 14, (1.0, 0.82, 0.26), lw=4)
    ctx.save(); ctx.translate(-110, -300); ctx.rotate(0.3)
    D.rrect(ctx, -30, 0, 34, 150, 10); D.fill_stroke(ctx, CARD, lw=6); ctx.restore()
    ctx.save(); ctx.translate(110, -300); ctx.rotate(-0.3 - arm)
    D.rrect(ctx, -4, 0, 34, 150, 10); D.fill_stroke(ctx, CARD, lw=6); ctx.restore()
    ctx.restore()


def mop(ctx, x, y, ang, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    D.rrect(ctx, -8, -300, 16, 300, 6); D.fill_stroke(ctx, (0.70, 0.50, 0.30), lw=5)
    for k in range(7):
        ctx.move_to(-40 + 13 * k, 0); ctx.curve_to(-44 + 13 * k, 40, -36 + 13 * k, 60, -40 + 13 * k, 90)
    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke_preserve()
    ctx.set_source_rgb(0.96, 0.94, 0.86); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act in ("gag", "payoff"))
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 120, 520, 220, 220)
        for k, (x, r) in enumerate(((180, 0.3), (300, -0.5), (900, 0.8), (980, -0.2))):   # mess
            P.paper(ctx, x, GROUND_Y - 20, r, 0.8)
        C.disc(ctx, 600, GROUND_Y - 30, 30, (0.95, 0.36, 0.40), lw=5)
    elif act == "hook":
        for i in range(4):
            b = abs(math.sin((t / beat) * math.pi + i * 0.8))
            robot(ctx, 160 + i * 250, 1000 - 80 * b, 0.55, t + i, arm=0.8 * b)
    elif act == "explain":
        C.sign(ctx, t, "ROBOTA = WORK", (0.56, 0.20, 0.28))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            for sx in (-1, 1):   # theatre curtains around a poster
                ctx.move_to(sx * 330, -260); ctx.curve_to(sx * 260, -100, sx * 300, 100, sx * 240, 260)
                ctx.line_to(sx * 360, 260); ctx.line_to(sx * 360, -260); ctx.close_path(); D.fill_stroke(ctx, (0.86, 0.18, 0.26), lw=6)
            P.poster(ctx, 0, 0, [("R.U.R.", 70, INK), ("A PLAY", 40, INK), ("1920", 60, (0.86, 0.18, 0.26))], w=380, h=400)
            D.label(ctx, "CZECH", 0, 250, 40, WHITE, (0.20, 0.36, 0.70))
            ctx.restore()
    else:
        robot(ctx, 130, 1250, 0.5, t, arm=0.5 + 0.4 * math.sin(t * 4))
        mop(ctx, 990, 1240, 0.3 * math.sin(t * 4), 0.7)
        for i in range(8):
            Q.sparkle(ctx, (i * 173 + 60) % W, 700 + 300 * ((t * 0.3 + i / 8) % 1.0), 14)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        robot(ctx, 780, GROUND_Y, 1.0, t, arm=0.6)
        D.label(ctx, "BEEP!", 900, 640, 46, WHITE, (0.30, 0.62, 0.86))
        E.bruno(ctx, t, "shock", "present", (0.8, -0.2), dx=-80)
        px, py = C.bruno_paw(t, "present", 1, dx=-80)
        mop(ctx, px + 10, py + 150, 0.35 * math.sin(t * 5), 0.9)
        C.burst(ctx, 200, 640, 100, "HUH?!", 46)
        E.kiki(ctx, t, "sly", "chin", (0.6, 0.0), dx=-570, scale=0.62)
    else:
        C.rest(ctx, t, act, beat)
