"""IZ-049 'taller in the morning' (body) - gag: Bruno pencils his height on the door frame at dawn and
again at night, sees the night mark is lower and panics that he is shrinking. Explain: the soft discs
between the spine bones squish by day and refill lying down (about a centimetre). Payoff: astronauts
grow a few centimetres in space."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.98, 0.88, 0.72), bot=(1.00, 0.95, 0.86), floor=(0.66, 0.50, 0.38), glow=0.0),
    "hook":    dict(top=(0.30, 0.70, 0.86), bot=(0.70, 0.92, 0.96), floor=(0.30, 0.52, 0.66), glow=1.0),
    "explain": dict(top=(0.94, 0.96, 1.00), bot=(0.84, 0.90, 0.98), floor=(0.50, 0.58, 0.72), glow=0.4),
    "payoff":  dict(top=(0.06, 0.08, 0.22), bot=(0.20, 0.18, 0.42), floor=(0.30, 0.28, 0.50), glow=0.9),
}
BONE, DISC = (0.98, 0.96, 0.90), (0.98, 0.56, 0.58)
FRAME = (0.84, 0.66, 0.46)


def door_frame(ctx, x, t):
    """Door frame with two pencil marks: DAY (up top) and NIGHT (lower)."""
    ctx.rectangle(x - 30, 380, 60, GROUND_Y - 380); D.fill_stroke(ctx, FRAME, lw=6)
    ctx.rectangle(x + 30, 380, 300, GROUND_Y - 380); ctx.set_source_rgba(0.62, 0.44, 0.30, 0.35); ctx.fill()
    for i in range(14):   # ruler ticks on the frame
        y = 420 + i * 60
        ctx.move_to(x - 30, y); ctx.line_to(x - 30 + (26 if i % 2 else 14), y)
    ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(4); ctx.stroke()
    for y, txt, col in ((890, "DAY", (0.92, 0.52, 0.18)), (950, "NIGHT", (0.36, 0.40, 0.80))):
        ctx.move_to(x - 40, y); ctx.line_to(x + 110, y); ctx.set_source_rgb(*col); ctx.set_line_width(9); ctx.stroke()
        D.font(ctx, 30); w = D.text_w(ctx, txt) + 20      # right-aligned to the ruler: stays in every close-up
        D.label(ctx, txt, x - 36 - w / 2, y + 14, 30, fg=WHITE, bg=col, pad=10)


def spine(ctx, cx, top, n, squish, s=1.0):
    """Stack of vertebrae (bones) with pink cushion discs; squish 0 = plump, 1 = flat."""
    y = top
    for i in range(n):
        D.rrect(ctx, cx - 70 * s, y, 140 * s, 56 * s, 16 * s); D.fill_stroke(ctx, BONE, lw=5)
        y += 56 * s
        if i < n - 1:
            dh = (30 - 16 * squish) * s
            ctx.save(); ctx.translate(cx, y + dh / 2); ctx.scale(66 * s * (1 + 0.25 * squish), dh / 2)
            ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, DISC, lw=4)
            y += dh
    return y


def astronaut(ctx, x, y, s=1.0, t=0.0):
    ctx.save(); ctx.translate(x, y + 12 * math.sin(t * 1.4)); ctx.rotate(0.2 * math.sin(t * 0.7)); ctx.scale(s, s)
    D.rrect(ctx, -60, -10, 120, 150, 40); D.fill_stroke(ctx, WHITE, lw=6)          # suit
    for sx in (-1, 1):
        D.rrect(ctx, sx * 60 - 22, 0, 44, 110, 20); D.fill_stroke(ctx, WHITE, lw=5)
        D.rrect(ctx, sx * 30 - 22, 120, 44, 90, 20); D.fill_stroke(ctx, WHITE, lw=5)
    C.disc(ctx, 0, -60, 66, WHITE, lw=6)
    ctx.arc(0, -60, 46, 0, 2 * math.pi); ctx.set_source_rgb(0.22, 0.36, 0.62); ctx.fill()
    ctx.arc(-16, -76, 12, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    ctx.restore()


def planet(ctx, x, y, r, col):
    C.disc(ctx, x, y, r, col, lw=6)
    ctx.save(); ctx.translate(x, y); ctx.scale(1.0, 0.25); ctx.arc(0, 0, r * 1.6, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=act in ("gag", "explain"))
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 620, 360, 320, 270, sky=(1.0, 0.82, 0.56))
        C.sun(ctx, t, 780, 560, 50, rays=8)
        door_frame(ctx, 260, t)
    elif act == "hook":
        b = abs(math.sin((t / beat) * math.pi))
        for i, x in enumerate((200, 880)):   # two spines breathing: squish and spring back to the beat
            q = b if i == 0 else 1 - b
            spine(ctx, x, 540 + 60 * q, 6, q, 0.8)
        C.sun(ctx, t, 200, 300, 60, rays=8); C.disc(ctx, 880, 300, 58, (0.96, 0.94, 0.80))
    elif act == "explain":
        C.sign(ctx, t, "DISCS REFILL AT NIGHT", (0.86, 0.38, 0.44), w=820)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 0); ctx.scale(a, a)
            hgt = lambda q: (5 * 56 + 4 * (30 - 16 * q)) * 0.72
            base, xl, xr = 1000, -120, 120
            spine(ctx, xl, base - hgt(1.0), 5, 1.0, 0.72)
            spine(ctx, xr, base - hgt(0.0), 5, 0.0, 0.72)
            for x0, yy in ((xl - 60, base - hgt(1.0)), (xr - 60, base - hgt(0.0))):
                ctx.move_to(x0, yy); ctx.line_to(xr + 150, yy)
            ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(4); ctx.set_dash([12, 10]); ctx.stroke(); ctx.set_dash([])
            D.label(ctx, "DAY", xl, base - hgt(1.0) - 40, 36, fg=WHITE, bg=(0.92, 0.52, 0.18), pad=12)
            D.label(ctx, "NIGHT", xr, base - hgt(0.0) - 40, 36, fg=WHITE, bg=(0.36, 0.40, 0.80), pad=12)
            D.label(ctx, "+1 cm", xr + 200, base - (hgt(0.0) + hgt(1.0)) / 2 + 14, 36, fg=WHITE, bg=(0.30, 0.66, 0.40), pad=12)
            ctx.restore()
    else:
        C.stars(ctx, t, beat, n=30, y1=1100, seed=7)
        planet(ctx, 120, 960, 54, (0.98, 0.62, 0.36))
        astronaut(ctx, 960, 1010, 0.7, t)
        a = C.pop(t, "payoff")
        if a > 0.05:
            D.label(ctx, "+ A FEW cm", 930, 880, 34 * a, fg=WHITE, bg=(0.30, 0.66, 0.40), pad=12)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        E.bruno(ctx, t, "panic", "both_up", (-1.0, -0.6), dx=20)
        E.kiki(ctx, t, "wise", "chin", (-0.6, 0.0), dx=150, scale=0.9)
        C.burst(ctx, 800, 800, 122, "SHRINKING?!", 34)
    else:
        C.rest(ctx, t, act, beat)
