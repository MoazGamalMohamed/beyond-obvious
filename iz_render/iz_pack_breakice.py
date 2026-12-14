"""IZ-069 'break the ice' - gag: at a quiet party Bruno whacks a huge block of ice with a hammer; chunks fly and
the room goes still and chilly. Explain: help new friends start talking (two shy kids, a HI! bubble).
Payoff: the ice is a puddle and the party is on."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.74, 0.86, 0.98), bot=(0.92, 0.96, 1.00), floor=(0.62, 0.52, 0.66), glow=0.0),
    "hook":    dict(top=(0.40, 0.76, 0.98), bot=(0.74, 0.92, 1.00), floor=(0.34, 0.54, 0.72), glow=1.0),
    "explain": dict(top=(0.98, 0.76, 0.48), bot=(1.00, 0.92, 0.72), floor=(0.62, 0.48, 0.36), glow=0.4),
    "payoff":  dict(top=(0.98, 0.62, 0.78), bot=(1.00, 0.86, 0.70), floor=(0.56, 0.46, 0.66), glow=0.9),
}
ICE = (0.78, 0.92, 1.00)
BLOCK_X = 780


def ice_block(ctx, x, y, w, h, cracks=0.0):
    D.rrect(ctx, x - w / 2, y - h, w, h, 22); D.fill_stroke(ctx, ICE, lw=8)
    ctx.move_to(x - w / 2 + 30, y - h + 40); ctx.line_to(x - w / 2 + 90, y - h + 40)
    ctx.move_to(x - w / 2 + 30, y - h + 70); ctx.line_to(x - w / 2 + 60, y - h + 70)
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()
    if cracks > 0:
        n = int(1 + 5 * cracks)
        for k in range(n):
            a = -math.pi * 0.9 + k * 0.5
            ctx.move_to(x - 20, y - h + 30)
            ctx.line_to(x - 20 + 60 * math.cos(a) * 1.6, y - h + 30 - 60 * math.sin(a))
            ctx.line_to(x - 20 + 120 * math.cos(a) * 1.4, y - h + 30 - 110 * math.sin(a) + 20)
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()


def chunk(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-30, -20); ctx.line_to(26, -28); ctx.line_to(34, 18); ctx.line_to(-18, 30); ctx.close_path()
    D.fill_stroke(ctx, ICE, lw=5 / max(s, 0.4)); ctx.restore()


def hammer(ctx, x, y, ang):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    D.rrect(ctx, -10, -230, 20, 240, 8); D.fill_stroke(ctx, (0.70, 0.48, 0.30), lw=5)
    D.rrect(ctx, -70, -290, 140, 70, 14); D.fill_stroke(ctx, (0.62, 0.64, 0.70), lw=6)
    ctx.restore()


def guest(ctx, x, y, col, hat):
    C.disc(ctx, x, y - 40, 40, col, lw=5)
    for sx in (-1, 1):
        C.disc(ctx, x + sx * 14, y - 46, 5, INK, lw=0)
    ctx.move_to(x - 12, y - 22); ctx.line_to(x + 12, y - 22); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(x - 26, y - 76); ctx.line_to(x, y - 140); ctx.line_to(x + 26, y - 76); ctx.close_path(); D.fill_stroke(ctx, hat, lw=4)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act in ("gag", "payoff"))
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        Q.bunting(ctx, 520, t)
        for k, (x, c) in enumerate(((120, (0.95, 0.36, 0.46)), (980, (0.36, 0.70, 0.96)), (900, (1.0, 0.84, 0.30)))):
            ctx.move_to(x, 760); ctx.curve_to(x + 10, 840, x - 10, 900, x, 980)
            ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
            ctx.save(); ctx.scale(1, 1.2); ctx.arc(x, 690 / 1.2, 56, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, c, lw=5)
        for i in range(6):   # the chill: frosty swirls drifting up
            ph = (t * 0.4 + i / 6) % 1.0
            D.text(ctx, "*", 100 + i * 170, 1000 - 300 * ph, 40, WHITE, INK, sw=3, alpha=1 - ph)
    elif act == "hook":
        for i in range(5):
            on = int(t / beat + i) % 2
            x = 140 + i * 200; y = 820 + 30 * math.sin(t * 3 + i)
            ice_block(ctx, x, y, 140, 140, cracks=1.0 if on else 0.0)
    elif act == "explain":
        C.sign(ctx, t, "HELP PEOPLE TALK", (0.90, 0.46, 0.20))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 880); ctx.scale(1.4 * a, 1.4 * a)
            guest(ctx, -150, 40, (0.98, 0.80, 0.62), (0.36, 0.70, 0.96)); guest(ctx, 150, 40, (0.80, 0.62, 0.48), (0.95, 0.36, 0.46))
            h0 = E._TL.act_start("explain") or 0.0
            if t - h0 > 0.8:
                P.speech(ctx, -170, -190, "HI!", size=54, bg=(1.0, 0.98, 0.86))
            if t - h0 > 1.8:
                P.speech(ctx, 130, -170, "HELLO!", size=48, bg=(0.86, 0.96, 1.0), tail=-1)
            ctx.restore()
    else:
        ctx.save(); ctx.translate(540, 1240); ctx.scale(1, 0.25); ctx.arc(0, 0, 300, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(0.60, 0.82, 1.0, 0.7); ctx.fill()
        Q.bunting(ctx, 520, t)
        for i in range(18):
            ph = (t * 0.5 + i / 18) % 1.0
            ctx.rectangle((i * 151) % W, 560 + 600 * ph, 14, 24)
            ctx.set_source_rgb(*[(0.95, 0.36, 0.46), (1.0, 0.84, 0.30), (0.36, 0.70, 0.96)][i % 3]); ctx.fill()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        g0 = E._TL.act_start("gag") or 0.0
        u = ((t - g0) % 1.25) / 1.25
        hit = u > 0.55
        cr = min(1.0, (t - g0) / 6.0)
        ice_block(ctx, BLOCK_X, GROUND_Y - 4, 340, 360, cracks=0.3 + 0.7 * cr)
        E.bruno(ctx, t, "excited" if not hit else "shock", "both_up", (0.6, -0.3), dx=-40)
        px, py = C.bruno_paw(t, "both_up", 1, dx=-40)
        ang = -0.6 + 1.9 * (min(1.0, u / 0.55) ** 2) if not hit else 1.3   # wind up, then smash
        hammer(ctx, px, py, ang)
        if hit:
            k = (u - 0.55) / 0.45
            for i in range(7):
                a = -math.pi * (0.2 + 0.6 * i / 6)
                chunk(ctx, BLOCK_X - 60 + 260 * k * math.cos(a), GROUND_Y - 330 + 300 * k * math.sin(a) + 300 * k * k,
                      0.9 - 0.3 * (i % 2), k * 6 + i)
            C.burst(ctx, BLOCK_X - 40, 820, 110, "CRACK!", 42, fill=(0.86, 0.96, 1.0), col=(0.20, 0.46, 0.80))
        E.kiki(ctx, t, "shock", "chin", (-0.8, -0.2), dx=-560, scale=0.70)
    else:
        C.rest(ctx, t, act, beat)
