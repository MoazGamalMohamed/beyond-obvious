"""IZ-069 'busy as a bee' - gag: Kiki says she is busy as a bee, so Bruno puts on a striped bee suit with wings
and antennae and buzzes from flower to flower with a honey pot, while Kiki's to-do list keeps growing. Explain:
lots to do (a checklist getting ticked, a clock spinning fast). Payoff: bees and flowers."""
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
    "gag":     dict(top=(0.56, 0.82, 0.98), bot=(0.86, 0.95, 1.00), floor=(0.52, 0.78, 0.40), glow=0.0),
    "hook":    dict(top=(0.98, 0.76, 0.22), bot=(1.00, 0.90, 0.50), floor=(0.74, 0.52, 0.14), glow=1.0),
    "explain": dict(top=(0.96, 0.94, 0.84), bot=(1.00, 0.99, 0.94), floor=(0.70, 0.66, 0.52), glow=0.4),
    "payoff":  dict(top=(0.70, 0.88, 0.98), bot=(0.92, 0.98, 1.00), floor=(0.50, 0.76, 0.40), glow=0.9),
}
YEL = (1.0, 0.82, 0.20)
BDX = -90


def _gag_u(t):
    sp = next(((a, t0, t1) for a, t0, t1 in E._TL.spans if a == "gag"), None)
    return 0.0 if sp is None else min(1.0, max(0.0, (t - sp[1]) / max(0.1, sp[2] - sp[1])))


def bee(ctx, x, y, s=1.0, t=0.0, flip=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(flip * s, s)
    fl = 0.6 + 0.4 * abs(math.sin(t * 40))
    for sx in (-14, 10):
        ctx.save(); ctx.translate(sx, -30); ctx.scale(0.7, fl)
        ctx.arc(0, 0, 24, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.8); ctx.set_line_width(3); ctx.stroke()
    ctx.save(); ctx.scale(1.35, 1.0); ctx.arc(0, 0, 28, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, YEL, lw=4)
    ctx.save(); ctx.scale(1.35, 1.0); ctx.arc(0, 0, 28, 0, 2 * math.pi); ctx.restore(); ctx.save(); ctx.clip()
    for k in (-10, 8):
        ctx.rectangle(k - 5, -40, 10, 80); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()
    ctx.move_to(-38, 0); ctx.line_to(-50, 4); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()      # stinger
    ctx.arc(26, -6, 5, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


def beehive(ctx, x, y, s=1.0):
    """(x, y) = branch point it hangs from."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, 20); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for k, w in enumerate((60, 90, 110, 100, 70)):
        D.rrect(ctx, -w, 20 + 40 * k, 2 * w, 46, 22); D.fill_stroke(ctx, (0.98, 0.74, 0.26), lw=5)
    ctx.arc(0, 150, 16, 0, 2 * math.pi); ctx.set_source_rgb(0.36, 0.22, 0.10); ctx.fill()
    ctx.restore()


def honey_pot(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-50, -80); ctx.curve_to(-80, -40, -70, 10, 0, 10); ctx.curve_to(70, 10, 80, -40, 50, -80); ctx.close_path()
    D.fill_stroke(ctx, (0.96, 0.62, 0.20), lw=5)
    D.rrect(ctx, -56, -100, 112, 26, 10); D.fill_stroke(ctx, (0.80, 0.52, 0.30), lw=5)
    ctx.move_to(-30, -74); ctx.curve_to(-30, -50, -10, -50, -12, -34); ctx.set_source_rgb(1.0, 0.86, 0.36); ctx.set_line_width(10); ctx.stroke()
    D.text(ctx, "HONEY", 0, -26, 22, INK)
    ctx.restore()


def bee_suit(ctx, t, dx, dy, s=1.06):
    """Wings behind are drawn before Bruno; this adds the striped tummy and antennae over him."""
    cx, cy = C.bruno_at(t, 0, -86, dx=dx, dy=dy)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(1.0, 1.1); ctx.arc(0, 0, 70 * s, 0, 2 * math.pi); ctx.restore()
    ctx.save(); ctx.clip()
    ctx.rectangle(cx - 100, cy - 100, 200, 200); ctx.set_source_rgba(*YEL, 0.95); ctx.fill()
    for k in (-44, 0, 44):
        ctx.rectangle(cx - 100, cy + k - 11, 200, 22); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(cx, cy); ctx.scale(1.0, 1.1); ctx.arc(0, 0, 70 * s, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for sg in (-1, 1):
        hx, hy = C.bruno_at(t, sg * 30, -318, dx=dx, dy=dy)
        tx, ty = hx + sg * 40 + 6 * math.sin(t * 6), hy - 80
        ctx.move_to(hx, hy); ctx.curve_to(hx + sg * 6, hy - 50, tx - sg * 10, ty + 20, tx, ty)
        ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
        ctx.arc(tx, ty, 14, 0, 2 * math.pi); D.fill_stroke(ctx, YEL, lw=5)


def wings(ctx, t, dx, dy):
    cx, cy = C.bruno_at(t, 0, -200, dx=dx, dy=dy)
    fl = 0.75 + 0.25 * abs(math.sin(t * 22))
    for sg in (-1, 1):
        ctx.save(); ctx.translate(cx + sg * 110, cy - 30); ctx.rotate(sg * 0.5); ctx.scale(0.65, fl)
        ctx.arc(0, 0, 110, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(0.90, 0.97, 1.0, 0.85); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()


def todo_list(ctx, x, y, rows, t):
    """Paper list hanging from (x, y); rows grows as Kiki keeps adding jobs."""
    h = 60 + 46 * rows
    D.rrect(ctx, x - 80, y, 160, h, 12); D.fill_stroke(ctx, WHITE, lw=5)
    D.text(ctx, "TO DO", x, y + 40, 28, (0.86, 0.30, 0.30))
    for k in range(rows):
        yy = y + 76 + 46 * k
        ctx.rectangle(x - 62, yy - 14, 22, 22); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        ctx.move_to(x - 28, yy - 3); ctx.line_to(x + 60, yy - 3); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(6); ctx.stroke()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=False)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        C.sun(ctx, t, 900, 450, 70, rays=10)
        ctx.move_to(0, 520); ctx.curve_to(120, 500, 220, 540, 300, 520); ctx.set_source_rgb(0.52, 0.36, 0.22); ctx.set_line_width(22)
        ctx.set_line_cap(1); ctx.stroke()                                         # branch from the left edge
        beehive(ctx, 230, 526, 0.8)
        for i, (x, col) in enumerate(((90, (0.98, 0.45, 0.55)), (470, (1.0, 0.95, 0.95)), (590, (0.70, 0.55, 0.98)),
                                      (1010, (0.98, 0.62, 0.30)))):
            C.flower(ctx, x, GROUND_Y, 1.1, col=col, sway=math.sin(t * 2 + i))
        for k in range(3):
            ph = t * 0.6 + k * 2.1
            bee(ctx, 540 + 300 * math.sin(ph), 700 + 120 * math.sin(2 * ph), 0.7, t + k, flip=1 if math.cos(ph) > 0 else -1)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: bee(ctx, x, y + 40, 1.6, t + i, flip=1 if i % 2 else -1), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "LOTS TO DO", (0.86, 0.56, 0.14))
        a = C.pop(t)
        if a > 0.05:
            h0 = E._TL.act_start("explain") or 0.0
            tt = t - h0
            ctx.save(); ctx.translate(540, 790); ctx.scale(a, a)
            D.rrect(ctx, -330, -190, 330, 380, 24); D.fill_stroke(ctx, WHITE, lw=7)
            for k in range(5):
                yy = -130 + 72 * k
                ctx.rectangle(-300, yy - 22, 44, 44); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
                ctx.move_to(-236, yy); ctx.line_to(-40, yy); ctx.set_source_rgba(*INK, 0.45); ctx.set_line_width(10); ctx.stroke()
                if tt > 0.6 + 0.5 * k:
                    ctx.move_to(-294, yy); ctx.line_to(-280, yy + 14); ctx.line_to(-252, yy - 22)
                    ctx.set_source_rgb(0.30, 0.70, 0.36); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()
            ctx.save(); ctx.translate(190, -20)
            ctx.arc(0, 0, 130, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=8)
            for ln, sp, lw in ((70, 2.0, 12), (105, 12.0, 7)):                    # the hours whizz by
                an = t * sp - math.pi / 2
                ctx.move_to(0, 0); ctx.line_to(ln * math.cos(an), ln * math.sin(an)); ctx.set_source_rgb(*INK)
                ctx.set_line_width(lw); ctx.set_line_cap(1); ctx.stroke()
            ctx.restore()
            bee(ctx, 190 + 160 * math.cos(t * 3), -20 + 160 * math.sin(t * 3), 0.6, t)
            ctx.restore()
    else:
        for i, (x, col) in enumerate(((70, (0.98, 0.45, 0.55)), (170, (1.0, 0.80, 0.30)), (930, (0.70, 0.55, 0.98)), (1020, (0.98, 0.62, 0.30)))):
            C.flower(ctx, x, GROUND_Y, 0.9, col=col, sway=math.sin(t * 2 + i))
        bee(ctx, 140 + 40 * math.sin(t * 2), 1040, 0.8, t); bee(ctx, 950 + 40 * math.cos(t * 2), 1000, 0.8, t + 1, flip=-1)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        u = _gag_u(t)
        dy = -70 - 30 * math.sin(t * 3)                         # Bruno hovers like a bee
        wings(ctx, t, BDX, dy)
        E.bruno(ctx, t, "excited", "present", (0.8, -0.3), dx=BDX, dy=dy)
        bee_suit(ctx, t, BDX, dy)
        px, py = C.bruno_paw(t, "present", side=1, dx=BDX, dy=dy)
        honey_pot(ctx, px + 40, py + 40, 0.8)
        E.kiki(ctx, t, "shock", "point", (-0.8, -0.4), dx=240, scale=0.8)
        todo_list(ctx, 740, 990, min(5, 2 + int(4 * u)), t)            # Kiki's list keeps growing (max 5 rows, stays above the ground)
        R.burst(ctx, 770, 720, "BUZZ BUZZ!", 34)
    else:
        C.rest(ctx, t, act, beat)
