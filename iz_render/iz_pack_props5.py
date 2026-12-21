"""Props for the April 2027 Idiom Zoo packs (IZ-127..IZ-156). Same flat style as props 1-4: thick ink outline,
flat fill, (x, y) = bottom centre unless the docstring says otherwise, s = scale."""
import math
import draw as D
from draw import INK, WHITE

TAPE = (1.0, 0.97, 0.80)
ORANGE = (0.98, 0.56, 0.22)


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


def _eye(ctx, x, y, r, look=(0.0, 0.0), white=True):
    if white:
        ctx.arc(x, y, r, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=max(3, r * 0.25))
        ctx.arc(x + look[0] * r * 0.4, y + look[1] * r * 0.4, r * 0.5, 0, 2 * math.pi)
    else:
        ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.set_source_rgb(*INK); ctx.fill()


def paper_fish(ctx, x, y, s=1.0, rot=0.0, col=(0.36, 0.70, 0.96), tape=True, a=1.0):
    """Paper fish cut-out, (x, y) = centre."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.push_group()
    ctx.move_to(-70, 0); ctx.curve_to(-40, -50, 40, -46, 62, 0); ctx.curve_to(40, 46, -40, 50, -70, 0); ctx.close_path()
    D.fill_stroke(ctx, col, lw=6)
    ctx.move_to(56, 0); ctx.line_to(104, -36); ctx.line_to(96, 0); ctx.line_to(104, 36); ctx.close_path(); D.fill_stroke(ctx, col, lw=6)
    for k in (-20, 4, 28):
        ctx.arc(k - 10, 0, 22, -0.9, 0.9); ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(4); ctx.stroke()
    _eye(ctx, -42, -8, 9, white=False)
    if tape:
        for tx, tr in ((-30, -0.5), (40, 0.45)):
            ctx.save(); ctx.translate(tx, -34); ctx.rotate(tr); ctx.rectangle(-26, -10, 52, 20)
            ctx.set_source_rgba(*TAPE, 0.85); ctx.fill(); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()


def fish(ctx, x, y, s=1.0, rot=0.0, col=(1.0, 0.60, 0.30), flip=1, t=0.0, mouth=0.0):
    """Cartoon fish, (x, y) = centre, faces left when flip=1."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s * flip, s)
    wag = 0.35 * math.sin(t * 9)
    ctx.save(); ctx.translate(50, 0); ctx.rotate(wag)
    ctx.move_to(0, 0); ctx.line_to(52, -38); ctx.curve_to(44, 0, 44, 0, 52, 38); ctx.close_path(); D.fill_stroke(ctx, col, lw=6)
    ctx.restore()
    _ell(ctx, 0, 0, 66, 40); D.fill_stroke(ctx, col, lw=6)
    ctx.move_to(-6, -36); ctx.curve_to(8, -66, 30, -60, 34, -32); D.fill_stroke(ctx, [c * 0.85 for c in col], lw=5)
    _eye(ctx, -32, -10, 13, (-0.5, 0))
    ctx.arc(-58, 10, 6 + 8 * mouth, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def seahorse(ctx, x, y, s=1.0, t=0.0, col=(1.0, 0.72, 0.30), pouch=0.0, flip=1, mood="happy"):
    """Upright seahorse, (x, y) = bottom of the tail curl; faces right when flip=1."""
    ctx.save(); ctx.translate(x, y + 6 * math.sin(t * 2.2)); ctx.scale(s * flip, s)
    ctx.arc(-8, -40, 34, -0.2, 1.5 * math.pi + 0.6); ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.stroke()
    ctx.arc(-8, -40, 34, -0.2, 1.5 * math.pi + 0.6); ctx.set_source_rgb(*col); ctx.set_line_width(14); ctx.stroke()
    ctx.move_to(-30, -150); ctx.curve_to(-56, -110, -40, -64, -10, -40); ctx.line_to(24, -46)
    ctx.curve_to(40 + 34 * pouch, -80, 40 + 30 * pouch, -130, 14, -160); ctx.close_path(); D.fill_stroke(ctx, col, lw=6)
    if pouch > 0.05:
        _ell(ctx, 24 + 14 * pouch, -96, 18 + 22 * pouch, 30 + 10 * pouch); D.fill_stroke(ctx, (1.0, 0.86, 0.56), lw=5)
    for k in range(4):
        ctx.move_to(-38, -140 + 24 * k); ctx.line_to(-54, -146 + 24 * k); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    _ell(ctx, -8, -186, 40, 36); D.fill_stroke(ctx, col, lw=6)
    ctx.rectangle(24, -196, 46, 20); D.fill_stroke(ctx, col, lw=5)
    ctx.move_to(-20, -222); ctx.line_to(-12, -246); ctx.line_to(2, -222); D.fill_stroke(ctx, col, lw=4)
    _eye(ctx, 4, -192, 11, (0.5, 0))
    ctx.move_to(-46, -120); ctx.curve_to(-80, -128, -80, -96, -48, -96); D.fill_stroke(ctx, (1.0, 0.86, 0.56), lw=4)
    ctx.restore()


def mule(ctx, x, y, s=1.0, t=0.0, yawn=0.0, col=(0.62, 0.60, 0.64), flip=1):
    """Grey mule sitting down stubbornly, (x, y) = ground under its rump; faces left when flip=1."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * flip, s)
    ctx.move_to(118, -100); ctx.curve_to(170, -90, 176, -40, 164, -10); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    _ell(ctx, 40, -110, 120, 90); D.fill_stroke(ctx, col, lw=7)
    for lx in (-40, -4):                                                    # front legs planted
        D.rrect(ctx, lx, -140, 30, 140, 12); D.fill_stroke(ctx, col, lw=6)
        D.rrect(ctx, lx - 4, -18, 38, 20, 6); D.fill_stroke(ctx, (0.30, 0.26, 0.26), lw=5)
    _ell(ctx, 120, -12, 56, 22); D.fill_stroke(ctx, col, lw=6)              # folded hind leg
    ctx.save(); ctx.translate(-60, -250); ctx.rotate(-0.25)
    for ex in (-30, 10):                                                    # long ears
        ctx.save(); ctx.translate(ex + 30, -60); ctx.rotate(0.25 * (1 if ex > 0 else -1) + 0.08 * math.sin(t * 2))
        _ell(ctx, 0, -50, 18, 58); D.fill_stroke(ctx, col, lw=6); _ell(ctx, 0, -50, 8, 40); ctx.set_source_rgb(0.92, 0.72, 0.74); ctx.fill()
        ctx.restore()
    _ell(ctx, 0, 0, 62, 80); D.fill_stroke(ctx, col, lw=7)
    _ell(ctx, -20, 70, 56, 40); D.fill_stroke(ctx, (0.84, 0.82, 0.82), lw=6)
    for nx in (-40, 0):
        ctx.arc(nx, 62, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    if yawn > 0.05:
        _ell(ctx, -20, 92, 30, 8 + 22 * yawn); D.fill_stroke(ctx, (0.50, 0.14, 0.18), lw=5)
    for ex in (-30, 24):                                                    # half-closed bored eyes
        ctx.arc(ex, -16, 13, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=4)
        ctx.arc(ex, -12, 7, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.rectangle(ex - 15, -32, 30, 14); ctx.set_source_rgb(*col); ctx.fill()
        ctx.move_to(ex - 15, -18); ctx.line_to(ex + 15, -18); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    ctx.restore()


def goat(ctx, x, y, s=1.0, t=0.0, col=(0.97, 0.95, 0.90), bell=(1.0, 0.80, 0.26), flip=1, mouth=0.0):
    """Little goat standing, (x, y) = ground centre; faces left when flip=1."""
    ctx.save(); ctx.translate(x, y + 3 * math.sin(t * 3)); ctx.scale(s * flip, s)
    for lx in (-50, -20, 34, 62):
        ctx.rectangle(lx - 9, -80, 18, 80); D.fill_stroke(ctx, col, lw=5)
        ctx.rectangle(lx - 10, -14, 20, 14); D.fill_stroke(ctx, (0.30, 0.26, 0.24), lw=4)
    _ell(ctx, 8, -110, 92, 52); D.fill_stroke(ctx, col, lw=6)
    ctx.move_to(96, -130); ctx.line_to(118, -150); ctx.line_to(102, -118); D.fill_stroke(ctx, col, lw=4)
    ctx.save(); ctx.translate(-82, -170)
    for hx in (-6, 16):
        ctx.move_to(hx, -40); ctx.curve_to(hx + 14, -80, hx + 40, -84, hx + 46, -62)
        ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke_preserve(); ctx.set_source_rgb(0.80, 0.72, 0.56); ctx.set_line_width(7); ctx.stroke()
    _ell(ctx, -40, -10, 34, 14); D.fill_stroke(ctx, col, lw=5)                  # ear
    _ell(ctx, 0, 0, 44, 48); D.fill_stroke(ctx, col, lw=6)
    ctx.move_to(-20, 40); ctx.line_to(-6, 84); ctx.line_to(8, 40); D.fill_stroke(ctx, col, lw=4)   # beard
    _eye(ctx, -14, -10, 9, (-0.5, 0))
    _ell(ctx, -30, 22 + 4 * mouth, 10, 4 + 10 * mouth); ctx.set_source_rgb(0.42, 0.12, 0.16); ctx.fill()
    ctx.restore()
    ctx.move_to(-62, -136); ctx.line_to(-40, -120); ctx.set_source_rgb(0.86, 0.26, 0.28); ctx.set_line_width(8); ctx.stroke()
    ctx.arc(-50, -112, 14, 0, math.pi); ctx.close_path(); D.fill_stroke(ctx, bell, lw=4)
    ctx.restore()


def turtle(ctx, x, y, s=1.0, t=0.0, shell=(0.40, 0.62, 0.36), head=1.0, flip=1):
    """Turtle in the water, (x, y) = waterline centre; head pokes out with head=1."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * flip, s)
    if head > 0.05:
        ctx.save(); ctx.translate(-120 * head, -24)
        _ell(ctx, 0, 0, 34, 26); D.fill_stroke(ctx, (0.66, 0.82, 0.46), lw=5)
        _eye(ctx, -10, -6, 7, (-0.5, 0)); ctx.arc(-24, 8, 8, 0.2, 2.6); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        ctx.restore()
    ctx.move_to(-110, 0); ctx.curve_to(-100, -120, 100, -120, 110, 0); ctx.close_path(); D.fill_stroke(ctx, shell, lw=7)
    for px, py in ((-46, -40), (0, -60), (46, -40)):
        ctx.save(); ctx.translate(px, py); ctx.scale(1, 0.8); ctx.arc(0, 0, 26, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def whale(ctx, x, y, s=1.0, t=0.0, spout=0.0, col=(0.36, 0.56, 0.90)):
    """Friendly whale, (x, y) = bottom centre; spout in [0, 1] = height of the blowhole fountain."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if spout > 0.02:
        h = 360 * spout
        for k in range(9):
            ph = (t * 1.6 + k / 9) % 1.0
            ang = -math.pi / 2 + (k - 4) * 0.16
            px = 40 + math.cos(ang) * h * 0.6 * ph * 1.6
            py = -230 + math.sin(ang) * h * ph * 1.2 + 240 * ph * ph
            ctx.arc(px, py, 14 * (1 - 0.5 * ph), 0, 2 * math.pi); ctx.set_source_rgba(0.70, 0.88, 1.0, 1 - 0.6 * ph); ctx.fill()
        ctx.move_to(30, -226); ctx.curve_to(10, -226 - h * 0.7, 70, -226 - h * 0.7, 50, -226)
        ctx.set_source_rgba(0.80, 0.94, 1.0, 0.9); ctx.set_line_width(22); ctx.stroke()
    ctx.save(); ctx.translate(250, -120); ctx.rotate(-0.5 + 0.15 * math.sin(t * 2.5))
    ctx.move_to(0, 0); ctx.curve_to(40, -40, 110, -90, 120, -60); ctx.curve_to(90, -30, 80, 0, 120, 40)
    ctx.curve_to(80, 50, 40, 30, 0, 0); D.fill_stroke(ctx, col, lw=7); ctx.restore()
    ctx.move_to(-270, -90); ctx.curve_to(-280, -230, 100, -260, 250, -130); ctx.curve_to(240, -40, 100, 0, -150, 0)
    ctx.curve_to(-240, 0, -266, -40, -270, -90); ctx.close_path(); D.fill_stroke(ctx, col, lw=8)
    ctx.move_to(-250, -60); ctx.curve_to(-120, -10, 60, -10, 200, -60); ctx.line_to(180, -30); ctx.curve_to(60, 0, -140, 0, -230, -30)
    ctx.close_path(); D.fill_stroke(ctx, (0.86, 0.92, 0.98), lw=5)
    for k in range(4):
        ctx.move_to(-200 + 80 * k, -40 + (4 if k in (0, 3) else 12)); ctx.line_to(-196 + 80 * k, -10); ctx.set_source_rgba(*INK, 0.4); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(-250, -100); ctx.curve_to(-220, -70, -180, -70, -160, -96); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    _eye(ctx, -150, -140, 16, (-0.3, 0.2))
    _ell(ctx, 40, -230, 16, 6); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def teddy(ctx, x, y, s=1.0, t=0.0, col=(0.72, 0.50, 0.30)):
    """Sitting teddy bear with button eyes that never blink, (x, y) = bottom centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sx in (-1, 1):
        _ell(ctx, sx * 60, -20, 40, 26); D.fill_stroke(ctx, col, lw=6)
        _ell(ctx, sx * 66, -20, 22, 15); ctx.set_source_rgb(0.92, 0.80, 0.62); ctx.fill()
    _ell(ctx, 0, -110, 86, 100); D.fill_stroke(ctx, col, lw=7)
    _ell(ctx, 0, -100, 50, 62); ctx.set_source_rgb(0.92, 0.80, 0.62); ctx.fill()
    for sx in (-1, 1):
        _ell(ctx, sx * 96, -120, 28, 54); D.fill_stroke(ctx, col, lw=6)
        ctx.arc(sx * 66, -300, 34, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=6)
        ctx.arc(sx * 66, -300, 16, 0, 2 * math.pi); ctx.set_source_rgb(0.92, 0.80, 0.62); ctx.fill()
    ctx.arc(0, -250, 84, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=7)
    _ell(ctx, 0, -222, 36, 28); D.fill_stroke(ctx, (0.92, 0.80, 0.62), lw=5)
    _ell(ctx, 0, -234, 12, 9); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(0, -226); ctx.line_to(0, -210); ctx.curve_to(-10, -202, -18, -206, -20, -212); ctx.move_to(0, -210)
    ctx.curve_to(10, -202, 18, -206, 20, -212); ctx.set_line_width(4); ctx.stroke()
    for sx in (-1, 1):                                                       # button eyes, stitched, always open
        ctx.arc(sx * 32, -270, 15, 0, 2 * math.pi); ctx.set_source_rgb(0.10, 0.10, 0.14); ctx.fill()
        ctx.arc(sx * 32 - 4, -275, 4, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        for dx, dy in ((-5, -5), (5, 5)):
            ctx.move_to(sx * 32 + dx, -270 + dy); ctx.line_to(sx * 32 - dx, -270 - dy); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(2); ctx.stroke()
    ctx.move_to(-40, -60); ctx.line_to(40, -60); ctx.set_source_rgba(*INK, 0.3); ctx.set_line_width(3); ctx.set_dash([8, 8]); ctx.stroke(); ctx.set_dash([])
    ctx.restore()


def fox(ctx, x, y, s=1.0, t=0.0, flip=1, tiptoe=True, pie=False):
    """Sly fox on tiptoe, (x, y) = ground centre; faces left when flip=1."""
    ctx.save(); ctx.translate(x, y - (8 * abs(math.sin(t * 5)) if tiptoe else 0)); ctx.scale(s * flip, s)
    sw = 0.2 * math.sin(t * 3)
    ctx.save(); ctx.translate(70, -110); ctx.rotate(-0.7 + sw)
    ctx.move_to(0, 0); ctx.curve_to(60, -70, 150, -60, 170, -10); ctx.curve_to(120, 10, 50, 30, 0, 20); ctx.close_path()
    D.fill_stroke(ctx, ORANGE, lw=6)
    ctx.move_to(140, -40); ctx.curve_to(160, -36, 172, -22, 170, -10); ctx.curve_to(156, -6, 140, -4, 126, 0); ctx.close_path(); D.fill_stroke(ctx, WHITE, lw=4)
    ctx.restore()
    for lx, ph in ((-30, 0.0), (30, 1.6)):
        k = math.sin(t * 5 + ph)
        ctx.move_to(lx, -80); ctx.line_to(lx + 10 * k, -6); ctx.set_source_rgb(*INK); ctx.set_line_width(18); ctx.set_line_cap(1); ctx.stroke()
        ctx.move_to(lx, -80); ctx.line_to(lx + 10 * k, -6); ctx.set_source_rgb(0.30, 0.20, 0.16); ctx.set_line_width(9); ctx.stroke()
    _ell(ctx, 0, -120, 70, 56); D.fill_stroke(ctx, ORANGE, lw=6)
    _ell(ctx, -16, -108, 34, 36); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.save(); ctx.translate(-40, -200)
    for ex in (-30, 26):
        ctx.move_to(ex - 18, -30); ctx.line_to(ex, -84); ctx.line_to(ex + 18, -26); ctx.close_path(); D.fill_stroke(ctx, ORANGE, lw=5)
    ctx.move_to(-60, -10); ctx.curve_to(-50, -60, 50, -60, 56, -10); ctx.line_to(-6, 50); ctx.close_path(); D.fill_stroke(ctx, ORANGE, lw=6)
    ctx.move_to(-56, 2); ctx.line_to(-6, 50); ctx.line_to(-20, 10); ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.arc(-8, 46, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    for ex in (-26, 14):                                                     # sly half-lidded eyes
        ctx.move_to(ex - 12, -18); ctx.curve_to(ex - 4, -10, ex + 4, -10, ex + 12, -18); ctx.set_line_width(5); ctx.stroke()
        ctx.arc(ex, -15, 4, 0, 2 * math.pi); ctx.fill()
    ctx.restore()
    if pie:
        ctx.save(); ctx.translate(-100, -150); pie_dish(ctx, 0, 0, 0.55); ctx.restore()
    ctx.restore()


def pie_dish(ctx, x, y, s=1.0, steam_t=None):
    """Pie in a dish, (x, y) = bottom centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-130, -40); ctx.line_to(130, -40); ctx.line_to(110, 0); ctx.line_to(-110, 0); ctx.close_path(); D.fill_stroke(ctx, (0.62, 0.78, 0.94), lw=6)
    ctx.move_to(-124, -40); ctx.curve_to(-110, -100, 110, -100, 124, -40); ctx.close_path(); D.fill_stroke(ctx, (0.94, 0.74, 0.42), lw=6)
    for k in range(-2, 3):
        ctx.move_to(-90 + 40 * (k + 2), -44); ctx.line_to(-70 + 40 * (k + 2), -84); ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(5); ctx.stroke()
    if steam_t is not None:
        for k in range(3):
            ph = (steam_t * 0.6 + k / 3) % 1.0
            ctx.move_to(-40 + 40 * k, -100 - 140 * ph); ctx.curve_to(-60 + 40 * k, -130 - 140 * ph, -20 + 40 * k, -150 - 140 * ph, -40 + 40 * k, -180 - 140 * ph)
            ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - ph)); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def die(ctx, x, y, s=1.0, rot=0.0, n=5, col=(1.0, 1.0, 1.0)):
    """Die, (x, y) = centre."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    D.rrect(ctx, -60, -60, 120, 120, 22); D.fill_stroke(ctx, col, lw=7)
    pts = {1: [(0, 0)], 2: [(-28, -28), (28, 28)], 3: [(-28, -28), (0, 0), (28, 28)], 4: [(-28, -28), (28, -28), (-28, 28), (28, 28)],
           5: [(-28, -28), (28, -28), (0, 0), (-28, 28), (28, 28)], 6: [(-28, -30), (28, -30), (-28, 0), (28, 0), (-28, 30), (28, 30)]}[n]
    for px, py in pts:
        ctx.arc(px, py, 11, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def scissors(ctx, x, y, s=1.0, rot=0.0, open_k=0.5, col=(0.92, 0.28, 0.30)):
    """Big craft scissors, (x, y) = pivot."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for sg in (-1, 1):
        ctx.save(); ctx.rotate(sg * 0.32 * open_k)
        ctx.move_to(0, -10 * sg); ctx.line_to(220, -4 * sg); ctx.line_to(0, 14 * sg); ctx.close_path(); D.fill_stroke(ctx, (0.84, 0.86, 0.90), lw=5)
        ctx.save(); ctx.translate(-70, 24 * sg); ctx.scale(1.3, 1.0); ctx.arc(0, 0, 32, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.stroke_preserve(); ctx.set_source_rgb(*col); ctx.set_line_width(14); ctx.stroke()
        ctx.restore()
    ctx.arc(0, 0, 9, 0, 2 * math.pi); D.fill_stroke(ctx, (0.6, 0.6, 0.64), lw=3)
    ctx.restore()


def viking_helmet(ctx, x, y, s=1.0):
    """(x, y) = bottom centre of the rim."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sg in (-1, 1):
        ctx.move_to(sg * 70, -50); ctx.curve_to(sg * 140, -60, sg * 150, -130, sg * 120, -170); ctx.curve_to(sg * 120, -120, sg * 100, -90, sg * 66, -86)
        ctx.close_path(); D.fill_stroke(ctx, (0.98, 0.94, 0.84), lw=6)
    ctx.move_to(-96, 0); ctx.curve_to(-96, -150, 96, -150, 96, 0); ctx.close_path(); D.fill_stroke(ctx, (0.70, 0.72, 0.78), lw=7)
    ctx.rectangle(-100, -16, 200, 24); D.fill_stroke(ctx, (0.80, 0.58, 0.30), lw=5)
    ctx.rectangle(-12, -110, 24, 100); D.fill_stroke(ctx, (0.80, 0.58, 0.30), lw=4)
    ctx.restore()


def safari_hat(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 130, 26); D.fill_stroke(ctx, (0.90, 0.82, 0.62), lw=6)
    ctx.move_to(-84, -4); ctx.curve_to(-84, -120, 84, -120, 84, -4); ctx.close_path(); D.fill_stroke(ctx, (0.90, 0.82, 0.62), lw=6)
    ctx.rectangle(-84, -30, 168, 18); D.fill_stroke(ctx, (0.56, 0.42, 0.26), lw=4)
    ctx.restore()


def detective_hat(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-110, 0); ctx.curve_to(-90, -130, 90, -130, 110, 0); ctx.curve_to(40, 18, -40, 18, -110, 0); ctx.close_path()
    D.fill_stroke(ctx, (0.66, 0.54, 0.36), lw=6)
    for k in range(-3, 4):
        ctx.move_to(k * 26, -6); ctx.line_to(k * 20, -96); ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(-110, 0); ctx.curve_to(-140, 10, -150, 30, -136, 40); ctx.curve_to(-110, 30, -96, 20, -90, 6); D.fill_stroke(ctx, (0.66, 0.54, 0.36), lw=5)
    ctx.move_to(-30, -100); ctx.curve_to(-10, -130, 30, -130, 30, -104); D.fill_stroke(ctx, (0.66, 0.54, 0.36), lw=4)
    ctx.restore()


def magnifier(ctx, x, y, s=1.0, rot=0.0):
    """(x, y) = lens centre."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(56, 56); ctx.line_to(140, 140); ctx.set_source_rgb(*INK); ctx.set_line_width(30); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(56, 56); ctx.line_to(140, 140); ctx.set_source_rgb(0.50, 0.30, 0.18); ctx.set_line_width(18); ctx.stroke()
    ctx.arc(0, 0, 76, 0, 2 * math.pi); ctx.set_source_rgba(0.80, 0.92, 1.0, 0.45); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(20); ctx.stroke_preserve(); ctx.set_source_rgb(0.86, 0.70, 0.30); ctx.set_line_width(10); ctx.stroke()
    ctx.arc(-24, -24, 22, math.pi, 1.5 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def toothbrush(ctx, x, y, s=1.0, rot=0.0, col=(0.30, 0.70, 0.92), paste=True):
    """(x, y) = bristle centre."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    D.rrect(ctx, -30, -12, 260, 24, 12); D.fill_stroke(ctx, col, lw=5)
    ctx.rectangle(-40, -50, 70, 38); D.fill_stroke(ctx, WHITE, lw=5)
    for k in range(5):
        ctx.move_to(-32 + 14 * k, -48); ctx.line_to(-32 + 14 * k, -14); ctx.set_source_rgba(*INK, 0.3); ctx.set_line_width(3); ctx.stroke()
    if paste:
        ctx.move_to(-40, -54); ctx.curve_to(-20, -80, 10, -64, 30, -80); ctx.curve_to(30, -60, 0, -50, -40, -54)
        D.fill_stroke(ctx, (0.62, 0.92, 0.86), lw=4)
    ctx.restore()


def mouse_ears(ctx, x, y, s=1.0):
    """Mouse-ear headband, (x, y) = top of the head."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 40, 90, 1.15 * math.pi, 1.85 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
    for sg in (-1, 1):
        ctx.arc(sg * 80, -40, 52, 0, 2 * math.pi); D.fill_stroke(ctx, (0.62, 0.62, 0.68), lw=6)
        ctx.arc(sg * 80, -40, 30, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.70, 0.76); ctx.fill()
    ctx.restore()


def skateboard(ctx, x, y, s=1.0, rot=0.0, col=(0.92, 0.28, 0.30)):
    """(x, y) = ground under the middle."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    D.rrect(ctx, -110, -46, 220, 22, 11); D.fill_stroke(ctx, col, lw=5)
    for wx in (-70, 70):
        ctx.arc(wx, -14, 13, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.86, 0.30), lw=4)
    ctx.restore()


def clipboard(ctx, x, y, s=1.0, rot=0.0, ticks=3, wet=0.0):
    """(x, y) = centre; wet in [0, 1] runs the ink."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    D.rrect(ctx, -80, -110, 160, 220, 12); D.fill_stroke(ctx, (0.62, 0.44, 0.28), lw=6)
    ctx.rectangle(-64, -86, 128, 180); D.fill_stroke(ctx, (1.0 - 0.1 * wet, 1.0 - 0.06 * wet, 0.98), lw=4)
    D.rrect(ctx, -30, -122, 60, 30, 8); D.fill_stroke(ctx, (0.80, 0.80, 0.84), lw=4)
    for k in range(4):
        yy = -60 + 40 * k
        ctx.rectangle(-50, yy - 10, 20, 20); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        ctx.move_to(-20, yy); ctx.line_to(48, yy); ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(4); ctx.stroke()
        if k < ticks:
            ctx.move_to(-48, yy); ctx.line_to(-41, yy + 8); ctx.line_to(-28, yy - 12); ctx.set_source_rgb(0.20, 0.64, 0.30); ctx.set_line_width(5); ctx.stroke()
        if wet > 0.05:
            ctx.move_to(-10 + 18 * k, yy + 4); ctx.line_to(-10 + 18 * k, yy + 4 + 50 * wet); ctx.set_source_rgba(0.30, 0.40, 0.80, 0.5); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def small_bird(ctx, x, y, s=1.0, col=(0.98, 0.70, 0.30), t=0.0, mouth=0.0, flip=1, look=(0.0, 0.0)):
    """Round little bird sitting, (x, y) = feet."""
    ctx.save(); ctx.translate(x, y - 4 * abs(math.sin(t * 4))); ctx.scale(s * flip, s)
    for fx in (-12, 12):
        ctx.move_to(fx, -14); ctx.line_to(fx, 0); ctx.set_source_rgb(0.92, 0.56, 0.20); ctx.set_line_width(5); ctx.stroke()
    _ell(ctx, 0, -64, 50, 54); D.fill_stroke(ctx, col, lw=6)
    _ell(ctx, 12, -52, 26, 30); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
    ctx.move_to(30, -70); ctx.curve_to(60, -60, 60, -40, 26, -40); D.fill_stroke(ctx, [c * 0.82 for c in col], lw=4)
    ctx.move_to(-48, -66); ctx.line_to(-70 - 10 * mouth, -58 - 8 * mouth); ctx.line_to(-48, -54); ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.78, 0.22), lw=4)
    _eye(ctx, -22, -82, 9, look)
    ctx.restore()


def banana_peel(ctx, x, y, s=1.0, rot=0.0):
    """Peeled banana skin, three floppy flaps, (x, y) = centre of the stub."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for k, ang in enumerate((-0.9, 0.0, 0.9)):
        ctx.save(); ctx.rotate(ang)
        ctx.move_to(-16, 0); ctx.curve_to(-30, 50, -14, 92, 0, 110); ctx.curve_to(14, 92, 30, 50, 16, 0); ctx.close_path()
        D.fill_stroke(ctx, (1.0, 0.86, 0.26), lw=5); ctx.restore()
    D.rrect(ctx, -14, -30, 28, 34, 8); D.fill_stroke(ctx, (0.62, 0.50, 0.24), lw=4)
    ctx.restore()


def chest(ctx, x, y, s=1.0, glow=0.0, open_k=0.0):
    """Treasure chest, (x, y) = bottom centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if glow > 0.02:
        for r, a in ((220, 0.10), (160, 0.16), (110, 0.24)):
            ctx.arc(0, -80, r * (0.9 + 0.1 * glow), 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.92, 0.40, a * glow); ctx.fill()
    ctx.rectangle(-110, -100, 220, 100); D.fill_stroke(ctx, (0.62, 0.38, 0.20), lw=7)
    ctx.save(); ctx.translate(0, -100); ctx.rotate(-0.8 * open_k)
    ctx.move_to(-110, 0); ctx.curve_to(-110, -70, 110, -70, 110, 0); ctx.close_path(); D.fill_stroke(ctx, (0.70, 0.44, 0.24), lw=7)
    ctx.restore()
    for bx in (-80, 80):
        ctx.rectangle(bx - 10, -150, 20, 150); D.fill_stroke(ctx, (0.98, 0.80, 0.30), lw=4)
    D.rrect(ctx, -18, -116, 36, 40, 6); D.fill_stroke(ctx, (0.98, 0.80, 0.30), lw=4)
    ctx.restore()


def hatchet(ctx, x, y, s=1.0, rot=0.0):
    """Little wooden toy hatchet, (x, y) = handle end."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    D.rrect(ctx, -9, -180, 18, 180, 8); D.fill_stroke(ctx, (0.80, 0.58, 0.32), lw=5)
    ctx.move_to(-6, -176); ctx.line_to(-70, -196); ctx.curve_to(-84, -170, -84, -140, -70, -116); ctx.line_to(-6, -132); ctx.close_path()
    D.fill_stroke(ctx, (0.84, 0.86, 0.90), lw=5)
    ctx.restore()


def lily_pad(ctx, x, y, s=1.0, col=(0.36, 0.72, 0.40)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s * 0.42)
    ctx.move_to(0, 0); ctx.arc(0, 0, 90, -1.2, 1.5 * math.pi + 0.4); ctx.close_path(); D.fill_stroke(ctx, col, lw=6)
    ctx.restore()


def turntable(ctx, x, y, s=1.0, t=0.0, crack=True, spin=1.0):
    """Record player on a stand, (x, y) = bottom centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-170, -150, 340, 150); D.fill_stroke(ctx, (0.62, 0.40, 0.26), lw=7)
    D.rrect(ctx, -190, -210, 380, 64, 14); D.fill_stroke(ctx, (0.30, 0.28, 0.34), lw=7)
    ctx.save(); ctx.translate(-30, -186); ctx.scale(1, 0.30)
    ctx.arc(0, 0, 130, 0, 2 * math.pi); ctx.set_source_rgb(0.10, 0.10, 0.12); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for r in (100, 76):
        ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(0, 0, 36, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.36, 0.46); ctx.fill()
    a = t * 4 * spin
    if crack:
        ctx.move_to(50 * math.cos(a), 50 * math.sin(a)); ctx.line_to(90 * math.cos(a + 0.2), 90 * math.sin(a + 0.2))
        ctx.line_to(128 * math.cos(a + 0.05), 128 * math.sin(a + 0.05)); ctx.set_source_rgb(0.98, 0.98, 0.98); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    ctx.move_to(150, -230); ctx.line_to(150, -200); ctx.line_to(60, -180); ctx.set_source_rgb(0.84, 0.84, 0.88); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def placard(ctx, x, y, w, h, txt, col=(1.0, 1.0, 1.0), size=44, rot=0.0, stick=True):
    """Hand-held sign on a stick, (x, y) = bottom of the stick."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    if stick:
        ctx.rectangle(-8, -h - 120, 16, h + 120); D.fill_stroke(ctx, (0.74, 0.54, 0.30), lw=5)
    D.rrect(ctx, -w / 2, -h - 260 + 140 - 0, w, h, 14); D.fill_stroke(ctx, col, lw=6)
    D.text(ctx, txt, 0, -h / 2 - 120 + 12, size, color=INK, sw=0)
    ctx.restore()


def waves_ribbon(ctx, x0, x1, y, amp, t, kind="sine", col=(0.98, 0.45, 0.55), a=1.0, lw=12):
    """Sound-wave ribbon: kind sine (smooth) or zig (spiky)."""
    ctx.move_to(x0, y)
    n = 60
    for i in range(1, n + 1):
        u = i / n; xx = x0 + (x1 - x0) * u
        ph = u * 6 * math.pi - t * 6
        v = math.sin(ph) if kind == "sine" else (2 * abs((ph / math.pi) % 2 - 1) - 1)
        ctx.line_to(xx, y + amp * v * math.sin(u * math.pi))
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(lw + 8); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke_preserve()
    ctx.set_source_rgba(*col, a); ctx.set_line_width(lw); ctx.stroke()


def worm(ctx, x, y, s=1.0, t=0.0, col=(0.98, 0.58, 0.64)):
    """Little wiggly worm standing up, (x, y) = bottom."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0)
    for k in range(1, 7):
        ctx.line_to(12 * math.sin(t * 6 + k * 0.9), -18 * k)
    ctx.set_source_rgb(*INK); ctx.set_line_width(34); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke_preserve()
    ctx.set_source_rgb(*col); ctx.set_line_width(22); ctx.stroke()
    hx = 12 * math.sin(t * 6 + 6 * 0.9)
    _eye(ctx, hx - 6, -112, 5, white=False); _eye(ctx, hx + 6, -112, 5, white=False)
    ctx.restore()


def float_ring(ctx, x, y, s=1.0, col=(1.0, 0.86, 0.26)):
    """Duck float ring around the waist, (x, y) = centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s * 0.45)
    ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.arc_negative(0, 0, 80, 2 * math.pi, 0); D.fill_stroke(ctx, col, lw=8)
    ctx.restore()
    ctx.save(); ctx.translate(x - 150 * s, y - 40 * s); ctx.scale(s, s)
    ctx.arc(0, 0, 44, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=6)
    ctx.move_to(-40, -6); ctx.line_to(-80, 4); ctx.line_to(-40, 14); ctx.close_path(); D.fill_stroke(ctx, (0.98, 0.56, 0.20), lw=5)
    _eye(ctx, -14, -12, 7, white=False)
    ctx.restore()


def snail_shell(ctx, x, y, s=1.0, col=(0.86, 0.58, 0.40)):
    """Big spiral snail shell, (x, y) = centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 120, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=8)
    ctx.move_to(0, 0)
    for i in range(1, 80):
        a = i * 0.16; r = 3.2 * a * a ** 0.5 + 6 * a
        if r > 110:
            break
        ctx.line_to(r * math.cos(a), r * math.sin(a))
    ctx.set_source_rgba(*INK, 0.8); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def soccer_ball(ctx, x, y, r, spin=0.0):
    """(x, y) = centre."""
    ctx.arc(x, y, r, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=6)
    ctx.save(); ctx.translate(x, y); ctx.rotate(spin)
    ctx.new_path()
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        ctx.line_to(0.38 * r * math.cos(a), 0.38 * r * math.sin(a))
    ctx.close_path(); ctx.set_source_rgb(*INK); ctx.fill()
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        ctx.move_to(0.38 * r * math.cos(a), 0.38 * r * math.sin(a)); ctx.line_to(0.92 * r * math.cos(a), 0.92 * r * math.sin(a))
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
