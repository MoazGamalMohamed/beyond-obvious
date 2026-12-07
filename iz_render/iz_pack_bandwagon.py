"""IZ-051 'jump on the bandwagon' - gag: a circus band wagon rolls in playing trumpets and Bruno leaps
aboard mid-air while Kiki gasps. Explain: everyone hops on just because it is popular."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.98, 0.86, 0.60), bot=(1.00, 0.95, 0.82), floor=(0.80, 0.62, 0.42), glow=0.0),
    "hook":    dict(top=(0.36, 0.30, 0.82), bot=(0.70, 0.52, 0.96), floor=(0.40, 0.30, 0.66), glow=1.0),
    "explain": dict(top=(0.96, 0.94, 0.86), bot=(0.90, 0.86, 0.74), floor=(0.60, 0.50, 0.40), glow=0.4),
    "payoff":  dict(top=(1.00, 0.70, 0.52), bot=(1.00, 0.90, 0.74), floor=(0.78, 0.52, 0.40), glow=0.9),
}
RED, GOLD, BLUE = (0.88, 0.24, 0.28), (1.0, 0.80, 0.26), (0.30, 0.56, 0.92)
CROWD = [(0.96, 0.62, 0.40), (0.56, 0.80, 0.50), (0.62, 0.66, 0.96), (0.98, 0.76, 0.40), (0.86, 0.56, 0.86)]


def wheel(ctx, x, y, r, t):
    C.disc(ctx, x, y, r, GOLD, lw=6)
    for k in range(6):
        a = k * math.pi / 3 - t * 3
        ctx.move_to(x, y); ctx.line_to(x + r * math.cos(a), y + r * math.sin(a))
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    C.disc(ctx, x, y, r * 0.22, RED, lw=4)


def trumpet(ctx, x, y, s=1.0, ang=-0.4):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(0, -9, 120, 18); D.fill_stroke(ctx, GOLD, lw=5)
    ctx.move_to(120, -10); ctx.line_to(180, -44); ctx.line_to(180, 44); ctx.line_to(120, 10); ctx.close_path(); D.fill_stroke(ctx, GOLD, lw=5)
    ctx.restore()


def note(ctx, x, y, s=1.0, col=INK, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.translate(0, 0); ctx.scale(20, 14); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*col, a); ctx.fill()
    ctx.rectangle(16, -80, 7, 80); ctx.fill()
    ctx.move_to(23, -80); ctx.curve_to(50, -64, 46, -40, 34, -30); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def wagon(ctx, x, t, s=1.0, label="BAND"):
    """Band wagon (x = centre), wheels on the ground."""
    ctx.save(); ctx.translate(x, GROUND_Y); ctx.scale(s, s)
    D.rrect(ctx, -300, -330, 600, 230, 20); D.fill_stroke(ctx, RED, lw=7)
    for k in range(6):
        ctx.rectangle(-280 + k * 96, -320, 48, 18); ctx.set_source_rgb(*GOLD); ctx.fill()
    D.text(ctx, label, 0, -190, 74, GOLD, INK, sw=4)
    ctx.move_to(-300, -330); ctx.line_to(300, -330); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    for sx in (-1, 1):
        trumpet(ctx, sx * 150 - 60, -380, 1.0, -0.5 if sx < 0 else -0.25)
    for k in range(3):   # notes rising out of the trumpets
        ph = (t * 0.7 + k / 3) % 1.0
        note(ctx, -40 + k * 110, -440 - 260 * ph, 0.9, INK, 1 - ph)
    wheel(ctx, -190, -80, 80, t); wheel(ctx, 190, -80, 80, t)
    ctx.restore()


def crowd(ctx, t, x0, n, y=GROUND_Y - 30, hop=True, s=1.0):
    for i in range(n):
        x = x0 + i * 92 * s
        b = 20 * abs(math.sin(t * 5 + i * 0.9)) if hop else 0
        C.disc(ctx, x, y - 60 * s - b, 38 * s, CROWD[i % 5], lw=5)
        for sx in (-1, 1):
            ctx.arc(x + sx * 13 * s, y - 66 * s - b, 5 * s, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        D.rrect(ctx, x - 30 * s, y - 26 * s - b, 60 * s, 50 * s, 16 * s); D.fill_stroke(ctx, CROWD[(i + 2) % 5], lw=5)


def wagon_x(t):
    return 580 + 30 * math.sin(t * 0.8)      # Dec 7: nearer centre so close-ups keep "BAND" whole


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        for k in range(8):   # bunting poles / stalls in the square
            ctx.rectangle(40 + k * 140, 500, 14, GROUND_Y - 500); ctx.set_source_rgba(*INK, 0.12); ctx.fill()
        wagon(ctx, wagon_x(t), t, 0.92)
    elif act == "hook":
        b = abs(math.sin((t / beat) * math.pi))
        for i in range(6):
            note(ctx, 120 + i * 170, 760 - 60 * (b if i % 2 else 1 - b), 1.3, (1, 1, 1), 0.85)
        for i, x in enumerate((170, 910)):
            trumpet(ctx, x - 90, 1000 - 40 * (b if i else 1 - b), 1.3, -0.6 if i == 0 else -2.5)
    elif act == "explain":
        C.sign(ctx, t, "IT'S POPULAR, SO I'M IN!", RED, w=880)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 840); ctx.scale(a, a); ctx.translate(-540, -840)
            ctx.save(); ctx.translate(0, 850 - GROUND_Y); wagon(ctx, 770, t, 0.45, label="TREND"); ctx.restore()
            crowd(ctx, t, 330, 4, y=850, s=0.7)
            for i in range(4):   # everyone hopping the same way
                x = 330 + i * 64 + 10
                ctx.move_to(x, 730); ctx.line_to(x + 44, 700); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(5); ctx.stroke()
            ctx.restore()
    else:
        wagon(ctx, 540, t, 0.9, label="BAND")
        crowd(ctx, t, 380, 4, y=GROUND_Y - 330 * 0.9, s=0.8)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        g0 = E._TL.act_start("gag") or 0.0
        ph = ((t - g0 - 1.0) / 3.0 + 0.3) % 1.0  # apex of the leap on the cover frame (gag start + 1 s)
        land = wagon_x(t) - E.BRUNO_X - 40
        top = 330 * 0.92 - 10                    # wagon deck height
        if ph < 0.6:
            u = ph / 0.6
            x, dy, tilt = -200 + (land + 200) * u, -top * u - 400 * math.sin(u * math.pi), 0.25 * math.sin(u * math.pi)
        else:                                    # riding the wagon, bopping to the music
            x, dy, tilt = land, -top - 10 * abs(math.sin(t * 6)), 0.0
        C.tilted(ctx, tilt, E.BRUNO_X + x, GROUND_Y + dy - 200,
                 lambda: E.bruno(ctx, t, "excited", "both_up", (1.0, -0.4), dx=x, dy=dy))
        if ph < 0.6:
            for i in range(3):   # motion lines behind the leap
                ctx.move_to(E.BRUNO_X + x - 160 - i * 26, GROUND_Y + dy - 140 + i * 60); ctx.rel_line_to(-110, 30)
                ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()
        E.kiki(ctx, t, "shock", "both_up", (0.6, -0.3), dx=-560, scale=0.78)
        C.burst(ctx, 880, 520, 116, "HOP ON?!", 34)
    else:
        C.rest(ctx, t, act, beat)
