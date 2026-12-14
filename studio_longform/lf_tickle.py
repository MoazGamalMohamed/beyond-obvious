# -*- coding: utf-8 -*-
"""Tickle visuals drawn in cairo (used by topics/bo_tickle.py via viz=..., options in vopt={...}).

  loop     - the prediction loop: the brain sends a movement command to the hand and a copy of it to a
             predictor; the predicted touch is subtracted from the felt touch. vopt who="self" (prediction
             matches, almost nothing left), "other" (no prediction, full surprise), "broken" (the copy never
             arrives: your own touch feels like someone else's).
  robot    - Blakemore, Frith & Wolpert (1999): a robot passes your own stroke to your palm with a delay of
             0, 100, 200 or 300 ms; the longer the delay, the more ticklish it feels. Bars are qualitative.
  eye      - move your eyes and the world stays still; nudge your eyeball from the side and the world jumps.
  hearing  - tickled rats call at about 50 kHz (Ishiyama & Brecht, Science 2016), far above human hearing
             (about 20 kHz).
  two      - the two kinds of tickle named by Hall & Allin (1897): knismesis (light, itchy) and gargalesis
             (hard, laughing).
  brain    - fMRI (Blakemore, Wolpert & Frith 1998): self-made touch gives less activity in the touch area of
             the cortex; the cerebellum makes the prediction. vopt who="self" / "other".
  escalate - Shergill et al. (Science 2003): each person tries to press back exactly as hard as they were
             pressed, yet the force rises by about 38 % per turn.
  cancels  - recap: what the prediction quietly cancels every day. vopt upto=N shows the first N rows.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
PINK = (1.00, 0.52, 0.66)
CYAN = (0.45, 0.85, 1.00)
RED = (1.00, 0.38, 0.32)
GREEN = (0.45, 0.86, 0.50)
GREY = (0.60, 0.64, 0.72)


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()


def _rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def _glow(c, x, y, r, col, a):
    if a <= 0 or r <= 0: return
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    c.new_path(); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def _box(c, x, y, w, h, col, a, label=None, size=34):
    _rrect(c, x, y, w, h, 22); c.set_source_rgba(col[0], col[1], col[2], 0.16 * a); c.fill_preserve()
    c.set_source_rgba(col[0], col[1], col[2], a); c.set_line_width(4); c.stroke()
    if label: _t(c, label, x + w / 2, y + h / 2 + size * 0.36, size, (*sc.INK, a))


def _arrow(c, x0, y0, x1, y1, col, a, q=1.0, lw=6, dash=False):
    if a <= 0 or q <= 0: return
    x1, y1 = lerp(x0, x1, q), lerp(y0, y1, q)
    c.new_path(); c.set_source_rgba(*col, a); c.set_line_width(lw)
    if dash: c.set_dash([18, 12])
    c.move_to(x0, y0); c.line_to(x1, y1); c.stroke(); c.set_dash([])
    ang = math.atan2(y1 - y0, x1 - x0)
    c.move_to(x1, y1)
    c.line_to(x1 - 26 * math.cos(ang - 0.45), y1 - 26 * math.sin(ang - 0.45))
    c.line_to(x1 - 26 * math.cos(ang + 0.45), y1 - 26 * math.sin(ang + 0.45))
    c.close_path(); c.fill()


def _brain(c, x, y, s, a, col=(0.95, 0.70, 0.78)):
    """A simple side-view brain with a cerebellum bump at the back (left)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.save(); c.scale(1.0, 0.72); c.arc(0, 0, 120, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(0.2, 0.1, 0.15, a); c.set_line_width(5); c.stroke()
    c.set_line_width(4)
    for k in range(5):                                            # a few folds
        xx = -80 + 38 * k
        c.move_to(xx, -60); c.curve_to(xx + 20, -30, xx - 20, -10, xx + 6, 30); c.stroke()
    c.restore()


def _cerebellum(c, x, y, s, a, col):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.save(); c.scale(1.0, 0.65); c.arc(0, 0, 46, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(0.2, 0.1, 0.15, a); c.set_line_width(4); c.stroke()
    for k in range(3):
        c.move_to(-38, -12 + 12 * k); c.line_to(38, -12 + 12 * k)
    c.stroke(); c.restore()


def _hand(c, x, y, s, a, col=(0.98, 0.80, 0.66)):
    """An open palm seen from the front, fingers up."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); _rrect(c, -60, -40, 120, 110, 40)
    for k, (fx, fl) in enumerate(((-48, 80), (-17, 100), (14, 96), (44, 78))):
        _rrect(c, fx - 14, -40 - fl, 28, fl + 30, 14)
    c.save(); c.translate(-60, 20); c.rotate(-0.8); _rrect(c, -14, -70, 28, 80, 14); c.restore()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(0.25, 0.15, 0.1, a); c.set_line_width(4); c.stroke()
    c.restore()


# ------------------------------------------------------------------ loop: the prediction loop
def loop(c, lt, dur, key="hour", labels=True, who="self"):
    a = ease_out(prog(lt, 0.0, 0.5))
    bx, by = W * 0.17, H * 0.24                                   # brain centre
    hx, hy = W * 0.52, H * 0.25                                   # hand centre
    row = H * 0.56                                                # top of the box row
    bw, bh = 400, 130
    px, fx, rx = W * 0.17 - bw / 2, W * 0.52 - bw / 2, W * 0.76
    _brain(c, bx, by, 1.35, a)
    if labels: _t(c, "BRAIN", bx, by - 140, 40, (*sc.INK, a))
    # command to the hand
    q1 = ease(prog(lt, 0.5, 1.3))
    _arrow(c, bx + 180, by, hx - 120, by, GOLD, a, q1)
    if labels and q1 > 0: _t(c, "MOVE!", (bx + hx) / 2, by - 30, 40, (*GOLD, q1))
    _hand(c, hx, hy + 40, 1.15, a * q1)
    # copy to the predictor
    arrives = who != "broken"
    q2 = ease(prog(lt, 1.3, 2.1))
    _arrow(c, bx, by + 100, bx, row - 8, CYAN, a * (1.0 if arrives else 0.6), q2 if arrives else q2 * 0.5, dash=not arrives)
    if labels and who == "self" and q2 > 0:
        _t(c, "COPY OF THE COMMAND", bx + 30, (by + 100 + row) / 2 + 12, 30, (*CYAN, q2), align="l")
    if who == "broken" and q2 >= 1:
        k = ease_out(prog(lt, 2.1, 2.5))
        cx, cy = bx, by + 100 + (row - by - 100) * 0.58
        c.set_source_rgba(*RED, k); c.set_line_width(9)
        c.move_to(cx - 28, cy - 28); c.line_to(cx + 28, cy + 28); c.move_to(cx + 28, cy - 28); c.line_to(cx - 28, cy + 28); c.stroke()
        if labels: _t(c, "THE COPY GETS LOST", cx + 50, cy + 12, 32, (*RED, k), align="l")
    _box(c, px, row, bw, bh, CYAN, a * (q2 if who != "other" else 0.35 * q2),
         "PREDICTION" if who != "other" else "NOTHING TO PREDICT", 40)
    # the felt touch
    q3 = ease(prog(lt, 2.2, 3.0))
    _arrow(c, hx, hy + 170, hx, row - 8, PINK, a, q3)
    _box(c, fx, row, bw, bh, PINK, a * q3, "WHAT YOU FEEL", 40)
    # the comparison
    q4 = ease(prog(lt, 3.0, 3.8))
    _arrow(c, fx + bw + 10, row + bh / 2, rx - 10, row + bh / 2, GREY, a, q4)
    left = {"self": 0.12, "other": 1.0, "broken": 1.0}[who]
    if q4 > 0:
        lw_ = W * 0.20
        lvl = ease(prog(lt, 3.6, 4.4))
        _rrect(c, rx, row, lw_, bh, 22); c.set_source_rgba(1, 1, 1, 0.07 * q4); c.fill()
        _rrect(c, rx, row, max(34, lw_ * left * lvl), bh, 22); c.set_source_rgba(*(RED if left > 0.5 else GREEN), 0.9 * q4); c.fill()
        if left > 0.5: _glow(c, rx + lw_ * 0.5, row + bh / 2, 260 * lvl, RED, 0.25 * lvl)
        if labels:
            _t(c, "WHAT'S LEFT OVER", rx + lw_ / 2, row - 26, 32, (*sc.INK, q4))
            _t(c, "FEEL MINUS PREDICTION", (fx + bw + rx) / 2, row + bh + 50, 28, (*sc.SUB, q4))
            msg = {"self": "ALMOST NOTHING: IT'S JUST YOU", "other": "ALL OF IT: TICKLE!",
                   "broken": "ALL OF IT: FEELS LIKE SOMEONE ELSE"}[who]
            _t(c, msg, W / 2, H * 0.79, 50, ((GREEN if left < 0.5 else RED) + (lvl,)))


# ------------------------------------------------------------------ delay: the tickle robot
def robot(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels:
        _t(c, "A ROBOT PASSES YOUR OWN STROKE TO YOUR PALM, A LITTLE LATE", W / 2, 140, 40, (*sc.INK, a))
        _t(c, "BLAKEMORE, FRITH & WOLPERT, 1999", W / 2, 190, 26, (*sc.SUB, a))
    base, top = H * 0.76, H * 0.30
    vals = [("NO DELAY", 0.30), ("0.1 S", 0.50), ("0.2 S", 0.72), ("0.3 S", 0.86)]
    for j, (lab, v) in enumerate(vals):
        x = W * (0.24 + 0.17 * j)
        q = ease(prog(lt, 0.5 + 0.6 * j, 1.3 + 0.6 * j))
        if q <= 0: continue
        h = (base - top) * v * q
        col = tuple(lerp(CYAN[i], PINK[i], j / 3.0) for i in range(3))
        _rrect(c, x - 90, base - h, 180, max(h, 30), 18); c.set_source_rgba(*col, 0.92); c.fill()
        if labels: _t(c, lab, x, base + 56, 36, (*sc.INK, q))
    b = ease_out(prog(lt, 3.0, 3.5))
    if labels and b > 0:
        _t(c, "MORE DELAY = MORE TICKLISH", W * 0.40, top - 10, 44, (*GOLD, b))
        _t(c, "HOW TICKLY IT FELT (ILLUSTRATIVE)", W * 0.12, top + 40, 26, (*sc.SUB, b), align="l")


# ------------------------------------------------------------------ eye: why the world doesn't jump
def _scene_box(c, x, y, w, h, off, a):
    c.save(); _rrect(c, x, y, w, h, 24); c.clip()
    c.set_source_rgba(0.55, 0.78, 0.98, a); c.paint()
    c.set_source_rgba(0.35, 0.62, 0.35, a); c.rectangle(x, y + h * 0.66, w, h); c.fill()
    hx = x + w * 0.5 + off
    c.set_source_rgba(0.95, 0.88, 0.70, a); c.rectangle(hx - 70, y + h * 0.40, 140, h * 0.28); c.fill()
    c.set_source_rgba(0.85, 0.35, 0.30, a); c.move_to(hx - 90, y + h * 0.40); c.line_to(hx, y + h * 0.22); c.line_to(hx + 90, y + h * 0.40); c.close_path(); c.fill()
    c.set_source_rgba(1.0, 0.85, 0.3, a); c.arc(x + w * 0.2 + off, y + h * 0.18, 34, 0, 2 * math.pi); c.fill()
    c.restore()
    _rrect(c, x, y, w, h, 24); c.set_source_rgba(1, 1, 1, a); c.set_line_width(4); c.stroke()


def _eyeball(c, x, y, a, look=0.0, push=0.0):
    c.new_path(); c.arc(x, y, 70, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill_preserve()
    c.set_source_rgba(0.2, 0.2, 0.25, a); c.set_line_width(4); c.stroke()
    c.arc(x + 30 * look + 12 * push, y, 30, 0, 2 * math.pi); c.set_source_rgba(0.30, 0.55, 0.85, a); c.fill()
    c.arc(x + 30 * look + 12 * push, y, 14, 0, 2 * math.pi); c.set_source_rgba(0.05, 0.05, 0.08, a); c.fill()


def eye(c, lt, dur, key="hour", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    for j in range(2):
        x0 = W * (0.06 + 0.47 * j); y0 = H * 0.30; w, h = W * 0.41, H * 0.38
        q = ease_out(prog(lt, 0.3 + 1.6 * j, 0.8 + 1.6 * j))
        if q <= 0: continue
        ph = max(0.0, lt - (0.8 + 1.6 * j))
        if j == 0:
            look = math.sin(ph * 2.4)
            _scene_box(c, x0, y0, w, h, 0, q); _eyeball(c, x0 + w / 2, y0 - 70, q, look=look)
        else:
            push = max(0.0, math.sin(ph * 2.4))
            _scene_box(c, x0, y0, w, h, -80 * push, q); _eyeball(c, x0 + w / 2, y0 - 70, q, push=push)
            _arrow(c, x0 + w / 2 - 190, y0 - 70, x0 + w / 2 - 80 - 10 * push, y0 - 70, GOLD, q, 1.0, lw=6)
        if labels:
            _t(c, "YOU MOVE YOUR EYES" if j == 0 else "A FINGER NUDGES YOUR EYE", x0 + w / 2, y0 + h + 60, 38, (*sc.INK, q))
            _t(c, "THE WORLD STAYS STILL" if j == 0 else "THE WORLD JUMPS", x0 + w / 2, y0 + h + 110, 40,
               (*(GREEN if j == 0 else RED), q))


# ------------------------------------------------------------------ hearing: the rat's laugh
def hearing(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, y = W * 0.10, W * 0.90, H * 0.56
    kHz = lambda f: lerp(x0, x1, f / 60.0)
    c.set_source_rgba(*sc.INK, a); c.set_line_width(4); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    for f in range(0, 61, 10):
        c.move_to(kHz(f), y - 12); c.line_to(kHz(f), y + 12); c.stroke()
        if labels: _t(c, "%d kHz" % f, kHz(f), y + 56, 28, (*sc.SUB, a))
    if labels: _t(c, "PITCH", x1, y - 30, 28, (*sc.SUB, a), align="r")
    q = ease(prog(lt, 0.6, 1.6))
    if q > 0:
        _rrect(c, kHz(0.02), y - 150, (kHz(20) - kHz(0.02)) * q, 110, 18); c.set_source_rgba(*CYAN, 0.55); c.fill()
        if labels: _t(c, "WHAT HUMANS CAN HEAR", kHz(10), y - 180, 36, (*CYAN, q))
    q2 = ease_out(prog(lt, 2.0, 2.6))
    if q2 > 0:
        xr = kHz(50)
        for k in range(3):
            r = 30 + ((lt * 60 + 40 * k) % 120)
            c.new_path(); c.arc(xr, y - 95, r, 0, 2 * math.pi); c.set_source_rgba(*PINK, q2 * (1 - (r - 30) / 120)); c.set_line_width(5); c.stroke()
        c.new_path(); c.arc(xr, y - 95, 22, 0, 2 * math.pi); c.set_source_rgba(*PINK, q2); c.fill()
        if labels:
            _t(c, "A TICKLED RAT'S LAUGH", xr, y - 250, 40, (*PINK, q2))
            _t(c, "ABOUT 50 kHz", xr, y + 120, 40, (*PINK, q2))
    if labels:
        b = ease_out(prog(lt, 3.0, 3.5))
        _t(c, "ISHIYAMA & BRECHT, SCIENCE, 2016", W / 2, H * 0.80, 26, (*sc.SUB, b))


# ------------------------------------------------------------------ two: knismesis vs gargalesis
def _feather(c, x, y, s, a, ang):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_source_rgba(0.95, 0.95, 1.0, a); c.set_line_width(3)
    c.move_to(0, 90); c.line_to(0, -110); c.stroke()
    for k in range(18):
        yy = -100 + 10 * k; L = 46 * math.sin(math.pi * (k + 1) / 19)
        c.move_to(0, yy); c.line_to(-L, yy - 22); c.move_to(0, yy); c.line_to(L, yy - 22)
    c.stroke(); c.restore()


def two(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "TWO KINDS OF TICKLE", W / 2, 140, 44, (*sc.INK, a))
    for j in range(2):
        x = W * (0.27 + 0.46 * j); y = H * 0.46
        q = ease_out(prog(lt, 0.5 + 1.4 * j, 1.0 + 1.4 * j))
        if q <= 0: continue
        if j == 0:
            _feather(c, x, y, 1.1, q, 0.5 + 0.25 * math.sin(lt * 3))
        else:
            for k in range(4):
                dx = (k - 1.5) * 70; bob = 22 * max(0, math.sin(lt * 9 + k))
                _rrect(c, x + dx - 24, y - 70 + bob, 48, 120, 24); c.set_source_rgba(0.98, 0.80, 0.66, q); c.fill()
            for k in range(5):
                _t(c, "HA", x + 160 * math.cos(lt * 1.5 + k * 1.26), y + 130 * math.sin(lt * 1.5 + k * 1.26) - 10, 34, (*PINK, 0.8 * q))
        if labels:
            _t(c, "KNISMESIS" if j == 0 else "GARGALESIS", x, y + 230, 52, (*(CYAN if j == 0 else PINK), q))
            _t(c, "LIGHT AND ITCHY, NO LAUGH" if j == 0 else "FIRM POKES, LAUGHTER", x, y + 280, 30, (*sc.INK, q))
            _t(c, "A FEATHER, A CRAWLING BUG" if j == 0 else "RIBS, ARMPITS, FEET", x, y + 320, 28, (*sc.SUB, q))
    if labels:
        b = ease_out(prog(lt, 3.0, 3.5))
        _t(c, "NAMES FROM HALL & ALLIN, 1897", W / 2, 200, 26, (*sc.SUB, b))


# ------------------------------------------------------------------ brain: what the scanner saw
def brain(c, lt, dur, key="week", labels=True, who="self"):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy = W * 0.36, H * 0.45
    _brain(c, cx, cy, 2.0, a)
    _cerebellum(c, cx - 150, cy + 150, 1.6, a, (0.95, 0.70, 0.78))
    q = ease(prog(lt, 0.8, 1.8))
    pulse = 0.5 + 0.5 * math.sin(lt * 5)
    touch = 1.0 if who == "other" else 0.3
    _glow(c, cx + 30, cy - 110, 150, PINK, q * touch * (0.55 + 0.25 * pulse))
    _glow(c, cx - 150, cy + 150, 120, CYAN, q * (0.65 if who == "self" else 0.25) * (0.6 + 0.3 * pulse))
    if labels:
        q2 = ease_out(prog(lt, 1.4, 1.9))
        _arrow(c, W * 0.62, H * 0.24, cx + 90, cy - 110, PINK, q2, 1.0, lw=4)
        _t(c, "TOUCH AREA", W * 0.63, H * 0.24, 38, (*PINK, q2), align="l")
        _t(c, "QUIETER WHEN IT'S YOUR OWN TOUCH" if who == "self" else "FULLY ON WHEN SOMEONE ELSE TOUCHES",
           W * 0.63, H * 0.24 + 48, 28, (*sc.INK, q2), align="l")
        q3 = ease_out(prog(lt, 2.4, 2.9))
        _arrow(c, W * 0.62, H * 0.66, cx - 80, cy + 160, CYAN, q3, 1.0, lw=4)
        _t(c, "CEREBELLUM", W * 0.63, H * 0.66, 38, (*CYAN, q3), align="l")
        _t(c, "MAKES THE PREDICTION", W * 0.63, H * 0.66 + 48, 28, (*sc.INK, q3), align="l")
        b = ease_out(prog(lt, 3.0, 3.5))
        _t(c, "BRAIN SCANS: BLAKEMORE, WOLPERT & FRITH, 1998", W / 2, H * 0.86, 26, (*sc.SUB, b))


# ------------------------------------------------------------------ escalate: the fight nobody started
def escalate(c, lt, dur, key="million", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels:
        _t(c, "PRESS BACK EXACTLY AS HARD AS YOU WERE PRESSED", W / 2, 140, 42, (*sc.INK, a))
        _t(c, "SHERGILL ET AL., SCIENCE, 2003", W / 2, 190, 26, (*sc.SUB, a))
    base, top = H * 0.78, H * 0.30
    n = 8; f = [1.38 ** k for k in range(n)]; fmax = f[-1]
    for k in range(n):
        q = ease(prog(lt, 0.5 + 0.38 * k, 0.9 + 0.38 * k))
        if q <= 0: continue
        x = W * 0.16 + k * W * 0.095
        h = (base - top) * f[k] / fmax * q
        col = CYAN if k % 2 == 0 else PINK
        _rrect(c, x - 44, base - h, 88, max(h, 24), 16); c.set_source_rgba(*col, 0.92); c.fill()
        if labels: _t(c, "A" if k % 2 == 0 else "B", x, base + 50, 34, (*col, q))
    if labels:
        q = ease_out(prog(lt, 3.6, 4.1))
        _t(c, "ABOUT +38% EVERY TURN", W * 0.36, top + 20, 50, (*GOLD, q))
        _t(c, "EACH TURN: PLAYER A, PLAYER B", W * 0.16 - 44, base + 100, 26, (*sc.SUB, q), align="l")


# ------------------------------------------------------------------ cancels: the recap
ROWS = [("YOUR OWN TOUCH", "why you can't tickle yourself"),
        ("YOUR OWN EYE MOVEMENTS", "why the world doesn't jump when you look around"),
        ("YOUR OWN STRENGTH", "why a shove back always comes out harder"),
        ("YOUR OWN VOICE", "your hearing area turns down while you speak")]


def cancels(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = ROWS[:upto] if upto else ROWS
    x0, y0, rh = W * 0.14, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "WHAT YOUR BRAIN QUIETLY CANCELS", x0, y0 - 30, 40, (*sc.INK, a), align="l")
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i))
        if q <= 0: continue
        y = y0 + 30 + rh * i
        _rrect(c, x0, y, 86, 86, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 43, y + 62, 54, (*acc, q))
        if labels:
            _t(c, h1, x0 + 130, y + 46, 48, (*sc.INK, q), align="l")
            _t(c, h2, x0 + 130, y + 90, 30, (*sc.SUB, q), align="l", font=sc.BODY)


VIZ = {"loop": loop, "robot": robot, "eye": eye, "hearing": hearing, "two": two, "brain": brain,
       "escalate": escalate, "cancels": cancels}
