"""IZ-043 'couch potato' - gag: Bruno sinks into the couch with the remote and slowly turns into a potato."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

PALETTE = {
    "gag":     dict(top=(0.36, 0.34, 0.52), bot=(0.50, 0.44, 0.60), floor=(0.52, 0.40, 0.36), glow=0.0),
    "hook":    dict(top=(0.86, 0.60, 0.92), bot=(0.70, 0.50, 0.86), floor=(0.46, 0.36, 0.52), glow=1.0),
    "explain": dict(top=(0.96, 0.90, 0.80), bot=(0.90, 0.80, 0.68), floor=(0.60, 0.46, 0.38), glow=0.4),
    "payoff":  dict(top=(0.56, 0.84, 1.00), bot=(0.80, 0.94, 1.00), floor=(0.44, 0.72, 0.36), glow=0.9),
}
POT, SPOT = (0.80, 0.62, 0.38), (0.62, 0.44, 0.26)
COUCH = (0.80, 0.30, 0.34)


def couch(ctx, x, y, w=620):
    D.rrect(ctx, x - w / 2, y - 330, w, 230, 50); D.fill_stroke(ctx, COUCH, lw=8)            # back
    D.rrect(ctx, x - w / 2 - 50, y - 210, 110, 210, 40); D.fill_stroke(ctx, COUCH, lw=8)     # arms
    D.rrect(ctx, x + w / 2 - 60, y - 210, 110, 210, 40); D.fill_stroke(ctx, COUCH, lw=8)
    D.rrect(ctx, x - w / 2 + 40, y - 130, w - 80, 110, 30); D.fill_stroke(ctx, (0.90, 0.40, 0.42), lw=8)   # seat


def tv(ctx, t, x, y, glow=True):
    D.rrect(ctx, x - 150, y - 110, 300, 200, 18); D.fill_stroke(ctx, (0.20, 0.20, 0.26), lw=8)
    f = 0.6 + 0.4 * abs(math.sin(t * 7)) * abs(math.sin(t * 3.1))
    D.rrect(ctx, x - 124, y - 86, 248, 152, 10); ctx.set_source_rgb(0.40 * f, 0.80 * f, 1.0 * f); ctx.fill()
    if glow:
        ctx.arc(x, y, 420, 0, 2 * math.pi); ctx.set_source_rgba(0.5, 0.8, 1.0, 0.10 * f); ctx.fill()
    ctx.move_to(x - 40, y + 90); ctx.line_to(x - 70, y + 150); ctx.move_to(x + 40, y + 90); ctx.line_to(x + 70, y + 150)
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()


def potato_body(ctx, t, k):
    """A potato growing over Bruno's body from the seat up (k = 0..1 of the way)."""
    x, y = C.bruno_at(t, 40, -60)
    h = 120 + 200 * k
    ctx.save(); ctx.translate(x, y - h / 2 + 60); ctx.scale(1.0, h / 240)
    ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, POT, lw=7)
    for i in range(6):
        ctx.arc(x - 80 + (i * 61) % 170, y + 40 - (i * 47) % int(h), 9, 0, 2 * math.pi)
        ctx.set_source_rgb(*SPOT); ctx.fill()


def remote(ctx, t):
    x, y = C.bruno_paw(t, "present", 1)
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.4)
    D.rrect(ctx, -18, -60, 36, 120, 12); D.fill_stroke(ctx, (0.24, 0.24, 0.30), lw=5)
    ctx.arc(0, -36, 8, 0, 2 * math.pi); ctx.set_source_rgb(0.96, 0.32, 0.30); ctx.fill()
    ctx.restore()


def clock(ctx, t, a):
    ctx.save(); ctx.translate(W / 2, 800); ctx.scale(a, a)
    ctx.arc(0, 0, 200, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=10)
    for k in range(12):
        an = k * math.pi / 6
        ctx.move_to(170 * math.cos(an), 170 * math.sin(an)); ctx.line_to(190 * math.cos(an), 190 * math.sin(an))
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for ln, sp, lw in ((110, 0.5, 14), (160, 6.0, 8)):   # the hours fly by
        an = t * sp - math.pi / 2
        ctx.move_to(0, 0); ctx.line_to(ln * math.cos(an), ln * math.sin(an)); ctx.set_line_width(lw); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=act != "payoff")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.wall_window(ctx, 70, 300, 240, 200, sky=(0.12, 0.14, 0.34))
        tv(ctx, t, 880, 960)
    elif act == "hook":
        for i, x in enumerate((180, 900)):
            b = abs(math.sin((t / beat) * math.pi + i))
            tv(ctx, t + i, x, 560 - 60 * b, glow=False)
    elif act == "explain":
        C.sign(ctx, t, "ALL DAY LONG", (0.80, 0.30, 0.34))
        if C.pop(t) > 0.05:
            clock(ctx, t, C.pop(t))
    else:
        C.sun(ctx, t, 860, 330, 100)
        C.flower(ctx, 120, GROUND_Y, 1.1, sway=0.1 * math.sin(t))
        fx = 540 + 330 * math.sin(t * 1.4); fy = 640 - 80 * abs(math.cos(t * 1.4))   # frisbee
        ctx.save(); ctx.translate(fx, fy); ctx.scale(1, 0.35); ctx.arc(0, 0, 60, 0, 2 * math.pi); ctx.restore()
        D.fill_stroke(ctx, (0.96, 0.40, 0.30), lw=6)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        g0 = E._TL.act_start("gag") or 0.0
        k = 0.55 + 0.35 * (0.5 + 0.5 * math.sin(1.2 * (t - g0 - 1.0) + math.pi / 2))   # most potato on the cover frame
        couch(ctx, E.BRUNO_X + 40, GROUND_Y)
        E.bruno(ctx, t, "sad", "present", (0.9, 0.2), dy=-90)
        potato_body(ctx, t, k)
        remote(ctx, t)
        C.zzz(ctx, t, E.BRUNO_X + 140, 760)
        E.kiki(ctx, t, "shock", "point", (-0.7, 0.0), dx=150, scale=0.8)
        C.burst(ctx, 760, 560, 90, "POTATO?!", 30)
    else:
        C.rest(ctx, t, act, beat)
