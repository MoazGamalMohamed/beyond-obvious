"""IZ EXTRA 'a bull in a china shop' - gag: Bruno proudly parades a huge bull
into a shop packed with delicate china; Kiki panics as the smashing starts.
gag -> hook(chaos) -> explain(be careful) -> payoff(tidy, tiptoe)."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y, BRUNO_X, KIKI_X
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

CHINA = (0.97, 0.97, 1.00)
COBALT = (0.17, 0.30, 0.68)
WOOD = (0.62, 0.42, 0.24)
WOOD_D = (0.48, 0.31, 0.17)
HIDE = (0.47, 0.27, 0.21)
HIDE_D = (0.35, 0.19, 0.15)
HORN = (0.94, 0.90, 0.78)

PALETTE = {
    "gag":     dict(top=(1.00, 0.93, 0.82), bot=(1.00, 0.87, 0.71), floor=(0.80, 0.62, 0.42), glow=0.0),
    "hook":    dict(top=(1.00, 0.72, 0.58), bot=(1.00, 0.83, 0.66), floor=(0.80, 0.52, 0.36), glow=1.0),
    "explain": dict(top=(0.12, 0.18, 0.40), bot=(0.24, 0.30, 0.56), floor=(0.42, 0.44, 0.52), glow=0.4),
    "payoff":  dict(top=(0.80, 0.98, 0.90), bot=(0.92, 1.00, 0.96), floor=(0.56, 0.78, 0.56), glow=0.9),
}


# ---------- china pieces ----------
def _plate(ctx, x, y, r, wob=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(wob)
    ctx.arc(0, 0, r, 0, 2 * math.pi); D.fill_stroke(ctx, CHINA, lw=5)
    ctx.arc(0, 0, r * 0.64, 0, 2 * math.pi); ctx.set_source_rgb(*COBALT); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(0, 0, r * 0.30, 0, 2 * math.pi); ctx.set_source_rgb(*COBALT); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def _cup(ctx, x, y, wob=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(wob)
    D.rrect(ctx, -26, -42, 52, 46, 12); D.fill_stroke(ctx, CHINA, lw=5)
    ctx.move_to(26, -34); ctx.curve_to(52, -34, 52, -2, 26, -4); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(-20, -30); ctx.line_to(20, -30); ctx.set_source_rgb(*COBALT); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def _vase(ctx, x, y, wob=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(wob)
    ctx.move_to(-16, -78); ctx.line_to(16, -78); ctx.line_to(28, -58)
    ctx.curve_to(42, -22, 34, 4, 0, 8); ctx.curve_to(-34, 4, -42, -22, -28, -58); ctx.close_path()
    D.fill_stroke(ctx, CHINA, lw=5)
    for yy in (-50, -22):
        ctx.move_to(-30, yy); ctx.line_to(30, yy); ctx.set_source_rgba(*COBALT, 0.9); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def _shelf(ctx, y, items, t, wobble=0.0):
    D.rrect(ctx, 70, y, W - 140, 26, 8); D.fill_stroke(ctx, WOOD, lw=5)
    D.rrect(ctx, 70, y + 18, W - 140, 12, 6); D.fill_stroke(ctx, WOOD_D, lw=4)
    for kind, x in items:
        w = wobble * 0.16 * math.sin(t * 24 + x)
        dx = wobble * 7 * math.sin(t * 21 + x * 0.5)
        if kind == "plate":
            _plate(ctx, x + dx, y - 46, 44, w)
        elif kind == "cup":
            _cup(ctx, x + dx, y - 2, w)
        else:
            _vase(ctx, x + dx, y - 2, w)


def _shard(ctx, x, y, a, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s)
    ctx.move_to(0, -18); ctx.line_to(15, 9); ctx.line_to(-13, 13); ctx.close_path()
    D.fill_stroke(ctx, CHINA, lw=3)
    ctx.move_to(0, -16); ctx.line_to(0, 3); ctx.set_source_rgb(*COBALT); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def _steam(ctx, x, y, t):
    for i in range(3):
        ph = (t * 1.4 + i / 3.0) % 1.0
        r = 9 + 24 * ph
        ctx.arc(x + (16 + i * 8) * ph, y - 42 * ph, r, 0, 2 * math.pi)
        ctx.set_source_rgba(0.96, 0.96, 0.99, 0.5 * (1 - ph)); ctx.fill()


def _speed(ctx, t, n=5):
    for k in range(n):
        y = 360 + k * 150 + 40 * math.sin(t * 6 + k)
        ph = (t * 1.6 + k / n) % 1.0
        x = W * (1 - ph)
        ctx.move_to(x, y); ctx.line_to(x + 120, y)
        ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - ph)); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()


def _bull(ctx, x, y, s, t, charge=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.translate(10 * charge, 3 * math.sin(t * 3))
    # legs + hooves
    for i, lx in enumerate((-86, -44, 46, 90)):
        ph = math.sin(t * 7 + i) if charge else 0.0
        D.rrect(ctx, lx - 13, -72, 26, 72, 11); D.fill_stroke(ctx, HIDE_D, lw=5)
        D.rrect(ctx, lx - 15, -10 + 8 * ph * charge, 30, 16, 6); D.fill_stroke(ctx, INK, lw=4)
    # tail
    ctx.move_to(-146, -172); ctx.curve_to(-206, -150, -196, -74, -170, -42)
    ctx.set_source_rgb(*HIDE_D); ctx.set_line_width(11); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(-170, -38, 13, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    # body
    ctx.save(); ctx.translate(0, -150); ctx.scale(1.05, 0.80); ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, HIDE, lw=6)
    # head
    hx, hy = 156, -196
    ctx.save(); ctx.translate(hx, hy); ctx.scale(1.0, 0.94); ctx.arc(0, 0, 90, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, HIDE, lw=6)
    # ears
    for e in (-1, 1):
        ctx.save(); ctx.translate(hx + e * 70, hy - 44); ctx.rotate(e * 0.5); ctx.scale(30, 18)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, HIDE_D, lw=4)
    # horns
    for e in (-1, 1):
        ctx.move_to(hx + e * 54, hy - 62)
        ctx.curve_to(hx + e * 92, hy - 104, hx + e * 120, hy - 96, hx + e * 128, hy - 62)
        ctx.curve_to(hx + e * 118, hy - 82, hx + e * 96, hy - 84, hx + e * 70, hy - 66)
        ctx.close_path(); D.fill_stroke(ctx, HORN, lw=5)
    # angry brow + eyes
    for e in (-1, 1):
        ex, ey = hx + e * 30, hy - 16
        ctx.arc(ex, ey, 17, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=4)
        ctx.arc(ex + 4, ey + 3, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.move_to(hx + e * 10, hy - 42); ctx.line_to(hx + e * 50, hy - 28)
        ctx.set_source_rgb(*HIDE_D); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()
    # snout + nostrils + nose ring
    D.rrect(ctx, hx + 34, hy - 6, 78, 70, 30); D.fill_stroke(ctx, (0.87, 0.71, 0.69), lw=5)
    for nx in (hx + 60, hx + 90):
        ctx.arc(nx, hy + 20, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(hx + 75, hy + 48, 16, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.78, 0.25); ctx.set_line_width(7); ctx.stroke()
    if charge > 0.05:
        _steam(ctx, hx + 60, hy + 14, t)
        _steam(ctx, hx + 90, hy + 14, t + 0.4)
    ctx.restore()


# ---------- background per act ----------
def paint_back(ctx, t, act, P):
    C.backdrop(ctx, P, room=True)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        _shelf(ctx, 520, [("vase", 200), ("plate", 360), ("cup", 520), ("plate", 700), ("vase", 880)], t)
        _shelf(ctx, 820, [("cup", 240), ("plate", 420), ("vase", 600), ("cup", 780)], t)
        C.sign(ctx, t, "FINE CHINA", (0.17, 0.30, 0.68), y=360, w=440)
    elif act == "hook":
        wob = 1.0
        _shelf(ctx, 520, [("vase", 200), ("plate", 360), ("cup", 520), ("plate", 700), ("vase", 880)], t, wob)
        _shelf(ctx, 820, [("cup", 240), ("plate", 420), ("vase", 600), ("cup", 780)], t, wob)
        _speed(ctx, t)
        _bull(ctx, 250, GROUND_Y - 6, 0.82, t, charge=1.0)
        for k in range(9):
            ph = (t * 1.5 + k / 9.0) % 1.0
            ax = (k * 173 + 120) % W
            ay = 600 + ((k * 211) % 600) - 380 * ph
            _shard(ctx, ax, ay, t * 4 + k, 0.8 + 0.5 * math.sin(k))
    elif act == "explain":
        C.stars(ctx, t, beat, n=20, y1=1050)
        # a single fragile vase on a pedestal, wobbling under a CARE sign
        D.rrect(ctx, W / 2 - 46, 980, 92, 120, 10); D.fill_stroke(ctx, (0.82, 0.78, 0.70), lw=6)
        _vase(ctx, W / 2, 984, 0.12 * math.sin(t * 3))
        C.sign(ctx, t, "HANDLE WITH CARE", (0.90, 0.40, 0.42), y=430, w=680)
    else:
        _shelf(ctx, 560, [("plate", 240), ("vase", 420), ("cup", 600), ("plate", 780), ("cup", 920)], t)
        for k in range(10):
            a = t * 2 + k
            x = (k * 151 + 90) % W
            yy = 300 + (k * 97) % 600
            r = 5 + 4 * (0.6 + 0.5 * math.sin(a))
            ctx.arc(x, yy, r, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.98, 0.78, 0.6); ctx.fill()


# ---------- foreground characters ----------
def stage_duo(ctx, t, act, beat):
    if act == "gag":
        # Bruno proudly leads the bull in from the left; Kiki panics on the right.
        _bull(ctx, 205, GROUND_Y - 6, 0.80, t, charge=0.0)
        E.bruno(ctx, t, "excited", "present", (0.4, -0.2), dx=140)
        E.kiki(ctx, t, "panic", "both_up", (-0.5, -0.2), dx=20)
        C.burst(ctx, KIKI_X + 150, 880, 80, "OH NO!", 34)
    else:
        C.rest(ctx, t, act, beat)
