"""Shared props for the Idiom Zoo January packs (IZ-055 to IZ-067). Plain cairo shapes, no emoji
(Fredoka has no emoji glyphs), so every prop renders identically on any box."""
import math
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

WOOD = (0.78, 0.56, 0.36)
COPPER = (0.86, 0.52, 0.28)
GERM = (0.46, 0.80, 0.36)
MONKEY = (0.56, 0.36, 0.22)
MFACE = (0.94, 0.78, 0.60)
POOP = (0.50, 0.34, 0.20)
GREEN_OK = (0.30, 0.66, 0.40)
RED_NO = (0.86, 0.22, 0.24)


def tick(ctx, x, y, s=1.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 40, 0, 2 * math.pi); ctx.set_source_rgba(*GREEN_OK, a); ctx.fill()
    ctx.move_to(-18, 2); ctx.line_to(-4, 16); ctx.line_to(20, -14)
    ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke()
    ctx.restore()


def cross(ctx, x, y, s=1.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 40, 0, 2 * math.pi); ctx.set_source_rgba(*RED_NO, a); ctx.fill()
    ctx.move_to(-15, -15); ctx.line_to(15, 15); ctx.move_to(15, -15); ctx.line_to(-15, 15)
    ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def arrow(ctx, x0, y0, x1, y1, col=INK, lw=10, head=28, a=1.0):
    ang = math.atan2(y1 - y0, x1 - x0)
    ctx.move_to(x0, y0); ctx.line_to(x1 - head * 0.6 * math.cos(ang), y1 - head * 0.6 * math.sin(ang))
    ctx.set_source_rgba(*col, a); ctx.set_line_width(lw); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(x1, y1)
    ctx.line_to(x1 - head * math.cos(ang - 0.45), y1 - head * math.sin(ang - 0.45))
    ctx.line_to(x1 - head * math.cos(ang + 0.45), y1 - head * math.sin(ang + 0.45))
    ctx.close_path(); ctx.fill()


def note(ctx, x, y, s=1.0, col=INK, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.translate(0, 0); ctx.rotate(-0.4); ctx.scale(22, 16); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*col, a); ctx.fill()
    ctx.move_to(19, -6); ctx.line_to(19, -80); ctx.line_to(44, -62)
    ctx.set_source_rgba(*col, a); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke()
    ctx.restore()


def broom(ctx, x, y, ang=0.3, s=1.0):
    """Broom held at (x, y) (top of the handle), leaning by ang."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(-8, 0, 16, 300); D.fill_stroke(ctx, WOOD, lw=5)
    ctx.move_to(-20, 290); ctx.line_to(20, 290); ctx.line_to(70, 400); ctx.line_to(-70, 400); ctx.close_path()
    D.fill_stroke(ctx, (0.96, 0.80, 0.36), lw=5)
    for k in range(-3, 4):
        ctx.move_to(k * 9, 300); ctx.line_to(k * 19, 396)
    ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def rug(ctx, cx, y, w, lump, col=(0.80, 0.30, 0.36), stripe=(0.98, 0.82, 0.44)):
    """Rug lying on the floor (top edge at y) with a hump of height `lump` in the middle."""
    hw = w / 2
    ctx.move_to(cx - hw, y + 70); ctx.line_to(cx - hw + 60, y)
    ctx.line_to(cx - 170, y)
    ctx.curve_to(cx - 120, y - lump, cx + 120, y - lump, cx + 170, y)
    ctx.line_to(cx + hw - 60, y); ctx.line_to(cx + hw, y + 70); ctx.close_path()
    D.fill_stroke(ctx, col, lw=6)
    for k in (0.3, 0.55):
        ctx.move_to(cx - hw + 60 * (1 - k) + 10, y + 70 * k)
        ctx.line_to(cx - 170 + 10, y + 70 * k * 0.2)
        ctx.curve_to(cx - 120, y - lump * (1 - k * 0.5) + 10, cx + 120, y - lump * (1 - k * 0.5) + 10, cx + 160, y + 70 * k * 0.2)
        ctx.line_to(cx + hw - 60 * (1 - k) - 10, y + 70 * k)
    ctx.set_source_rgba(*stripe, 0.9); ctx.set_line_width(10); ctx.stroke()
    for i in range(14):   # fringe
        fx = cx - hw + 20 + i * (w - 40) / 13
        ctx.move_to(fx, y + 70); ctx.line_to(fx, y + 94)
    ctx.set_source_rgb(*stripe); ctx.set_line_width(5); ctx.stroke()


def dust(ctx, t, x, y, s=1.0, a=0.8):
    for k in range(4):
        ph = (t * 1.2 + k * 0.25) % 1.0
        ctx.arc(x + 60 * s * math.cos(k * 1.7) * ph, y - 50 * s * ph, (14 + 22 * ph) * s, 0, 2 * math.pi)
        ctx.set_source_rgba(0.62, 0.58, 0.54, a * (1 - ph)); ctx.fill()


def germ(ctx, x, y, s=1.0, t=0.0, col=GERM, a=1.0, wave=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path()
    for i in range(24):
        ang = i * 2 * math.pi / 24
        r = 44 + (9 if i % 2 else 0) + 2 * math.sin(t * 6 + i)
        ctx.line_to(r * math.cos(ang), r * math.sin(ang))
    ctx.close_path(); ctx.set_source_rgba(*col, a); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke()
    for ex in (-14, 14):
        ctx.arc(ex, -8, 9, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
        ctx.arc(ex + 2, -7, 4.5, 0, 2 * math.pi); ctx.set_source_rgba(*INK, a); ctx.fill()
    ctx.arc(0, 8, 14, 0.15 * math.pi, 0.85 * math.pi); ctx.set_source_rgba(*INK, a); ctx.set_line_width(4); ctx.stroke()
    if wave:   # little waving arm
        w = 0.5 * math.sin(t * 9)
        ctx.move_to(44, -10); ctx.line_to(44 + 34 * math.cos(-1.0 + w), -10 + 34 * math.sin(-1.0 + w))
        ctx.set_source_rgba(*INK, a); ctx.set_line_width(6); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def bubble(ctx, x, y, r, a=0.8):
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(0.86, 0.94, 1.0, 0.45 * a); ctx.fill_preserve()
    ctx.set_source_rgba(0.40, 0.60, 0.86, a); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(x - r * 0.35, y - r * 0.35, r * 0.22, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()


def sink(ctx, cx, y):
    D.rrect(ctx, cx - 230, y, 460, 70, 20); D.fill_stroke(ctx, (0.96, 0.97, 1.0), lw=6)
    ctx.move_to(cx - 190, y + 70); ctx.curve_to(cx - 170, y + 200, cx + 170, y + 200, cx + 190, y + 70)
    ctx.close_path(); D.fill_stroke(ctx, (0.90, 0.93, 0.98), lw=6)
    ctx.rectangle(cx - 30, y + 150, 60, 280); D.fill_stroke(ctx, (0.90, 0.93, 0.98), lw=6)
    ctx.move_to(cx + 150, y); ctx.line_to(cx + 150, y - 110); ctx.line_to(cx + 60, y - 110)
    ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke_preserve()
    ctx.set_source_rgb(0.76, 0.80, 0.86); ctx.set_line_width(14); ctx.stroke()


def clock20(ctx, x, y, r, frac, a=1.0):
    """A stopwatch face filling up to frac of a turn, labelled 20 s."""
    C.disc(ctx, x, y, r, WHITE, lw=7)
    if frac > 0.001:
        ctx.move_to(x, y); ctx.arc(x, y, r - 12, -math.pi / 2, -math.pi / 2 + 2 * math.pi * min(frac, 1.0)); ctx.close_path()
        ctx.set_source_rgba(0.40, 0.72, 0.96, a); ctx.fill()
    D.rrect(ctx, x - 16, y - r - 30, 32, 26, 6); D.fill_stroke(ctx, (0.76, 0.80, 0.86), lw=5)
    D.text(ctx, "20 s", x, y + r * 0.2, r * 0.48, INK, WHITE, sw=0)


def vase(ctx, x, y, s=1.0, broken=False, col=(0.40, 0.62, 0.92)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if broken:
        for dx, dy, rot in ((-60, 0, -0.5), (10, 6, 0.3), (70, -4, 1.0)):
            ctx.save(); ctx.translate(dx, dy); ctx.rotate(rot)
            ctx.move_to(-30, 0); ctx.line_to(0, -40); ctx.line_to(34, -10); ctx.line_to(20, 10); ctx.close_path()
            D.fill_stroke(ctx, col, lw=5); ctx.restore()
    else:
        ctx.move_to(-26, -170); ctx.line_to(26, -170); ctx.curve_to(26, -120, 80, -100, 70, -40)
        ctx.curve_to(60, 0, -60, 0, -70, -40); ctx.curve_to(-80, -100, -26, -120, -26, -170); ctx.close_path()
        D.fill_stroke(ctx, col, lw=6)
    ctx.restore()


def drum(ctx, x, y, s=1.0, t=0.0, hit=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-90, -120, 180, 120); D.fill_stroke(ctx, (0.88, 0.26, 0.30), lw=6)
    for k in range(4):
        ctx.move_to(-90 + 60 * k, -120); ctx.line_to(-60 + 60 * k, 0)
    ctx.set_source_rgb(0.98, 0.84, 0.40); ctx.set_line_width(6); ctx.stroke()
    ctx.save(); ctx.translate(0, -120); ctx.scale(90, 22); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, (0.98, 0.96, 0.90), lw=6)
    for sx in (-1, 1):
        ctx.move_to(sx * 40, -128 - 10 * hit); ctx.line_to(sx * 110, -230 + 40 * hit)
        ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def tuba(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-30, 0); ctx.curve_to(-90, -60, -60, -200, 0, -220); ctx.curve_to(60, -230, 80, -140, 40, -110)
    ctx.set_source_rgb(*INK); ctx.set_line_width(48); ctx.set_line_cap(1); ctx.stroke_preserve()
    ctx.set_source_rgb(0.98, 0.78, 0.30); ctx.set_line_width(36); ctx.stroke()
    ctx.move_to(0, -240); ctx.line_to(-80, -330); ctx.line_to(80, -330); ctx.close_path(); D.fill_stroke(ctx, (0.98, 0.78, 0.30), lw=6)
    ctx.save(); ctx.translate(0, -330); ctx.scale(80, 18); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, (0.80, 0.56, 0.16), lw=5)
    ctx.restore()


def tree(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-34, -260, 68, 260); D.fill_stroke(ctx, (0.60, 0.42, 0.28), lw=6)
    for dx, dy, r in ((-90, -300, 100), (80, -310, 104), (0, -400, 124), (0, -250, 90)):
        ctx.arc(dx, dy, r, 0, 2 * math.pi); D.fill_stroke(ctx, (0.40, 0.72, 0.38), lw=6)
    ctx.restore()


def goose(ctx, x, y, s=1.0, flip=1, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(flip * s, s)
    ctx.save(); ctx.scale(80, 46); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, WHITE, lw=6)
    ctx.move_to(50, -20); ctx.curve_to(80, -60, 60, -110, 90, -130)
    ctx.set_source_rgb(*INK); ctx.set_line_width(30); ctx.set_line_cap(1); ctx.stroke_preserve()
    ctx.set_source_rgb(*WHITE); ctx.set_line_width(20); ctx.stroke()
    C.disc(ctx, 96, -136, 22, WHITE, lw=5)
    ctx.move_to(112, -144); ctx.line_to(150, -132); ctx.line_to(112, -124); ctx.close_path(); D.fill_stroke(ctx, (0.98, 0.60, 0.20), lw=4)
    ctx.arc(100, -142, 4, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    fl = 0.6 * math.sin(t * 14)
    ctx.save(); ctx.translate(-10, -20); ctx.rotate(-0.4 + fl)
    ctx.move_to(0, 0); ctx.curve_to(-40, -60, -100, -70, -110, -30); ctx.curve_to(-70, -20, -40, 0, 0, 0)
    D.fill_stroke(ctx, (0.92, 0.92, 0.94), lw=5); ctx.restore()
    for lx in (-20, 20):
        ctx.move_to(lx, 40); ctx.line_to(lx + 8 * math.sin(t * 14 + lx), 80)
    ctx.set_source_rgb(0.98, 0.60, 0.20); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def swirl(ctx, x, y, r, t, col=(0.56, 0.40, 0.86), a=0.9):
    ctx.new_path()
    for i in range(60):
        th = i * 0.25 + t * 6
        rr = r * i / 60
        ctx.line_to(x + rr * math.cos(th), y + rr * math.sin(th))
    ctx.set_source_rgba(*col, a); ctx.set_line_width(6); ctx.set_line_cap(1); ctx.stroke()


def flame(ctx, x, y, s=1.0, t=0.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s * (1 + 0.08 * math.sin(t * 13)))
    for col, k in (((0.96, 0.36, 0.20), 1.0), ((0.99, 0.72, 0.22), 0.66), ((1.0, 0.94, 0.60), 0.36)):
        ctx.move_to(0, 0); ctx.curve_to(-70 * k, -10 * k, -50 * k, -110 * k, 0, -170 * k - 6 * math.sin(t * 9))
        ctx.curve_to(50 * k, -110 * k, 70 * k, -10 * k, 0, 0)
        ctx.set_source_rgba(*col, a); ctx.fill()
    ctx.restore()


def campfire(ctx, x, y, t, s=1.0):
    for ang in (-0.35, 0.35):
        ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
        D.rrect(ctx, -90, -18, 180, 36, 16); D.fill_stroke(ctx, (0.60, 0.40, 0.24), lw=5); ctx.restore()
    flame(ctx, x, y - 10 * s, 0.9 * s, t)


def can(ctx, x, y, s, word, word_col=RED_NO, body=(0.90, 0.30, 0.26)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -95, -220, 190, 220, 18); D.fill_stroke(ctx, body, lw=6)
    ctx.rectangle(-22, -256, 44, 36); D.fill_stroke(ctx, (0.80, 0.82, 0.86), lw=5)
    D.rrect(ctx, -86, -156, 172, 76, 8); D.fill_stroke(ctx, WHITE, lw=4)
    size = 34
    D.font(ctx, size)
    wv = D.text_w(ctx, word)
    if wv > 156:
        size = size * 156 / wv
    D.text(ctx, word, 0, -118 + size * 0.36, size, word_col, WHITE, sw=0)
    ctx.restore()


def teacup(ctx, cx, y, s=1.0, col=(0.98, 0.98, 1.0), band=(0.96, 0.50, 0.60)):
    ctx.save(); ctx.translate(cx, y); ctx.scale(s, s)
    ctx.save(); ctx.translate(0, 10); ctx.scale(200, 34); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, col, lw=6)                                                     # saucer
    ctx.arc(150, -110, 50, -math.pi / 2, math.pi / 2); ctx.set_source_rgb(*INK); ctx.set_line_width(24); ctx.stroke_preserve()
    ctx.set_source_rgb(*col); ctx.set_line_width(12); ctx.stroke()                    # handle
    ctx.move_to(-150, -200); ctx.curve_to(-150, -40, -90, 0, 0, 0); ctx.curve_to(90, 0, 150, -40, 150, -200)
    ctx.close_path(); D.fill_stroke(ctx, col, lw=6)
    ctx.rectangle(-148, -170, 296, 26); ctx.set_source_rgb(*band); ctx.fill()
    ctx.save(); ctx.translate(0, -200); ctx.scale(150, 30); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, (0.70, 0.46, 0.28), lw=5)                                     # tea
    ctx.restore()


def storm(ctx, x, y, s, t, a=1.0):
    """Tiny grey cloud with rain and a flicker of lightning."""
    for i in range(7):
        ph = (t * 1.6 + i / 7) % 1.0
        rx = x + (-60 + 20 * i) * s
        ctx.move_to(rx, y + 30 * s + 70 * s * ph); ctx.rel_line_to(-6 * s, 20 * s)
    ctx.set_source_rgba(0.40, 0.62, 0.96, a); ctx.set_line_width(4 * s); ctx.set_line_cap(1); ctx.stroke()
    if (t * 2.3) % 1.0 < 0.18:
        ctx.move_to(x + 10 * s, y + 20 * s); ctx.line_to(x - 8 * s, y + 60 * s); ctx.line_to(x + 8 * s, y + 60 * s)
        ctx.line_to(x - 12 * s, y + 104 * s); ctx.set_source_rgba(1.0, 0.90, 0.30, a); ctx.set_line_width(6 * s); ctx.stroke()
    C.cloud(ctx, x, y, s * 0.9, col=(0.50, 0.52, 0.60))


def umbrella(ctx, x, y, s=1.0, col=(0.96, 0.36, 0.50)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, 110); ctx.arc_negative(14, 110, 14, math.pi, 0)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(-90, 0); ctx.curve_to(-90, -70, 90, -70, 90, 0)
    for k in range(3):
        ctx.curve_to(70 - 60 * k, -14, 50 - 60 * k, -14, 30 - 60 * k, 0)
    ctx.close_path(); D.fill_stroke(ctx, col, lw=5)
    ctx.restore()


def tent_stripes(ctx, y0, y1, t, c1=(0.94, 0.30, 0.34), c2=(0.99, 0.95, 0.88)):
    n = 9
    for i in range(n):
        x0 = i * 1080 / n
        ctx.move_to(540, y0); ctx.line_to(x0, y1); ctx.line_to(x0 + 1080 / n, y1); ctx.close_path()
        ctx.set_source_rgb(*(c1 if i % 2 else c2)); ctx.fill()
    for i in range(10):   # bunting
        x = 40 + i * 112
        ctx.move_to(x, y1); ctx.line_to(x + 50, y1 + 60 + 4 * math.sin(t * 3 + i)); ctx.line_to(x + 100, y1); ctx.close_path()
        ctx.set_source_rgb(*((0.98, 0.80, 0.30) if i % 2 else (0.36, 0.62, 0.92))); ctx.fill()


def monkey(ctx, x, y, s=1.0, t=0.0, arms_up=0.0, tie=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(40, 20); ctx.curve_to(110, 10, 110, -90, 70, -80)                   # tail
    ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.set_line_cap(1); ctx.stroke_preserve()
    ctx.set_source_rgb(*MONKEY); ctx.set_line_width(9); ctx.stroke()
    ctx.save(); ctx.scale(46, 56); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, MONKEY, lw=5)
    for sx in (-1, 1):   # arms
        a = -0.5 - 1.6 * arms_up + 0.2 * math.sin(t * 8 + sx)
        ctx.move_to(sx * 36, -20); ctx.line_to(sx * (36 + 60 * math.cos(a)), -20 + 60 * math.sin(a))
        ctx.set_source_rgb(*INK); ctx.set_line_width(18); ctx.set_line_cap(1); ctx.stroke_preserve()
        ctx.set_source_rgb(*MONKEY); ctx.set_line_width(10); ctx.stroke()
    if tie:
        ctx.move_to(0, -40); ctx.line_to(-12, -20); ctx.line_to(0, 30); ctx.line_to(12, -20); ctx.close_path()
        D.fill_stroke(ctx, tie, lw=3)
    for sx in (-1, 1):
        C.disc(ctx, sx * 52, -96, 20, MFACE, lw=5)
    C.disc(ctx, 0, -96, 48, MONKEY, lw=5)
    ctx.save(); ctx.translate(0, -86); ctx.scale(34, 28); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, MFACE, lw=4)
    for ex in (-14, 14):
        ctx.arc(ex, -100, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(0, -82, 12, 0.1 * math.pi, 0.9 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def hat(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.save(); ctx.scale(70, 14); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, (0.28, 0.30, 0.40), lw=5)
    D.rrect(ctx, -42, -80, 84, 80, 10); D.fill_stroke(ctx, (0.28, 0.30, 0.40), lw=5)
    ctx.rectangle(-42, -26, 84, 14); ctx.set_source_rgb(0.90, 0.30, 0.34); ctx.fill()
    ctx.restore()


def ball(ctx, x, y, r, col):
    C.disc(ctx, x, y, r, col, lw=5)


def penny(ctx, x, y, s=1.0, spin=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * max(0.12, abs(math.cos(spin))), s)
    C.disc(ctx, 0, 0, 40, COPPER, lw=5)
    ctx.arc(0, 0, 30, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(3); ctx.stroke()
    D.text(ctx, "1", 0, 14, 40, (0.56, 0.30, 0.12), WHITE, sw=0)
    ctx.restore()


def thought(ctx, x, y, w, h, col=(1.0, 0.86, 0.92), slot=False, a=1.0):
    ctx.save(); ctx.translate(x, y)
    for dx, dy, r in ((-w * 0.3, 0, h * 0.45), (0, -h * 0.15, h * 0.55), (w * 0.3, 0, h * 0.45), (0, h * 0.18, h * 0.42)):
        ctx.arc(dx, dy, r, 0, 2 * math.pi); ctx.set_source_rgba(*INK, a); ctx.fill()
    for dx, dy, r in ((-w * 0.3, 0, h * 0.45 - 6), (0, -h * 0.15, h * 0.55 - 6), (w * 0.3, 0, h * 0.45 - 6), (0, h * 0.18, h * 0.42 - 6)):
        ctx.arc(dx, dy, r, 0, 2 * math.pi); ctx.set_source_rgba(*col, a); ctx.fill()
    if slot:
        D.rrect(ctx, -60, -h * 0.66, 120, 22, 10); ctx.set_source_rgba(*INK, a); ctx.fill()
    ctx.restore()


def wombat(ctx, x, y, s=1.0, t=0.0, flip=1):
    col = (0.56, 0.44, 0.34)
    ctx.save(); ctx.translate(x, y); ctx.scale(flip * s, s)
    for lx in (-60, -20, 30, 70):
        D.rrect(ctx, lx - 16, -40, 32, 46, 10); D.fill_stroke(ctx, col, lw=5)
    ctx.move_to(-110, -40); ctx.curve_to(-120, -170, 80, -190, 110, -90); ctx.curve_to(120, -40, 60, -30, -110, -40)
    ctx.close_path(); D.fill_stroke(ctx, col, lw=6)
    C.disc(ctx, 110, -110, 62, col, lw=6)
    for ex in (84, 130):
        C.disc(ctx, ex, -170, 16, (0.46, 0.36, 0.28), lw=4)
    ctx.save(); ctx.translate(156, -100); ctx.scale(24, 20); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.24, 0.20, 0.18); ctx.fill()
    ctx.arc(118, -126, 7, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def cube(ctx, x, y, s=40, col=POOP, a=1.0):
    """An isometric little cube with bottom-centre at (x, y)."""
    h = s * 0.5
    ctx.move_to(x, y); ctx.line_to(x - s, y - h); ctx.line_to(x - s, y - h - s); ctx.line_to(x, y - s); ctx.close_path()
    ctx.set_source_rgba(col[0] * 0.8, col[1] * 0.8, col[2] * 0.8, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(x, y); ctx.line_to(x + s, y - h); ctx.line_to(x + s, y - h - s); ctx.line_to(x, y - s); ctx.close_path()
    ctx.set_source_rgba(col[0] * 0.65, col[1] * 0.65, col[2] * 0.65, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.stroke()
    ctx.move_to(x, y - s); ctx.line_to(x - s, y - h - s); ctx.line_to(x, y - 2 * h - s); ctx.line_to(x + s, y - h - s); ctx.close_path()
    ctx.set_source_rgba(*col, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.stroke()


def rock(ctx, cx, y, w, h, col=(0.62, 0.62, 0.66)):
    ctx.move_to(cx - w / 2, y); ctx.curve_to(cx - w / 2, y - h, cx - w / 4, y - h * 1.1, cx, y - h)
    ctx.curve_to(cx + w / 3, y - h * 1.05, cx + w / 2, y - h * 0.7, cx + w / 2, y); ctx.close_path()
    D.fill_stroke(ctx, col, lw=6)


def desk(ctx, cx, y, w=520):
    ctx.rectangle(cx - w / 2, y, w, 30); D.fill_stroke(ctx, WOOD, lw=6)
    for sx in (-1, 1):
        ctx.rectangle(cx + sx * (w / 2 - 40) - 14, y + 30, 28, 1300 - y - 30); D.fill_stroke(ctx, WOOD, lw=5)


def laptop(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -90, -130, 180, 120, 10); D.fill_stroke(ctx, (0.30, 0.32, 0.40), lw=5)
    ctx.rectangle(-76, -118, 152, 94); ctx.set_source_rgb(0.56, 0.80, 0.96); ctx.fill()
    ctx.move_to(-110, 0); ctx.line_to(110, 0); ctx.line_to(90, -12); ctx.line_to(-90, -12); ctx.close_path()
    D.fill_stroke(ctx, (0.66, 0.68, 0.74), lw=5)
    ctx.restore()


def paper(ctx, x, y, rot, s=1.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(-40, -52, 80, 104); ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(4); ctx.stroke()
    for k in range(4):
        ctx.move_to(-26, -30 + 18 * k); ctx.line_to(26, -30 + 18 * k)
    ctx.set_source_rgba(*INK, 0.35 * a); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def banana(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-50, -10); ctx.curve_to(-30, 40, 30, 40, 50, -10); ctx.curve_to(30, 16, -30, 16, -50, -10)
    ctx.close_path(); D.fill_stroke(ctx, (0.99, 0.86, 0.30), lw=5)
    ctx.restore()


def poster(ctx, x, y, lines, w=300, h=380, rot=0.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(a, a)
    ctx.rectangle(-w / 2, -h / 2, w, h); D.fill_stroke(ctx, (1.0, 0.98, 0.90), lw=6)
    for i, (txt, size, col) in enumerate(lines):
        D.text(ctx, txt, 0, -h / 2 + 70 + i * (h - 90) / max(1, len(lines)), size, col, WHITE, sw=0)
    C.disc(ctx, 0, -h / 2 + 4, 10, RED_NO, lw=3)
    ctx.restore()


def speech(ctx, x, y, txt, size=44, fg=INK, bg=WHITE, tail=1, a=1.0):
    D.font(ctx, size)                      # Dec 22: close-ups never cut a bubble (textclip.py CUT check)
    x, y = C.keep_in(ctx, x, y, (D.text_w(ctx, txt) + 40) / 2 + 6, size * 0.68 + 20)
    D.label(ctx, txt, x, y, size, fg=fg, bg=bg, pad=20, alpha=a)
    ctx.move_to(x + tail * 20, y + size * 0.6); ctx.line_to(x + tail * 50, y + size * 0.6 + 34); ctx.line_to(x + tail * 60, y + size * 0.6)
    ctx.close_path(); ctx.set_source_rgba(*bg, a); ctx.fill()


def dropper(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    D.rrect(ctx, -22, -150, 44, 70, 20); D.fill_stroke(ctx, (0.96, 0.40, 0.46), lw=5)
    ctx.move_to(-14, -84); ctx.line_to(14, -84); ctx.line_to(4, 0); ctx.line_to(-4, 0); ctx.close_path()
    D.fill_stroke(ctx, (0.86, 0.94, 1.0), lw=4)
    ctx.restore()


def sea(ctx, y, t, col=(0.26, 0.56, 0.88), amp=14):
    ctx.move_to(0, 1920)
    for i in range(0, 1081, 20):
        ctx.line_to(i, y + amp * math.sin(i * 0.02 + t * 2.2))
    ctx.line_to(1080, 1920); ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill()
    ctx.new_path()
    for i in range(0, 1081, 20):
        ctx.line_to(i, y + amp * math.sin(i * 0.02 + t * 2.2))
    ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(6); ctx.stroke()


def bucket(ctx, x, y, fill, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if fill > 0.01:
        top = -10 - 170 * min(fill, 1.0)
        ctx.move_to(-96 + 16 * (1 - (-top) / 180), top); ctx.line_to(96 - 16 * (1 - (-top) / 180), top)
        ctx.line_to(80, -10); ctx.line_to(-80, -10); ctx.close_path(); ctx.set_source_rgb(0.40, 0.68, 0.96); ctx.fill()
    ctx.move_to(-100, -190); ctx.line_to(100, -190); ctx.line_to(80, 0); ctx.line_to(-80, 0); ctx.close_path()
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.arc(0, -190, 100, math.pi, 2 * math.pi); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def lamppost(ctx, x, y_ground, top=520):
    ctx.rectangle(x - 16, top, 32, y_ground - top); D.fill_stroke(ctx, (0.30, 0.34, 0.42), lw=6)
    ctx.move_to(x, top + 10); ctx.curve_to(x, top - 80, x + 120, top - 80, x + 130, top)
    ctx.set_source_rgb(*INK); ctx.set_line_width(22); ctx.stroke_preserve(); ctx.set_source_rgb(0.30, 0.34, 0.42); ctx.set_line_width(12); ctx.stroke()
    ctx.move_to(x + 90, top); ctx.line_to(x + 170, top); ctx.line_to(x + 150, top + 50); ctx.line_to(x + 110, top + 50); ctx.close_path()
    D.fill_stroke(ctx, (1.0, 0.92, 0.56), lw=5)


def rainbow(ctx, cx, cy, r, a=1.0):
    for k, col in enumerate(((0.92, 0.30, 0.30), (0.98, 0.62, 0.24), (0.99, 0.86, 0.30), (0.40, 0.76, 0.40), (0.34, 0.58, 0.92), (0.56, 0.40, 0.86))):
        ctx.arc(cx, cy, r - k * 26, math.pi, 2 * math.pi); ctx.set_source_rgba(*col, a); ctx.set_line_width(26); ctx.stroke()


def door(ctx, cx, y_ground, w=240, h=420, open_k=0.0):
    ctx.rectangle(cx - w / 2, y_ground - h, w, h); ctx.set_source_rgb(1.0, 0.94, 0.70); ctx.fill()
    ow = w * (1 - 0.8 * open_k)
    ctx.rectangle(cx - w / 2, y_ground - h, ow, h); D.fill_stroke(ctx, (0.56, 0.36, 0.84), lw=6)
    C.disc(ctx, cx - w / 2 + ow - 24, y_ground - h / 2, 10, (0.98, 0.80, 0.30), lw=3)
    ctx.rectangle(cx - w / 2, y_ground - h, w, h); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()


def newspaper(ctx, cx, cy, w, h, head, lines, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(a, a); ctx.rotate(-0.03)
    ctx.rectangle(-w / 2, -h / 2, w, h); D.fill_stroke(ctx, (0.96, 0.93, 0.84), lw=6)
    D.text(ctx, head, 0, -h / 2 + 54, 36, INK, WHITE, sw=0)
    ctx.move_to(-w / 2 + 20, -h / 2 + 76); ctx.line_to(w / 2 - 20, -h / 2 + 76); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    for i, (txt, size, col) in enumerate(lines):
        D.text(ctx, txt, 0, -h / 2 + 140 + i * 70, size, col, WHITE, sw=0)
    ctx.restore()
