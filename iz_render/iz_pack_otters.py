"""IZ-052 'sea otters hold hands' (animal fact) - gag: two otters float on their backs paw in paw at
dusk; Bruno, in a bow tie and holding a cake, thinks it is a wedding. Explain: they hold paws or
wrap in kelp so they do not drift apart while they sleep; a group is a raft."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.98, 0.62, 0.52), bot=(1.00, 0.84, 0.66), floor=(0.92, 0.80, 0.58), glow=0.0),
    "hook":    dict(top=(0.20, 0.36, 0.66), bot=(0.40, 0.64, 0.86), floor=(0.88, 0.78, 0.58), glow=1.0),
    "explain": dict(top=(0.88, 0.96, 0.98), bot=(0.72, 0.88, 0.94), floor=(0.90, 0.80, 0.60), glow=0.4),
    "payoff":  dict(top=(0.08, 0.12, 0.30), bot=(0.20, 0.30, 0.56), floor=(0.82, 0.74, 0.56), glow=0.9),
}
FUR, FACE, SEA = (0.56, 0.38, 0.26), (0.86, 0.76, 0.62), (0.22, 0.54, 0.78)
KELP = (0.36, 0.56, 0.24)


def sea(ctx, t, y0, y1, col=SEA):
    D.water(ctx, 0, y0, W, y1, t, color=col, alpha=1.0, amp=10)
    for k in range(5):
        x = (k * 260 + t * 30) % (W + 200) - 100
        ctx.move_to(x, y0 + 50 + k % 2 * 60); ctx.rel_line_to(80, 0)
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(6); ctx.set_line_cap(1); ctx.stroke()


def otter(ctx, x, y, s=1.0, flip=1, t=0.0, sleep=True, kelp=False):
    """Otter floating on its back (belly up), head toward the outside. Returns its inner paw position."""
    bob = 6 * math.sin(t * 1.6 + x * 0.01)
    ctx.save(); ctx.translate(x, y + bob); ctx.scale(flip * s, s)
    ctx.save(); ctx.scale(150, 50); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, FUR, lw=6)   # body
    ctx.save(); ctx.translate(10, -20); ctx.scale(110, 30); ctx.arc(0, 0, 1, math.pi, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*FACE); ctx.fill()                                                                           # belly
    ctx.move_to(140, 0); ctx.curve_to(200, -10, 230, -30, 250, -50); ctx.set_source_rgb(*FUR); ctx.set_line_width(26); ctx.set_line_cap(1); ctx.stroke()
    C.disc(ctx, -160, -30, 62, FUR, lw=6)                                                                            # head
    C.disc(ctx, -170, -20, 40, FACE, lw=0)
    for ex in (-190, -140):
        if sleep:
            ctx.arc(ex, -44, 10, 0.2, math.pi - 0.2); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        else:
            ctx.arc(ex, -44, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    C.disc(ctx, -166, -16, 10, INK, lw=0)
    for ex in (-206, -116):
        ctx.arc(ex, -82, 14, 0, 2 * math.pi); D.fill_stroke(ctx, FUR, lw=4)                                        # ears
    if kelp:
        ctx.move_to(-60, -60); ctx.curve_to(-20, 20, 30, -70, 70, 20); ctx.curve_to(110, 80, 140, -40, 180, 60)
        ctx.set_source_rgb(*KELP); ctx.set_line_width(16); ctx.stroke()
    ctx.restore()
    return x + flip * s * 20, y + bob - 66 * s


def pair(ctx, cx, y, s, t, kelp=False):
    """Two otters floating head to head, front paws joined above them."""
    otter(ctx, cx - 250 * s, y, s, flip=-1, t=t, kelp=kelp)
    otter(ctx, cx + 250 * s, y, s, flip=1, t=t, kelp=kelp)
    bob = 6 * math.sin(t * 1.6)
    mx, my = cx, y - 150 * s + bob
    for sx in (-1, 1):
        ctx.move_to(cx + sx * 150 * s, y - 40 * s + bob); ctx.curve_to(cx + sx * 120 * s, y - 120 * s, cx + sx * 50 * s, my, mx + sx * 14 * s, my)
        ctx.set_source_rgb(*FUR); ctx.set_line_width(24 * s); ctx.set_line_cap(1); ctx.stroke()
    C.disc(ctx, mx, my, 22 * s, FACE, lw=4)
    C.heart(ctx, mx, my - 70 * s - 8 * math.sin(t * 3), 0.9 * s)


def cake(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -70, -60, 140, 60, 10); D.fill_stroke(ctx, (1.0, 0.94, 0.90), lw=5)
    D.rrect(ctx, -50, -110, 100, 50, 10); D.fill_stroke(ctx, (1.0, 0.80, 0.86), lw=5)
    C.heart(ctx, 0, -130, 0.7)
    ctx.restore()


def bow_tie(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sx in (-1, 1):
        ctx.move_to(0, 0); ctx.line_to(sx * 44, -24); ctx.line_to(sx * 44, 24); ctx.close_path(); D.fill_stroke(ctx, (0.18, 0.18, 0.26), lw=4)
    C.disc(ctx, 0, 0, 10, (0.86, 0.24, 0.30), lw=3)
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 820, 560, 90, col=(1.0, 0.72, 0.36))
        sea(ctx, t, 760, GROUND_Y - 60)
        pair(ctx, 620, 920, 0.8, t)
        C.zzz(ctx, t, 900, 820, size=40)
    elif act == "hook":
        C.stars(ctx, t, beat, n=20, y1=700)
        sea(ctx, t, 820, GROUND_Y - 60, col=(0.16, 0.40, 0.66))
        b = abs(math.sin((t / beat) * math.pi))
        for i, x in enumerate((240, 840)):
            C.heart(ctx, x, 600 - 40 * (b if i else 1 - b), 1.6)
    elif act == "explain":
        C.sign(ctx, t, "HOLD PAWS = NO DRIFTING", (0.22, 0.54, 0.78), w=880)
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a); ctx.translate(-540, -820)
            sea(ctx, t, 700, 960)
            pair(ctx, 540, 800, 0.5, t)
            otter(ctx, 560, 910, 0.42, flip=1, t=t, kelp=True)
            ctx.restore()
    else:
        C.stars(ctx, t, beat, n=30, y1=900, seed=5)
        C.disc(ctx, 900, 920, 60, (0.98, 0.96, 0.80), lw=5)
        sea(ctx, t, 1000, GROUND_Y - 40, col=(0.14, 0.30, 0.56))
        pair(ctx, 540, 1080, 0.5, t)   # the raft drifting behind the duo


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        BX = -260
        E.bruno(ctx, t, "excited", "present", (1.0, -0.2), dx=BX, scale=0.92)
        nx, ny = C.bruno_at(t, 40, -150, dx=BX, s=0.92)
        bow_tie(ctx, nx - 10, ny + 10, 1.0)
        px, py = C.bruno_paw(t, "present", 1, dx=BX, s=0.92)
        cake(ctx, px + 20, py + 10, 0.9)
        E.kiki(ctx, t, "happy", "point", (0.6, -0.2), dx=260, scale=0.72)
        C.burst(ctx, 330, 560, 116, "WEDDING?!", 34)
    else:
        C.rest(ctx, t, act, beat)
