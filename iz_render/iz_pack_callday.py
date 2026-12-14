"""IZ-093 'call it a day' - gag: at sunset Bruno phones the sun, 'Hello, is this Day?'; the sun, in a headset,
says it's busy and hangs up. Explain: stop for now (tools put away, a clock at 5, a comfy couch). Payoff: the
moon rises and the duo goes to play."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.98, 0.62, 0.42), bot=(1.00, 0.84, 0.60), floor=(0.52, 0.62, 0.36), glow=0.0),
    "hook":    dict(top=(0.30, 0.70, 0.86), bot=(0.62, 0.88, 0.96), floor=(0.26, 0.48, 0.58), glow=1.0),
    "explain": dict(top=(0.80, 0.70, 0.96), bot=(0.94, 0.90, 1.00), floor=(0.56, 0.48, 0.70), glow=0.4),
    "payoff":  dict(top=(0.18, 0.20, 0.42), bot=(0.36, 0.34, 0.62), floor=(0.24, 0.30, 0.30), glow=0.9),
}
PHONE = (0.95, 0.36, 0.40)


def phone(ctx, x, y, s=1.0, ring=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.15 * math.sin(ring * 40)); ctx.scale(s, s)
    D.rrect(ctx, -90, -50, 180, 100, 24); D.fill_stroke(ctx, PHONE, lw=6)
    C.disc(ctx, 0, 0, 30, WHITE, lw=5)
    D.rrect(ctx, -100, -90, 200, 40, 20); D.fill_stroke(ctx, PHONE, lw=6)
    ctx.restore()


def face_sun(ctx, t, x, y, r):
    C.sun(ctx, t, x, y, r, col=(1.0, 0.78, 0.30), rays=12)
    for sx in (-1, 1):
        C.disc(ctx, x + sx * r * 0.32, y - r * 0.15, r * 0.09, INK, lw=0)
    ctx.move_to(x - r * 0.3, y + r * 0.3); ctx.line_to(x + r * 0.3, y + r * 0.3)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(x, y - r * 0.2, r * 1.02, math.pi * 1.1, math.pi * 1.9); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    for sx in (-1, 1):
        D.rrect(ctx, x + sx * r - 18, y - r * 0.35, 36, 60, 12); D.fill_stroke(ctx, (0.30, 0.30, 0.36), lw=5)
    ctx.move_to(x + r, y); ctx.curve_to(x + r * 0.9, y + r * 0.6, x + r * 0.5, y + r * 0.5, x + r * 0.3, y + r * 0.45)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        face_sun(ctx, t, 820, 440, 120)
        for k, (x, r) in enumerate(((120, -0.3), (200, 0.4))):   # tools on the grass
            ctx.save(); ctx.translate(x, GROUND_Y - 10); ctx.rotate(r)
            D.rrect(ctx, -6, -160, 12, 160, 4); D.fill_stroke(ctx, (0.70, 0.50, 0.30), lw=4); ctx.restore()
    elif act == "hook":
        for i in range(4):
            ring = (t / beat) % 1.0 < 0.5
            phone(ctx, 170 + i * 250, 860, 1.0, t if ring else 0.0)
            if ring:
                D.text(ctx, "RING", 170 + i * 250, 740, 40, WHITE, INK, sw=6)
    elif act == "explain":
        C.sign(ctx, t, "STOP FOR NOW", (0.44, 0.34, 0.80))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 840); ctx.scale(a, a)
            C.disc(ctx, -200, -40, 130, WHITE, lw=8)   # clock at five
            for k in range(12):
                ang = k * math.pi / 6
                C.disc(ctx, -200 + 106 * math.sin(ang), -40 - 106 * math.cos(ang), 6, INK, lw=0)
            ctx.move_to(-200, -40); ctx.line_to(-200, -140); ctx.move_to(-200, -40); ctx.line_to(-200 + 60 * math.sin(5 * math.pi / 6), -40 - 60 * math.cos(5 * math.pi / 6))
            ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()
            D.rrect(ctx, 60, -10, 320, 120, 30); D.fill_stroke(ctx, (0.60, 0.80, 0.96), lw=7)   # comfy couch
            D.rrect(ctx, 40, -80, 360, 90, 30); D.fill_stroke(ctx, (0.50, 0.72, 0.92), lw=7)
            D.text(ctx, "REST", 220, 50, 50, WHITE, INK, sw=6)
            ctx.restore()
    else:
        C.stars(ctx, t, beat, n=24, y1=1000)
        C.disc(ctx, 860, 520, 80, (0.98, 0.96, 0.84), lw=6)
        C.disc(ctx, 830, 500, 70, Pp["top"], lw=0)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "excited", "chin", (0.8, -0.6), dx=-120)
        px, py = C.bruno_paw(t, "chin", 1, dx=-120)
        D.rrect(ctx, px - 20, py - 50, 40, 110, 18); D.fill_stroke(ctx, PHONE, lw=6)   # receiver at his ear
        ctx.move_to(px, py + 50)   # the long curly cord up to the sun
        for k in range(1, 40):
            u = k / 39
            x = px + (700 - px) * u + 16 * math.sin(k * 1.6); y = py + 50 + (520 - py - 50) * u - 200 * math.sin(math.pi * u)
            ctx.line_to(x, y)
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        P.speech(ctx, 300, 640, "HELLO, DAY?", size=44)
        P.speech(ctx, 820, 660, "BUSY! BYE!", size=40, tail=-1)
        E.kiki(ctx, t, "sly", "chin", (-0.6, 0.0), dx=300, scale=0.62)
    else:
        C.rest(ctx, t, act, beat)
