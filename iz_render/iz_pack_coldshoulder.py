"""IZ-089 'give someone the cold shoulder' - gag: Bruno's shoulder is made of ice and snow with icicles; he turns
it to Kiki, a freezing wind blows, and Kiki is stuck in an ice cube. Explain: ignore a friend on purpose (a friend
turning away, arms crossed). Payoff: snow melts, warm hearts."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.70, 0.84, 0.96), bot=(0.90, 0.96, 1.00), floor=(0.92, 0.96, 1.00), glow=0.0),
    "hook":    dict(top=(0.30, 0.50, 0.86), bot=(0.58, 0.76, 0.98), floor=(0.36, 0.48, 0.74), glow=1.0),
    "explain": dict(top=(0.84, 0.78, 0.96), bot=(0.95, 0.92, 1.00), floor=(0.60, 0.54, 0.74), glow=0.4),
    "payoff":  dict(top=(0.98, 0.76, 0.56), bot=(1.00, 0.92, 0.78), floor=(0.66, 0.56, 0.44), glow=0.9),
}
ICE = (0.80, 0.93, 1.00)


def snowflake(ctx, x, y, r, rot=0.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    for k in range(6):
        ctx.rotate(math.pi / 3); ctx.move_to(0, 0); ctx.line_to(0, -r)
        ctx.move_to(0, -r * 0.6); ctx.line_to(-r * 0.25, -r * 0.8); ctx.move_to(0, -r * 0.6); ctx.line_to(r * 0.25, -r * 0.8)
    ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(max(3, r * 0.12)); ctx.set_line_cap(1); ctx.stroke(); ctx.restore()


def icy_shoulder(ctx, x, y, t):
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(-110, 40); ctx.curve_to(-120, -80, 80, -120, 120, 0); ctx.curve_to(130, 60, 40, 80, -110, 40); ctx.close_path()
    D.fill_stroke(ctx, ICE, lw=7)
    for k in range(5):   # icicles
        x0 = -80 + 40 * k; L = 50 + 20 * ((k * 7) % 3)
        ctx.move_to(x0 - 12, 50); ctx.line_to(x0, 50 + L); ctx.line_to(x0 + 12, 50); ctx.close_path(); D.fill_stroke(ctx, ICE, lw=4)
    ctx.move_to(-60, -40); ctx.line_to(-10, -60); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(10); ctx.stroke()
    for k in range(3):
        Q.sparkle(ctx, -60 + 60 * k, -110 - 10 * math.sin(t * 5 + k), 14)
    ctx.restore()


def ice_cube(ctx, x, y, w, h):
    D.rrect(ctx, x - w / 2, y - h, w, h, 26); ctx.set_source_rgba(*ICE, 0.55); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(x - w / 2 + 30, y - h + 40); ctx.line_to(x - w / 2 + 100, y - h + 40)
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(12); ctx.set_line_cap(1); ctx.stroke()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for x, s in ((120, 1.1), (980, 1.3)):
            ctx.save(); ctx.translate(x, GROUND_Y); ctx.scale(s, s)
            for k, (w, yy) in enumerate(((160, -60), (120, -160), (90, -250))):
                ctx.move_to(-w / 2 - 20, yy); ctx.line_to(0, yy - 140); ctx.line_to(w / 2 + 20, yy); ctx.close_path()
                D.fill_stroke(ctx, (0.30, 0.56, 0.44), lw=6)
                ctx.move_to(-w / 2, yy - 10); ctx.line_to(0, yy - 120); ctx.line_to(w / 2, yy - 10)
                ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(14); ctx.stroke()
            ctx.restore()
        for i in range(22):
            ph = (t * 0.25 + i / 22) % 1.0
            snowflake(ctx, (i * 151 + 40 * math.sin(t + i)) % W, 200 + 1100 * ph, 14, t + i, a=0.9)
    elif act == "hook":
        for i in range(6):
            b = abs(math.sin((t / beat) * math.pi + i * 0.5))
            snowflake(ctx, 110 + i * 172, 860 - 140 * b, 60, t * 2 + i)
    elif act == "explain":
        C.sign(ctx, t, "IGNORE ON PURPOSE", (0.46, 0.36, 0.80))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 840); ctx.scale(a, a)
            for sx, turned in ((-1, False), (1, True)):   # one friend says hi, the other turns away
                x = sx * 190
                D.rrect(ctx, x - 70, -60, 140, 200, 50); D.fill_stroke(ctx, (0.60, 0.80, 0.98) if sx < 0 else (0.98, 0.66, 0.66), lw=6)
                C.disc(ctx, x, -130, 74, (0.98, 0.84, 0.70), lw=6)
                if turned:
                    ctx.move_to(x - 60, 0); ctx.line_to(x + 60, 40); ctx.move_to(x + 60, 0); ctx.line_to(x - 60, 40)
                    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
                    D.text(ctx, "HMPH", x, -260, 44, INK, WHITE, sw=6)
                else:
                    for ex in (-24, 24):
                        C.disc(ctx, x + ex, -140, 9, INK, lw=0)
                    ctx.arc(x, -110, 26, 1.15 * math.pi, 1.85 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
                    P.speech(ctx, x - 10, -280, "HI?", size=46)
            ctx.restore()
    else:
        for i in range(12):
            ph = (t * 0.4 + i / 12) % 1.0
            C.heart(ctx, (i * 197) % W, 1000 - 420 * ph, 0.8, a=1 - ph)
        C.sun(ctx, t, 540, 860, 70, rays=10)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "sly", "rest", (-0.8, -0.2), dx=-140)
        sx, sy = C.bruno_at(t, 100, -170, dx=-140)
        icy_shoulder(ctx, sx + 10, sy, t)
        for k in range(5):   # the freezing wind blowing at Kiki
            ph = (t * 1.2 + k / 5) % 1.0
            x = sx + 130 + 360 * ph; y = sy - 60 + 30 * k
            ctx.move_to(x, y); ctx.curve_to(x + 40, y - 20, x + 80, y + 20, x + 120, y)
            ctx.set_source_rgba(0.60, 0.80, 1.0, 1 - ph); ctx.set_line_width(8); ctx.set_line_cap(1); ctx.stroke()
        E.kiki(ctx, t, "shock", "both_up", (-0.6, -0.2), dx=110, scale=0.86)
        kx, ky = C.kiki_at(t, 0, 0, dx=110, s=0.86)
        ice_cube(ctx, kx, GROUND_Y + 10, 300, 420)
        C.burst(ctx, 860, 640, 100, "BRRR!", 46, fill=(0.86, 0.96, 1.0), col=(0.20, 0.46, 0.80))
    else:
        C.rest(ctx, t, act, beat)
