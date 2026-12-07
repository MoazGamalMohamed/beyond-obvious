"""IZ-047 'nightmare' (word origin) - gag: Bruno wakes from a bad dream and piles pillows against the
door to keep a horse out; Kiki reveals the old 'mare' was a dream goblin, not a horse."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.14, 0.14, 0.32), bot=(0.30, 0.26, 0.50), floor=(0.36, 0.30, 0.46), glow=0.0),
    "hook":    dict(top=(0.44, 0.30, 0.76), bot=(0.70, 0.52, 0.90), floor=(0.40, 0.30, 0.60), glow=1.0),
    "explain": dict(top=(0.96, 0.90, 0.76), bot=(0.90, 0.80, 0.62), floor=(0.56, 0.42, 0.32), glow=0.4),
    "payoff":  dict(top=(1.00, 0.84, 0.64), bot=(1.00, 0.94, 0.82), floor=(0.62, 0.52, 0.70), glow=0.9),
}
PILLOW, HORSE = (0.96, 0.92, 1.00), (0.84, 0.62, 0.40)


def plush_horse(ctx, x, y, s=1.0, wave=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -70, -60, 140, 110, 40); D.fill_stroke(ctx, HORSE, lw=6)          # body
    ctx.save(); ctx.rotate(-0.5 + wave); D.rrect(ctx, 20, -170, 70, 120, 30); ctx.restore(); D.fill_stroke(ctx, HORSE, lw=6)
    ctx.arc(60, -150, 46, 0, 2 * math.pi); D.fill_stroke(ctx, HORSE, lw=6)        # head
    ctx.arc(74, -160, 7, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    for i in range(4):   # mane
        ctx.arc(30 - i * 6, -190 + i * 26, 16, 0, 2 * math.pi); ctx.set_source_rgb(0.46, 0.30, 0.22); ctx.fill()
    ctx.restore()


def goblin(ctx, x, y, s=1.0, t=0.0):
    """A silly little old-tale goblin (the 'mare'): round, green, harmless."""
    ctx.save(); ctx.translate(x, y + 6 * math.sin(t * 3)); ctx.scale(s, s)
    C.disc(ctx, 0, 0, 70, (0.50, 0.78, 0.44))
    for sx in (-1, 1):
        ctx.move_to(sx * 50, -40); ctx.line_to(sx * 100, -90); ctx.line_to(sx * 66, -20); ctx.close_path(); D.fill_stroke(ctx, (0.50, 0.78, 0.44), lw=5)
        ctx.arc(sx * 24, -10, 12, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=3)
        ctx.arc(sx * 24, -8, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(-20, 26); ctx.curve_to(-8, 38, 8, 38, 20, 26); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def bedroom(ctx, t):
    C.wall_window(ctx, 70, 470, 330, 300, sky=(0.08, 0.10, 0.26))
    C.disc(ctx, 320, 540, 36, (1.0, 0.96, 0.76), lw=4)
    D.rrect(ctx, 760, 640, 260, GROUND_Y - 640, 14); D.fill_stroke(ctx, (0.56, 0.40, 0.30), lw=7)   # door
    ctx.arc(800, 980, 12, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.84, 0.30); ctx.fill()
    for i, (x, y, w) in enumerate(((800, 1230, 240), (830, 1150, 210), (810, 1072, 190), (840, 1000, 160))):
        D.rrect(ctx, x - 50, y - 40 + 3 * math.sin(t * 4 + i), w, 80, 34); D.fill_stroke(ctx, PILLOW, lw=6)


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.stars(ctx, t, n=10, y1=480)
        bedroom(ctx, t)
        plush_horse(ctx, 210, 790, 0.95, 0.15 * math.sin(t * 2))   # peeking in at the window
    elif act == "hook":
        C.stars(ctx, t, beat)
        for i, x in enumerate((220, 860)):   # thought bubbles: horse crossed out
            b = abs(math.sin((t / beat) * math.pi + i))
            C.cloud(ctx, x, 560 - 30 * b, 1.7, col=(1, 1, 1))
            plush_horse(ctx, x - 30, 600 - 30 * b, 0.55)
            ctx.move_to(x - 90, 470 - 30 * b); ctx.line_to(x + 90, 640 - 30 * b)
            ctx.move_to(x + 90, 470 - 30 * b); ctx.line_to(x - 90, 640 - 30 * b)
            ctx.set_source_rgb(0.92, 0.20, 0.24); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()
    elif act == "explain":
        C.sign(ctx, t, "OLD ENGLISH: MARE = GOBLIN", (0.46, 0.30, 0.70), w=860)
        a = C.pop(t)
        if a > 0.05:
            D.rrect(ctx, 300, 760, 480, 120, 50); D.fill_stroke(ctx, PILLOW, lw=6)   # sleeper's pillow
            goblin(ctx, 540, 720, 1.1 * a, t)
            C.zzz(ctx, t, 760, 760)
    else:
        C.sun(ctx, t, 860, 320, 100)
        plush_horse(ctx, 940, 1150, 0.7, 0.4 * math.sin(t * 4))   # the horse waves goodnight
        D.rrect(ctx, 80, 1040, 300, 120, 40); D.fill_stroke(ctx, PILLOW, lw=6)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        push = 14 * math.sin(t * 9)
        E.bruno(ctx, t, "panic", "both_up", (1.0, -0.2), dx=250 + push)
        E.kiki(ctx, t, "shock", "point", (0.8, 0.0), dx=-520, scale=0.78)
        C.burst(ctx, 560, 640, 96, "HORSE?!", 36)
    else:
        C.rest(ctx, t, act, beat)
