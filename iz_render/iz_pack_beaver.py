"""IZ promo sequel 'Eager beaver' (IZ812, sequel of IZ-019 night owl) - gag: Kiki calls Bruno an eager beaver, so he
pops in big buck teeth and a flat beaver tail, chomps the table leg (wood chips flying) and stacks the chairs into a
wobbly dam while bath water creeps across the floor. Explain: keen to work and help (a job list ticked off at speed,
a broom sweeping). Payoff: a tidy room and a real beaver giving a thumbs up."""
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
    "gag":     dict(top=(0.80, 0.90, 0.96), bot=(0.94, 0.97, 1.00), floor=(0.74, 0.56, 0.38), glow=0.3),
    "hook":    dict(top=(0.86, 0.56, 0.30), bot=(0.98, 0.80, 0.52), floor=(0.56, 0.36, 0.20), glow=1.0),
    "explain": dict(top=(0.92, 0.97, 0.90), bot=(0.99, 1.00, 0.97), floor=(0.60, 0.70, 0.52), glow=0.4),
    "payoff":  dict(top=(0.74, 0.88, 0.98), bot=(0.92, 0.97, 1.00), floor=(0.70, 0.54, 0.36), glow=0.9),
}
FUR, DFUR, TAIL = (0.62, 0.40, 0.24), (0.44, 0.27, 0.15), (0.36, 0.24, 0.16)
WATER = (0.42, 0.70, 0.96)
BDX = -120


def _gag_u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def log(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    D.rrect(ctx, -70, -24, 140, 48, 24); D.fill_stroke(ctx, (0.66, 0.44, 0.26), lw=5)
    ctx.save(); ctx.translate(58, 0); ctx.scale(0.5, 1.0); ctx.arc(0, 0, 24, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, (0.94, 0.80, 0.56), lw=4)
    ctx.arc(58, 0, 8, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.4); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def beaver(ctx, x, y, s=1.0, t=0.0, thumbs=False):
    """Small cartoon beaver sitting up; (x, y) = feet."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.translate(-70, -20); ctx.rotate(-0.5 + 0.1 * math.sin(t * 4)); D.rrect(ctx, -60, -26, 120, 52, 24)
    D.fill_stroke(ctx, TAIL, lw=5); ctx.restore()
    ctx.save(); ctx.scale(1.0, 1.2); ctx.arc(0, -70, 62, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, FUR, lw=5)
    ctx.save(); ctx.scale(1.0, 1.2); ctx.arc(0, -60, 38, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(0.86, 0.70, 0.52); ctx.fill()
    ctx.arc(0, -170, 52, 0, 2 * math.pi); D.fill_stroke(ctx, FUR, lw=5)
    for sg in (-1, 1):
        ctx.arc(sg * 40, -212, 14, 0, 2 * math.pi); D.fill_stroke(ctx, DFUR, lw=4)
        ctx.arc(sg * 20, -182, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(0, -160, 10, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.rectangle(-12, -150, 24, 24); D.fill_stroke(ctx, WHITE, lw=3)
    ctx.move_to(0, -150); ctx.line_to(0, -126); ctx.set_source_rgb(*INK); ctx.set_line_width(2); ctx.stroke()
    if thumbs:
        ctx.arc(62, -110 + 6 * math.sin(t * 6), 18, 0, 2 * math.pi); D.fill_stroke(ctx, FUR, lw=4)
        ctx.rectangle(56, -146 + 6 * math.sin(t * 6), 12, 26); D.fill_stroke(ctx, FUR, lw=4)
    ctx.restore()


def chewed_table(ctx, x, y, t, u):
    """Table whose right leg is chewed thinner and thinner, so the top tilts."""
    tilt = 0.10 * u
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt)
    ctx.rectangle(-150, 0, 300, 26); D.fill_stroke(ctx, P.WOOD, lw=6)
    ctx.rectangle(-130, 26, 26, GROUND_Y - y - 26); D.fill_stroke(ctx, P.WOOD, lw=5)
    w = 26 * (1 - 0.75 * u)
    ctx.move_to(116, 26); ctx.line_to(142, 26); ctx.line_to(129 + w / 2, (GROUND_Y - y) * 0.55)
    ctx.line_to(142, GROUND_Y - y); ctx.line_to(116, GROUND_Y - y); ctx.line_to(129 - w / 2, (GROUND_Y - y) * 0.55)
    ctx.close_path(); D.fill_stroke(ctx, P.WOOD, lw=5)
    P.vase(ctx, -60, 0, 0.7)
    ctx.restore()


def chips(ctx, t, x, y):
    for i in range(8):
        ph = (t * 1.3 + i / 8) % 1.0
        px = x + (i - 3.5) * 22 + (130 * ph) * (1 if i % 2 else -1)
        py = y - 200 * ph + 320 * ph * ph
        ctx.save(); ctx.translate(px, py); ctx.rotate(t * 5 + i)
        ctx.move_to(-14, 0); ctx.line_to(0, -8); ctx.line_to(14, 0); ctx.line_to(0, 8); ctx.close_path()
        ctx.set_source_rgba(0.90, 0.72, 0.46, 1 - 0.6 * ph); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, 0.7 * (1 - ph)); ctx.set_line_width(2); ctx.stroke(); ctx.restore()


def flood(ctx, t, u):
    """Bath water creeping in from the bathroom door on the right, a shallow sheet on the floor."""
    x0 = W - 120 - 760 * u
    ctx.rectangle(W - 150, 900, 150, GROUND_Y - 900); D.fill_stroke(ctx, (0.96, 0.92, 0.86), lw=6)   # bathroom door
    ctx.move_to(W - 150, GROUND_Y - 40)
    for i in range(0, 9):
        ctx.line_to(W - 150 - 10 * i, GROUND_Y - 40 + 5 * i)
    ctx.move_to(W, GROUND_Y + 50); ctx.line_to(x0, GROUND_Y + 50)
    for i in range(0, 13):
        xx = x0 + (W - x0) * i / 12
        ctx.line_to(xx, GROUND_Y + 12 + 7 * math.sin(t * 5 + i))
    ctx.line_to(W, GROUND_Y + 12); ctx.close_path()
    ctx.set_source_rgba(*WATER, 0.85); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(4); ctx.stroke()
    for i in range(3):
        ph = (t * 0.8 + i / 3) % 1.0
        ctx.arc(x0 + 40 + 200 * i, GROUND_Y + 30, 10 + 30 * ph, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - ph)); ctx.set_line_width(3); ctx.stroke()


def chair_dam(ctx, x, y, t, u):
    """Chairs and logs stacked into a dam; it wobbles more as it grows."""
    n = 2 + int(2 * min(1.0, u * 1.4))
    wob = 0.05 * math.sin(t * 5) * (0.5 + u)
    ctx.save(); ctx.translate(x, y); ctx.rotate(wob)
    for k in range(n):
        R2 = 0.18 * (1 if k % 2 else -1)
        ctx.save(); ctx.translate(0, -150 * k); ctx.rotate(R2)
        chair(ctx, 0, 0, flip=1 if k % 2 else -1)
        ctx.restore()
    for k in range(2):
        log(ctx, -40 + 80 * k, -20, 0.9, 0.1 * (k - 0.5))
    ctx.restore()


def chair(ctx, x, y, flip=1, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(flip * s, s)
    ctx.rectangle(-60, -170, 18, 170); D.fill_stroke(ctx, P.WOOD, lw=5)
    ctx.rectangle(42, -80, 18, 80); D.fill_stroke(ctx, P.WOOD, lw=5)
    ctx.rectangle(-60, -100, 120, 22); D.fill_stroke(ctx, (0.36, 0.62, 0.86), lw=5)
    ctx.rectangle(-60, -170, 18, 70); D.fill_stroke(ctx, (0.36, 0.62, 0.86), lw=5)
    ctx.restore()


def teeth_and_tail(ctx, t, dx, dy):
    """Flat scaly beaver tail sticking out behind Bruno, slapping."""
    tx, ty = C.bruno_at(t, -96, -60, dx=dx, dy=dy)
    ctx.save(); ctx.translate(tx, ty); ctx.rotate(-2.3 + 0.22 * math.sin(t * 10))
    ctx.save(); ctx.scale(1.0, 0.55); ctx.arc(110, 0, 100, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, TAIL, lw=6)
    ctx.save(); ctx.scale(1.0, 0.55); ctx.arc(110, 0, 100, 0, 2 * math.pi); ctx.restore(); ctx.save(); ctx.clip()
    for k in range(-6, 7):
        ctx.move_to(30 + 26 * k, -80); ctx.line_to(30 + 26 * k + 80, 80)
        ctx.move_to(30 + 26 * k + 80, -80); ctx.line_to(30 + 26 * k, 80)
    ctx.set_source_rgba(0, 0, 0, 0.28); ctx.set_line_width(3); ctx.stroke(); ctx.restore()
    ctx.restore()


def buck_teeth(ctx, t, dx, dy):
    mx, my = C.bruno_at(t, 22, -176, dx=dx, dy=dy)
    for sg in (-1, 1):
        D.rrect(ctx, mx + sg * 15 - 14, my, 28, 44, 6); D.fill_stroke(ctx, WHITE, lw=4)


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        u = _gag_u(t)
        C.wall_window(ctx, 90, 420, 260, 240)
        chewed_table(ctx, 700, 1010, t, u)
        flood(ctx, t, u)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: log(ctx, x, y + 40, 1.1, 0.3 * math.sin(t * 3 + i)), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "KEEN TO HELP", (0.40, 0.62, 0.30))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            tt = t - h0
            ctx.save(); ctx.translate(540, 790); ctx.scale(a, a)
            D.rrect(ctx, -300, -180, 300, 360, 24); D.fill_stroke(ctx, WHITE, lw=7)
            D.rrect(ctx, -200, -200, 100, 40, 12); D.fill_stroke(ctx, (0.70, 0.70, 0.76), lw=5)       # clipboard clip
            for k in range(4):
                yy = -110 + 72 * k
                ctx.rectangle(-270, yy - 22, 44, 44); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                ctx.move_to(-206, yy); ctx.line_to(-40, yy); ctx.set_source_rgba(*INK, 0.45); ctx.set_line_width(10); ctx.stroke()
                if tt > 0.3 + 0.35 * k:                                                       # ticked fast: keen!
                    P.tick(ctx, -248, yy, 0.6)
            P.broom(ctx, 150, -200, ang=0.25 * math.sin(t * 6), s=0.85)
            for i in range(4):
                P.dust(ctx, t + i, 120 + 50 * i, 160, 0.8, a=0.6)
            ctx.restore()
    else:
        C.wall_window(ctx, 760, 440, 240, 220)
        for k in range(3):
            log(ctx, 150 + 40 * (k % 2), 1270 - 46 * k, 0.9, 0.04)
        beaver(ctx, 980, GROUND_Y - 10, 0.75, t, thumbs=True)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _gag_u(t)
        dy = -10 * abs(math.sin(t * 9))                                            # chomp, chomp
        teeth_and_tail(ctx, t, BDX, dy)
        E.bruno(ctx, t, "excited", "present", (0.8, 0.2), dx=BDX, dy=dy)
        buck_teeth(ctx, t, BDX, dy)
        chips(ctx, t, 640, 1080)
        chair_dam(ctx, 560, GROUND_Y, t, u)
        E.kiki(ctx, t, "panic", "both_up", (-0.6, -0.2), dx=230, scale=0.8)
        R.burst(ctx, 420, 760, "CHOMP!", 40)
    else:
        C.rest(ctx, t, act, beat)
