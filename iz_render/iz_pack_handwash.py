"""IZ-056 'the 20-second hand wash' (life skill) - gag: Bruno splashes his paws for one second; the germs
still wave hello. Explain: germs cling to the oil on skin; water slides off; soap grabs oil and water so
scrubbing for 20 s lifts them away (CDC: scrub at least 20 seconds, e.g. hum Happy Birthday twice)."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, prog
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P

PALETTE = {
    "gag":     dict(top=(0.82, 0.94, 0.98), bot=(0.94, 0.99, 1.00), floor=(0.56, 0.70, 0.78), glow=0.0),
    "hook":    dict(top=(0.40, 0.76, 0.96), bot=(0.76, 0.94, 1.00), floor=(0.30, 0.56, 0.72), glow=1.0),
    "explain": dict(top=(0.96, 0.96, 1.00), bot=(0.86, 0.92, 0.98), floor=(0.50, 0.58, 0.72), glow=0.4),
    "payoff":  dict(top=(0.70, 0.92, 0.80), bot=(0.92, 0.99, 0.94), floor=(0.40, 0.62, 0.50), glow=0.9),
}


def tiles(ctx):
    for i in range(12):
        for j in range(8):
            ctx.rectangle(i * 90, 360 + j * 90, 88, 88)
    ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        tiles(ctx)
        P.sink(ctx, 690, 860)
        for k in range(5):   # water splash from the tap
            ph = (t * 3 + k / 5) % 1.0
            C.drop(ctx, 750 + 10 * k - 20, 760 + 120 * ph, 0.8, a=1 - ph)
    elif act == "hook":
        b = (t / beat) % 1.0
        P.clock20(ctx, 540, 640, 150, (t % 20.0) / 20.0)
        for k in range(14):
            ph = (t * 0.35 + k / 14) % 1.0
            P.bubble(ctx, 80 + (k * 151) % 920, 1150 - 800 * ph, 18 + 14 * (k % 3), a=1 - ph)
    elif act == "explain":
        C.sign(ctx, t, "SOAP GRABS THE OIL", (0.30, 0.56, 0.86), w=760)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            ctx.save(); ctx.scale(110, 80); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(0.98, 0.86, 0.44); ctx.fill()                                      # oil drop
            P.germ(ctx, 0, 0, 0.8, t, wave=False)
            for k in range(14):                                                                   # soap molecules: tail in, head out
                ang = k * 2 * math.pi / 14 + 0.2 * math.sin(t)
                x0, y0 = 120 * math.cos(ang), 92 * math.sin(ang)
                x1, y1 = 170 * math.cos(ang), 140 * math.sin(ang)
                ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                C.disc(ctx, x1, y1, 14, (0.40, 0.72, 0.96), lw=4)
            P.arrow(ctx, 210, 0, 330, 0, col=(0.30, 0.56, 0.86))
            for k in range(5):
                C.drop(ctx, 370 + 20 * math.sin(t * 3 + k), -60 + 30 * k, 0.9)
            ctx.restore()
    else:
        a = C.pop(t, "payoff")
        P.clock20(ctx, 150, 900, 85, 1.0)
        if a > 0.3:
            P.tick(ctx, 225, 830, 0.8, a)
        for k in range(10):
            ph = (t * 0.3 + k / 10) % 1.0
            P.bubble(ctx, 80 + (k * 197) % 920, 1200 - 700 * ph, 22, a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "happy", "up", (0.6, 0.0), dx=-60)
        E.kiki(ctx, t, "shock", "point", (-0.8, 0.0), dx=230, scale=0.84)
        for k, (x, y) in enumerate(((300, 900), (470, 860), (380, 1010))):   # germs on Bruno's paws, waving
            P.germ(ctx, x, y + 8 * math.sin(t * 4 + k), 0.6, t + k)
        C.burst(ctx, 270, 640, 120, "STILL HERE!", 32)
    else:
        C.rest(ctx, t, act, beat)
