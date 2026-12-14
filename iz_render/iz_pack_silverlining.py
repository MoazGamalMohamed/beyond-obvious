"""IZ-101 'every cloud has a silver lining' - gag: in the rain Bruno climbs a tall ladder into the clouds to find
the silver lining; he scrubs a grey cloud with a sponge until its edge shines and tries to fold the silver into
his bag, while Kiki waits below under an umbrella. Explain: a bad thing can bring something good (a grey cloud
with a shining edge and a rainbow under it). Payoff: little rainbows and shining clouds."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q
import iz_pack_props3 as R
import iz_pack_props4 as F

PALETTE = {
    "gag":     dict(top=(0.50, 0.58, 0.72), bot=(0.78, 0.84, 0.92), floor=(0.44, 0.58, 0.44), glow=0.0),
    "hook":    dict(top=(0.36, 0.62, 0.92), bot=(0.66, 0.84, 0.98), floor=(0.30, 0.48, 0.70), glow=1.0),
    "explain": dict(top=(0.88, 0.92, 0.98), bot=(0.96, 0.98, 1.00), floor=(0.60, 0.66, 0.76), glow=0.4),
    "payoff":  dict(top=(0.62, 0.84, 0.98), bot=(0.90, 0.97, 1.00), floor=(0.50, 0.74, 0.46), glow=0.9),
}
SILVER = (0.88, 0.90, 0.96)
BDX, BDY = -70, -500                     # Bruno stands on the ladder's top rung
CLOUD = (700, 600, 2.0)


def _gag_u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def lined_cloud(ctx, cx, cy, s, k=1.0, t=0.0, col=(0.62, 0.65, 0.72)):
    """Grey cloud whose edge shines silver; k 0..1 is how much of the edge is polished."""
    puffs = ((-60, 10, 48), (0, -12, 62), (62, 8, 50), (14, 22, 44))
    if k > 0:
        al = min(1.0, 1.6 * k)
        for dx, dy, r in puffs:                       # ink outline of the whole rim, then silver over the inside
            ctx.new_sub_path(); ctx.arc(cx + dx * s, cy + dy * s, (r + 9) * s, 0, 2 * math.pi)
        ctx.set_source_rgba(*INK, al); ctx.set_line_width(8); ctx.stroke()
        for dx, dy, r in puffs:
            ctx.new_sub_path(); ctx.arc(cx + dx * s, cy + dy * s, (r + 9) * s, 0, 2 * math.pi)
        ctx.set_source_rgba(*SILVER, al); ctx.fill()
    C.cloud(ctx, cx, cy, s, col=col)
    if k > 0.3:
        for i, (dx, dy) in enumerate(((-100, -20), (0, -80), (100, -30), (60, 60))):
            tw = 0.6 + 0.4 * abs(math.sin(t * 3 + i))
            Q.sparkle(ctx, cx + dx * s, cy + dy * s, 14 * s * tw)


def ladder(ctx, x, y0, y1, w=120):
    for sx in (-w / 2, w / 2):
        ctx.move_to(x + sx, y0); ctx.line_to(x + sx * 0.8, y1)
    ctx.set_source_rgb(*INK); ctx.set_line_width(20); ctx.set_line_cap(1); ctx.stroke()
    for sx in (-w / 2, w / 2):
        ctx.move_to(x + sx, y0); ctx.line_to(x + sx * 0.8, y1)
    ctx.set_source_rgb(0.80, 0.58, 0.34); ctx.set_line_width(10); ctx.stroke()
    n = int((y0 - y1) / 80)
    for k in range(1, n + 1):
        yy = y0 - k * (y0 - y1) / n
        f = 1 - 0.2 * (y0 - yy) / (y0 - y1)
        ctx.move_to(x - w / 2 * f, yy); ctx.line_to(x + w / 2 * f, yy)
    ctx.set_source_rgb(0.62, 0.42, 0.24); ctx.set_line_width(8); ctx.stroke()


def sack(ctx, x, y, s=1.0, shine=0.0, t=0.0):
    """(x, y) = the knot the paw holds."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-20, 0); ctx.curve_to(-90, 40, -80, 150, 0, 150); ctx.curve_to(80, 150, 90, 40, 20, 0); ctx.close_path()
    D.fill_stroke(ctx, (0.84, 0.70, 0.50), lw=6)
    if shine > 0:
        for i in range(3):
            ctx.move_to(-30 + 30 * i, 10); ctx.curve_to(-40 + 30 * i, -30, -10 + 30 * i, -40, -20 + 30 * i, -70 * shine)
            ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
            ctx.move_to(-30 + 30 * i, 10); ctx.curve_to(-40 + 30 * i, -30, -10 + 30 * i, -40, -20 + 30 * i, -70 * shine)
            ctx.set_source_rgb(*SILVER); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.cloud(ctx, 160, 420, 1.3, col=(0.56, 0.60, 0.68)); C.cloud(ctx, 440, 380, 1.1, col=(0.58, 0.62, 0.70))
        R.rain(ctx, t, x0=60, x1=1080, y0=460, y1=GROUND_Y, n=34, a=0.5)
        bx = E.BRUNO_X + BDX
        ladder(ctx, bx, GROUND_Y, GROUND_Y + BDY - 10, 150)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: lined_cloud(ctx, x, y, 0.95, 1.0, t + i), amp=140)
    elif act == "explain":
        C.sign(ctx, t, "GOOD FROM BAD", (0.40, 0.56, 0.80))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            u = min(1.0, max(0.0, (t - h0 - 1.0) / 1.0))
            ctx.save(); ctx.translate(540, 0); ctx.scale(a, a)
            if u > 0:
                P.rainbow(ctx, 60, 960, 250, a=u)
            lined_cloud(ctx, -150, 760, 2.0, 1.0, t)
            R.rain(ctx, t, x0=-280, x1=-40, y0=840, y1=980, n=10, a=0.6)
            ctx.restore()
    else:
        P.rainbow(ctx, 130, 1250, 120); P.rainbow(ctx, 960, 1250, 110)
        lined_cloud(ctx, 120, 1000, 0.7, 1.0, t); lined_cloud(ctx, 960, 980, 0.6, 1.0, t + 1)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _gag_u(t)
        polish = min(1.0, 0.55 + 0.45 * u / 0.75)                  # half shiny on the cover, fully shiny by line 4
        cx, cy, cs = CLOUD
        lined_cloud(ctx, cx, cy, cs, polish, t, col=(0.60, 0.63, 0.70))
        E.bruno(ctx, t, "excited", "wave", (0.9, -0.5), dx=BDX, dy=BDY)
        px, py = C.bruno_paw(t, "wave", side=1, dx=BDX, dy=BDY)
        sx = px + 30 + 18 * math.cos(t * 9); sy = py - 20 + 14 * math.sin(t * 9)     # scrub, scrub
        ctx.save(); ctx.translate(sx, sy); ctx.rotate(-0.3)
        D.rrect(ctx, -40, -26, 80, 52, 14); D.fill_stroke(ctx, (1.0, 0.86, 0.30), lw=5)
        ctx.restore()
        lx, ly = C.bruno_paw(t, "wave", side=-1, dx=BDX, dy=BDY)
        sack(ctx, lx - 10, ly, 0.6, shine=min(1.0, max(0.0, (u - 0.75) / 0.1)), t=t)
        E.kiki(ctx, t, "shock", "chin", (-0.6, -0.9), dx=200, scale=0.78)
        kx, ky = C.kiki_at(t, 0, -330, dx=200, s=0.78)
        P.umbrella(ctx, kx, ky - 20, 0.8, col=(0.96, 0.36, 0.50))
    else:
        C.rest(ctx, t, act, beat)
