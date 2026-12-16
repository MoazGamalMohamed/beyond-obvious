"""IZ promo sequel 'Snowed under' (IZ814, sequel of IZ-001 raining cats and dogs) - gag: snow falls INSIDE the living
room; Kiki is buried up to her neck in a huge drift (homework pages poking out of it) and Bruno in a woolly hat shovels
to rescue her, while the snow piles up on his own head. Explain: too much work (a homework tower growing on a desk).
Payoff: cosy room, snow outside the window, one neat finished stack with a tick."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props3 as R
import iz_pack_props4 as F

PALETTE = {
    "gag":     dict(top=(0.84, 0.90, 0.98), bot=(0.95, 0.97, 1.00), floor=(0.70, 0.56, 0.44), glow=0.3),
    "hook":    dict(top=(0.36, 0.60, 0.92), bot=(0.70, 0.86, 1.00), floor=(0.82, 0.90, 0.98), glow=1.0),
    "explain": dict(top=(0.97, 0.94, 0.88), bot=(1.00, 0.99, 0.96), floor=(0.70, 0.62, 0.52), glow=0.4),
    "payoff":  dict(top=(0.40, 0.46, 0.72), bot=(0.66, 0.70, 0.90), floor=(0.66, 0.50, 0.40), glow=0.9),
}
SNOW, SHADE = (0.98, 0.99, 1.00), (0.80, 0.88, 0.98)
RED_HAT = (0.90, 0.30, 0.34)
BDX = -150


def _gag_u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def snowflake(ctx, x, y, r, rot=0.0, a=1.0, col=SNOW):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    for k in range(6):
        ctx.rotate(math.pi / 3); ctx.move_to(0, 0); ctx.line_to(0, -r)
        ctx.move_to(0, -r * 0.6); ctx.line_to(-r * 0.25, -r * 0.8); ctx.move_to(0, -r * 0.6); ctx.line_to(r * 0.25, -r * 0.8)
    ctx.set_source_rgba(*col, a); ctx.set_line_width(max(3, r * 0.12)); ctx.set_line_cap(1); ctx.stroke(); ctx.restore()


def indoor_snow(ctx, t, n=30, y1=GROUND_Y - 40):
    for i in range(n):
        x = (i * 263 + 40 * math.sin(t * 0.8 + i)) % W
        y = 140 + (i * 151 + t * (70 + (i % 4) * 25)) % (y1 - 140)
        ctx.arc(x, y, 5 + (i % 3) * 3, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
        ctx.set_source_rgba(0.55, 0.66, 0.84, 0.6); ctx.set_line_width(2); ctx.stroke()


def drift(ctx, x, top, w, t):
    """Big snow mound from the floor up to `top`, with homework pages poking out."""
    ctx.move_to(x - w, GROUND_Y + 30)
    ctx.curve_to(x - w * 0.9, top + 60, x - w * 0.35, top, x, top)
    ctx.curve_to(x + w * 0.35, top, x + w * 0.9, top + 70, x + w, GROUND_Y + 30)
    ctx.close_path(); D.fill_stroke(ctx, SNOW, lw=7)
    ctx.move_to(x - w * 0.6, GROUND_Y - 20); ctx.curve_to(x - w * 0.3, top + 120, x + w * 0.2, top + 110, x + w * 0.5, GROUND_Y - 30)
    ctx.set_source_rgba(*SHADE, 0.9); ctx.set_line_width(14); ctx.stroke()
    for k, (dx, dy, rot) in enumerate(((-0.55, 0.62, -0.5), (0.48, 0.55, 0.45), (-0.15, 0.80, 0.15))):
        P.paper(ctx, x + w * dx, top + (GROUND_Y - top) * dy, rot + 0.05 * math.sin(t * 3 + k), 0.8)


def woolly_hat(ctx, t, dx, dy):
    hx, hy = C.bruno_at(t, 0, -322, dx=dx, dy=dy)
    ctx.move_to(hx - 92, hy + 26); ctx.curve_to(hx - 90, hy - 90, hx + 90, hy - 90, hx + 92, hy + 26); ctx.close_path()
    D.fill_stroke(ctx, RED_HAT, lw=6)
    D.rrect(ctx, hx - 100, hy + 6, 200, 40, 18); D.fill_stroke(ctx, WHITE, lw=6)
    ctx.arc(hx, hy - 82, 26, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=5)
    return hx, hy


def snow_cap(ctx, hx, hy, u, t):
    """Snow piling up on Bruno's hat as he digs."""
    h = 20 + 120 * u
    ctx.move_to(hx - 96, hy - 60); ctx.curve_to(hx - 90, hy - 60 - h, hx + 90, hy - 60 - h, hx + 96, hy - 60)
    ctx.curve_to(hx + 40, hy - 40, hx - 40, hy - 40, hx - 96, hy - 60); ctx.close_path()
    D.fill_stroke(ctx, SNOW, lw=6)


def shovel(ctx, x, y, ang, s=1.0, load=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(-8, 0, 16, 230); D.fill_stroke(ctx, P.WOOD, lw=5)
    D.rrect(ctx, -30, -24, 60, 30, 10); D.fill_stroke(ctx, (0.30, 0.30, 0.36), lw=5)                 # grip
    ctx.move_to(-62, 228); ctx.line_to(62, 228); ctx.line_to(52, 330); ctx.line_to(-52, 330); ctx.close_path()
    D.fill_stroke(ctx, (0.62, 0.70, 0.80), lw=6)
    if load:
        ctx.move_to(-50, 300); ctx.curve_to(-40, 250, 40, 250, 50, 300); ctx.close_path(); D.fill_stroke(ctx, SNOW, lw=5)
    ctx.restore()


def flung(ctx, t, x, y):
    for i in range(6):
        ph = (t * 1.2 + i / 6) % 1.0
        px = x - 60 * i * ph - 140 * ph
        py = y - 260 * ph + 380 * ph * ph
        ctx.arc(px, py, 14 + 4 * (i % 2), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 1 - 0.7 * ph); ctx.fill_preserve()
        ctx.set_source_rgba(0.55, 0.66, 0.84, 0.7 * (1 - ph)); ctx.set_line_width(3); ctx.stroke()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 380, 380, 300, 260, sky=(0.62, 0.74, 0.92))
        indoor_snow(ctx, t)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: snowflake(ctx, x, y + 20, 64, t * 1.5 + i,
                                                               col=(1.0, 1.0, 1.0)), amp=160)
    elif act == "explain":
        C.sign(ctx, t, "TOO MUCH TO DO", (0.36, 0.56, 0.86))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            n = min(9, 2 + int(4 * max(0.0, t - h0)))                              # the pile keeps growing
            ctx.save(); ctx.translate(540, 0); ctx.scale(a, a)
            ctx.rectangle(-240, 940, 480, 26); D.fill_stroke(ctx, P.WOOD, lw=6)
            for k in range(n):
                ctx.save(); ctx.translate(-30 + 8 * math.sin(k * 1.7), 912 - 38 * k); ctx.rotate(0.06 * math.sin(k * 2.3 + t))
                ctx.rectangle(-130, -18, 260, 36); D.fill_stroke(ctx, WHITE, lw=4)
                ctx.move_to(-100, 0); ctx.line_to(100, 0); ctx.set_source_rgba(*INK, 0.3); ctx.set_line_width(4); ctx.stroke()
                ctx.restore()
            for i in range(3):
                ph = (t * 0.6 + i / 3) % 1.0
                P.paper(ctx, 170 + 30 * i, 560 + 300 * ph, 0.4 * math.sin(t * 2 + i), 0.6, a=1 - ph)
            ctx.restore()
    else:
        C.wall_window(ctx, 680, 420, 320, 260, sky=(0.26, 0.30, 0.52))
        for i in range(10):
            ph = (t * 0.25 + i / 10) % 1.0
            ctx.arc(700 + (i * 53) % 280, 440 + 220 * ph, 6, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
        for k in range(4):
            ctx.rectangle(110, 1250 - 26 * k, 200, 24); D.fill_stroke(ctx, WHITE, lw=4)
        P.tick(ctx, 210, 1110, 1.0)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _gag_u(t)
        E.kiki(ctx, t, "panic", "both_up", (-0.5, -0.3), dx=150, dy=-80, scale=0.9)   # buried to the neck
        drift(ctx, 840, GROUND_Y - 175, 270, t)
        dig = math.sin(t * 7)
        E.bruno(ctx, t, "excited", "present", (0.8, 0.1), dx=BDX, dy=-6 * abs(dig))
        hx, hy = woolly_hat(ctx, t, BDX, -6 * abs(dig))
        snow_cap(ctx, hx, hy, u, t)
        px, py = C.bruno_paw(t, "present", side=1, dx=BDX)
        shovel(ctx, px + 10, py - 60, -0.9 + 0.25 * dig, 0.95, load=dig > 0)
        flung(ctx, t, 640, 1120)
        R.burst(ctx, 860, 640, "BRRR!", 40)
    else:
        C.rest(ctx, t, act, beat)
