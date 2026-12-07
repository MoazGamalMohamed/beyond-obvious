# -*- coding: utf-8 -*-
"""Idiom Zoo guest animals + props for "Animal Sayings Put to the Test", drawn in cairo in the same
flat style as Kiki & Bruno (kit/idiomzoo.py): thick navy ink outline, flat fills, big white eyes.
Every function draws in world/screen pixels with (x, y) = the point where the animal meets the ground
(or the water line), s = scale, t = time in seconds (for idle motion)."""
import math
import cairo
from draw import INK, fill_stroke

def _ell(c, x, y, rx, ry, a0=0, a1=2 * math.pi):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, a0, a1); c.restore()

def eye(c, x, y, r, look=(0, 0), blink=False, lid=0.0, s=1.0, lash=False):
    """Big cartoon eye: white ball + ink pupil. lid 0..1 = sleepy/annoyed upper lid."""
    if blink:
        c.set_source_rgb(*INK); c.set_line_width(5 * s); c.set_line_cap(1)
        c.move_to(x - r, y); c.curve_to(x - r / 2, y + r / 3, x + r / 2, y + r / 3, x + r, y); c.stroke(); return
    _ell(c, x, y, r, r * 1.08); fill_stroke(c, (1, 1, 1), lw=4 * s)
    c.arc(x + look[0] * r * 0.38, y + look[1] * r * 0.38, r * 0.5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.arc(x + look[0] * r * 0.38 - r * 0.18, y + look[1] * r * 0.38 - r * 0.2, r * 0.15, 0, 2 * math.pi)
    c.set_source_rgb(1, 1, 1); c.fill()
    if lid > 0:
        c.save(); _ell(c, x, y, r, r * 1.08); c.clip()
        c.rectangle(x - r - 2, y - r * 1.1 - 2, 2 * r + 4, (2 * r * 1.08) * lid + 2); c.set_source_rgb(*_LIDCOL[0]); c.fill()
        c.restore()
        c.set_source_rgb(*INK); c.set_line_width(4 * s); c.move_to(x - r, y - r * 1.08 + 2 * r * 1.08 * lid); c.line_to(x + r, y - r * 1.08 + 2 * r * 1.08 * lid); c.stroke()
    if lash:
        c.set_line_width(3 * s); c.set_line_cap(1); c.set_source_rgb(*INK)
        for i in range(3):
            a = math.radians(-125 + i * 30)
            c.move_to(x + math.cos(a) * r, y + math.sin(a) * r * 1.08); c.line_to(x + math.cos(a) * (r + 9 * s), y + math.sin(a) * (r * 1.08 + 9 * s)); c.stroke()
_LIDCOL = [(0.5, 0.5, 0.5)]

def limb(c, pts, col, w, s=1.0):
    c.set_line_cap(1); c.set_line_join(1)
    for cc, lw in ((INK, w + 12 * s), (col, w)):
        c.set_source_rgb(*cc); c.set_line_width(lw); c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.stroke()

# ---------------------------------------------------------------- bat (straw-coloured fruit bat + tiny insect bat)
BAT = (0.55, 0.40, 0.30); BAT_D = (0.30, 0.22, 0.20); BAT_FACE = (0.86, 0.66, 0.42)

def fruit_bat(c, x, y, s=1.0, t=0.0, mode="hang", open_eyes=1.0, look=(0, 0), flap=0.0):
    """mode 'hang': upside down from a branch at (x, y) (y = branch); 'fly': centred at (x, y), wings flapping."""
    c.save(); c.translate(x, y)
    if mode == "hang":
        sway = 0.06 * math.sin(t * 1.3)
        c.rotate(sway)
        for dx in (-14, 14):                                      # feet gripping the branch
            limb(c, [(dx * s, 0), (dx * s, 26 * s)], BAT_D, 8 * s, s)
        c.translate(0, 120 * s); c.scale(1, -1)                    # upside down: head at the bottom
        _ell(c, 0, 10 * s, 62 * s, 92 * s); fill_stroke(c, BAT_D, lw=6 * s)          # wrapped wings
        c.move_to(-58 * s, -10 * s); c.curve_to(-30 * s, 40 * s, 30 * s, 40 * s, 58 * s, -10 * s)
        c.set_source_rgb(*INK); c.set_line_width(4 * s); c.stroke()
        hy = -78 * s
    else:
        bob = 10 * s * math.sin(flap)
        c.translate(0, bob)
        wa = 0.55 * math.sin(flap)
        for sgn in (-1, 1):
            c.save(); c.scale(sgn, 1); c.rotate(-wa)
            c.move_to(20 * s, -10 * s); c.line_to(150 * s, -70 * s); c.line_to(210 * s, -20 * s)
            c.curve_to(170 * s, -10 * s, 160 * s, 20 * s, 140 * s, 30 * s)
            c.curve_to(120 * s, 10 * s, 100 * s, 30 * s, 80 * s, 40 * s)
            c.curve_to(60 * s, 20 * s, 40 * s, 40 * s, 20 * s, 30 * s); c.close_path()
            fill_stroke(c, BAT_D, lw=6 * s)
            c.set_source_rgb(*INK); c.set_line_width(3 * s)
            for (a, b) in ((150, -70), (140, 30), (80, 40)):
                c.move_to(20 * s, -10 * s); c.line_to(a * s, b * s); c.stroke()
            c.restore()
        _ell(c, 0, 10 * s, 36 * s, 52 * s); fill_stroke(c, BAT, lw=6 * s)
        hy = -50 * s
    # head (fox-like face)
    for sgn in (-1, 1):
        c.move_to(sgn * 18 * s, hy - 28 * s); c.line_to(sgn * 34 * s, hy - 70 * s); c.line_to(sgn * 44 * s, hy - 22 * s); c.close_path()
        fill_stroke(c, BAT, lw=5 * s)
    _ell(c, 0, hy, 46 * s, 40 * s); fill_stroke(c, BAT_FACE, lw=6 * s)
    c.move_to(-16 * s, hy + 10 * s); c.curve_to(-10 * s, hy + 46 * s, 10 * s, hy + 46 * s, 16 * s, hy + 10 * s); c.close_path()
    fill_stroke(c, BAT_FACE, lw=5 * s)
    _ell(c, 0, hy + 34 * s, 7 * s, 5 * s); c.set_source_rgb(*INK); c.fill()
    _LIDCOL[0] = BAT_FACE
    for sgn in (-1, 1):
        if open_eyes < 0.15:
            eye(c, sgn * 20 * s, hy - 6 * s, 15 * s, blink=True, s=s)
        else:
            eye(c, sgn * 20 * s, hy - 6 * s, 15 * s * (0.7 + 0.3 * open_eyes), look=look, lid=max(0, 0.6 - open_eyes), s=s)
    c.restore()

def tiny_bat(c, x, y, s=1.0, flap=0.0):
    c.save(); c.translate(x, y); wa = 0.6 * math.sin(flap)
    for sgn in (-1, 1):
        c.save(); c.scale(sgn, 1); c.rotate(-wa)
        c.move_to(6 * s, 0); c.line_to(46 * s, -18 * s); c.line_to(60 * s, 4 * s); c.curve_to(44 * s, 2 * s, 34 * s, 12 * s, 6 * s, 8 * s); c.close_path()
        fill_stroke(c, BAT_D, lw=3 * s); c.restore()
    _ell(c, 0, 4 * s, 10 * s, 13 * s); fill_stroke(c, BAT, lw=3 * s)
    for sgn in (-1, 1):
        c.move_to(sgn * 3 * s, -6 * s); c.line_to(sgn * 8 * s, -18 * s); c.line_to(sgn * 10 * s, -4 * s); c.close_path(); fill_stroke(c, BAT, lw=2.5 * s)
    c.restore()

def moth(c, x, y, s=1.0, flap=0.0):
    c.save(); c.translate(x, y); k = 0.6 + 0.4 * abs(math.sin(flap))
    for sgn in (-1, 1):
        _ell(c, sgn * 14 * s * k, -4 * s, 16 * s * k, 12 * s); fill_stroke(c, (0.93, 0.88, 0.70), lw=3 * s)
    _ell(c, 0, 0, 5 * s, 12 * s); fill_stroke(c, (0.70, 0.60, 0.45), lw=2.5 * s)
    c.restore()

def echo_rings(c, x, y, p, dirx=1, n=3, col=(1, 1, 1)):
    """Echolocation calls: arcs travelling outward (p = 0..1 loops)."""
    c.set_line_cap(1)
    for i in range(n):
        q = (p + i / n) % 1.0; r = 30 + 380 * q
        c.set_source_rgba(*col, (1 - q) * 0.9); c.set_line_width(8 * (1 - q) + 2)
        a0 = -0.6 if dirx > 0 else math.pi - 0.6
        c.arc(x, y, r, a0, a0 + 1.2); c.stroke()

# ---------------------------------------------------------------- goldfish + bowl
GOLD = (1.0, 0.55, 0.15); GOLD_HI = (1.0, 0.75, 0.35)

def goldfish(c, x, y, s=1.0, t=0.0, flip=False, look=(1, 0), happy=0.0, mouth=0.0):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    wig = 0.35 * math.sin(t * 9)
    c.save(); c.translate(-60, 0); c.rotate(wig)                       # tail
    c.move_to(0, 0); c.curve_to(-40, -50, -80, -60, -90, -40); c.curve_to(-70, -10, -70, 10, -90, 40)
    c.curve_to(-80, 60, -40, 50, 0, 0); c.close_path(); fill_stroke(c, GOLD_HI, lw=5); c.restore()
    c.move_to(-10, -34); c.curve_to(0, -70, 30, -66, 30, -36); fill_stroke(c, GOLD_HI, lw=5)   # dorsal fin
    _ell(c, 0, 0, 70, 46); fill_stroke(c, GOLD, lw=6)
    c.save(); c.translate(-6, 18); c.rotate(-0.4 + 0.3 * math.sin(t * 7)); _ell(c, 0, 0, 18, 9); c.restore(); fill_stroke(c, GOLD_HI, lw=4)
    for i in range(3):                                                    # scales
        c.arc(-30 + i * 18, -4, 12, -0.9, 0.9); c.set_source_rgba(*INK, 0.35); c.set_line_width(3); c.stroke()
    _LIDCOL[0] = GOLD
    eye(c, 36, -12, 17, look=look)
    c.set_source_rgb(*INK); c.set_line_width(4)
    if mouth > 0.1:
        _ell(c, 66, 8, 6, 6 * mouth + 3); c.fill()
    else:
        c.arc(58, 8, 9, 0.2 + 0.3 * happy, 1.6); c.stroke()
    c.restore()

def bowl(c, x, y, s=1.0, t=0.0, front=False):
    """Fishbowl standing on (x, y). front=False draws water + back glass; front=True draws the rim + highlights."""
    R = 190 * s; cy = y - R * 0.95
    if not front:
        c.save(); c.arc(x, cy, R, 0, 2 * math.pi); c.clip()
        c.rectangle(x - R, cy - R * 0.55 + 4 * math.sin(t * 2), 2 * R, 2 * R); c.set_source_rgba(0.55, 0.82, 0.95, 0.75); c.fill()
        c.rectangle(x - R, y - 40 * s, 2 * R, 60 * s); c.set_source_rgba(0.85, 0.72, 0.50, 1); c.fill()      # gravel
        for i in range(9):
            c.arc(x - R * 0.7 + i * R * 0.17, y - 30 * s + (i % 2) * 8, 12 * s, 0, 2 * math.pi)
            c.set_source_rgb(*[(0.9, 0.5, 0.4), (0.5, 0.7, 0.9), (0.95, 0.85, 0.5)][i % 3]); c.fill()
        c.restore()
        return
    c.arc(x, cy, R, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.10); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(6 * s); c.stroke()
    _ell(c, x, cy - R * 0.84, R * 0.52, R * 0.10); c.set_source_rgba(1, 1, 1, 0.5); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.75); c.set_line_width(12 * s); c.set_line_cap(1)
    c.arc(x, cy, R * 0.8, math.radians(200), math.radians(235)); c.stroke()

TABLE_H = 250
def side_table(c, x, y, s=1.0):
    """Small table standing on the floor at y; its top is at y - TABLE_H*s."""
    W_ = 280 * s; top = y - TABLE_H * s
    for dx in (-W_ * 0.38, W_ * 0.38):
        limb(c, [(x + dx, top), (x + dx * 1.05, y - 4)], (0.55, 0.36, 0.22), 18 * s, s)
    c.rectangle(x - W_ / 2, top - 22 * s, W_, 26 * s); fill_stroke(c, (0.66, 0.44, 0.27), lw=6 * s)
    return top - 22 * s

def food_flakes(c, x, y, p):
    for i in range(7):
        yy = y + 260 * p * (0.6 + 0.08 * i); xx = x - 40 + i * 13 + 10 * math.sin(p * 9 + i)
        c.rectangle(xx, yy, 9, 6); c.set_source_rgb(*[(0.95, 0.45, 0.25), (0.98, 0.80, 0.30), (0.55, 0.75, 0.35)][i % 3]); c.fill()

def bell(c, x, y, s=1.0, ring=0.0):
    c.save(); c.translate(x, y); c.rotate(0.35 * math.sin(ring * 30) * (1 - ring) if ring > 0 else 0)
    c.move_to(-40 * s, 30 * s); c.curve_to(-40 * s, -40 * s, 40 * s, -40 * s, 40 * s, 30 * s); c.close_path()
    fill_stroke(c, (1.0, 0.80, 0.25), lw=6 * s)
    c.arc(0, 36 * s, 10 * s, 0, 2 * math.pi); fill_stroke(c, (0.9, 0.6, 0.2), lw=4 * s)
    c.restore()

# ---------------------------------------------------------------- elephant
ELE = (0.66, 0.68, 0.74); ELE_D = (0.52, 0.54, 0.62); ELE_EAR = (0.86, 0.68, 0.72)

def elephant(c, x, y, s=1.0, t=0.0, walk=0.0, trunk=0.0, look=(-1, 0), blink=False, flip=False, ear=0.0, smile=0.0):
    """Faces LEFT by default (flip=True faces right). trunk: 0 hanging, 1 pointing forward-down (at the ground ahead),
    -1 raised (trumpet)."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    bob = 6 * abs(math.sin(walk))
    for i, dx in enumerate((150, 70, -60, -140)):                       # legs (far pair darker)
        ph = walk + (0 if i % 2 else math.pi)
        lx = dx + 18 * math.sin(ph); col = ELE_D if i in (1, 3) else ELE
        c.rectangle(lx - 34, -210 - bob, 68, 210 + bob - 30 * max(0, math.sin(ph)) * (1 if walk else 0))
        fill_stroke(c, col, lw=6)
        _ell(c, lx, -4 - 30 * max(0, math.sin(ph)) * (1 if walk else 0), 38, 12); fill_stroke(c, (0.88, 0.86, 0.82), lw=4)
    c.move_to(200, -300 - bob); c.curve_to(230, -230, 230, -200, 238, -170); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()  # tail
    _ell(c, 20, -330 - bob, 230, 160); fill_stroke(c, ELE, lw=7)       # body
    hx, hy = -190, -400 - bob                                           # head
    c.save(); c.translate(hx + 70, hy + 10); c.rotate(-0.15 * ear * math.sin(t * 6))
    _ell(c, 0, 0, 105, 135); fill_stroke(c, ELE_D, lw=7); _ell(c, -6, 6, 76, 104); c.set_source_rgb(*ELE_EAR); c.fill()
    c.restore()
    _ell(c, hx, hy, 120, 112); fill_stroke(c, ELE, lw=7)
    # trunk: smooth curve from the face
    k = trunk
    if k >= 0:
        p1 = (hx - 70, hy + 90); p2 = (hx - 110 - 60 * k, hy + 230 - 40 * k); p3 = (hx - 60 - 230 * k, hy + 340 - 30 * k)
    else:
        k = -k; p1 = (hx - 110, hy + 20 - 60 * k); p2 = (hx - 170, hy - 80 - 120 * k); p3 = (hx - 120 - 40 * k, hy - 140 - 160 * k)
    c.set_line_cap(1)
    for cc, lw in ((INK, 74), (ELE, 60)):
        c.set_source_rgb(*cc); c.set_line_width(lw); c.move_to(hx - 40, hy + 30); c.curve_to(*p1, *p2, *p3); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(4)
    for i in range(3):                                                  # trunk wrinkles
        q = 0.45 + i * 0.12
        mx = (1 - q) ** 3 * (hx - 40) + 3 * (1 - q) ** 2 * q * p1[0] + 3 * (1 - q) * q * q * p2[0] + q ** 3 * p3[0]
        my = (1 - q) ** 3 * (hy + 30) + 3 * (1 - q) ** 2 * q * p1[1] + 3 * (1 - q) * q * q * p2[1] + q ** 3 * p3[1]
        c.move_to(mx - 18, my - 6); c.line_to(mx + 18, my + 6); c.stroke()
    c.move_to(hx - 20, hy + 70); c.curve_to(hx - 40, hy + 110, hx - 70, hy + 120, hx - 90, hy + 110)   # tusk
    c.curve_to(hx - 60, hy + 104, hx - 40, hy + 90, hx - 34, hy + 66); c.close_path(); fill_stroke(c, (1, 0.98, 0.92), lw=5)
    _LIDCOL[0] = ELE
    eye(c, hx - 34, hy - 26, 20, look=look, blink=blink)
    if smile > 0:
        c.set_source_rgb(*INK); c.set_line_width(5); c.arc(hx + 10, hy + 50, 26, 0.5, 1.5); c.stroke()
    c.restore()

# ---------------------------------------------------------------- crocodile (in the river)
CROC = (0.36, 0.62, 0.34); CROC_D = (0.26, 0.48, 0.28); CROC_BELLY = (0.86, 0.86, 0.60)

def crocodile(c, x, wy, s=1.0, t=0.0, rise=0.0, mouth=0.0, tears=0.0, look=(-1, 0), blink=False, chew=0.0):
    """Floating in the river, facing LEFT; wy = water line. rise 0 = only eyes + nostrils above water,
    1 = head lifted out of the water. mouth 0..1 open. tears 0..1 = tear drops welling and running."""
    c.save(); c.translate(x, wy); c.scale(s, s)
    lift = -70 * rise + 6 * math.sin(t * 1.6)
    c.save(); c.rectangle(-900, -900, 1800, 900 + 4); c.clip()            # above-water part only
    c.translate(0, lift)
    # back ridges + tail tip beyond the head
    for i in range(6):
        bx_ = 120 + i * 70; c.move_to(bx_ - 26, 30); c.line_to(bx_, -8 - 4 * (i % 2)); c.line_to(bx_ + 26, 30); c.close_path(); fill_stroke(c, CROC_D, lw=5)
    _ell(c, 260, 34, 260, 44); fill_stroke(c, CROC, lw=6)
    # jaws: upper jaw rotates open about the hinge
    hxj, hyj = 40, 10
    c.save(); c.translate(hxj, hyj + 30)                                  # lower jaw
    c.rotate(0.10 * mouth)
    c.move_to(0, -20); c.line_to(-300, -10); c.curve_to(-330, -8, -330, 20, -300, 22); c.line_to(0, 26); c.close_path(); fill_stroke(c, CROC_BELLY, lw=6)
    c.restore()
    c.save(); c.translate(hxj, hyj); c.rotate(0.45 * mouth + 0.06 * chew * math.sin(t * 14))
    if mouth > 0.05:                                                      # teeth + inside of the mouth
        c.move_to(0, 20); c.line_to(-300, 26); c.line_to(-300, 50); c.line_to(0, 46); c.close_path(); c.set_source_rgb(0.80, 0.30, 0.32); c.fill()
        for i in range(8):
            tx = -40 - i * 34; c.move_to(tx, 22); c.line_to(tx - 10, 42); c.line_to(tx - 20, 22); c.close_path(); fill_stroke(c, (1, 1, 1), lw=3)
    c.move_to(30, -40); c.curve_to(-80, -60, -250, -40, -320, -10); c.curve_to(-345, 0, -340, 26, -310, 26)
    c.line_to(20, 22); c.close_path(); fill_stroke(c, CROC, lw=6)
    _ell(c, -300, -20, 16, 10); fill_stroke(c, CROC_D, lw=4)            # nostril bump
    c.arc(-305, -22, 4, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.restore()
    # eye bumps (on top of the head, behind the jaw hinge)
    for dx in (-10, 40):
        _ell(c, dx, -52, 34, 30); fill_stroke(c, CROC, lw=6)
    _LIDCOL[0] = CROC
    for dx in (-10, 40):
        eye(c, dx, -58, 17, look=look, blink=blink, lid=0.35)
    # tears
    if tears > 0:
        for i, dx in enumerate((-22, 28)):
            q = (t * 0.9 + i * 0.45) % 1.0
            ty = -40 + 90 * q * tears
            c.save(); c.translate(dx - 4, ty); c.scale(9, 13)
            c.move_to(0, -1.4); c.curve_to(0.9, -0.2, 0.9, 0.8, 0, 1); c.curve_to(-0.9, 0.8, -0.9, -0.2, 0, -1.4); c.restore()
            c.set_source_rgba(0.55, 0.85, 1.0, 0.95 * tears); c.fill_preserve(); c.set_source_rgba(*INK, 0.8 * tears); c.set_line_width(2.5); c.stroke()
    c.restore()                                                           # end clip
    # water line ripples in front
    for i in range(5):
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(5); c.set_line_cap(1)
        xx = -340 + i * 150 + 20 * math.sin(t * 2 + i)
        c.move_to(xx, 6); c.curve_to(xx + 20, 0, xx + 40, 12, xx + 60, 6); c.stroke()
    c.restore()

def snack_fish(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-40, 0); c.line_to(-62, -18); c.line_to(-62, 18); c.close_path(); fill_stroke(c, (0.55, 0.70, 0.85), lw=4)
    _ell(c, 0, 0, 46, 22); fill_stroke(c, (0.65, 0.80, 0.92), lw=5)
    c.arc(26, -5, 5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.restore()

# ---------------------------------------------------------------- chameleon on a branch
def chameleon(c, x, y, s=1.0, t=0.0, col=(0.40, 0.72, 0.30), look=(0, 0), roll=0.0, tongue=0.0, flip=False):
    """Sitting on a branch at height y (branch top). col = body colour (animate it!). roll = independent eye roll."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    dark = tuple(v * 0.72 for v in col); hi = tuple(min(1, v * 1.18 + 0.05) for v in col)
    c.move_to(80, -40); c.curve_to(170, -40, 190, 30, 150, 50); c.curve_to(120, 66, 100, 30, 130, 22)   # curled tail
    c.curve_to(150, 16, 150, 40, 140, 40)
    c.set_line_cap(1)
    for cc, lw in ((INK, 34), (col, 22)):
        c.set_source_rgb(*cc); c.set_line_width(lw)
        c.move_to(80, -40); c.curve_to(170, -40, 190, 30, 150, 50); c.curve_to(120, 66, 100, 30, 130, 22); c.stroke()
    for dx in (-60, 40):                                                   # feet gripping
        limb(c, [(dx, -40), (dx - 10, -4)], dark, 16)
    c.move_to(-110, -60); c.curve_to(-90, -150, 60, -150, 100, -60); c.curve_to(60, -20, -80, -20, -110, -60); c.close_path()
    fill_stroke(c, col, lw=7)
    for i in range(4):                                                     # stripes
        c.move_to(-60 + i * 40, -120 + 10 * (i % 2)); c.line_to(-50 + i * 40, -50); c.set_source_rgba(*hi, 0.9); c.set_line_width(10); c.stroke()
    c.move_to(-110, -60); c.line_to(-200, -80); c.line_to(-190, -40); c.line_to(-120, -30); c.close_path(); fill_stroke(c, col, lw=7)   # head
    c.move_to(-130, -76); c.line_to(-150, -140); c.line_to(-100, -100); c.close_path(); fill_stroke(c, dark, lw=6)                      # casque
    _ell(c, -150, -66, 30, 30); fill_stroke(c, hi, lw=6)                  # turret eye
    c.arc(-150 + 14 * math.cos(roll) + 6 * look[0], -66 + 14 * math.sin(roll) + 6 * look[1], 9, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    if tongue > 0:
        L = 260 * tongue
        limb(c, [(-198, -60), (-198 - L, -60 - 20 * tongue)], (0.95, 0.50, 0.55), 10)
        c.arc(-198 - L, -60 - 20 * tongue, 16, 0, 2 * math.pi); fill_stroke(c, (0.95, 0.50, 0.55), lw=4)
    c.restore()

def branch(c, x0, x1, y, s=1.0):
    limb(c, [(x0, y), ((x0 + x1) / 2, y - 10 * s), (x1, y + 6 * s)], (0.48, 0.32, 0.20), 30 * s, s)

# ---------------------------------------------------------------- bull
BULL = (0.36, 0.24, 0.20); BULL_D = (0.26, 0.17, 0.15); MUZ = (0.88, 0.70, 0.62)

def bull(c, x, y, s=1.0, t=0.0, walk=0.0, head_down=0.0, look=(-1, 0), blink=False, snort=0.0, chew=0.0, flip=False, angry=0.0):
    """Faces LEFT by default. head_down 0..1 = lowers horns for a charge; snort puffs steam from the nostrils."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    bob = 8 * abs(math.sin(walk))
    for i, dx in enumerate((130, 60, -90, -160)):
        ph = walk + (0 if i % 2 else math.pi); lx = dx + 26 * math.sin(ph)
        col = BULL_D if i in (1, 3) else BULL
        c.rectangle(lx - 26, -190 - bob, 52, 186 + bob - 26 * max(0, math.sin(ph)) * (1 if walk else 0)); fill_stroke(c, col, lw=6)
        _ell(c, lx, -6 - 26 * max(0, math.sin(ph)) * (1 if walk else 0), 30, 11); fill_stroke(c, INK, lw=2)
    c.move_to(190, -290 - bob); c.curve_to(240, -240, 240, -180, 236, -150); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    _ell(c, 236, -146, 12, 18); c.fill()
    _ell(c, 30, -280 - bob, 220, 120); fill_stroke(c, BULL, lw=7)
    _ell(c, -90, -320 - bob, 120, 110); fill_stroke(c, BULL, lw=7)       # shoulder hump
    hd = head_down
    c.save(); c.translate(-190, -300 - bob + 60 * hd); c.rotate(-0.5 * hd)
    for sgn in (-1, 1):                                                    # horns
        c.move_to(sgn * 40 - 20, -70); c.curve_to(sgn * 90 - 20, -90, sgn * 120 - 20, -130, sgn * 100 - 20, -170)
        c.curve_to(sgn * 90 - 20, -120, sgn * 60 - 20, -100, sgn * 20 - 20, -86); c.close_path(); fill_stroke(c, (0.98, 0.94, 0.84), lw=5)
    _ell(c, -20, -20, 92, 86); fill_stroke(c, BULL, lw=7)
    _ell(c, -40, 54, 74, 46); fill_stroke(c, MUZ, lw=6)                  # muzzle (chews)
    for sgn in (-1, 1):
        _ell(c, -40 + sgn * 26, 52, 10, 14); c.set_source_rgb(*INK); c.fill()
    if chew > 0:
        c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(-70, 86 + 4 * math.sin(t * 12)); c.line_to(-10, 86 - 4 * math.sin(t * 12)); c.stroke()
        c.move_to(-90, 80); c.line_to(-120, 74 + 6 * math.sin(t * 6)); c.set_source_rgb(0.45, 0.70, 0.25); c.set_line_width(7); c.stroke()  # grass stalk
    _LIDCOL[0] = BULL
    for dx in (-70, 10):
        eye(c, dx, -40, 20, look=look, blink=blink, lid=0.25 + 0.35 * angry)
    if angry > 0:
        c.set_source_rgb(*INK); c.set_line_width(8); c.set_line_cap(1)
        c.move_to(-96, -74); c.line_to(-44, -60); c.move_to(36, -74); c.line_to(-16, -60); c.stroke()
    if snort > 0:
        for i in range(3):
            q = (snort + i * 0.3) % 1.0
            c.arc(-110 - 90 * q, 70 + 10 * i, 16 + 30 * q, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.8 * (1 - q)); c.fill()
    c.restore()
    c.restore()

def cape(c, x, y, s=1.0, t=0.0, wave=0.0, col=(0.86, 0.12, 0.15)):
    """A cape held at (x, y) (the hand); wave 0..1 amplitude of the flourish."""
    c.save(); c.translate(x, y); c.scale(s, s)
    w = 30 * math.sin(t * 9) * wave
    c.move_to(0, 0); c.line_to(170, -10 + w * 0.3)
    c.curve_to(190 + w, 80, 170 - w, 160, 200 + w, 230); c.curve_to(120, 250 + w * 0.5, 40, 240, -10, 230)
    c.curve_to(10 + w * 0.5, 150, -10, 80, 0, 0); c.close_path(); fill_stroke(c, col, lw=6)
    c.restore()

def bone(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.rectangle(-50, -10, 100, 20)
    for sx in (-50, 50):
        for sy in (-12, 12): c.new_sub_path(); c.arc(sx, sy, 15, 0, 2 * math.pi)
    fill_stroke(c, (1.0, 0.97, 0.88), lw=5)
    c.restore()

def blindfold(c, x, y, s=1.0):
    """A sleep-mask band across Bruno's eyes (x, y = centre of his eyes)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-112, -26, 224, 52); fill_stroke(c, (0.25, 0.25, 0.45), lw=6)
    c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(4)
    for sgn in (-1, 1):
        c.move_to(sgn * 52 - 22, 4); c.curve_to(sgn * 52 - 10, 14, sgn * 52 + 10, 14, sgn * 52 + 22, 4); c.stroke()
    c.restore()

def tear_drop(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(10 * s, 14 * s)
    c.move_to(0, -1.4); c.curve_to(0.9, -0.2, 0.9, 0.8, 0, 1); c.curve_to(-0.9, 0.8, -0.9, -0.2, 0, -1.4); c.restore()
    c.set_source_rgba(0.55, 0.85, 1.0, a); c.fill()

# ---------------------------------------------------------------- cat (orange tabby)
CAT = (0.98, 0.64, 0.30); CAT_D = (0.86, 0.48, 0.20); CAT_W = (1.0, 0.95, 0.88)

def _cat_head(c, s, look, blink, mood):
    for sgn in (-1, 1):                                                   # ears
        c.move_to(sgn * 22 * s, -50 * s); c.line_to(sgn * 58 * s, -96 * s); c.line_to(sgn * 66 * s, -26 * s); c.close_path()
        fill_stroke(c, CAT, lw=5 * s)
        c.move_to(sgn * 30 * s, -52 * s); c.line_to(sgn * 54 * s, -82 * s); c.line_to(sgn * 58 * s, -40 * s); c.close_path()
        c.set_source_rgb(1.0, 0.72, 0.72); c.fill()
    _ell(c, 0, 0, 74 * s, 62 * s); fill_stroke(c, CAT, lw=6 * s)
    for dx in (-14, 0, 14):                                               # tabby stripes
        c.move_to(dx * s, -60 * s); c.line_to(dx * 0.8 * s, -36 * s); c.set_source_rgb(*CAT_D); c.set_line_width(7 * s); c.stroke()
    _ell(c, 0, 26 * s, 34 * s, 22 * s); c.set_source_rgb(*CAT_W); c.fill()
    _LIDCOL[0] = CAT
    for sgn in (-1, 1):
        eye(c, sgn * 28 * s, -8 * s, 15 * s, look=look, blink=blink, lid=0.35 if mood == "smug" else 0.0, s=s)
    c.move_to(-7 * s, 14 * s); c.line_to(7 * s, 14 * s); c.line_to(0, 22 * s); c.close_path(); c.set_source_rgb(0.95, 0.45, 0.55); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(3 * s); c.set_line_cap(1)
    c.move_to(0, 22 * s); c.curve_to(-6 * s, 32 * s, -14 * s, 30 * s, -16 * s, 26 * s); c.move_to(0, 22 * s); c.curve_to(6 * s, 32 * s, 14 * s, 30 * s, 16 * s, 26 * s); c.stroke()
    c.set_line_width(2.5 * s)
    for sgn in (-1, 1):                                                   # whiskers
        for k in (-1, 0, 1):
            c.move_to(sgn * 30 * s, 20 * s + k * 6 * s); c.line_to(sgn * 92 * s, 14 * s + k * 14 * s); c.stroke()

def cat(c, x, y, s=1.0, t=0.0, pose="sit", look=(0, 0), blink=False, mood="calm", rf=0.0, rb=0.0, legs=1.0, lick=0.0):
    """Orange tabby. pose 'sit': (x, y) = the surface it sits on, facing the viewer.
    pose 'fall': (x, y) = body centre, side view facing left; rf / rb = rotation of the front / back half
    (pi = upside down, 0 = feet down) for the righting reflex; legs 0..1 = tucked .. reaching down."""
    c.save(); c.translate(x, y)
    if pose == "sit":
        sw = 0.25 * math.sin(t * 2.2)
        c.set_line_cap(1)                                                 # tail curling round the side
        for cc, lw in ((INK, 34 * s), (CAT, 22 * s)):
            c.set_source_rgb(*cc); c.set_line_width(lw)
            c.move_to(50 * s, -20 * s); c.curve_to(130 * s, -10 * s, 140 * s, -110 * s, (110 + 30 * sw) * s, -150 * s); c.stroke()
        c.move_to(-70 * s, 0); c.curve_to(-90 * s, -110 * s, -50 * s, -170 * s, 0, -170 * s)
        c.curve_to(50 * s, -170 * s, 90 * s, -110 * s, 70 * s, 0); c.close_path(); fill_stroke(c, CAT, lw=6 * s)
        _ell(c, 0, -70 * s, 36 * s, 60 * s); c.set_source_rgb(*CAT_W); c.fill()
        for dx in (-26, 26):                                              # front paws
            lift = -40 * s * lick if dx < 0 else 0
            _ell(c, dx * s, -10 * s + lift, 22 * s, 13 * s); fill_stroke(c, CAT_W, lw=4 * s)
        c.save(); c.translate(0, -215 * s); c.rotate(0.08 * math.sin(t * 1.3)); _cat_head(c, s, look, blink, mood); c.restore()
        c.restore(); return
    # ---- falling / landing, side view facing left: back half then front half, each with its own rotation
    def half(rot, front):
        c.save(); c.rotate(rot)
        ox = -38 * s if front else 38 * s
        for k, dx in enumerate((-20, 14)):                               # two legs per half, reaching "down" (+y)
            lx = ox + dx * s; L = (40 + 46 * legs) * s
            limb(c, [(lx, 10 * s), (lx + (6 if front else -6) * s, 10 * s + L)], CAT, 18 * s, s)
            _ell(c, lx + (6 if front else -6) * s, 14 * s + L, 15 * s, 9 * s); fill_stroke(c, CAT_W, lw=3 * s)
        if not front:
            c.set_line_cap(1)
            for cc, lw in ((INK, 30 * s), (CAT, 18 * s)):
                c.set_source_rgb(*cc); c.set_line_width(lw)
                c.move_to(70 * s, -8 * s); c.curve_to(130 * s, -30 * s, 150 * s, -80 * s, 140 * s, -120 * s); c.stroke()
        _ell(c, ox, 0, 66 * s, 44 * s); fill_stroke(c, CAT, lw=6 * s)
        for dx in (-20, 0, 20):
            c.move_to(ox + dx * s, -40 * s); c.line_to(ox + dx * s, -18 * s); c.set_source_rgb(*CAT_D); c.set_line_width(7 * s); c.stroke()
        if front:
            c.save(); c.translate(-96 * s, -34 * s); c.rotate(-0.15); _cat_head(c, s * 0.82, look, blink, mood); c.restore()
        c.restore()
    half(rb, False); half(rf, True)
    c.restore()
