"""IZ promo sequel 'Bookworm' (IZ811, sequel of IZ-019 night owl) - gag: Kiki says she is a bookworm, so Bruno
zips into a green worm suit and wriggles out of a hole he munched through a giant open book, a page in his mouth,
while Kiki stares. Explain: someone who loves to read (an open book on a stack, hearts rising). Payoff: the library."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props3 as R
import iz_pack_props4 as F

PALETTE = {
    "gag":     dict(top=(0.98, 0.86, 0.62), bot=(1.00, 0.95, 0.82), floor=(0.66, 0.44, 0.30), glow=0.3),
    "hook":    dict(top=(0.46, 0.80, 0.52), bot=(0.78, 0.94, 0.70), floor=(0.30, 0.58, 0.32), glow=1.0),
    "explain": dict(top=(0.95, 0.92, 0.98), bot=(1.00, 0.99, 1.00), floor=(0.66, 0.60, 0.74), glow=0.4),
    "payoff":  dict(top=(0.98, 0.84, 0.60), bot=(1.00, 0.94, 0.80), floor=(0.62, 0.42, 0.28), glow=0.9),
}
GREEN, DGREEN = (0.50, 0.82, 0.36), (0.30, 0.60, 0.24)
PAGE = (0.99, 0.97, 0.90)
SPINES = ((0.86, 0.30, 0.34), (0.30, 0.56, 0.90), (0.98, 0.76, 0.26), (0.44, 0.74, 0.46), (0.66, 0.44, 0.86),
          (0.96, 0.52, 0.30), (0.26, 0.66, 0.70))
BDX = -60


def shelves(ctx, rows=(560, 820), x0=0, x1=W):
    """Wall bookshelf: boards with rows of coloured spines standing on them."""
    for r, y in enumerate(rows):
        x = x0 + 14
        k = r * 3
        while x < x1 - 40:
            w = 34 + (k * 17) % 26; h = 150 + (k * 37) % 60
            col = SPINES[k % len(SPINES)]
            lean = 0.12 if k % 9 == 4 else 0.0
            ctx.save(); ctx.translate(x + w / 2, y); ctx.rotate(lean)
            ctx.rectangle(-w / 2, -h, w, h); D.fill_stroke(ctx, col, lw=4)
            ctx.rectangle(-w / 2 + 6, -h + 22, w - 12, 8); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
            ctx.restore()
            x += w + 4 + (12 if k % 7 == 3 else 0); k += 1
        ctx.rectangle(x0, y, x1 - x0, 24); D.fill_stroke(ctx, (0.56, 0.36, 0.22), lw=5)


def page_lines(ctx, xs, y0, y1, n=6, a=0.35):
    for k in range(n):
        yy = y0 + (y1 - y0) * (k + 0.5) / n
        ctx.move_to(xs[0], yy); ctx.line_to(xs[1], yy)
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke()


def big_book_back(ctx, cx, t):
    """Giant open book lying on the floor (perspective): pages, cover edge and text lines."""
    yb, yf = GROUND_Y - 150, GROUND_Y + 40
    ctx.move_to(cx - 300, yb + 20); ctx.line_to(cx, yb); ctx.line_to(cx + 300, yb + 20)
    ctx.line_to(cx + 340, yf + 14); ctx.line_to(cx, yf); ctx.line_to(cx - 340, yf + 14); ctx.close_path()
    D.fill_stroke(ctx, (0.80, 0.26, 0.30), lw=6)                                  # cover peeking out
    ctx.move_to(cx - 290, yb + 10); ctx.curve_to(cx - 150, yb - 30, cx - 40, yb - 10, cx, yb + 6)
    ctx.line_to(cx, yf - 10); ctx.curve_to(cx - 60, yf - 30, cx - 200, yf - 20, cx - 322, yf)
    ctx.close_path(); D.fill_stroke(ctx, PAGE, lw=5)
    ctx.move_to(cx + 290, yb + 10); ctx.curve_to(cx + 150, yb - 30, cx + 40, yb - 10, cx, yb + 6)
    ctx.line_to(cx, yf - 10); ctx.curve_to(cx + 60, yf - 30, cx + 200, yf - 20, cx + 322, yf)
    ctx.close_path(); D.fill_stroke(ctx, PAGE, lw=5)
    page_lines(ctx, (cx - 260, cx - 40), yb + 20, yf - 30)
    page_lines(ctx, (cx + 40, cx + 260), yb + 20, yf - 30)


def hole(ctx, x, y, t):
    """The munched hole Bruno pokes out of (dark, with a ragged page rim)."""
    ctx.new_path()
    for i in range(24):
        a = 2 * math.pi * i / 24
        rr = 1.0 + 0.10 * math.sin(i * 2.7)
        ctx.line_to(x + 135 * rr * math.cos(a), y + 42 * rr * math.sin(a))
    ctx.close_path(); ctx.set_source_rgb(0.20, 0.14, 0.12); ctx.fill()


def front_page(ctx, cx, x, y):
    """Front half of the book drawn over Bruno, so he pokes out of the hole (y = hole centre)."""
    yf = GROUND_Y + 40
    ctx.move_to(cx - 330, y); ctx.line_to(x - 135, y)
    ctx.curve_to(x - 120, y + 50, x + 120, y + 50, x + 135, y)
    ctx.line_to(cx + 330, y); ctx.line_to(cx + 340, yf + 14); ctx.line_to(cx, yf); ctx.line_to(cx - 340, yf + 14)
    ctx.close_path(); D.fill_stroke(ctx, PAGE, lw=5)
    for k in range(3):                                                         # ragged bitten rim
        a0 = math.pi * (0.15 + 0.25 * k)
        ctx.move_to(x + 135 * math.cos(a0), y + 42 * math.sin(a0))
        ctx.line_to(x + 120 * math.cos(a0 + 0.12), y + 60 * math.sin(a0 + 0.12))
    ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(cx, y + 6); ctx.line_to(cx, yf); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(5); ctx.stroke()


def hood(ctx, t, dx, dy):
    hx, hy = C.bruno_at(t, 0, -250, dx=dx, dy=dy)
    ctx.arc(hx, hy, 150, 0, 2 * math.pi); D.fill_stroke(ctx, GREEN, lw=6)
    for k in (-1, 1):                                                          # little hood ridges
        ctx.arc(hx + k * 112, hy - 70, 26, 0, 2 * math.pi); D.fill_stroke(ctx, DGREEN, lw=5)


def worm_suit(ctx, t, dx, dy, s=1.06):
    cx, cy = C.bruno_at(t, 0, -86, dx=dx, dy=dy)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(1.0, 1.1); ctx.arc(0, 0, 72 * s, 0, 2 * math.pi); ctx.restore()
    ctx.save(); ctx.clip()
    ctx.rectangle(cx - 100, cy - 100, 200, 200); ctx.set_source_rgb(*GREEN); ctx.fill()
    for k in (-50, -16, 18, 52):                                                # worm rings
        ctx.move_to(cx - 90, cy + k); ctx.curve_to(cx - 30, cy + k + 12, cx + 30, cy + k + 12, cx + 90, cy + k)
    ctx.set_source_rgb(*DGREEN); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()
    ctx.save(); ctx.translate(cx, cy); ctx.scale(1.0, 1.1); ctx.arc(0, 0, 72 * s, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()


def munched_page(ctx, x, y, t, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.25 + 0.12 * math.sin(t * 9)); ctx.scale(s, s)
    ctx.move_to(-46, -34); ctx.line_to(40, -40); ctx.line_to(46, 30); ctx.line_to(20, 24); ctx.line_to(8, 38)
    ctx.line_to(-6, 22); ctx.line_to(-40, 36); ctx.close_path(); D.fill_stroke(ctx, PAGE, lw=4)
    for k in range(3):
        ctx.move_to(-30, -18 + 16 * k); ctx.line_to(28, -22 + 16 * k)
    ctx.set_source_rgba(*INK, 0.4); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def scraps(ctx, t, x, y):
    for i in range(6):
        ph = (t * 0.9 + i / 6) % 1.0
        px = x + (i - 2.5) * 40 + 90 * ph * (1 if i % 2 else -1)
        py = y - 160 * ph + 260 * ph * ph
        ctx.save(); ctx.translate(px, py); ctx.rotate(t * 3 + i)
        ctx.rectangle(-12, -9, 24, 18); ctx.set_source_rgba(*PAGE, 1 - ph); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, 0.6 * (1 - ph)); ctx.set_line_width(2); ctx.stroke(); ctx.restore()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=act != "hook")
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        shelves(ctx)
        ctx.move_to(930, 880); ctx.line_to(930, 1300); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        ctx.move_to(870, 880); ctx.line_to(990, 880); ctx.line_to(960, 800); ctx.line_to(900, 800); ctx.close_path()
        D.fill_stroke(ctx, (0.98, 0.84, 0.40), lw=5)                                # reading lamp
        big_book_back(ctx, 360, t)
    elif act == "hook":
        F.bounce_row(ctx, t, beat, lambda x, y, i: F.book(ctx, x, y + 30, 1.0, col=SPINES[i % len(SPINES)],
                                                          rot=0.15 * math.sin(t * 3 + i)), amp=150)
    elif act == "explain":
        C.sign(ctx, t, "LOVES TO READ", (0.36, 0.60, 0.30))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 820); ctx.scale(a, a)
            for k, col in enumerate(((0.30, 0.56, 0.90), (0.86, 0.30, 0.34), (0.98, 0.76, 0.26))):
                D.rrect(ctx, -170 + 8 * k, 70 - 44 * k + 60, 340 - 16 * k, 44, 8); D.fill_stroke(ctx, col, lw=5)
            for sg in (-1, 1):                                                      # open book on the stack
                ctx.move_to(0, 40); ctx.curve_to(sg * 60, 10, sg * 130, 10, sg * 180, 30)
                ctx.line_to(sg * 170, -110); ctx.curve_to(sg * 120, -130, sg * 50, -130, 0, -100); ctx.close_path()
                D.fill_stroke(ctx, PAGE, lw=6)
                page_lines(ctx, sorted((sg * 30, sg * 150)), -95, 10, n=5)
            flip = (t * 0.8) % 1.0                                                  # a page turning
            ctx.save(); ctx.scale(math.cos(math.pi * flip), 1.0)
            ctx.move_to(0, 40); ctx.line_to(160, 26); ctx.line_to(150, -106); ctx.line_to(0, -100); ctx.close_path()
            D.fill_stroke(ctx, (0.96, 0.94, 0.86), lw=5); ctx.restore()
            for i in range(4):
                ph = (t * 0.5 + i / 4) % 1.0
                C.heart(ctx, -120 + 80 * i, -130 - 150 * ph, 0.9, a=1 - ph)
            ctx.restore()
    else:
        shelves(ctx, rows=(600,))
        for i in range(3):
            ph = (t * 0.35 + i / 3) % 1.0
            C.heart(ctx, 150 + 380 * i, 900 - 220 * ph, 1.1, a=1 - ph)


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        dx = BDX + 16 * math.sin(t * 7)                                            # the wriggle
        dy = -90 + 8 * math.sin(t * 14)                                            # popping up out of the hole
        hx = E.BRUNO_X + BDX
        hood(ctx, t, dx, dy)
        hole(ctx, hx, GROUND_Y - 120, t)
        E.bruno(ctx, t, "excited", "both_up", (0.6, -0.2), dx=dx, dy=dy)
        worm_suit(ctx, t, dx, dy)
        front_page(ctx, 360, hx, GROUND_Y - 120)
        mx, my = C.bruno_at(t, 64, -168, dx=dx, dy=dy)
        munched_page(ctx, mx, my, t, s=0.72)
        scraps(ctx, t, hx, GROUND_Y - 200)
        E.kiki(ctx, t, "shock", "point", (-0.8, -0.3), dx=170, scale=0.86)
        R.burst(ctx, 640, 760, "MUNCH!", 40)
    else:
        C.rest(ctx, t, act, beat)
