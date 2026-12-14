"""IZ-072 'two left feet' - gag: Bruno shows up at the dance in two LEFT sneakers (both marked L) and spins
himself dizzy. Explain: clumsy when you dance (footprints that loop the wrong way). Payoff: dancing anyway."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q

PALETTE = {
    "gag":     dict(top=(0.20, 0.16, 0.36), bot=(0.36, 0.26, 0.56), floor=(0.24, 0.20, 0.36), glow=0.0),
    "hook":    dict(top=(0.98, 0.42, 0.62), bot=(1.00, 0.72, 0.62), floor=(0.56, 0.30, 0.46), glow=1.0),
    "explain": dict(top=(0.46, 0.80, 0.90), bot=(0.76, 0.94, 0.98), floor=(0.36, 0.58, 0.66), glow=0.4),
    "payoff":  dict(top=(0.36, 0.26, 0.60), bot=(0.70, 0.46, 0.86), floor=(0.30, 0.24, 0.46), glow=0.9),
}
TILES = [(0.95, 0.36, 0.56), (0.30, 0.70, 0.96), (1.0, 0.84, 0.30), (0.46, 0.84, 0.50)]


def dance_floor(ctx, t, beat):
    k = int(t / beat)
    for r in range(4):
        for c in range(9):
            y0 = GROUND_Y + r * 155; x0 = c * 120
            col = TILES[(r + c + k) % 4]
            ctx.rectangle(x0, y0, 120, 155); ctx.set_source_rgba(*col, 0.85 if (r + c + k) % 3 else 0.45); ctx.fill_preserve()
            ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(3); ctx.stroke()


def disco_ball(ctx, x, y, r, t):
    ctx.move_to(x, 0); ctx.line_to(x, y - r); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    C.disc(ctx, x, y, r, (0.80, 0.84, 0.90), lw=6)
    ctx.save(); ctx.arc(x, y, r - 3, 0, 2 * math.pi); ctx.clip()
    for i in range(-4, 5):
        for j in range(-4, 5):
            if (i + j + int(t * 6)) % 3 == 0:
                ctx.rectangle(x + i * r / 4.5, y + j * r / 4.5, r / 5, r / 5); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    ctx.restore()
    for k in range(6):   # light beams
        a = math.pi / 2 + (k - 2.5) * 0.35 + 0.2 * math.sin(t * 1.5 + k)
        ctx.move_to(x, y); ctx.line_to(x + 1400 * math.cos(a - 0.04), y + 1400 * math.sin(a - 0.04))
        ctx.line_to(x + 1400 * math.cos(a + 0.04), y + 1400 * math.sin(a + 0.04)); ctx.close_path()
        ctx.set_source_rgba(*TILES[k % 4], 0.16); ctx.fill()


def footprint(ctx, x, y, ang, s=1.0, col=INK, a=0.8):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.save(); ctx.scale(0.6, 1.0); ctx.arc(0, 0, 30, 0, 2 * math.pi); ctx.restore()
    for k in range(4):
        ctx.new_sub_path(); ctx.arc(-14 + 9 * k, -40 + 2 * abs(k - 1.5), 7, 0, 2 * math.pi)
    ctx.set_source_rgba(*col, a); ctx.fill(); ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act in ("gag", "payoff"):
        dance_floor(ctx, t, beat)
        disco_ball(ctx, 540, 520 if act == "gag" else 760, 80, t)
        if act == "payoff":
            for i in range(10):
                ph = (t * 0.4 + i / 10) % 1.0
                P.note(ctx, (i * 211) % W, 1100 - 500 * ph, 0.9, col=TILES[i % 4], a=1 - ph)
    elif act == "hook":
        for i in range(4):
            stomp = abs(math.sin((t / beat) * math.pi + i * 0.8))
            Q.sneaker(ctx, 170 + i * 250, 880 - 120 * stomp, 1.3, flip=1, letter="L", col=TILES[i % 4])
    else:
        C.sign(ctx, t, "CLUMSY DANCER", (0.16, 0.50, 0.62))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 800); ctx.scale(a, a)
            for sx in (-1, 1):   # two LEFT feet: same shape, same way round
                footprint(ctx, sx * 150, 0, -0.25, 3.2, col=(0.16, 0.50, 0.62), a=0.9)
                D.label(ctx, "L", sx * 150, 170, 64, WHITE, (0.95, 0.36, 0.56))
            ctx.new_path()
            for k in range(40):   # the wobbly dance path between them
                x = -260 + 13 * k; y = -230 + 40 * math.sin(k * 0.6 + t * 4)
                (ctx.move_to if k == 0 else ctx.line_to)(x, y)
            ctx.set_dash([16, 12]); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke(); ctx.set_dash([])
            ctx.restore()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        spin = math.sin(t * 4.0)
        bx, by = C.bruno_at(t, 0, 0, dx=-20)
        def guy():
            E.bruno(ctx, t, "panic", "both_up", (spin, -0.2), dx=-20 + 40 * spin)
            Q.sneaker(ctx, bx - 70 + 40 * spin, GROUND_Y + 6, 1.0, flip=-1, letter="L", col=(0.95, 0.36, 0.56))
            Q.sneaker(ctx, bx + 70 + 40 * spin, GROUND_Y + 6, 1.0, flip=-1, letter="L", col=(0.95, 0.36, 0.56))
        C.tilted(ctx, 0.16 * spin, bx, by, guy)
        for k in range(3):   # dizzy loop arrows
            a0 = t * 4 + k * 2.1
            P.arrow(ctx, bx + 190 * math.cos(a0), by - 470 + 50 * math.sin(a0),
                    bx + 190 * math.cos(a0 + 0.5), by - 470 + 50 * math.sin(a0 + 0.5), col=(1.0, 0.84, 0.30), lw=8, head=20)
        C.burst(ctx, 820, 760, 110, "L + L?!", 44)
        E.kiki(ctx, t, "excited", "both_up", (-0.6, -0.2), dx=200, scale=0.80, dy=-10 * abs(math.sin(t * 6)))
    else:
        C.rest(ctx, t, act, beat)
