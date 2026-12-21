# -*- coding: utf-8 -*-
"""Stomach-acid visuals drawn in cairo (used by topics/bo_acid.py via viz=..., options in vopt={...}).

  beaker   - a glass of stomach acid with a zinc nugget fizzing and shrinking. vopt shift=px moves it sideways.
  penny    - an X-ray style tummy with a swallowed coin, then the coin cut open: copper skin, zinc inside eaten away.
  body     - a torso outline with the stomach glowing acid-green; vopt zoom=1 pushes the camera in on the stomach.
  phscale  - the pH scale 0-14 with markers: water 7, coffee 5, lemon/vinegar ~2-3, empty stomach 1-2,
             battery acid below 1. vopt upto=N reveals markers in order (1 water, 2 coffee+lemon, 3 stomach+battery).
  pumps    - a parietal cell with proton pumps pushing H+ into the stomach. vopt million=True: "~1,000,000 x".
  germs    - food germs falling into the acid and popping. vopt protein=True: a protein chain unravelling instead.
  dive     - a camera dive from the stomach into its wall. vopt stage=0 whole stomach, 1 close-up on the mucus layer.
  shield   - cross-section: acid above, the mucus layer, cells below pumping bicarbonate. vopt gradient=True adds the
             pH ruler across the layer (about 1-2 above, about 7 at the cells).
  tiles    - stomach cells sealed edge to edge (tight junctions); acid drops bounce off the seams.
  catch    - the enzyme made "switched off" (pepsinogen) inside the cell and switched on (pepsin) only in the acid.
             vopt knife=True shows the folding-knife comparison.
  conveyor - the lining as a conveyor: new cells rise from pits, old ones are shed. vopt stage=1 shows damage only;
             repair=True shows neighbours sliding over a gap.
  counter  - a calendar ticking through a year with "~100 new linings".
  musket   - Mackinac Island trading post, June 6 1822 (no injury shown). vopt stage=0 the island only.
  window   - Beaumont's patient drawn as a simple outline with a small round opening into the stomach.
             vopt thread=True: food on a silk thread; jar=True: juice digesting meat in a glass.
  book     - Beaumont's 1833 book. vopt years=True adds St. Martin's timeline 1822-1880.
  valve    - food pipe, valve and stomach; acid splashing up = heartburn. vopt stage=1 closed valve only.
  ulcer    - a sore in the stomach wall; vopt stage=1 without bacteria, blame=True crosses out "stress + spicy food".
  drink    - a glass of bacteria broth (Marshall, 1984). vopt nobel=True adds the 2005 Nobel medal.
  hpylori  - the curved germ inside its ammonia cloud. vopt half=True: about half of all people carry it.
  champs   - stomach-acid champions: vulture, bearded vulture, hyena, python. vopt upto=N.
  arecap   - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
ORANGE = (1.00, 0.54, 0.30)
RED = (1.00, 0.36, 0.28)
CYAN = (0.45, 0.85, 1.00)
PINK = (1.00, 0.56, 0.62)
GREEN = (0.71, 0.95, 0.35)     # acid green
TEAL = (0.40, 0.90, 0.75)
GREY = (0.60, 0.64, 0.72)
WHITE = (0.96, 0.97, 1.00)
FLESH = (0.93, 0.52, 0.55)
CELL = (0.98, 0.70, 0.72)
MUCUS = (0.75, 0.92, 1.00)
COPPER = (0.86, 0.50, 0.30)
ZINC = (0.74, 0.77, 0.80)


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()


def _b(c, s, x, y, size, rgba, align="c"):
    _t(c, s, x, y, size, rgba, align=align, font=sc.BODY)


def _rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def _glow(c, x, y, r, col, a):
    if a <= 0 or r <= 0: return
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *col, 0.9 * a); g.add_color_stop_rgba(0.35, *col, 0.35 * a); g.add_color_stop_rgba(1, *col, 0.0)
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill()


def _arrow(c, x0, y0, x1, y1, col, a, lw=6, head=22):
    if a <= 0: return
    c.set_source_rgba(*col, a); c.set_line_width(lw); c.set_line_cap(1)
    c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    ang = math.atan2(y1 - y0, x1 - x0)
    c.move_to(x1 + 4 * math.cos(ang), y1 + 4 * math.sin(ang))
    c.line_to(x1 - head * math.cos(ang - 0.45), y1 - head * math.sin(ang - 0.45))
    c.line_to(x1 - head * math.cos(ang + 0.45), y1 - head * math.sin(ang + 0.45)); c.close_path(); c.fill()


def _bubbles(c, x0, x1, y0, y1, lt, a, n=28, seed=3, col=WHITE, speed=90.0, rmax=9):
    rnd = random.Random(seed)
    for i in range(n):
        bx = rnd.uniform(x0, x1); ph = rnd.uniform(0, 1); r = rnd.uniform(3, rmax); sp = speed * rnd.uniform(0.7, 1.3)
        y = y1 - ((lt * sp + ph * (y1 - y0)) % (y1 - y0))
        wob = 6 * math.sin(lt * 3 + i)
        c.arc(bx + wob, y, r, 0, 2 * math.pi); c.set_source_rgba(*col, 0.55 * a); c.set_line_width(2); c.stroke()


def _cross(c, x, y, s, a):
    c.set_source_rgba(*RED, a); c.set_line_width(10); c.set_line_cap(1)
    c.move_to(x - s, y - s); c.line_to(x + s, y + s); c.move_to(x + s, y - s); c.line_to(x - s, y + s); c.stroke()


# ------------------------------------------------------------------ stomach shape (J-shaped bag), centred on (0, 0)
def _stomach_path(c):
    c.new_path()
    c.move_to(-60, -230)                                  # where the food pipe joins
    c.curve_to(-150, -230, -230, -150, -230, -30)         # big curve (fundus)
    c.curve_to(-230, 120, -120, 220, 40, 220)             # bottom
    c.curve_to(150, 220, 230, 170, 250, 90)               # toward the exit
    c.line_to(300, 60); c.line_to(300, 10)                # exit (pylorus)
    c.curve_to(240, 30, 200, 60, 140, 70)
    c.curve_to(40, 80, -40, 20, -40, -120)                # small curve
    c.curve_to(-40, -170, -30, -200, -20, -230)
    c.close_path()


def _stomach(c, cx, cy, s, a, acid=1.0, lt=0.0, glow=True):
    c.save(); c.translate(cx, cy); c.scale(s, s)
    if glow: _glow(c, 0, 0, 380, GREEN, 0.25 * a * acid)
    _stomach_path(c); c.set_source_rgba(*FLESH, 0.92 * a); c.fill_preserve()
    c.set_source_rgba(0.45, 0.12, 0.16, a); c.set_line_width(7 / s * 1.4); c.stroke()
    # acid pool, sloshing
    c.save(); _stomach_path(c); c.clip()
    lvl = 60 + 8 * math.sin(lt * 1.6)
    c.new_path(); c.move_to(-260, lvl)
    for i in range(0, 581, 20):
        c.line_to(-260 + i, lvl + 10 * math.sin(i * 0.03 + lt * 2.2))
    c.line_to(320, 260); c.line_to(-260, 260); c.close_path()
    c.set_source_rgba(*GREEN, 0.75 * acid * a); c.fill()
    _bubbles(c, -200, 220, lvl + 10, 230, lt, a * acid, n=18, seed=5, speed=40, rmax=7)
    c.restore()
    # food pipe
    c.set_source_rgba(*FLESH, 0.92 * a); c.rectangle(-60, -330, 40, 104); c.fill()
    c.set_source_rgba(0.45, 0.12, 0.16, a); c.set_line_width(5); c.move_to(-60, -330); c.line_to(-60, -228)
    c.move_to(-20, -330); c.line_to(-20, -228); c.stroke()
    c.restore()


# ------------------------------------------------------------------ beaker
def beaker(c, lt, dur, key="cold", labels=True, shift=0):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx = W * 0.5 + shift; top, bot = H * 0.14, H * 0.74; bw = 420
    x0, x1 = cx - bw / 2, cx + bw / 2
    lvl = top + 110
    # liquid
    c.rectangle(x0 + 8, lvl, bw - 16, bot - lvl - 8); c.set_source_rgba(*GREEN, 0.55 * a); c.fill()
    _glow(c, cx, bot - 140, 300, GREEN, 0.35 * a)
    # zinc nugget shrinking
    f = clamp(lt / max(dur, 1.0), 0, 1)
    r = 80 * (1 - 0.75 * f)
    ny = bot - 30 - r
    rnd = random.Random(7)
    c.new_path()
    for i in range(14):
        ang = i / 14 * 2 * math.pi; rr = r * rnd.uniform(0.75, 1.05)
        (c.move_to if i == 0 else c.line_to)(cx + rr * math.cos(ang), ny + rr * 0.8 * math.sin(ang))
    c.close_path(); c.set_source_rgba(*ZINC, a); c.fill_preserve(); c.set_source_rgba(0.4, 0.42, 0.46, a); c.set_line_width(3); c.stroke()
    # fizz from the metal
    rnd2 = random.Random(11)
    for i in range(40):
        ph = rnd2.uniform(0, 1); sp = rnd2.uniform(120, 220); bx = cx + rnd2.uniform(-r, r)
        y = ny - ((lt * sp + ph * 400) % (ny - lvl))
        rr = rnd2.uniform(3, 9)
        c.arc(bx + 10 * math.sin(lt * 4 + i), y, rr, 0, 2 * math.pi); c.set_source_rgba(*WHITE, 0.7 * a); c.set_line_width(2.5); c.stroke()
    # glass
    c.set_source_rgba(*WHITE, 0.85 * a); c.set_line_width(7)
    c.move_to(x0 - 14, top); c.line_to(x0, top + 14); c.line_to(x0, bot); c.line_to(x1, bot); c.line_to(x1, top + 14); c.line_to(x1 + 14, top); c.stroke()
    for i in range(1, 5):
        y = bot - i * (bot - top) / 5.5
        c.set_source_rgba(*WHITE, 0.4 * a); c.set_line_width(3); c.move_to(x1 - 50, y); c.line_to(x1 - 8, y); c.stroke()
    if labels:
        _b(c, "STOMACH ACID", cx, top - 20, 34, (*GREEN, a))
        q = ease_out(prog(lt, 1.0, 1.6))
        _t(c, "ZINC", cx + bw / 2 + 120, ny + 10, 48, (*ZINC, q * a))
        _arrow(c, cx + bw / 2 + 50, ny, cx + r + 20, ny, ZINC, q * a, lw=4, head=16)


# ------------------------------------------------------------------ penny
def penny(c, lt, dur, key="cold", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    # left: x-ray style torso with a coin in the stomach
    lx, ly = W * 0.28, H * 0.44
    c.save(); c.translate(lx, ly)
    c.new_path(); c.move_to(-180, -300); c.curve_to(-220, -100, -210, 120, -160, 300); c.line_to(160, 300)
    c.curve_to(210, 120, 220, -100, 180, -300); c.close_path()
    c.set_source_rgba(0.10, 0.16, 0.22, a); c.fill_preserve(); c.set_source_rgba(*CYAN, 0.5 * a); c.set_line_width(4); c.stroke()
    for i in range(6):   # ribs
        y = -240 + i * 46
        c.set_source_rgba(*CYAN, 0.25 * a); c.set_line_width(8)
        c.move_to(-170, y + 10); c.curve_to(-100, y - 20, -40, y - 10, -10, y); c.stroke()
        c.move_to(170, y + 10); c.curve_to(100, y - 20, 40, y - 10, 10, y); c.stroke()
    c.restore()
    _stomach(c, lx - 10, ly + 70, 0.42, 0.55 * a, acid=0.6, lt=lt, glow=False)
    c.arc(lx - 30, ly + 110, 22, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    _glow(c, lx - 30, ly + 110, 60, WHITE, 0.6 * a)
    # right: the coin, cut open
    q = ease_out(prog(lt, 0.8, 1.6))
    rx, ry, R = W * 0.68, H * 0.42, 200
    c.arc(rx, ry, R, 0, 2 * math.pi); c.set_source_rgba(*COPPER, q * a); c.fill()
    c.arc(rx, ry, R - 16, 0, 2 * math.pi); c.set_source_rgba(*ZINC, q * a); c.fill()
    eat = ease(prog(lt, 1.6, 4.0))
    rnd = random.Random(4)
    for i in range(26):
        ang = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(0, R - 40); pr = rnd.uniform(14, 46) * eat
        c.arc(rx + d * math.cos(ang), ry + d * math.sin(ang), pr, 0, 2 * math.pi)
        c.set_source_rgba(0.16, 0.18, 0.12, q * a); c.fill()
    if labels:
        _b(c, "a swallowed coin", lx, ly - 340, 34, (*sc.SUB, a))
        _t(c, "COPPER SKIN", rx + R + 30, ry - R + 30, 40, (*COPPER, q * a), align="l")
        _t(c, "ZINC INSIDE", rx + R + 30, ry + 10, 40, (*ZINC, q * a), align="l")
        _t(c, "EATEN AWAY", rx, ry + R + 80, 56, (*GREEN, eat * q * a))


# ------------------------------------------------------------------ body
def body(c, lt, dur, key="cold", labels=True, zoom=0):
    a = ease_out(prog(lt, 0.0, 0.5))
    z = 1.0 + (0.9 * ease(prog(lt, 0.0, max(dur, 1.0))) if zoom else 0.12 * ease(prog(lt, 0.0, max(dur, 1.0))))
    c.save(); c.translate(W * 0.5, H * 0.46); c.scale(z, z); c.translate(-W * 0.5, -H * 0.46 - (40 * (z - 1) if zoom else 0))
    cx, cy = W * 0.5, H * 0.46
    # torso silhouette
    c.new_path(); c.move_to(cx - 90, cy - 420); c.line_to(cx + 90, cy - 420)
    c.curve_to(cx + 150, cy - 360, cx + 330, cy - 360, cx + 340, cy - 250)
    c.curve_to(cx + 330, cy - 50, cx + 260, cy + 150, cx + 250, cy + 420)
    c.line_to(cx - 250, cy + 420); c.curve_to(cx - 260, cy + 150, cx - 330, cy - 50, cx - 340, cy - 250)
    c.curve_to(cx - 330, cy - 360, cx - 150, cy - 360, cx - 90, cy - 420); c.close_path()
    c.set_source_rgba(0.14, 0.16, 0.24, a); c.fill_preserve(); c.set_source_rgba(*GREY, 0.6 * a); c.set_line_width(4); c.stroke()
    # heart (small, for scale)
    hx, hy = cx + 40, cy - 190
    c.save(); c.translate(hx, hy); c.scale(1.0, 1.0)
    c.move_to(0, 30); c.curve_to(-60, -10, -40, -60, 0, -30); c.curve_to(40, -60, 60, -10, 0, 30); c.close_path()
    beat = 1 + 0.06 * max(0, math.sin(lt * 7.5))
    c.restore()
    c.save(); c.translate(hx, hy); c.scale(beat, beat)
    c.move_to(0, 30); c.curve_to(-60, -10, -40, -60, 0, -30); c.curve_to(40, -60, 60, -10, 0, 30); c.close_path()
    c.set_source_rgba(*RED, 0.8 * a); c.fill(); c.restore()
    _stomach(c, cx + 10, cy + 40, 0.55, a, acid=1.0, lt=lt)
    c.restore()
    if labels and not zoom:
        q = ease_out(prog(lt, 0.8, 1.4))
        _t(c, "~1.5 LITRES", W * 0.80, H * 0.40, 72, (*GREEN, q * a))
        _b(c, "of stomach juice a day", W * 0.80, H * 0.40 + 60, 34, (*sc.INK, q * a))
        _b(c, "heart", cx + 40 + 90, cy - 190, 30, (*sc.SUB, q * a), align="l")


# ------------------------------------------------------------------ pH scale
PH_MARKS = [  # (pH, label, colour, group)
    (7.0, "PURE WATER  7", CYAN, 1),
    (5.0, "BLACK COFFEE  ~5", GOLD, 2),
    (2.4, "LEMON, VINEGAR  2-3", (1.0, 0.92, 0.35), 2),
    (1.5, "EMPTY STOMACH  1-2", GREEN, 3),
    (0.8, "BATTERY ACID  <1", RED, 3),
]


def phscale(c, lt, dur, key="hour", labels=True, upto=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, y = W * 0.10, W * 0.90, H * 0.62
    for i in range(14):
        f = i / 13.0
        col = (1.0 if f < 0.5 else lerp(1.0, 0.3, (f - 0.5) * 2),
               lerp(0.25, 1.0, f * 2) if f < 0.5 else lerp(1.0, 0.45, (f - 0.5) * 2), lerp(0.2, 1.0, f))
        xx = lerp(x0, x1, i / 14.0)
        c.rectangle(xx, y - 40, (x1 - x0) / 14.0 - 4, 80); c.set_source_rgba(*col, 0.85 * a); c.fill()
    if labels:
        for i in range(15):
            _b(c, str(i), lerp(x0, x1, i / 14.0), y + 90, 32, (*sc.SUB, a))
        _b(c, "<  MORE ACIDIC", x0, y + 150, 32, (*RED, a), align="l")
        _b(c, "NEUTRAL", lerp(x0, x1, 0.5), y + 150, 32, (*sc.INK, a))
        _b(c, "BASIC  >", x1, y + 150, 32, (*CYAN, a), align="r")
        _b(c, "each step down = 10x more acidic", W / 2, H * 0.06, 32, (*sc.SUB, a))
    rows = {7.0: 0, 5.0: 1, 2.4: 2, 1.5: 3, 0.8: 4}
    shown = [m for m in PH_MARKS if upto is None or m[3] <= upto]
    for k, (ph, lab, col, g) in enumerate(shown):
        new = upto is not None and g == upto
        q = ease_out(prog(lt, 0.4 + 0.5 * k, 1.0 + 0.5 * k)) if (upto is None or new) else a
        xx = lerp(x0, x1, ph / 14.0)
        ty = y - 90 - 78 * rows[ph]
        c.set_source_rgba(*col, q); c.set_line_width(4); c.move_to(xx, y - 44); c.line_to(xx, ty + 10); c.stroke()
        c.arc(xx, y - 44, 9, 0, 2 * math.pi); c.fill()
        c.move_to(xx, ty + 10); c.line_to(xx + 24, ty + 10); c.stroke()
        if labels: _t(c, lab, xx + 34, ty + 24, 38, (*col, q), align="l")


# ------------------------------------------------------------------ pumps (parietal cell)
def pumps(c, lt, dur, key="hour", labels=True, million=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    wall = H * 0.56
    # stomach side (top), blood side (bottom)
    c.rectangle(0, 0, W, wall); c.set_source_rgba(*GREEN, 0.10 * a); c.fill()
    c.rectangle(0, wall, W, H * 0.30); c.set_source_rgba(*RED, 0.08 * a); c.fill()
    # the cell
    cx, cy = W * 0.5, wall + 10
    c.save(); c.translate(cx, cy); c.scale(1.6, 1.0); c.arc(0, 0, 200, math.pi, 2 * math.pi); c.restore()
    c.close_path(); c.set_source_rgba(*CELL, 0.9 * a); c.fill_preserve(); c.set_source_rgba(0.5, 0.2, 0.25, a); c.set_line_width(5); c.stroke()
    c.arc(cx, cy - 80, 50, 0, 2 * math.pi); c.set_source_rgba(0.55, 0.25, 0.45, a); c.fill()
    # pumps along the top edge
    for i in range(7):
        ang = math.pi + (i + 1) / 8 * math.pi
        px, py = cx + 320 * math.cos(ang), cy + 200 * math.sin(ang)
        c.save(); c.translate(px, py); c.rotate(ang + math.pi / 2)
        spin = lt * 4 + i
        c.rectangle(-16, -16, 32, 32); c.set_source_rgba(*GOLD, a); c.fill()
        c.restore()
        # H+ shooting out
        for k in range(3):
            f = ((lt * 0.8 + k / 3.0 + i * 0.13) % 1.0)
            hx = px + math.cos(ang) * 260 * f; hy = py + math.sin(ang) * 260 * f
            _t(c, "H+", hx, hy + 12, 30, (*GREEN, a * (1 - f)))
    if labels:
        _t(c, "PARIETAL CELL", cx, cy + 120, 44, (*sc.INK, a))
        _b(c, "STOMACH", W * 0.08, H * 0.12, 34, (*GREEN, a), align="l")
        _b(c, "BLOOD SIDE", W * 0.08, wall + 60, 34, (*PINK, a), align="l")
        _b(c, "proton pumps", cx + 380, cy - 220, 32, (*GOLD, a), align="l")
        if million:
            q = ease_out(prog(lt, 0.8, 1.6))
            _t(c, "~1,000,000 x", W * 0.80, H * 0.24, 80, (*GREEN, q * a))
            _b(c, "more acid than in your blood", W * 0.80, H * 0.24 + 56, 32, (*sc.INK, q * a))


# ------------------------------------------------------------------ germs
def germs(c, lt, dur, key="hour", labels=True, protein=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    pool = H * 0.52
    c.rectangle(W * 0.12, pool, W * 0.76, H * 0.26); c.set_source_rgba(*GREEN, 0.45 * a); c.fill()
    _bubbles(c, W * 0.14, W * 0.86, pool + 10, H * 0.77, lt, a, n=30, seed=9, speed=50)
    if not protein:
        rnd = random.Random(2)
        for i in range(12):
            gx = rnd.uniform(W * 0.18, W * 0.82); ph = rnd.uniform(0, 1)
            f = (lt * 0.35 + ph) % 1.0
            gy = lerp(H * 0.06, pool + 80, f)
            if gy < pool:
                c.save(); c.translate(gx, gy); c.rotate(lt + i)
                c.save(); c.scale(1.6, 1.0); c.arc(0, 0, 18, 0, 2 * math.pi); c.restore()
                c.set_source_rgba(0.55, 0.85, 0.40, a); c.fill()
                for k in range(6):
                    ang = k / 6 * 2 * math.pi
                    c.move_to(26 * math.cos(ang), 16 * math.sin(ang)); c.line_to(40 * math.cos(ang), 26 * math.sin(ang))
                c.set_source_rgba(0.55, 0.85, 0.40, a); c.set_line_width(3); c.stroke(); c.restore()
            else:
                pop = clamp((gy - pool) / 80, 0, 1)
                for k in range(8):
                    ang = k / 8 * 2 * math.pi
                    c.arc(gx + 40 * pop * math.cos(ang), pool + 10 + 40 * pop * math.sin(ang), 5 * (1 - pop), 0, 2 * math.pi)
                    c.set_source_rgba(0.55, 0.85, 0.40, a * (1 - pop)); c.fill()
        if labels:
            _t(c, "GERMS IN YOUR FOOD", W / 2, H * 0.10, 48, (*sc.INK, a))
            _t(c, "ACID", W * 0.84, pool + 70, 48, (*GREEN, a), align="r")
    else:
        u = ease(prog(lt, 0.6, 3.0))
        n = 18
        c.new_path()
        for i in range(n * 8 + 1):
            f = i / (n * 8.0)
            xx = lerp(W * 0.22, W * 0.78, f)
            yy = H * 0.30 + (1 - u) * 90 * math.sin(f * 40) + (1 - u) * 60 * math.cos(f * 13)
            xx = lerp(W * 0.42 + 120 * math.cos(f * 30) * (1 - u), xx, u)
            (c.move_to if i == 0 else c.line_to)(xx, yy)
        c.set_source_rgba(*GOLD, a); c.set_line_width(7); c.stroke()
        if labels:
            _t(c, "A FOOD PROTEIN", W / 2, H * 0.10, 48, (*sc.INK, a))
            _t(c, "UNFOLDED BY ACID", W / 2, H * 0.46, 44, (*GREEN, u * a))


# ------------------------------------------------------------------ dive (camera move into the wall)
def dive(c, lt, dur, key="week", labels=True, stage=0):
    a = ease_out(prog(lt, 0.0, 0.5))
    if stage == 0:
        z = 1.0 + 0.25 * ease(prog(lt, 0, max(dur, 1)))
        c.save(); c.translate(W / 2, H * 0.45); c.scale(z, z)
        _stomach(c, 0, 0, 1.0, a, lt=lt)
        c.restore()
        if labels:
            _t(c, "MUSCLE AND LIVING CELLS", W * 0.5, H * 0.08, 44, (*sc.INK, a))
            _t(c, "+ ACID", W * 0.5, H * 0.80, 48, (*GREEN, a))
        return
    # stage 1: zoom from the wall into the layers
    z = ease(prog(lt, 0.0, 2.2))
    c.save(); c.translate(W / 2, H * 0.45); c.scale(1 + 5 * (1 - z) * 0, 1)
    c.restore()
    s0 = lerp(3.2, 1.0, z)
    c.save(); c.translate(W * 0.5, H * 0.45); c.scale(s0, s0); c.translate(-W * 0.5, -H * 0.45)
    _layers(c, lt, a, labels and z > 0.9)
    c.restore()


def _layers(c, lt, a, labels, gradient=False):
    acid_bot = H * 0.36; muc_bot = H * 0.48; cell_bot = H * 0.70
    c.rectangle(0, 0, W, acid_bot); c.set_source_rgba(*GREEN, 0.55 * a); c.fill()
    _bubbles(c, 0, W, 10, acid_bot - 10, lt, a, n=26, seed=12, speed=40)
    # mucus gel
    c.new_path(); c.move_to(0, acid_bot)
    for i in range(0, W + 1, 30): c.line_to(i, acid_bot + 8 * math.sin(i * 0.02 + lt * 1.5))
    c.line_to(W, muc_bot); c.line_to(0, muc_bot); c.close_path()
    c.set_source_rgba(*MUCUS, 0.45 * a); c.fill()
    # cells
    cw = 120
    for i in range(int(W / cw) + 1):
        x = i * cw
        _rrect(c, x + 4, muc_bot + 4, cw - 8, cell_bot - muc_bot - 8, 18); c.set_source_rgba(*CELL, 0.95 * a); c.fill()
        c.arc(x + cw / 2, muc_bot + (cell_bot - muc_bot) * 0.62, 16, 0, 2 * math.pi); c.set_source_rgba(0.55, 0.25, 0.45, a); c.fill()
    if labels:
        _t(c, "ACID", W * 0.06, acid_bot - 40, 48, (*(0.1, 0.2, 0.05), a), align="l")
        _t(c, "MUCUS (ABOUT AS THIN AS PAPER)", W * 0.06, muc_bot - 22, 40, (*WHITE, a), align="l")
        _t(c, "YOUR CELLS", W * 0.06, cell_bot + 56, 44, (*CELL, a), align="l")


# ------------------------------------------------------------------ shield
def shield(c, lt, dur, key="week", labels=True, gradient=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    _layers(c, lt, a, labels)
    acid_bot = H * 0.36; muc_bot = H * 0.48
    # bicarbonate rising from the cells into the gel
    rnd = random.Random(21)
    for i in range(30):
        x = rnd.uniform(40, W - 40); ph = rnd.uniform(0, 1)
        f = (lt * 0.5 + ph) % 1.0
        y = lerp(muc_bot + 10, acid_bot + 6, f)
        c.arc(x, y, 7, 0, 2 * math.pi); c.set_source_rgba(*CYAN, a * (1 - f) * 0.9); c.fill()
    # acid drops being cancelled at the top of the gel
    for i in range(18):
        x = rnd.uniform(40, W - 40); ph = rnd.uniform(0, 1)
        f = (lt * 0.6 + ph) % 1.0
        y = lerp(acid_bot - 90, acid_bot + 20, f)
        c.arc(x, y, 6, 0, 2 * math.pi); c.set_source_rgba(*GREEN, a * (1 - f)); c.fill()
    if labels:
        q = ease_out(prog(lt, 0.6, 1.2))
        _t(c, "BICARBONATE (LIKE BAKING SODA)", W * 0.45, muc_bot - 22, 32, (*CYAN, q * a), align="l")
    if gradient:
        q = ease_out(prog(lt, 0.4, 1.2))
        gx = W * 0.80; gy0 = H * 0.06; gy1 = H * 0.66
        g = cairo.LinearGradient(0, gy0, 0, gy1)
        g.add_color_stop_rgba(0, *GREEN, q * a); g.add_color_stop_rgba(0.5, *GREEN, q * a)
        g.add_color_stop_rgba(0.75, *CYAN, q * a); g.add_color_stop_rgba(1, *CYAN, q * a)
        _rrect(c, gx, gy0, 60, gy1 - gy0, 26); c.set_source(g); c.fill()
        _rrect(c, gx - 8, gy0 + 40, 320, 110, 24); c.set_source_rgba(0, 0, 0, 0.5 * q * a); c.fill()
        _t(c, "pH 1-2", gx + 80, gy0 + 118, 64, (*GREEN, q * a), align="l")
        _rrect(c, gx - 8, gy1 - 140, 320, 110, 24); c.set_source_rgba(0, 0, 0, 0.5 * q * a); c.fill()
        _t(c, "pH ~7", gx + 80, gy1 - 62, 64, (*CYAN, q * a), align="l")


# ------------------------------------------------------------------ tiles
def tiles(c, lt, dur, key="week", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, y0, s, n, m = W * 0.18, H * 0.34, 150, 8, 3
    for i in range(n):
        for j in range(m):
            _rrect(c, x0 + i * s, y0 + j * s, s - 10, s - 10, 22); c.set_source_rgba(*CELL, 0.95 * a); c.fill()
    seal = ease_out(prog(lt, 0.4, 1.4))
    c.set_source_rgba(*GOLD, seal * a); c.set_line_width(8)
    for i in range(1, n):
        c.move_to(x0 + i * s - 5, y0); c.line_to(x0 + i * s - 5, y0 + m * s - 10)
    for j in range(1, m):
        c.move_to(x0, y0 + j * s - 5); c.line_to(x0 + n * s - 10, y0 + j * s - 5)
    c.stroke()
    rnd = random.Random(5)
    for i in range(10):
        dx = x0 + rnd.randint(1, n - 1) * s - 5; ph = rnd.uniform(0, 1)
        f = (lt * 0.7 + ph) % 1.0
        y = lerp(H * 0.06, y0 - 10, min(1, f * 1.4)) if f < 0.72 else lerp(y0 - 10, y0 - 120, (f - 0.72) / 0.28)
        c.arc(dx, y, 11, 0, 2 * math.pi); c.set_source_rgba(*GREEN, a); c.fill()
    if labels:
        _t(c, "SEALED EDGE TO EDGE", W / 2, y0 + m * s + 70, 52, (*GOLD, seal * a))


# ------------------------------------------------------------------ catch (pepsinogen -> pepsin)
def _pac(c, x, y, r, mouth, col, a):
    c.move_to(x, y); c.arc(x, y, r, mouth, 2 * math.pi - mouth); c.close_path(); c.set_source_rgba(*col, a); c.fill()


def catch(c, lt, dur, key="week", labels=True, knife=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    if knife:
        f = ease(prog(lt, 0.6, 2.0))
        cx, cy = W * 0.5, H * 0.42
        c.save(); c.translate(cx - 280, cy); c.scale(2.0, 2.0)
        _rrect(c, -10, -34, 300, 68, 30); c.set_source_rgba(0.42, 0.30, 0.22, a); c.fill()
        c.rotate(-math.pi * (1 - f))
        c.new_path(); c.move_to(0, -24); c.line_to(300, -10); c.line_to(330, 0); c.line_to(0, 22); c.close_path()
        c.set_source_rgba(*ZINC, a); c.fill(); c.restore()
        if labels:
            _t(c, "CLOSED IN THE DRAWER", W * 0.5, H * 0.18, 44, (*sc.SUB, a * (1 - f)))
            _t(c, "OPEN ONLY IN THE ACID", W * 0.5, H * 0.18, 44, (*GREEN, a * f))
        return
    # left: inside the cell, enzyme folded shut (a closed circle with a lid)
    lx, rx, cy = W * 0.28, W * 0.72, H * 0.42
    _rrect(c, lx - 300, cy - 260, 600, 520, 60); c.set_source_rgba(*CELL, 0.20 * a); c.fill_preserve()
    c.set_source_rgba(*CELL, 0.8 * a); c.set_line_width(5); c.stroke()
    c.rectangle(rx - 300, cy - 260, 600, 520); c.set_source_rgba(*GREEN, 0.25 * a); c.fill()
    _bubbles(c, rx - 290, rx + 290, cy - 250, cy + 250, lt, a, n=14, seed=4, speed=40)
    _pac(c, lx, cy, 90, 0.02, GREY, a)
    c.arc(lx + 60, cy, 26, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill()    # the "lid" blocking the mouth
    # moving across
    f = ease(prog(lt, 0.8, 2.2))
    mouth = 0.6 * abs(math.sin(lt * 5)) * f
    ex = lerp(lx, rx, f)
    if f > 0.02:
        _pac(c, ex, cy + 0, 90, mouth + 0.02, GREEN if f > 0.9 else GREY, a)
    if labels:
        _t(c, "INSIDE THE CELL", lx, cy - 300, 40, (*CELL, a))
        _b(c, "made switched OFF", lx, cy + 170, 34, (*sc.INK, a))
        _t(c, "IN THE ACID", rx, cy - 300, 40, (*GREEN, a))
        _b(c, "switched ON", rx, cy + 170, 34, (*GREEN, f * a))


# ------------------------------------------------------------------ conveyor (lining renewal)
def conveyor(c, lt, dur, key="year", labels=True, stage=2, repair=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    base = H * 0.62; cw = 110; n = 15
    c.rectangle(0, 0, W, base - 210); c.set_source_rgba(*GREEN, 0.30 * a); c.fill()
    shift = (lt * 26) % cw if stage == 2 and not repair else 0
    for i in range(-1, n + 1):
        x = i * cw + W * 0.04
        # pits every 4 cells
        if i % 4 == 0:
            c.rectangle(x, base - 60, cw - 6, 200); c.set_source_rgba(0.30, 0.10, 0.14, a); c.fill()
            if stage == 2:
                for k in range(3):
                    f = ((lt * 0.4 + k / 3.0) % 1.0)
                    yy = lerp(base + 120, base - 40, f)
                    c.arc(x + cw / 2, yy, 20 + 10 * f, 0, 2 * math.pi); c.set_source_rgba(*TEAL, a * 0.9); c.fill()
            continue
        if repair and i in (6, 7):
            continue
        dmg = 0.0
        if stage == 1 or (i % 4 == 3):
            dmg = 0.5 + 0.5 * math.sin(i * 1.7)
        h = 200
        _rrect(c, x + 3, base - h, cw - 6, h, 18)
        col = (lerp(CELL[0], 0.55, dmg * 0.6), lerp(CELL[1], 0.45, dmg * 0.6), lerp(CELL[2], 0.40, dmg * 0.6))
        c.set_source_rgba(*col, a); c.fill()
        if dmg > 0.6:
            c.set_source_rgba(0.3, 0.15, 0.1, a); c.set_line_width(3)
            c.move_to(x + 20, base - h + 30); c.line_to(x + 50, base - h + 70); c.line_to(x + 30, base - h + 110); c.stroke()
    if stage == 2 and not repair:
        # old cells peeling off into the acid
        rnd = random.Random(8)
        for k in range(6):
            ph = rnd.uniform(0, 1); x = rnd.uniform(W * 0.1, W * 0.9)
            f = (lt * 0.25 + ph) % 1.0
            c.save(); c.translate(x, lerp(base - 230, H * 0.06, f)); c.rotate(f * 3)
            _rrect(c, -40, -60, 80, 120, 14); c.set_source_rgba(*CELL, a * (1 - f) * 0.8); c.fill(); c.restore()
    if repair:
        f = ease(prog(lt, 0.6, 2.8))
        gx0 = 6 * cw + W * 0.04
        for side in (0, 1):
            x = gx0 - cw + side * (cw * 3) + (1 if side == 0 else -1) * f * cw * 0.9
            _rrect(c, x + 3, base - 200, cw * (1 + 0.4 * f) - 6, 200, 18); c.set_source_rgba(*TEAL, a * 0.9); c.fill()
    if labels:
        if stage == 1:
            _t(c, "DAMAGED EVERY DAY", W / 2, H * 0.12, 52, (*RED, a))
        elif repair:
            _t(c, "NEIGHBOURS SLIDE OVER THE GAP", W / 2, H * 0.12, 48, (*TEAL, a))
        else:
            _t(c, "NEW CELLS RISE FROM THE PITS", W * 0.5, base + 190, 40, (*TEAL, a))
            _t(c, "OLD CELLS ARE SHED", W * 0.5, H * 0.12, 44, (*CELL, a))


# ------------------------------------------------------------------ counter
def counter(c, lt, dur, key="year", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    f = ease(prog(lt, 0.3, max(dur - 1.0, 1.5)))
    day = int(1 + 364 * f)
    cx, cy = W * 0.33, H * 0.42
    _rrect(c, cx - 220, cy - 240, 440, 480, 40); c.set_source_rgba(*WHITE, 0.92 * a); c.fill()
    _rrect(c, cx - 220, cy - 240, 440, 120, 40); c.set_source_rgba(*RED, a); c.fill()
    c.rectangle(cx - 220, cy - 160, 440, 40); c.fill()
    _t(c, "DAY", cx, cy - 160, 54, (1, 1, 1, a))
    _t(c, str(day), cx, cy + 120, 200, (0.1, 0.1, 0.14, a))
    lin = int(day / 3.6)
    _t(c, str(lin), W * 0.70, H * 0.44, 220, (*GREEN, a))
    if labels:
        _t(c, "NEW STOMACH LININGS", W * 0.70, H * 0.44 + 90, 44, (*sc.INK, a))
        _b(c, "(about one every 3-4 days)", W * 0.70, H * 0.44 + 150, 32, (*sc.SUB, a))


# ------------------------------------------------------------------ musket (Mackinac Island, 1822)
def musket(c, lt, dur, key="k1000", labels=True, stage=1):
    a = ease_out(prog(lt, 0.0, 0.5))
    # lake and island
    hz = H * 0.58
    g = cairo.LinearGradient(0, 0, 0, hz)
    g.add_color_stop_rgba(0, 0.12, 0.16, 0.30, a); g.add_color_stop_rgba(1, 0.80, 0.55, 0.35, a)
    c.rectangle(0, 0, W, hz); c.set_source(g); c.fill()
    c.rectangle(0, hz, W, H - hz); c.set_source_rgba(0.10, 0.20, 0.30, a); c.fill()
    for i in range(8):
        y = hz + 30 + i * 26
        c.set_source_rgba(1, 0.8, 0.6, 0.15 * a); c.set_line_width(3)
        c.move_to(W * 0.2 + 30 * math.sin(lt + i), y); c.line_to(W * 0.8 + 30 * math.sin(lt + i), y); c.stroke()
    c.new_path(); c.move_to(W * 0.10, hz); c.curve_to(W * 0.25, hz - 200, W * 0.70, hz - 220, W * 0.92, hz); c.close_path()
    c.set_source_rgba(0.10, 0.12, 0.10, a); c.fill()
    # fort and trading post
    fx = W * 0.58
    c.rectangle(fx - 140, hz - 230, 280, 80); c.set_source_rgba(0.85, 0.82, 0.74, a); c.fill()
    for k in range(6):
        c.rectangle(fx - 140 + k * 56, hz - 250, 30, 22); c.fill()
    hx = W * 0.32
    c.rectangle(hx - 90, hz - 150, 180, 90); c.set_source_rgba(0.40, 0.26, 0.18, a); c.fill()
    c.new_path(); c.move_to(hx - 110, hz - 150); c.line_to(hx, hz - 220); c.line_to(hx + 110, hz - 150); c.close_path(); c.fill()
    if stage != 0:
        f = prog(lt, 1.2, 1.6)
        if 0 < f < 1:
            _glow(c, hx + 60, hz - 110, 240 * (1 - f) + 40, (1.0, 0.9, 0.6), (1 - f) * a)
    if labels:
        _t(c, "MACKINAC ISLAND", W * 0.5, H * 0.12, 54, (*sc.INK, a))
        q = ease_out(prog(lt, 0.6, 1.2))
        _t(c, "JUNE 6, 1822", W * 0.5, H * 0.12 + 76, 60, (*GOLD, q * a))
        _b(c, "trading post", hx, hz - 240, 30, (*sc.SUB, a))
        _b(c, "fort", fx, hz - 270, 30, (*sc.SUB, a))


# ------------------------------------------------------------------ window (Beaumont's patient, schematic)
def window(c, lt, dur, key="k1000", labels=True, thread=False, jar=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy = W * 0.34, H * 0.46
    # torso outline (side-on, simple)
    c.new_path(); c.move_to(cx - 150, cy - 330); c.curve_to(cx - 210, cy - 100, cx - 200, cy + 200, cx - 140, cy + 340)
    c.line_to(cx + 170, cy + 340); c.curve_to(cx + 230, cy + 160, cx + 230, cy - 120, cx + 160, cy - 330); c.close_path()
    c.set_source_rgba(0.85, 0.68, 0.55, 0.9 * a); c.fill_preserve(); c.set_source_rgba(0.3, 0.2, 0.15, a); c.set_line_width(5); c.stroke()
    _stomach(c, cx + 20, cy + 30, 0.42, a * 0.85, lt=lt, glow=False)
    ox, oy = cx + 175, cy - 10
    c.arc(ox, oy, 34, 0, 2 * math.pi); c.set_source_rgba(0.35, 0.08, 0.10, a); c.fill()
    c.arc(ox, oy, 34, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.set_line_width(5); c.stroke()
    if labels:
        q = ease_out(prog(lt, 0.4, 1.0))
        _t(c, "AN OPENING INTO THE STOMACH", W * 0.70, H * 0.14, 42, (*GOLD, q * a))
        _arrow(c, W * 0.62, H * 0.18, ox + 50, oy - 30, GOLD, q * a, lw=4)
    if thread:
        f = 0.5 + 0.5 * math.sin(lt * 0.9)
        tx = ox + 60 + 260 * (1 - f)
        c.set_source_rgba(*WHITE, a); c.set_line_width(3); c.move_to(W * 0.86, H * 0.10); c.curve_to(W * 0.80, H * 0.30, tx + 60, oy - 40, tx, oy); c.stroke()
        c.arc(tx, oy + 18, 22, 0, 2 * math.pi); c.set_source_rgba(0.75, 0.35, 0.30, a); c.fill()
        if labels:
            _b(c, "food on a silk thread", W * 0.70, H * 0.74, 34, (*sc.INK, a))
    if jar:
        q = ease_out(prog(lt, 0.4, 1.2))
        jx, jy = W * 0.76, H * 0.50
        c.rectangle(jx - 110, jy - 140, 220, 280); c.set_source_rgba(*GREEN, 0.35 * q * a); c.fill()
        c.set_source_rgba(*WHITE, q * a); c.set_line_width(5)
        c.move_to(jx - 110, jy - 160); c.line_to(jx - 110, jy + 140); c.line_to(jx + 110, jy + 140); c.line_to(jx + 110, jy - 160); c.stroke()
        m = 1 - 0.7 * ease(prog(lt, 1.0, max(dur, 2.0)))
        c.arc(jx, jy + 60, 54 * m, 0, 2 * math.pi); c.set_source_rgba(0.75, 0.35, 0.30, q * a); c.fill()
        if labels:
            _b(c, "stomach juice digests meat in a glass", jx, jy + 210, 32, (*sc.INK, q * a))


# ------------------------------------------------------------------ book
def book(c, lt, dur, key="k1000", labels=True, years=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    bx, by = W * 0.30, H * 0.44
    c.save(); c.translate(bx, by); c.rotate(-0.06)
    _rrect(c, -230, -300, 460, 600, 18); c.set_source_rgba(0.42, 0.24, 0.16, a); c.fill()
    _rrect(c, -205, -275, 410, 550, 12); c.set_source_rgba(0.93, 0.88, 0.76, a); c.fill()
    _t(c, "EXPERIMENTS", 0, -170, 44, (0.2, 0.12, 0.08, a))
    _b(c, "and Observations on the", 0, -120, 26, (0.3, 0.2, 0.15, a))
    _t(c, "GASTRIC JUICE", 0, -60, 44, (0.2, 0.12, 0.08, a))
    _b(c, "and the Physiology of Digestion", 0, -14, 24, (0.3, 0.2, 0.15, a))
    c.set_source_rgba(0.3, 0.2, 0.15, a); c.set_line_width(2); c.move_to(-120, 40); c.line_to(120, 40); c.stroke()
    _b(c, "by William Beaumont", 0, 90, 28, (0.3, 0.2, 0.15, a))
    _t(c, "1833", 0, 200, 54, (0.2, 0.12, 0.08, a))
    c.restore()
    if years:
        q = ease_out(prog(lt, 0.4, 1.4))
        x0, x1, y = W * 0.56, W * 0.92, H * 0.46
        c.set_source_rgba(*GREY, q * a); c.set_line_width(5); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
        f = ease(prog(lt, 0.8, 3.0))
        c.set_source_rgba(*GOLD, q * a); c.set_line_width(12); c.move_to(x0, y); c.line_to(lerp(x0, x1, f), y); c.stroke()
        _t(c, "1822", x0, y + 70, 48, (*sc.INK, q * a))
        _t(c, "1880", x1, y + 70, 48, (*sc.INK, q * f * a))
        _t(c, "NEARLY 60 MORE YEARS", (x0 + x1) / 2, y - 60, 44, (*GOLD, f * a))


# ------------------------------------------------------------------ valve (heartburn)
def valve(c, lt, dur, key="million", labels=True, stage=2):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy = W * 0.46, H * 0.56
    _stomach(c, cx, cy, 0.85, a, lt=lt, glow=stage != 1)
    px = cx - 40 * 0.85; ptop = H * 0.02; pbot = cy - 230 * 0.85
    c.rectangle(px - 20, ptop, 34, pbot - ptop); c.set_source_rgba(*FLESH, 0.8 * a); c.fill()
    open_ = 0 if stage == 1 else 0.5 + 0.5 * math.sin(lt * 2.0)
    c.set_source_rgba(*GOLD, a); c.set_line_width(8)
    c.move_to(px - 30, pbot); c.line_to(px - 30 + 22 * (1 - open_), pbot); c.move_to(px + 24, pbot); c.line_to(px + 24 - 22 * (1 - open_), pbot); c.stroke()
    if stage != 1:
        for k in range(8):
            f = ((lt * 0.7 + k / 8.0) % 1.0)
            y = lerp(pbot + 10, pbot - 260, f) - 20 * open_
            c.arc(px - 3 + 6 * math.sin(k + lt * 4), y, 9 * open_, 0, 2 * math.pi); c.set_source_rgba(*GREEN, a * (1 - f) * open_); c.fill()
        _glow(c, px, pbot - 160, 150, RED, 0.5 * open_ * a)
    if labels:
        _t(c, "FOOD PIPE", px + 60, H * 0.12, 40, (*sc.INK, a), align="l")
        _b(c, "no mucus shield", px + 60, H * 0.12 + 46, 30, (*sc.SUB, a), align="l")
        _t(c, "ONE-WAY VALVE", px + 60, pbot + 10, 36, (*GOLD, a), align="l")
        if stage != 1:
            _t(c, "HEARTBURN", W * 0.80, H * 0.30, 64, (*RED, ease_out(prog(lt, 0.8, 1.4)) * a))


# ------------------------------------------------------------------ ulcer
def _hp(c, x, y, s, a, rot=0.0, lt=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.new_path()
    for i in range(30):
        f = i / 29.0
        c.line_to(-60 + 120 * f, 14 * math.sin(f * 2 * math.pi * 1.2))
    c.set_source_rgba(0.95, 0.55, 0.25, a); c.set_line_width(16); c.set_line_cap(1); c.stroke()
    for k in range(3):
        c.move_to(60, 0); c.curve_to(80, -10 + 10 * k, 90, 10 * math.sin(lt * 6 + k), 110, -14 + 14 * k)
    c.set_source_rgba(0.95, 0.55, 0.25, a); c.set_line_width(3); c.stroke()
    c.restore()


def ulcer(c, lt, dur, key="million", labels=True, stage=2, blame=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    _layers(c, lt, a, False)
    muc = H * 0.48; cb = H * 0.70
    cx = W * 0.5
    c.new_path(); c.move_to(cx - 220, H * 0.36); c.curve_to(cx - 140, cb + 40, cx + 140, cb + 40, cx + 220, H * 0.36); c.close_path()
    c.set_source_rgba(0.55, 0.08, 0.10, a); c.fill()
    _glow(c, cx, H * 0.56, 220, RED, 0.5 * a)
    if stage != 1:
        rnd = random.Random(3)
        for i in range(7):
            _hp(c, cx + rnd.uniform(-160, 160), rnd.uniform(H * 0.40, H * 0.62), 0.7, a, rot=rnd.uniform(-1, 1), lt=lt)
    if labels:
        _t(c, "AN ULCER", cx, H * 0.80, 56, (*RED, a))
        if blame:
            q = ease_out(prog(lt, 0.4, 1.0))
            _rrect(c, W * 0.62, H * 0.06, 640, 170, 30); c.set_source_rgba(0, 0, 0, 0.55 * q * a); c.fill()
            _t(c, "STRESS?", W * 0.62 + 320, H * 0.06 + 70, 54, (*sc.INK, q * a))
            _t(c, "SPICY FOOD?", W * 0.62 + 320, H * 0.06 + 140, 54, (*sc.INK, q * a))
            x = ease_out(prog(lt, 2.0, 2.6))
            if x > 0: _cross(c, W * 0.62 + 320, H * 0.06 + 85, 90, x * a)
        elif stage != 1:
            _t(c, "CURVED BACTERIA", W * 0.80, H * 0.10, 44, (0.95, 0.55, 0.25, a))


# ------------------------------------------------------------------ drink (Marshall, 1984)
def drink(c, lt, dur, key="million", labels=True, nobel=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    gx, gy = W * 0.32, H * 0.46
    tilt = 0.35 * ease(prog(lt, 1.0, 2.2)) if not nobel else 0.0
    c.save(); c.translate(gx, gy); c.rotate(-tilt)
    c.new_path(); c.move_to(-110, -190); c.line_to(-90, 190); c.line_to(90, 190); c.line_to(110, -190); c.close_path()
    c.set_source_rgba(*WHITE, 0.15 * a); c.fill_preserve(); c.set_source_rgba(*WHITE, 0.8 * a); c.set_line_width(5); c.stroke()
    c.new_path(); c.move_to(-100, -60); c.line_to(-90, 186); c.line_to(90, 186); c.line_to(100, -60); c.close_path()
    c.set_source_rgba(0.80, 0.70, 0.40, 0.7 * a); c.fill()
    rnd = random.Random(6)
    for i in range(9):
        _hp(c, rnd.uniform(-60, 60), rnd.uniform(-20, 160), 0.35, a, rot=rnd.uniform(-1, 1), lt=lt)
    c.restore()
    if labels:
        _t(c, "1984", gx, H * 0.10, 72, (*GOLD, a))
        _b(c, "Barry Marshall drinks the bacteria", gx, H * 0.10 + 60, 32, (*sc.INK, a))
    if nobel:
        q = ease_out(prog(lt, 0.8, 1.6))
        mx, my = W * 0.70, H * 0.44
        _glow(c, mx, my, 300, GOLD, 0.35 * q * a)
        c.arc(mx, my, 170, 0, 2 * math.pi); c.set_source_rgba(*GOLD, q * a); c.fill()
        c.arc(mx, my, 140, 0, 2 * math.pi); c.set_source_rgba(0.80, 0.58, 0.18, q * a); c.set_line_width(6); c.stroke()
        _t(c, "NOBEL PRIZE", mx, my - 10, 44, (0.35, 0.22, 0.05, q * a))
        _t(c, "2005", mx, my + 60, 56, (0.35, 0.22, 0.05, q * a))
        _b(c, "Robin Warren and Barry Marshall", mx, my + 240, 32, (*sc.INK, q * a))


# ------------------------------------------------------------------ hpylori
def hpylori(c, lt, dur, key="million", labels=True, half=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    if half:
        q = ease_out(prog(lt, 0.3, 1.2))
        n, cols = 40, 10
        for i in range(n):
            x = W * 0.20 + (i % cols) * 120; y = H * 0.22 + (i // cols) * 150
            on = i % 2 == 0
            col = (0.95, 0.55, 0.25) if on else GREY
            c.arc(x, y - 30, 22, 0, 2 * math.pi); c.set_source_rgba(*col, q * a); c.fill()
            _rrect(c, x - 30, y - 4, 60, 70, 24); c.fill()
        if labels: _t(c, "ABOUT HALF OF ALL PEOPLE CARRY IT", W / 2, H * 0.84 - 20, 48, (0.95, 0.55, 0.25, q * a))
        return
    c.rectangle(0, 0, W, H * 0.80); c.set_source_rgba(*GREEN, 0.40 * a); c.fill()
    _bubbles(c, 0, W, 10, H * 0.78, lt, a, n=30, seed=14, speed=40)
    cx, cy = W * 0.5, H * 0.42
    r = 260 + 12 * math.sin(lt * 2)
    g = cairo.RadialGradient(cx, cy, 0, cx, cy, r)
    g.add_color_stop_rgba(0, *CYAN, 0.55 * a); g.add_color_stop_rgba(0.7, *CYAN, 0.30 * a); g.add_color_stop_rgba(1, *CYAN, 0.0)
    c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source(g); c.fill()
    _hp(c, cx, cy, 1.6, a, rot=0.2 * math.sin(lt), lt=lt)
    if labels:
        _t(c, "AMMONIA CLOUD", cx, cy - r - 20, 46, (*CYAN, a))
        _b(c, "its own antacid", cx, cy + r + 40, 34, (*sc.INK, a))


# ------------------------------------------------------------------ champs
CHAMPS = [
    ("VULTURE", "eats rotting carcasses", "pH ~1"),
    ("BEARDED VULTURE", "lives mostly on bones", "digests bone"),
    ("HYENA", "crunches bones", "white droppings"),
    ("PYTHON", "swallows prey whole", "only fur is left"),
]


def _bird(c, x, y, s, a, col):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-120, 0); c.curve_to(-60, -50, -20, -40, 0, -10); c.curve_to(20, -40, 60, -50, 120, 0)
    c.curve_to(60, -20, 20, -10, 0, 10); c.curve_to(-20, -10, -60, -20, -120, 0); c.close_path()
    c.set_source_rgba(*col, a); c.fill(); c.restore()


def champs(c, lt, dur, key="payoff", labels=True, upto=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = CHAMPS[:upto] if upto else CHAMPS
    for i, (name, what, stat) in enumerate(rows):
        q = ease_out(prog(lt, 0.2, 0.9)) if (upto is None or i == len(rows) - 1) else a
        x = W * (0.14 + 0.24 * i); y = H * 0.36
        _rrect(c, x - 140, y - 200, 280, 470, 36); c.set_source_rgba(0.06, 0.08, 0.14, 0.75 * q); c.fill_preserve()
        c.set_source_rgba(*GREEN, 0.7 * q); c.set_line_width(4); c.stroke()
        if i < 2:
            _bird(c, x, y - 70, 0.9 if i == 0 else 1.05, q, (0.25, 0.20, 0.18) if i == 0 else (0.85, 0.60, 0.35))
            if i == 1:
                c.set_source_rgba(*WHITE, q); c.set_line_width(10); c.set_line_cap(1)
                c.move_to(x - 40, y + 10); c.line_to(x + 40, y + 10); c.stroke()
                for dx in (-40, 40):
                    c.arc(x + dx, y + 4, 9, 0, 2 * math.pi); c.arc(x + dx, y + 16, 9, 0, 2 * math.pi); c.fill()
        elif i == 2:
            c.save(); c.translate(x, y - 60)
            c.save(); c.scale(1.6, 1.0); c.arc(0, 0, 50, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(0.75, 0.62, 0.40, q); c.fill()
            c.arc(80, -30, 32, 0, 2 * math.pi); c.fill()
            for dx in (-50, -20, 20, 50):
                c.rectangle(dx - 8, 30, 16, 60); c.fill()
            for k in range(5):
                c.arc(-40 + 20 * k, -20 + 10 * (k % 2), 7, 0, 2 * math.pi); c.set_source_rgba(0.30, 0.22, 0.12, q); c.fill()
            c.restore()
        else:
            c.new_path()
            for k in range(60):
                f = k / 59.0
                c.line_to(x - 110 + 220 * f, y - 60 + 40 * math.sin(f * 9 + lt * 2))
            c.set_source_rgba(0.55, 0.62, 0.25, q); c.set_line_width(26); c.set_line_cap(1); c.stroke()
        if labels:
            _t(c, name, x, y + 90, 36 if len(name) > 10 else 42, (*sc.INK, q))
            _b(c, what, x, y + 140, 26, (*sc.SUB, q))
            _t(c, stat, x, y + 210, 36, (*GREEN, q))


# ------------------------------------------------------------------ recap
RECROWS = [
    ("A STRONG ACID", "about pH 1-2: it can dissolve zinc"),
    ("IT HAS A JOB", "kills germs, unfolds proteins, helps you absorb iron and B12"),
    ("A PAPER-THIN SHIELD", "mucus + bicarbonate keep your cells near pH 7"),
    ("SEALED CELLS, SAFE ENZYME", "tight seams; the enzyme only switches on in the acid"),
    ("A NEW LINING EVERY FEW DAYS", "damaged cells are simply replaced"),
]


def arecap(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = GREEN
    rows = RECROWS[:upto] if upto else RECROWS
    x0, y0, rh = W * 0.12, H * 0.12, 128
    a = ease_out(prog(lt, 0.0, 0.5))
    _t(c, "WHY YOUR STOMACH DOESN'T EAT ITSELF", x0, y0 - 10, 40, (*sc.INK, a), align="l")
    for i, (h1, h2) in enumerate(rows):
        first_new = 0 if upto else 2
        q = ease_out(prog(lt, 0.3 + 0.6 * (i - first_new), 0.8 + 0.6 * (i - first_new))) if i >= first_new else a
        if q <= 0: continue
        y = y0 + 30 + rh * i
        _rrect(c, x0, y, 80, 80, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 40, y + 58, 50, (*acc, q))
        _t(c, h1, x0 + 120, y + 42, 44, (*sc.INK, q), align="l")
        _b(c, h2, x0 + 120, y + 84, 28, (*sc.SUB, q), align="l")


VIZ = {"beaker": beaker, "penny": penny, "body": body, "phscale": phscale, "pumps": pumps, "germs": germs,
       "dive": dive, "mucus": shield, "tiles": tiles, "catch": catch, "conveyor": conveyor, "cellcount": counter,
       "musket": musket, "window": window, "book": book, "valve": valve, "ulcer": ulcer, "drink": drink,
       "hpylori": hpylori, "champs": champs, "arecap": arecap}
