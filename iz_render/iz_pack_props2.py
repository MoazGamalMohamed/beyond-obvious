"""Shared props for the Feb-Mar 2027 Idiom Zoo packs (IZ-068 on). Same conventions as iz_pack_props:
(x, y) is the prop's anchor in world px, s its scale, a its alpha/pop scale; every pop-in caller keeps the
scale(0) guard (skip below ~0.03)."""
import math
import cairo
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

RED = (0.92, 0.28, 0.30)
GOLD = (1.0, 0.80, 0.26)
BONE = (0.98, 0.95, 0.86)


def tinted(ctx, fn, col, k=0.75):
    """Draw fn() and multiply its own pixels by col (k = strength): paints a character green, red, ..."""
    ctx.push_group(); fn(); pat = ctx.pop_group()
    ctx.set_source(pat); ctx.paint()
    ctx.save(); ctx.set_operator(cairo.OPERATOR_MULTIPLY)
    ctx.set_source_rgba(*col, k); ctx.mask(pat); ctx.restore()


def bone(ctx, x, y, s=1.0, rot=0.0, col=BONE):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.new_path()
    for sx in (-1, 1):
        for sy in (-1, 1):
            ctx.new_sub_path(); ctx.arc(sx * 52, sy * 13, 17, 0, 2 * math.pi)
    ctx.new_sub_path(); ctx.rectangle(-52, -12, 104, 24)
    ctx.set_fill_rule(cairo.FILL_RULE_WINDING); ctx.set_source_rgb(*INK); ctx.set_line_width(10 / max(s, 0.3))
    ctx.stroke_preserve(); ctx.set_source_rgb(*col); ctx.fill()
    ctx.restore()


def striped_ball(ctx, x, y, r, spin=0.0, cols=((0.95, 0.30, 0.32), (1.0, 0.95, 0.88), (0.25, 0.55, 0.92))):
    ctx.save(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.clip()
    ctx.set_source_rgb(*cols[1]); ctx.paint()
    for k in range(6):
        a0 = spin + k * math.pi / 3
        ctx.move_to(x, y); ctx.arc(x, y, r * 1.1, a0, a0 + math.pi / 6); ctx.close_path()
        ctx.set_source_rgb(*(cols[0] if k % 2 else cols[2])); ctx.fill()
    ctx.restore()
    ctx.arc(x - r * 0.35, y - r * 0.38, r * 0.16, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()


def speed_lines(ctx, x, y, n=5, length=160, gap=34, a=0.7, dirn=-1):
    for i in range(n):
        yy = y + (i - n / 2) * gap
        ctx.move_to(x, yy); ctx.line_to(x + dirn * (length - 30 * (i % 2)), yy)
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()


def house(ctx, x, y, w=160, h=140, wall=(0.96, 0.88, 0.76), roof=(0.82, 0.38, 0.34)):
    D.rrect(ctx, x - w / 2, y - h, w, h, 6); D.fill_stroke(ctx, wall, lw=5)
    ctx.move_to(x - w / 2 - 16, y - h + 4); ctx.line_to(x, y - h - w * 0.5); ctx.line_to(x + w / 2 + 16, y - h + 4)
    ctx.close_path(); D.fill_stroke(ctx, roof, lw=5)
    D.rrect(ctx, x - 22, y - 60, 44, 60, 4); D.fill_stroke(ctx, (0.56, 0.38, 0.26), lw=4)


def marble(ctx, x, y, r, col, swirl=0.0):
    ctx.arc(x, y, r, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=max(3, r * 0.14))
    ctx.save(); ctx.arc(x, y, r * 0.82, 0, 2 * math.pi); ctx.clip()
    ctx.move_to(x - r, y + r * 0.2 * math.sin(swirl)); ctx.curve_to(x - r * 0.3, y - r * 0.8, x + r * 0.3, y + r * 0.8, x + r, y)
    ctx.set_source_rgba(1, 1, 1, 0.65); ctx.set_line_width(r * 0.22); ctx.stroke(); ctx.restore()
    ctx.arc(x - r * 0.35, y - r * 0.35, r * 0.18, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()


def sneaker(ctx, x, y, s=1.0, flip=1, letter="L", col=(0.30, 0.62, 0.96)):
    """A chunky sneaker, toe pointing flip (+1 right); the big letter is printed on its side."""
    ctx.save(); ctx.translate(x, y); ctx.scale(flip * s, s)
    ctx.move_to(-70, 0); ctx.line_to(-70, -62); ctx.curve_to(-40, -70, -10, -70, 0, -56)
    ctx.curve_to(30, -40, 70, -34, 80, -12); ctx.line_to(80, 0); ctx.close_path(); D.fill_stroke(ctx, col, lw=6)
    D.rrect(ctx, -76, -8, 160, 18, 8); D.fill_stroke(ctx, WHITE, lw=5)
    for k in range(3):
        ctx.move_to(-20 + 14 * k, -58 + 4 * k); ctx.line_to(-4 + 14 * k, -40 + 4 * k)
    ctx.set_source_rgb(*WHITE); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    if letter:
        D.text(ctx, letter, x - flip * 34 * s, y - 30 * s, 46 * s, WHITE, INK, sw=6)


def octopus(ctx, x, y, s=1.0, t=0.0, col=(0.72, 0.42, 0.86), mood="happy"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(8):   # tentacles
        a = math.pi * (0.10 + 0.8 * k / 7)
        w = 0.25 * math.sin(t * 3 + k)
        x1, y1 = 120 * math.cos(a), 40 + 70 * math.sin(a)
        ctx.move_to(0.4 * x1, 20); ctx.curve_to(x1 * 0.9, y1 - 10, x1 * (1.3 + w), y1 + 60, x1 * (1.5 + w), y1 + 20)
        ctx.set_source_rgb(*INK); ctx.set_line_width(34); ctx.set_line_cap(1); ctx.stroke_preserve()
        ctx.set_source_rgb(*col); ctx.set_line_width(24); ctx.stroke()
    ctx.save(); ctx.scale(1.0, 1.15); ctx.arc(0, -40, 92, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, col, lw=7)
    for sx in (-1, 1):
        C.disc(ctx, sx * 32, -50, 20, WHITE, lw=4); C.disc(ctx, sx * 32 + 4, -46, 9, INK, lw=0)
    if mood == "happy":
        ctx.arc(0, -10, 22, 0.15 * math.pi, 0.85 * math.pi)
    else:
        ctx.arc(0, -4, 12, 0, 2 * math.pi)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def bell(ctx, x, y, s=1.0, swing=0.0, col=GOLD):
    """Bell hanging from (x, y); swing in radians."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(swing); ctx.scale(s, s)
    ctx.move_to(-20, 0); ctx.line_to(20, 0); ctx.curve_to(40, 10, 50, 60, 60, 120); ctx.curve_to(70, 150, 90, 160, 90, 170)
    ctx.line_to(-90, 170); ctx.curve_to(-90, 160, -70, 150, -60, 120); ctx.curve_to(-50, 60, -40, 10, -20, 0); ctx.close_path()
    D.fill_stroke(ctx, col, lw=7)
    ctx.arc(0, 180, 24, 0, 2 * math.pi); D.fill_stroke(ctx, (0.80, 0.56, 0.18), lw=6)
    ctx.move_to(-46, 60); ctx.curve_to(-40, 90, -44, 120, -50, 140); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()


def cactus(ctx, x, y, s=1.0, col=(0.36, 0.70, 0.38)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -24, -160, 48, 160, 24); D.fill_stroke(ctx, col, lw=6)
    D.rrect(ctx, -70, -110, 36, 70, 18); D.fill_stroke(ctx, col, lw=6)
    D.rrect(ctx, 34, -130, 36, 80, 18); D.fill_stroke(ctx, col, lw=6)
    ctx.rectangle(-36, -60, 20, 18); ctx.rectangle(16, -70, 20, 18); ctx.set_source_rgb(*col); ctx.fill()
    ctx.restore()


def cake_slice(ctx, x, y, s=1.0, icing=(0.98, 0.62, 0.74), sponge=(0.98, 0.88, 0.62)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-110, 0); ctx.line_to(110, 0); ctx.line_to(110, -110); ctx.line_to(-110, -60); ctx.close_path()
    D.fill_stroke(ctx, sponge, lw=6)
    ctx.move_to(-110, -34); ctx.line_to(110, -60); ctx.set_source_rgb(*icing); ctx.set_line_width(14); ctx.stroke()
    ctx.move_to(-114, -62); ctx.line_to(114, -114); ctx.line_to(114, -124); ctx.line_to(-114, -74); ctx.close_path()
    D.fill_stroke(ctx, icing, lw=5)
    C.disc(ctx, 30, -120, 18, RED, lw=4)
    ctx.restore()


def plate(ctx, x, y, w=300, col=(0.98, 0.98, 1.0)):
    ctx.save(); ctx.translate(x, y); ctx.scale(1.0, 0.22); ctx.arc(0, 0, w / 2, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, col, lw=6)
    ctx.save(); ctx.translate(x, y - 2); ctx.scale(1.0, 0.16); ctx.arc(0, 0, w / 3, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(3); ctx.stroke()


def box(ctx, x, y, w=200, h=150, col=(0.84, 0.64, 0.40), tape=True):
    D.rrect(ctx, x - w / 2, y - h, w, h, 6); D.fill_stroke(ctx, col, lw=6)
    if tape:
        ctx.rectangle(x - 16, y - h, 32, h * 0.45); ctx.set_source_rgba(0.98, 0.90, 0.60, 0.9); ctx.fill()


def foam_hand(ctx, x, y, s=1.0, rot=0.0, col=(0.98, 0.78, 0.30)):
    """Giant foam hand on a stick: (x, y) is the bottom of the stick."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    D.rrect(ctx, -10, -260, 20, 260, 8); D.fill_stroke(ctx, (0.62, 0.44, 0.28), lw=5)
    D.rrect(ctx, -70, -420, 140, 170, 50); D.fill_stroke(ctx, col, lw=7)
    for k, (fx, fh) in enumerate(((-52, 110), (-18, 140), (18, 140), (52, 110))):
        D.rrect(ctx, fx - 17, -400 - fh, 34, fh + 30, 17); D.fill_stroke(ctx, col, lw=6)
    ctx.save(); ctx.translate(-80, -330); ctx.rotate(-0.7)
    D.rrect(ctx, -18, -70, 36, 100, 18); D.fill_stroke(ctx, col, lw=6); ctx.restore()
    ctx.restore()


def tag(ctx, x, y, txt, size=34, col=(1.0, 0.98, 0.90), rot=0.1):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    D.label(ctx, txt, 0, 0, size, INK, col); ctx.restore()


def glove(ctx, x, y, s=1.0, col=RED):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 46, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=6)
    ctx.arc(-34, 10, 20, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=5)
    D.rrect(ctx, -30, 34, 60, 30, 8); D.fill_stroke(ctx, WHITE, lw=5)
    ctx.restore()


def car(ctx, x, y, s=1.0, t=0.0, col=(0.30, 0.62, 0.96), flip=1, luggage=False):
    """(x, y) = road contact point at the car's middle."""
    ctx.save(); ctx.translate(x, y); ctx.scale(flip * s, s)
    if luggage:
        D.rrect(ctx, -90, -232, 110, 50, 8); D.fill_stroke(ctx, (0.86, 0.40, 0.36), lw=5)
        D.rrect(ctx, 10, -222, 80, 40, 8); D.fill_stroke(ctx, (0.98, 0.80, 0.30), lw=5)
    D.rrect(ctx, -170, -120, 340, 90, 30); D.fill_stroke(ctx, col, lw=7)
    ctx.move_to(-100, -118); ctx.line_to(-60, -186); ctx.line_to(70, -186); ctx.line_to(110, -118); ctx.close_path()
    D.fill_stroke(ctx, col, lw=7)
    ctx.move_to(-78, -124); ctx.line_to(-50, -170); ctx.line_to(0, -170); ctx.line_to(0, -124); ctx.close_path()
    ctx.move_to(14, -124); ctx.line_to(14, -170); ctx.line_to(60, -170); ctx.line_to(88, -124); ctx.close_path()
    D.fill_stroke(ctx, (0.78, 0.90, 1.0), lw=5)
    for wx in (-100, 100):
        C.disc(ctx, wx, -30, 38, (0.22, 0.22, 0.26), lw=6); C.disc(ctx, wx, -30, 15, (0.80, 0.80, 0.84), lw=4)
        ctx.move_to(wx, -30); ctx.line_to(wx + 15 * math.cos(t * 12), -30 + 15 * math.sin(t * 12))
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    C.disc(ctx, 160, -90, 12, (1.0, 0.92, 0.50), lw=4)
    ctx.restore()


def pine(ctx, x, y, s=1.0, col=(0.22, 0.52, 0.34)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -20, -90, 40, 90, 6); D.fill_stroke(ctx, (0.52, 0.36, 0.24), lw=5)
    for k, (w, yy) in enumerate(((200, -80), (160, -200), (120, -310))):
        ctx.move_to(-w / 2 - 20, yy); ctx.line_to(0, yy - 170); ctx.line_to(w / 2 + 20, yy); ctx.close_path()
        D.fill_stroke(ctx, col, lw=6)
    ctx.restore()


def pine_cone(ctx, x, y, s=1.0, rot=0.0, col=(0.62, 0.40, 0.22)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.save(); ctx.scale(0.62, 1.0); ctx.arc(0, 0, 60, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, col, lw=5)
    for row in range(5):
        yy = -44 + row * 22
        for k in range(-1, 2):
            ctx.move_to(k * 16 - 10, yy); ctx.line_to(k * 16, yy + 12); ctx.line_to(k * 16 + 10, yy)
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def pineapple(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for k in range(5):   # crown
        a = -math.pi / 2 + (k - 2) * 0.38
        ctx.move_to(0, -66); ctx.curve_to(18 * math.cos(a) - 10, -90, 60 * math.cos(a), -66 + 110 * math.sin(a),
                                          70 * math.cos(a), -66 + 120 * math.sin(a))
        ctx.curve_to(40 * math.cos(a), -90, 10, -80, 0, -66)
        D.fill_stroke(ctx, (0.30, 0.66, 0.32), lw=4)
    ctx.save(); ctx.scale(0.72, 1.0); ctx.arc(0, 10, 80, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, (0.98, 0.76, 0.24), lw=6)
    ctx.save(); ctx.scale(0.72, 1.0); ctx.arc(0, 10, 76, 0, 2 * math.pi); ctx.restore(); ctx.clip()
    for k in range(-6, 7):
        ctx.move_to(-80 + 26 * k, -80); ctx.line_to(80 + 26 * k, 100); ctx.move_to(80 + 26 * k, -80); ctx.line_to(-80 + 26 * k, 100)
    ctx.set_source_rgba(0.70, 0.46, 0.14, 0.8); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def pea(ctx, x, y, r=30, col=(0.48, 0.80, 0.36)):
    C.disc(ctx, x, y, r, col, lw=max(3, r * 0.16))
    ctx.arc(x - r * 0.35, y - r * 0.35, r * 0.22, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()


def baby(ctx, x, y, s=1.0, t=0.0, badge=None):
    """A sitting baby (x, y = floor contact), rattle in hand, optional badge text on the bib."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    skin = (1.0, 0.84, 0.70)
    ctx.save(); ctx.scale(1.0, 0.7); ctx.arc(0, -90, 100, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, WHITE, lw=6)   # diaper
    C.disc(ctx, -70, -20, 30, skin, lw=5); C.disc(ctx, 70, -20, 30, skin, lw=5)   # feet
    D.rrect(ctx, -70, -220, 140, 140, 60); D.fill_stroke(ctx, (0.62, 0.84, 0.98), lw=6)   # body
    C.disc(ctx, 0, -300, 90, skin, lw=6)   # head
    ctx.move_to(-10, -390); ctx.curve_to(10, -420, 30, -400, 14, -384); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for sx in (-1, 1):
        C.disc(ctx, sx * 32, -306, 11, INK, lw=0)
        ctx.arc(sx * 50, -276, 14, 0, 2 * math.pi); ctx.set_source_rgba(0.98, 0.56, 0.60, 0.5); ctx.fill()
    ctx.arc(0, -272, 18, 0.1 * math.pi, 0.9 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    shake = 0.4 * math.sin(t * 9)
    ctx.save(); ctx.translate(96, -170); ctx.rotate(shake)
    D.rrect(ctx, -8, -10, 16, 70, 6); D.fill_stroke(ctx, (0.98, 0.60, 0.70), lw=4)
    C.disc(ctx, 0, -30, 30, (0.98, 0.86, 0.36), lw=5); ctx.restore()
    C.disc(ctx, 80, -170, 22, skin, lw=5); C.disc(ctx, -80, -170, 22, skin, lw=5)
    if badge:
        D.label(ctx, badge, 0, -150, 38, WHITE, RED)
    ctx.restore()


def domino(ctx, x, y, ang, h=150, col=(0.98, 0.98, 0.96)):
    """A domino standing at (x, y) tipped by ang (radians, falls to the right)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    D.rrect(ctx, -6, -h, 50, h, 8); D.fill_stroke(ctx, col, lw=5)
    for dy in (0.28, 0.72):
        C.disc(ctx, 19, -h * dy, 7, INK, lw=0)
    ctx.restore()


def sparkle(ctx, x, y, r, a=1.0, col=(1.0, 0.95, 0.60)):
    ctx.move_to(x, y - r); ctx.curve_to(x + r * 0.15, y - r * 0.15, x + r * 0.15, y - r * 0.15, x + r, y)
    ctx.curve_to(x + r * 0.15, y + r * 0.15, x + r * 0.15, y + r * 0.15, x, y + r)
    ctx.curve_to(x - r * 0.15, y + r * 0.15, x - r * 0.15, y + r * 0.15, x - r, y)
    ctx.curve_to(x - r * 0.15, y - r * 0.15, x - r * 0.15, y - r * 0.15, x, y - r); ctx.close_path()
    ctx.set_source_rgba(*col, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a * 0.8); ctx.set_line_width(3); ctx.stroke()


def bunting(ctx, y, t, cols=((0.95, 0.36, 0.46), (1.0, 0.84, 0.30), (0.36, 0.70, 0.96), (0.50, 0.82, 0.46))):
    ctx.move_to(0, y); ctx.curve_to(W3, y + 60, 2 * W3, y + 60, 1080, y); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    for i in range(12):
        x = 45 + i * 90; yy = y + 40 * math.sin(math.pi * x / 1080) + 3 * math.sin(t * 3 + i)
        ctx.move_to(x - 30, yy); ctx.line_to(x + 30, yy); ctx.line_to(x, yy + 56); ctx.close_path()
        D.fill_stroke(ctx, cols[i % len(cols)], lw=4)


W3 = 360
