"""IZ-053 'all ears' - gag: at a campfire Kiki starts a story and Bruno sprouts ears everywhere (on his
head, his nose, his paws) to listen. Explain: all ears = listening carefully and eagerly."""
import math
import cairo
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.06, 0.10, 0.26), bot=(0.22, 0.20, 0.42), floor=(0.24, 0.30, 0.26), glow=0.0),
    "hook":    dict(top=(0.92, 0.46, 0.26), bot=(1.00, 0.72, 0.40), floor=(0.40, 0.30, 0.24), glow=1.0),
    "explain": dict(top=(0.98, 0.94, 0.84), bot=(0.94, 0.86, 0.72), floor=(0.56, 0.44, 0.34), glow=0.4),
    "payoff":  dict(top=(0.10, 0.14, 0.34), bot=(0.36, 0.26, 0.50), floor=(0.26, 0.32, 0.28), glow=0.9),
}
EAR, EAR_IN = (0.55, 0.36, 0.22), (0.86, 0.64, 0.56)
FIRE = [(1.0, 0.36, 0.16), (1.0, 0.64, 0.20), (1.0, 0.88, 0.40)]


def campfire(ctx, x, y, t, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    g = cairo.RadialGradient(0, -40, 10, 0, -40, 320)                                         # warm glow
    g.add_color_stop_rgba(0, 1.0, 0.70, 0.30, 0.35); g.add_color_stop_rgba(1, 1.0, 0.70, 0.30, 0.0)
    ctx.arc(0, -40, 320, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    for ang in (-0.35, 0.35):
        ctx.save(); ctx.rotate(ang); D.rrect(ctx, -110, -18, 220, 36, 16); D.fill_stroke(ctx, (0.50, 0.32, 0.20), lw=5); ctx.restore()
    for k, col in enumerate(FIRE):
        h = (150 - 40 * k) * (1 + 0.12 * math.sin(t * 9 + k))
        w = 80 - 20 * k
        ctx.move_to(-w, -10); ctx.curve_to(-w, -h * 0.5, -10, -h * 0.7, 0, -h)
        ctx.curve_to(10, -h * 0.7, w, -h * 0.5, w, -10); ctx.close_path()
        ctx.set_source_rgb(*col); ctx.fill()
    for i in range(5):   # sparks
        ph = (t * 0.8 + i / 5) % 1.0
        ctx.arc(30 * math.sin(i * 2.3 + t), -160 - 260 * ph, 6 * (1 - ph), 0, 2 * math.pi)
        ctx.set_source_rgba(1.0, 0.86, 0.40, 1 - ph); ctx.fill()
    ctx.restore()


def ear(ctx, x, y, s=1.0, ang=0.0, t=0.0, k=0):
    """One floppy dog ear, pinned at (x, y), wiggling to listen."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang + 0.12 * math.sin(t * 7 + k)); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.curve_to(-46, 20, -44, 110, -6, 128); ctx.curve_to(30, 112, 40, 30, 0, 0); ctx.close_path()
    ctx.set_source_rgba(1.0, 0.90, 0.70, 0.9); ctx.set_line_width(16); ctx.stroke_preserve()   # firelit rim
    D.fill_stroke(ctx, EAR, lw=5)
    ctx.move_to(-2, 18); ctx.curve_to(-28, 36, -24, 96, -6, 106); ctx.curve_to(14, 92, 20, 36, -2, 18); ctx.close_path()
    ctx.set_source_rgb(*EAR_IN); ctx.fill()
    ctx.restore()


def pine(ctx, x, y, s=1.0, col=(0.14, 0.26, 0.22)):
    for k in range(3):
        w, h = (150 - 30 * k) * s, 150 * s
        yy = y - k * 110 * s
        ctx.move_to(x - w, yy); ctx.line_to(x, yy - h); ctx.line_to(x + w, yy); ctx.close_path()
        ctx.set_source_rgb(*col); ctx.fill()


def big_ear(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-30, -110); ctx.curve_to(80, -150, 120, -20, 50, 40); ctx.curve_to(20, 70, 30, 120, -20, 120)
    ctx.curve_to(-60, 120, -70, 80, -50, 50)
    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(-10, -60); ctx.curve_to(40, -70, 50, -10, 10, 20); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.stars(ctx, t, n=22, y1=760, seed=9)
        C.disc(ctx, 880, 430, 54, (0.98, 0.96, 0.80), lw=5)
        for i, x in enumerate((60, 200, 900, 1040)):
            pine(ctx, x, GROUND_Y - 120, 0.9 + 0.15 * (i % 2))
        campfire(ctx, 560, GROUND_Y - 30, t, 0.8)
    elif act == "hook":
        b = abs(math.sin((t / beat) * math.pi))
        for i in range(8):   # ears bouncing in a ring to the beat
            a = i * math.pi / 4 + t * 0.4
            ear(ctx, 540 + 420 * math.cos(a), 760 + 300 * math.sin(a) - 30 * (b if i % 2 else 1 - b), 1.1, a + math.pi / 2, t, i)
    elif act == "explain":
        C.sign(ctx, t, "LISTENING CAREFULLY", (0.86, 0.46, 0.20), w=820)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 780); ctx.scale(a, a)
            big_ear(ctx, -40, 0, 1.2)
            for k in range(3):   # sound waves arriving
                r = 60 + k * 50 + 20 * ((t * 1.5) % 1.0)
                ctx.arc(-260, 0, r, -0.5, 0.5); ctx.set_source_rgba(0.86, 0.46, 0.20, 1 - k * 0.25); ctx.set_line_width(12); ctx.stroke()
            ctx.restore()
    else:
        C.stars(ctx, t, beat, n=26, y1=900, seed=2)
        campfire(ctx, 540, 1060, t, 0.6)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        BX = -170
        E.bruno(ctx, t, "excited", "both_up", (1.0, -0.3), dx=BX)
        g0 = E._TL.act_start("gag") or 0.0
        grow = min(1.0, max(0.0, (t - g0 + 0.2) / 1.0))     # ears pop in over the first second, full on the cover
        spots = [(-150, -330, -0.7), (-60, -420, -0.2), (60, -430, 0.2), (160, -360, 0.7),     # crown of ears
                 (40, -175, 1.4), (-230, -110, -1.3), (250, -120, 1.3), (0, -40, 0.0)]       # nose, paws, belly
        for k, (rx, ry, ang) in enumerate(spots):
            if grow * len(spots) > k:
                x, y = C.bruno_at(t, rx, ry, dx=BX)
                ear(ctx, x, y, 0.95, ang, t, k)
        E.kiki(ctx, t, "sly", "point", (-0.8, -0.2), dx=160, scale=0.86)
        C.burst(ctx, 250, 560, 120, "TELL ME!", 32)
    else:
        C.rest(ctx, t, act, beat)
