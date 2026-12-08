# -*- coding: utf-8 -*-
"""Infant-memory visuals drawn in cairo (used by topics/bo_babymemory.py via viz=..., options in vopt={...}).

  missing  - a life as a timeline (0-12 years), each dot a memory you can still recall. The first three years are
             fog: most people's earliest memory dates from about age 3 to 3.5. vopt firsts=True plants the
             milestones you DID live through in that fog (first smile, steps, words, sentences).
  growth   - brain volume as a share of the adult brain, from MRI (Knickmeyer et al. 2008): ~36 % a few weeks
             after birth, ~72 % at one, ~83 % at two. It doubles in the first year.
  scanner  - the 2025 Yale experiment (Yates et al., Science): an awake baby in an MRI scanner watches pictures
             (a face, a toy, a scene) while the hippocampus is recorded. vopt test=True: later, a seen picture
             next to a new one; babies look longer at the one they remember.
  hippo    - a brain in side view with the hippocampus lit. vopt part="back" lights its rear part (single
             events, as in adults); part="front" lights its front part (patterns across many events).
  ages     - the Yale result by age: the hippocampal memory signal was strongest in babies over about 12 months.
  recall   - Bauer & Larkina 2014: events discussed at age 3; children of 5-7 still recalled over 60 % of them,
             children of 8-9 under 40 %.
  rewire   - why new neurons can make an old memory unreachable (Akers et al. 2014): a memory is a chain of
             linked cells; new cells wire in and the old chain loses its path. vopt light=True: tagged cells are
             switched on with light (Guskjolen et al. 2018, mice) and the lost memory comes back.
  survey   - Akhtar et al. 2018: of 6,641 people, about 4 in 10 (38.6 %) claimed a memory from age 2 or younger;
             893 from age 1 or younger. Almost certainly built later from photos and family stories.
  words    - Simcock & Hayne 2002: children described a "magic shrinking machine" game months later only with
             words they already knew at the time (illustrative example words).
  fates    - where infant memories may go: never saved, or saved but locked away. vopt pick="locked" marks the
             view the Yale team leans to.
  reasons  - the leading explanations as a checklist. vopt upto=N shows the first N rows.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
TEAL = (0.20, 0.82, 0.75)
PINK = (1.00, 0.56, 0.72)
BLUE = (0.45, 0.70, 1.00)
VIOLET = (0.78, 0.62, 1.00)
GREEN = (0.45, 0.86, 0.50)
GREY = (0.62, 0.66, 0.74)
RED = (1.00, 0.40, 0.34)
SKIN = (0.98, 0.84, 0.72)
BRAIN = (0.96, 0.70, 0.74)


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


# ------------------------------------------------------------------ shared drawings
def _brain_path(c):
    """Outline of a brain in side view, front to the LEFT, centred on (0, 0), about 530 wide."""
    c.move_to(-250, 20)
    c.curve_to(-282, -92, -192, -196, -60, -204)
    c.curve_to(64, -216, 204, -170, 252, -70)
    c.curve_to(286, 0, 262, 70, 202, 92)
    c.curve_to(150, 112, 92, 104, 44, 98)
    c.curve_to(4, 132, -82, 140, -152, 110)
    c.curve_to(-222, 90, -246, 58, -250, 20)
    c.close_path()


HIPPO = [(-112, 74), (-80, 82), (-40, 82), (0, 74), (40, 62), (76, 44), (104, 20), (118, -6)]   # front -> back


def _brain(c, x, y, s, a=1.0, part=None, glow=0.0, hip_a=1.0, col=BRAIN):
    """A side-view brain; part='all' | 'back' | 'front' lights the hippocampus (glow 0..1)."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    # cerebellum + brainstem behind the cerebrum
    c.save(); c.translate(196, 116); c.scale(1.0, 0.56); c.arc(0, 0, 82, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(col[0] * 0.80, col[1] * 0.72, col[2] * 0.74, a); c.fill_preserve()
    c.set_source_rgba(0.20, 0.10, 0.16, 0.8 * a); c.set_line_width(5); c.stroke()
    c.move_to(96, 96); c.curve_to(110, 150, 104, 200, 94, 250); c.line_to(58, 250); c.curve_to(64, 200, 60, 150, 46, 100)
    c.close_path(); c.set_source_rgba(col[0] * 0.86, col[1] * 0.78, col[2] * 0.80, a); c.fill_preserve()
    c.set_source_rgba(0.20, 0.10, 0.16, 0.8 * a); c.set_line_width(5); c.stroke()
    _brain_path(c)
    g = cairo.LinearGradient(0, -210, 0, 140)
    g.add_color_stop_rgba(0, min(1, col[0] + 0.03), min(1, col[1] + 0.12), min(1, col[2] + 0.10), a)
    g.add_color_stop_rgba(1, col[0] * 0.86, col[1] * 0.76, col[2] * 0.80, a)
    c.set_source(g); c.fill_preserve()
    c.set_source_rgba(0.20, 0.10, 0.16, 0.9 * a); c.set_line_width(6); c.stroke()
    # folds
    c.save(); _brain_path(c); c.clip()
    rng = random.Random(7)
    c.set_line_width(4); c.set_line_cap(1)
    for i in range(22):
        px, py = rng.uniform(-230, 230), rng.uniform(-190, 90)
        c.move_to(px, py)
        for k in range(3):
            px += rng.uniform(-50, 50); py += rng.uniform(-30, 30)
            c.curve_to(px - 20, py + rng.uniform(-24, 24), px + 10, py + rng.uniform(-24, 24), px, py)
        c.set_source_rgba(0.55, 0.28, 0.36, 0.45 * a); c.stroke()
    c.move_to(-200, -10); c.curve_to(-120, 10, -40, 40, 20, 40)          # lateral fissure
    c.set_source_rgba(0.45, 0.20, 0.28, 0.7 * a); c.set_line_width(6); c.stroke()
    c.restore()
    # hippocampus (seen through the temporal lobe)
    if hip_a > 0:
        n = len(HIPPO)
        for i, (hx, hy) in enumerate(HIPPO):
            r = lerp(26, 12, i / (n - 1))
            lit = 0.0
            if part == "all": lit = glow
            elif part == "back": lit = glow * clamp((i - 3) / 3.0)
            elif part == "front": lit = glow * clamp((3 - i) / 3.0)
            if lit > 0: _glow(c, hx, hy, r * 3.2, GOLD, 0.55 * lit * a)
            c.new_path(); c.arc(hx, hy, r, 0, 2 * math.pi)
            base = (0.78, 0.40, 0.50)
            colr = (lerp(base[0], GOLD[0], lit), lerp(base[1], GOLD[1], lit), lerp(base[2], GOLD[2], lit))
            c.set_source_rgba(*colr, hip_a * a); c.fill()
        c.set_line_width(4)
        for i in range(n - 1):
            (ax, ay), (bx, by) = HIPPO[i], HIPPO[i + 1]
            c.move_to(ax, ay + lerp(20, 8, i / (n - 1))); c.line_to(bx, by + lerp(20, 8, (i + 1) / (n - 1)))
        c.set_source_rgba(0.45, 0.20, 0.28, 0.6 * hip_a * a); c.stroke()
    c.restore()


def _hippo_xy(x, y, s, i):
    hx, hy = HIPPO[i]
    return x + hx * s, y + hy * s


def _baby(c, x, y, s, look=(0.0, 0.0), a=1.0, blink=False):
    """A baby's face, front view, centred at (x, y); look moves the pupils (-1..1)."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1):                                                     # ears
        c.new_path(); c.arc(sx * 98, 10, 22, 0, 2 * math.pi); c.set_source_rgba(*SKIN, a); c.fill_preserve()
        c.set_source_rgba(0.35, 0.22, 0.18, a); c.set_line_width(5); c.stroke()
    c.new_path(); c.arc(0, 0, 100, 0, 2 * math.pi)
    g = cairo.RadialGradient(-30, -40, 10, 0, 0, 110)
    g.add_color_stop_rgba(0, 1.0, 0.92, 0.84, a); g.add_color_stop_rgba(1, 0.93, 0.76, 0.64, a)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(0.35, 0.22, 0.18, a); c.set_line_width(6); c.stroke()
    c.move_to(-6, -98); c.curve_to(-26, -126, 12, -136, 10, -112)                # one curl of hair
    c.set_source_rgba(0.45, 0.30, 0.20, a); c.set_line_width(7); c.set_line_cap(1); c.stroke()
    for sx in (-1, 1):
        ex, ey = sx * 38, -8
        if blink:
            c.move_to(ex - 18, ey); c.line_to(ex + 18, ey); c.set_source_rgba(0.2, 0.12, 0.1, a); c.set_line_width(6); c.stroke()
            continue
        c.new_path(); c.arc(ex, ey, 22, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill_preserve()
        c.set_source_rgba(0.35, 0.22, 0.18, a); c.set_line_width(4); c.stroke()
        c.new_path(); c.arc(ex + 9 * look[0], ey + 8 * look[1], 12, 0, 2 * math.pi); c.set_source_rgba(0.16, 0.10, 0.08, a); c.fill()
        c.new_path(); c.arc(ex + 9 * look[0] - 4, ey + 8 * look[1] - 5, 4, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    for sx in (-1, 1):                                                     # cheeks
        _glow(c, sx * 60, 34, 30, (1.0, 0.55, 0.55), 0.35 * a)
    c.move_to(-16, 46); c.curve_to(-8, 58, 8, 58, 16, 46)
    c.set_source_rgba(0.45, 0.20, 0.16, a); c.set_line_width(5); c.stroke()
    c.restore()


def _pic(c, kind, x, y, w, h, a=1.0, frame=True):
    """One of the pictures babies saw: 'face', 'toy' or 'scene' (simple icons), in a card."""
    if a <= 0: return
    if frame:
        _rrect(c, x - w / 2, y - h / 2, w, h, 18); c.set_source_rgba(0.97, 0.97, 0.95, a); c.fill_preserve()
        c.set_source_rgba(0.15, 0.17, 0.25, a); c.set_line_width(5); c.stroke()
    s = min(w, h) / 200.0
    c.save(); c.translate(x, y); c.scale(s, s)
    if kind == "face":
        c.new_path(); c.arc(0, -8, 74, 0, 2 * math.pi); c.set_source_rgba(0.30, 0.19, 0.13, a); c.fill()
        c.new_path(); c.arc(0, 10, 60, 0, 2 * math.pi); c.set_source_rgba(0.92, 0.75, 0.62, a); c.fill()
        c.move_to(-58, -14); c.curve_to(-30, -46, 30, -50, 58, -14); c.curve_to(30, -34, -30, -30, -58, -14); c.close_path()
        c.set_source_rgba(0.30, 0.19, 0.13, a); c.fill()
        for sx in (-1, 1):
            c.new_path(); c.arc(sx * 22, 0, 7, 0, 2 * math.pi); c.set_source_rgba(0.15, 0.1, 0.08, a); c.fill()
        c.move_to(-22, 28); c.curve_to(-10, 40, 10, 40, 22, 28); c.set_source_rgba(0.5, 0.2, 0.2, a); c.set_line_width(5); c.stroke()
    elif kind == "toy":
        c.new_path(); c.arc(-6, 24, 52, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.82, 0.20, a); c.fill()          # rubber duck
        c.new_path(); c.arc(30, -34, 32, 0, 2 * math.pi); c.fill()
        c.move_to(58, -36); c.line_to(86, -28); c.line_to(58, -22); c.close_path(); c.set_source_rgba(1.0, 0.50, 0.15, a); c.fill()
        c.new_path(); c.arc(38, -42, 6, 0, 2 * math.pi); c.set_source_rgba(0.1, 0.1, 0.1, a); c.fill()
    elif kind == "scene":
        c.rectangle(-90, -80, 180, 160); c.set_source_rgba(0.62, 0.84, 1.0, a); c.fill()
        c.rectangle(-90, 30, 180, 50); c.set_source_rgba(0.45, 0.78, 0.40, a); c.fill()
        c.rectangle(-60, -10, 70, 50); c.set_source_rgba(0.95, 0.55, 0.40, a); c.fill()
        c.move_to(-70, -10); c.line_to(-25, -50); c.line_to(20, -10); c.close_path(); c.set_source_rgba(0.70, 0.25, 0.22, a); c.fill()
        c.new_path(); c.arc(52, -6, 26, 0, 2 * math.pi); c.set_source_rgba(0.25, 0.62, 0.30, a); c.fill()
        c.rectangle(48, 14, 8, 26); c.set_source_rgba(0.45, 0.30, 0.18, a); c.fill()
        c.new_path(); c.arc(60, -58, 14, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.90, 0.35, a); c.fill()
    elif kind == "flower":
        for k in range(6):
            ang = k * math.pi / 3
            c.new_path(); c.arc(30 * math.cos(ang), -10 + 30 * math.sin(ang), 24, 0, 2 * math.pi)
            c.set_source_rgba(0.95, 0.45, 0.65, a); c.fill()
        c.new_path(); c.arc(0, -10, 20, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.85, 0.25, a); c.fill()
        c.rectangle(-4, 30, 8, 60); c.set_source_rgba(0.3, 0.65, 0.3, a); c.fill()
    c.restore()


def _person(c, x, y, s, col, a=1.0):
    c.new_path(); c.arc(x, y - 30 * s, 13 * s, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
    c.new_path(); c.move_to(x - 20 * s, y + 22 * s); c.curve_to(x - 20 * s, y - 14 * s, x + 20 * s, y - 14 * s, x + 20 * s, y + 22 * s)
    c.close_path(); c.fill()


# ------------------------------------------------------------------ missing: the life timeline
FIRSTS = [(2 / 12, "FIRST SMILE", "~2 MONTHS"), (0.95, "FIRST STEPS", "~1 YEAR"), (1.15, "FIRST WORDS", "~1 YEAR"),
          (2.0, "TWO-WORD SENTENCES", "~2 YEARS")]


def missing(c, lt, dur, key="cold", labels=True, firsts=False):
    acc = sc.pal(key)[1]
    xa, xb, y = 180, 1740, H * 0.66
    amax = 12.0
    X = lambda age: xa + (xb - xa) * age / amax
    a0 = ease_out(prog(lt, 0.0, 0.5))
    c.set_source_rgba(*sc.INK, 0.85 * a0); c.set_line_width(5); c.move_to(xa, y); c.line_to(xb, y); c.stroke()
    for age in range(0, 13, 2 if not labels else 1):
        x = X(age)
        c.set_source_rgba(*sc.INK, a0); c.rectangle(x - 2.5, y - 12, 5, 24); c.fill()
        if labels: _t(c, f"{age}", x, y + 56, 36, (*sc.SUB, a0))
    if labels: _t(c, "AGE (YEARS)", xb, y + 100, 28, (*sc.SUB, a0), align="r")
    # dots: memories you can still recall, sweeping in left -> right
    rng = random.Random(11)
    sweep = ease(prog(lt, 0.3, min(dur * 0.55, 3.0)))
    for k in range(48):
        age = 3.2 + (amax - 3.3) * k / 47.0
        dens = clamp((age - 3.0) / 4.0) ** 0.8
        n = int(round(9 * dens + rng.uniform(-1.0, 1.0)))
        if age / amax > sweep: continue
        x = X(age)
        for j in range(max(0, n)):
            yy = y - 32 - j * 30
            c.new_sub_path(); c.arc(x, yy, 9, 0, 2 * math.pi); c.set_source_rgba(*BLUE, 0.95); c.fill()
    # the fog over the first three years
    f = ease_out(prog(lt, 0.8, 1.8))
    if f > 0:
        x0, x1 = X(0), X(3.25)
        g = cairo.LinearGradient(x0, 0, x1 + 60, 0)
        g.add_color_stop_rgba(0, 0.72, 0.76, 0.86, 0.30 * f); g.add_color_stop_rgba(0.8, 0.72, 0.76, 0.86, 0.22 * f)
        g.add_color_stop_rgba(1, 0.72, 0.76, 0.86, 0.0)
        c.rectangle(x0 - 20, y - 380, x1 - x0 + 80, 380); c.set_source(g); c.fill()
        if labels and not firsts:
            q = (math.sin(lt * 2.0) + 1) / 2
            _t(c, "?", (x0 + x1) / 2, y - 140, 150, (*sc.INK, (0.55 + 0.25 * q) * f))
            _t(c, "THE MISSING YEARS", (x0 + x1) / 2 + 20, y - 300, 40, (*acc, f))
    b = ease_out(prog(lt, 1.8, 2.4)) if labels else 0
    if b > 0 and not firsts:
        x = X(3.25)
        c.set_source_rgba(*GOLD, b); c.set_line_width(4); c.set_dash([10, 8]); c.move_to(x, y - 12); c.line_to(x, y - 360); c.stroke(); c.set_dash([])
        _t(c, "MOST EARLIEST MEMORIES:", x + 24, y - 330, 34, (*GOLD, b), align="l")
        _t(c, "AGE 3 TO 3½", x + 24, y - 286, 34, (*GOLD, b), align="l")
        _t(c, "EACH DOT = A MEMORY YOU CAN STILL RECALL (ILLUSTRATION)", xb, 150, 28, (*sc.SUB, b), align="r")
    if firsts:
        px, py = W * 0.50, 146
        pa = ease_out(prog(lt, 1.0, 1.5))
        if pa > 0:
            _rrect(c, px, py, 760, 70 + 56 * len(FIRSTS), 22); c.set_source_rgba(0.06, 0.08, 0.14, 0.96 * pa); c.fill_preserve()
            c.set_source_rgba(*acc, 0.8 * pa); c.set_line_width(3); c.stroke()
            if labels: _t(c, "WHAT YOU DID IN THE FOG", px + 380, py + 48, 34, (*acc, pa))
        for i, (age, lab, when) in enumerate(FIRSTS):
            q = ease_out(prog(lt, 1.3 + 0.55 * i, 1.8 + 0.55 * i))
            if q <= 0: continue
            x = X(age); my = y - 36 - 52 * i
            c.set_source_rgba(*acc, q); c.set_line_width(3); c.move_to(x, y - 8); c.line_to(x, my + 22); c.stroke()
            c.new_path(); c.arc(x, my, 22, 0, 2 * math.pi); c.set_source_rgba(*acc, q); c.fill()
            _t(c, str(i + 1), x, my + 11, 30, (0.06, 0.08, 0.14, q))
            if labels:
                yy = py + 106 + 56 * i
                c.new_path(); c.arc(px + 50, yy - 12, 20, 0, 2 * math.pi); c.set_source_rgba(*acc, q); c.fill()
                _t(c, str(i + 1), px + 50, yy - 1, 28, (0.06, 0.08, 0.14, q))
                _t(c, lab, px + 90, yy, 34, (*sc.INK, q), align="l")
                _t(c, when, px + 730, yy, 30, (*acc, q), align="r")
        b2 = ease_out(prog(lt, 3.6, 4.2))
        if b2 > 0 and labels:
            _t(c, "YOU LIVED ALL OF IT. YOU REMEMBER NONE OF IT.", W / 2, 118, 42, (*sc.INK, b2))


# ------------------------------------------------------------------ growth: brain volume in the first years
GROW = [("NEWBORN", 0.36), ("AGE 1", 0.72), ("AGE 2", 0.83), ("ADULT", 1.0)]


def growth(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "BRAIN VOLUME, SHARE OF AN ADULT BRAIN", W / 2, 140, 44, (*sc.INK, a))
    xs = [W * 0.17, W * 0.39, W * 0.61, W * 0.83]
    base = H * 0.62
    for i, ((lab, v), x) in enumerate(zip(GROW, xs)):
        q = ease_out(prog(lt, 0.3 + 0.5 * i, 0.9 + 0.5 * i))
        if q <= 0: continue
        s = 0.62 * v ** (1 / 3.0) * (0.85 + 0.15 * q)
        _brain(c, x, base - 120 * s, s, a=q, hip_a=0.0)
        if labels:
            _t(c, "%d %%" % round(v * 100), x, base + 120, 64, (*acc, q))
            _t(c, lab, x, base + 172, 32, (*sc.SUB, q))
    b = ease_out(prog(lt, 2.6, 3.2))
    if b > 0 and labels:
        x0, x1 = xs[0] + 120, xs[1] - 120; yy = base - 300
        c.set_source_rgba(*GOLD, b); c.set_line_width(6); c.move_to(x0, yy); c.curve_to(x0 + 80, yy - 70, x1 - 80, yy - 70, x1, yy); c.stroke()
        c.move_to(x1, yy); c.line_to(x1 - 30, yy - 16); c.line_to(x1 - 10, yy - 34); c.close_path(); c.fill()
        _t(c, "DOUBLES IN THE FIRST YEAR", (x0 + x1) / 2, yy - 76, 38, (*GOLD, b))
        _t(c, "MRI STUDY OF BABIES' BRAINS (KNICKMEYER ET AL., 2008)", W / 2, 196, 26, (*sc.SUB, b))


# ------------------------------------------------------------------ scanner: the Yale experiment
SEQ = ["face", "toy", "scene", "flower"]


def scanner(c, lt, dur, key="week", labels=True, test=False):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    bx, by = W * 0.27, H * 0.42                                       # scanner bore, front view
    c.new_path(); _rrect(c, bx - 330, by - 300, 660, 600, 120)
    c.set_source_rgba(0.86, 0.89, 0.94, a); c.fill_preserve(); c.set_source_rgba(0.35, 0.40, 0.50, a); c.set_line_width(6); c.stroke()
    c.new_path(); c.arc(bx, by, 210, 0, 2 * math.pi); c.set_source_rgba(0.10, 0.12, 0.20, a); c.fill_preserve()
    c.set_source_rgba(0.55, 0.60, 0.70, a); c.set_line_width(14); c.stroke()
    _glow(c, bx, by - 120, 220, (0.6, 0.8, 1.0), 0.18 * a)
    # the screen the baby watches
    sx, sy, sw, sh = W * 0.69, H * 0.36, 620, 400
    _rrect(c, sx - sw / 2 - 18, sy - sh / 2 - 18, sw + 36, sh + 36, 26); c.set_source_rgba(0.08, 0.09, 0.14, a); c.fill_preserve()
    c.set_source_rgba(0.45, 0.50, 0.62, a); c.set_line_width(5); c.stroke()
    look = (0.6, -0.4)
    if not test:
        per = 1.3
        i = int(max(0.0, lt - 0.6) / per) % len(SEQ)
        ph = (max(0.0, lt - 0.6) % per) / per
        on = ease_out(prog(ph, 0.0, 0.15)) * (1 - ease(prog(ph, 0.85, 1.0)))
        _pic(c, SEQ[i], sx, sy, 300, 300, a * on)
        # hippocampus inset: lights up as each picture goes in
        mx, my, ms = W * 0.62, H * 0.71, 0.32
        _brain(c, mx, my, ms, a=a, part="back", glow=on * (0.6 + 0.4 * (i % 2)))
        if labels:
            hx, hy = _hippo_xy(mx, my, ms, 5)
            _t(c, "HIPPOCAMPUS", mx + 150, my + 40, 30, (*GOLD, a * 0.95), align="l")
            c.set_source_rgba(*GOLD, 0.8 * a); c.set_line_width(3); c.move_to(hx + 10, hy + 4); c.line_to(mx + 140, my + 30); c.stroke()
            _t(c, "1. SEE A NEW PICTURE", sx, sy - sh / 2 - 50, 36, (*sc.INK, a))
    else:
        old_x, new_x = sx - 160, sx + 160
        _pic(c, "face", old_x, sy - 10, 250, 250, a)
        _pic(c, "scene", new_x, sy - 10, 250, 250, a)
        # gaze: mostly on the old picture
        t = max(0.0, lt - 0.6)
        on_old = (math.sin(t * 2.4) > -0.55)
        look = (0.35, -0.35) if on_old else (0.95, -0.3)
        gx = old_x if on_old else new_x
        _glow(c, gx, sy - 10, 170, acc, 0.30 * a)
        c.new_path(); _rrect(c, gx - 135, sy - 145, 270, 270, 22); c.set_source_rgba(*acc, 0.9 * a); c.set_line_width(7); c.stroke()
        if labels:
            _t(c, "SEEN BEFORE", old_x, sy + 160, 30, (*GOLD, a))
            _t(c, "NEW", new_x, sy + 160, 30, (*sc.SUB, a))
            _t(c, "2. LATER: OLD NEXT TO NEW", sx, sy - sh / 2 - 50, 36, (*sc.INK, a))
            q = ease(prog(lt, 0.8, min(dur, 6.0)))
            for j, (xx, frac, col) in enumerate(((old_x, 0.68, GOLD), (new_x, 0.32, GREY))):
                y0 = sy + sh / 2 + 80
                _rrect(c, xx - 110, y0, 220, 34, 10); c.set_source_rgba(1, 1, 1, 0.10 * a); c.fill()
                _rrect(c, xx - 110, y0, max(20, 220 * frac * q), 34, 10); c.set_source_rgba(*col, 0.95 * a); c.fill()
            _t(c, "LOOKING TIME", sx, sy + sh / 2 + 160, 28, (*sc.SUB, a))
    blink = (lt % 4.1) > 3.95
    _baby(c, bx, by + 10, 1.25, look=look, a=a, blink=blink)
    if labels:
        _t(c, "AWAKE BABY IN AN MRI SCANNER", bx, by + 350, 32, (*sc.SUB, a))


# ------------------------------------------------------------------ hippo: where it happens
def hippo(c, lt, dur, key="week", labels=True, part="all"):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.6))
    left = part == "front"                                         # label on the left for the front part
    x, y, s = (W * 0.60 if left else W * 0.40), H * 0.45, 1.35
    gl = ease(prog(lt, 0.8, 1.8)) * (0.85 + 0.15 * math.sin(lt * 3))
    _brain(c, x, y, s, a=a, part=part, glow=gl)
    if not labels: return
    b = ease_out(prog(lt, 1.0, 1.6))
    i = {"all": 4, "back": 6, "front": 1}[part]
    hx, hy = _hippo_xy(x, y, s, i)
    title = {"all": "HIPPOCAMPUS", "back": "BACK OF THE HIPPOCAMPUS", "front": "FRONT OF THE HIPPOCAMPUS"}[part]
    sub = {"all": "WHERE NEW MEMORIES ARE MADE", "back": "ONE MOMENT: THIS FACE, THIS TIME",
           "front": "PATTERNS ACROSS MANY MOMENTS"}[part]
    if left:
        lx, ly, al = W * 0.05, H * 0.20, "l"
        ex, ey = lx + 300, ly + 60
    else:
        lx, ly, al = W * 0.95, H * 0.20, "r"
        ex, ey = lx - 300, ly + 60
    c.set_source_rgba(*GOLD, b); c.set_line_width(4); c.move_to(hx, hy); c.line_to(ex, ey); c.stroke()
    c.new_path(); c.arc(hx, hy, 9, 0, 2 * math.pi); c.fill()
    _t(c, title, lx, ly, 42, (*GOLD, b), align=al)
    _t(c, sub, lx, ly + 46, 30, (*sc.INK, b), align=al)
    _t(c, "FRONT", x - 330, y + 290, 28, (*sc.SUB, a))
    _t(c, "BACK", x + 330, y + 290, 28, (*sc.SUB, a))


# ------------------------------------------------------------------ ages: the result by age
def ages(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    for j, (x, lab, g) in enumerate(((W * 0.29, "4 TO 12 MONTHS", 0.12), (W * 0.71, "12 TO 24 MONTHS", 1.0))):
        q = ease_out(prog(lt, 0.2 + 0.6 * j, 0.8 + 0.6 * j))
        gl = ease(prog(lt, 0.8 + 0.6 * j, 2.0 + 0.6 * j)) * g * (0.88 + 0.12 * math.sin(lt * 3 + j))
        _brain(c, x, H * 0.44, 0.95, a=q, part="back", glow=gl)
        if labels:
            _t(c, lab, x, H * 0.44 + 290, 40, (*sc.INK, q))
            _t(c, "WEAKER SIGNAL" if j == 0 else "CLEAREST SIGNAL", x, H * 0.44 + 340, 32, (*(sc.SUB if j == 0 else GOLD), q))
    b = ease_out(prog(lt, 2.4, 3.0))
    if b > 0 and labels:
        _t(c, "HIPPOCAMPUS ACTIVITY THAT PREDICTED REMEMBERING", W / 2, 140, 40, (*sc.INK, b))


# ------------------------------------------------------------------ recall: childhood amnesia sets in
def recall(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels:
        _t(c, "EVENTS A CHILD TALKED ABOUT AT AGE 3:", W / 2, 140, 42, (*sc.INK, a))
        _t(c, "HOW MANY THEY COULD STILL RECALL LATER", W / 2, 192, 32, (*sc.SUB, a))
    base, top = H * 0.76, H * 0.30
    hgt = base - top
    for j, (x, lab, v, txt, col) in enumerate(((W * 0.33, "AT AGE 5 TO 7", 0.63, "OVER 60 %", acc),
                                               (W * 0.67, "AT AGE 8 TO 9", 0.37, "UNDER 40 %", RED))):
        q = ease(prog(lt, 0.5 + 0.9 * j, 1.6 + 0.9 * j))
        if q <= 0: continue
        h = hgt * v * q
        _rrect(c, x - 130, base - hgt, 260, hgt, 22); c.set_source_rgba(1, 1, 1, 0.07 * q); c.fill()
        _rrect(c, x - 130, base - h, 260, max(h, 44), 22); c.set_source_rgba(*col, 0.92); c.fill()
        if labels:
            _t(c, txt, x, base - h - 30, 54, (*col, q))
            _t(c, lab, x, base + 60, 36, (*sc.INK, q))
    b = ease_out(prog(lt, 2.8, 3.4))
    if b > 0 and labels:
        _t(c, "BAUER & LARKINA, 2014", W / 2, 236, 26, (*sc.SUB, b))


# ------------------------------------------------------------------ rewire: new neurons vs an old memory trace
TRACE = [(300, 560), (520, 470), (720, 560), (930, 470), (1140, 560), (1350, 470), (1560, 540)]
NEW = [(620, 600), (830, 420), (1040, 620), (1250, 410), (420, 610), (1460, 420)]


def _cell(c, x, y, r, col, a, glow=0.0):
    if glow > 0: _glow(c, x, y, r * 3.0, col, 0.5 * glow * a)
    c.new_path()
    for k in range(7):
        ang = k * 2 * math.pi / 7 + 0.4
        c.move_to(x, y); c.line_to(x + 2.1 * r * math.cos(ang), y + 2.1 * r * math.sin(ang))
    c.set_source_rgba(*col, 0.55 * a); c.set_line_width(4); c.stroke()
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()


def rewire(c, lt, dur, key="million", labels=True, light=False):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    n = len(TRACE)
    broke = 1.0 if light else ease(prog(lt, 1.6, 3.0))          # how far the rewiring has gone
    lit = ease(prog(lt, 1.0, 2.0)) if light else 0.0               # optogenetic light on the tagged cells
    # links of the original trace; links 2-3 and 4-5 get torn by new cells
    torn = {2: 0, 4: 1}
    for i in range(n - 1):
        (x0, y0), (x1, y1) = TRACE[i], TRACE[i + 1]
        if i in torn and broke > 0:
            gap = 0.5 * broke
            mx, my = lerp(x0, x1, 0.5), lerp(y0, y1, 0.5)
            c.move_to(x0, y0); c.line_to(lerp(x0, mx, 1 - gap), lerp(y0, my, 1 - gap))
            c.move_to(x1, y1); c.line_to(lerp(x1, mx, 1 - gap), lerp(y1, my, 1 - gap))
        else:
            c.move_to(x0, y0); c.line_to(x1, y1)
        c.set_source_rgba(*BLUE, 0.85 * a); c.set_line_width(7); c.stroke()
        if i in torn and broke > 0.5 and not light:
            mx, my = lerp(x0, x1, 0.5), lerp(y0, y1, 0.5); k = ease(prog(broke, 0.5, 1.0))
            c.set_source_rgba(*RED, k * a); c.set_line_width(6)
            c.move_to(mx - 18, my - 18); c.line_to(mx + 18, my + 18); c.move_to(mx + 18, my - 18); c.line_to(mx - 18, my + 18); c.stroke()
    # new cells wiring in
    for j, (x, y) in enumerate(NEW):
        q = ease_out(prog(broke, j / len(NEW) * 0.7, j / len(NEW) * 0.7 + 0.3))
        if q <= 0: continue
        tx, ty = TRACE[min(n - 1, j + 1)]
        c.move_to(x, y); c.line_to(lerp(x, tx, q), lerp(y, ty, q)); c.set_source_rgba(*GREEN, 0.7 * q * a); c.set_line_width(5); c.stroke()
        _cell(c, x, y, 16 * q, GREEN, q * a)
    # the travelling signal: stops at the first torn link unless the light is on
    stop = n - 1 if (light and lit > 0.5) or broke < 0.3 else 2
    period = 2.2
    ph = (max(0.0, lt - 0.4) % period) / period
    pos = ph * (n - 1)
    if pos <= stop + 0.5:
        i = min(int(pos), n - 2); f = pos - i
        if pos > stop: f = min(f, 0.5); i = min(stop, n - 2)
        px, py = lerp(TRACE[i][0], TRACE[i + 1][0], f), lerp(TRACE[i][1], TRACE[i + 1][1], f)
        _glow(c, px, py, 60, GOLD, 0.9 * a)
    for i, (x, y) in enumerate(TRACE):
        g = lit if light else (1.0 - broke * 0.6 if i <= stop else 0.25)
        col = (0.55, 0.75, 1.0) if light and lit > 0 else BLUE
        _cell(c, x, y, 22, col, a, glow=g)
    if light and lit > 0:                                          # the light beams
        for i, (x, y) in enumerate(TRACE):
            c.move_to(x - 30, 160); c.line_to(x + 30, 160); c.line_to(x + 8, y - 30); c.line_to(x - 8, y - 30); c.close_path()
            g = cairo.LinearGradient(0, 160, 0, y); g.add_color_stop_rgba(0, 0.45, 0.75, 1.0, 0.0); g.add_color_stop_rgba(1, 0.45, 0.75, 1.0, 0.35 * lit * a)
            c.set_source(g); c.fill()
    if not labels: return
    _t(c, "REMINDER", TRACE[0][0], TRACE[0][1] + 90, 30, (*sc.SUB, a))
    ok = (light and lit > 0.5) or broke < 0.3
    _t(c, "MEMORY" if ok else "MEMORY ?", TRACE[-1][0], TRACE[-1][1] + 90, 34, (*(GOLD if ok else RED), a))
    b = ease_out(prog(lt, 2.2, 2.8))
    if light:
        _t(c, "LIGHT SWITCHES THE TAGGED CELLS BACK ON", W / 2, 120, 40, (*sc.INK, lit))
        _t(c, "IN MICE: THE LOST MEMORY RETURNS", W / 2, 840 - 70, 34, (*GOLD, b))
    else:
        _t(c, "NEW NEURONS WIRE IN", W / 2, 120, 40, (*GREEN, ease_out(prog(lt, 1.6, 2.2))))
        _t(c, "THE OLD PATH TO THE MEMORY IS LOST", W / 2, 840 - 70, 34, (*RED, b))


# ------------------------------------------------------------------ survey: memories from before age 2
def survey(c, lt, dur, key="million", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    cols, rows = 20, 5
    x0, y0, dx, dy = W * 0.5 - 19 * 38, H * 0.27, 76, 96
    for k in range(cols * rows):
        q = ease_out(prog(lt, 0.2 + 0.012 * k, 0.6 + 0.012 * k))
        if q <= 0: continue
        r_, c_ = divmod(k, cols)
        hot = k < 39 and lt > 1.8
        col = GOLD if hot else GREY
        _person(c, x0 + c_ * dx, y0 + r_ * dy, 1.25, col, q * (1.0 if hot else 0.6))
    if not labels: return
    _t(c, "6,641 PEOPLE ASKED FOR THEIR FIRST MEMORY", W / 2, 150, 40, (*sc.INK, a))
    b = ease_out(prog(lt, 1.9, 2.5))
    _t(c, "ABOUT 4 IN 10 PLACED IT AT AGE 2 OR YOUNGER", W / 2, y0 + 5 * dy + 10, 42, (*GOLD, b))
    b2 = ease_out(prog(lt, 3.4, 4.0))
    _t(c, "893 OF THEM: AGE 1 OR YOUNGER", W / 2, y0 + 5 * dy + 62, 32, (*sc.SUB, b2))
    _t(c, "AKHTAR ET AL., 2018", W / 2, 196, 26, (*sc.SUB, a))


# ------------------------------------------------------------------ words: memories frozen in old words
THEN = ["BEAR", "BOX", "BIG", "LITTLE", "PUSH"]
LATER = ["MACHINE", "SHRINK", "LEVER", "SMALLER"]


def words(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    # the machine: a box with a funnel; a big bear goes in, a small one comes out
    mx, my = W * 0.26, H * 0.50
    _rrect(c, mx - 170, my - 130, 340, 260, 30); c.set_source_rgba(0.55, 0.40, 0.85, a); c.fill_preserve()
    c.set_source_rgba(0.18, 0.12, 0.30, a); c.set_line_width(6); c.stroke()
    c.move_to(mx - 110, my - 130); c.line_to(mx - 160, my - 230); c.line_to(mx + 160, my - 230); c.line_to(mx + 110, my - 130); c.close_path()
    c.set_source_rgba(0.75, 0.60, 1.0, a); c.fill_preserve(); c.set_source_rgba(0.18, 0.12, 0.30, a); c.stroke()
    for k in range(3):
        c.new_path(); c.arc(mx - 90 + 90 * k, my - 30, 22, 0, 2 * math.pi)
        c.set_source_rgba(*((GOLD, TEAL, PINK)[k]), a * (0.6 + 0.4 * (math.sin(lt * 4 + k * 2) > 0))); c.fill()
    _t(c, "MAGIC SHRINKING MACHINE", mx, my + 60, 26, (1, 1, 1, a))
    ph = (lt % 3.0) / 3.0

    def bear(x, y, s, al):
        if al <= 0: return
        for ox, oy, r in ((0, 0, 40), (0, -56, 30), (-24, -80, 12), (24, -80, 12)):
            c.new_path(); c.arc(x + ox * s, y + oy * s, r * s, 0, 2 * math.pi); c.set_source_rgba(0.72, 0.48, 0.28, al); c.fill()
    bear(mx, lerp(my - 380, my - 220, ease(prog(ph, 0.0, 0.4))), 1.3, a * (1 - prog(ph, 0.38, 0.42)))
    bear(lerp(mx + 120, mx + 290, ease(prog(ph, 0.5, 0.9))), my + 110, 0.55, a * prog(ph, 0.48, 0.52))
    # what the child said months later
    bx, by = W * 0.70, H * 0.40
    b = ease_out(prog(lt, 1.0, 1.6))
    _rrect(c, bx - 330, by - 170, 660, 300, 40); c.set_source_rgba(0.97, 0.97, 0.95, 0.95 * b); c.fill()
    c.move_to(bx - 200, by + 130); c.line_to(bx - 260, by + 200); c.line_to(bx - 140, by + 130); c.close_path(); c.fill()
    for k, w_ in enumerate(THEN):
        q = ease_out(prog(lt, 1.4 + 0.25 * k, 1.8 + 0.25 * k))
        xx = bx - 250 + (k % 3) * 200; yy = by - 80 + (k // 3) * 110
        _rrect(c, xx - 80, yy - 40, 180, 64, 18); c.set_source_rgba(*acc, 0.9 * q * b); c.fill()
        _t(c, w_, xx + 10, yy + 4, 34, (0.06, 0.08, 0.14, q * b))
    if not labels: return
    _t(c, "MONTHS LATER: ONLY WORDS THEY KNEW BACK THEN", bx, by - 210, 32, (*sc.INK, b))
    d = ease_out(prog(lt, 3.0, 3.6))
    for k, w_ in enumerate(LATER):
        xx = bx - 240 + k * 165; yy = by + 260
        _t(c, w_, xx, yy, 28, (*sc.SUB, 0.7 * d))
        c.set_source_rgba(*RED, 0.8 * d); c.set_line_width(4); c.move_to(xx - 60, yy - 10); c.line_to(xx + 60, yy - 10); c.stroke()
    _t(c, "WORDS LEARNED LATER: NEVER USED", bx, by + 320, 28, (*RED, d))
    _t(c, "SIMCOCK & HAYNE, 2002 (EXAMPLE WORDS)", W - 120, 830, 24, (*sc.SUB, d), align="r")


# ------------------------------------------------------------------ fates: lost or locked?
def fates(c, lt, dur, key="payoff", labels=True, pick=None):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    for j, (x, title) in enumerate(((W * 0.30, "NEVER SAVED"), (W * 0.70, "SAVED, BUT LOCKED AWAY"))):
        q = ease_out(prog(lt, 0.3 + 0.7 * j, 0.9 + 0.7 * j))
        if q <= 0: continue
        dim = 0.45 if (pick == "locked" and j == 0 and lt > 2.4) else 1.0
        y = H * 0.46
        if j == 0:                                                     # a memory card crumbling to dust
            f = ease(prog((lt * 0.5) % 2.0, 0.2, 1.4))
            rng = random.Random(5)
            for k in range(160):
                px, py = rng.uniform(-160, 160), rng.uniform(-120, 120)
                dx_, dy_ = rng.uniform(20, 140), rng.uniform(-80, 60)
                c.new_path(); c.arc(x + px + dx_ * f, y + py + dy_ * f, 7, 0, 2 * math.pi)
                c.set_source_rgba(*BLUE, q * dim * (1 - 0.85 * f)); c.fill()
        else:                                                          # a memory card inside a locked box
            _rrect(c, x - 170, y - 130, 340, 260, 26); c.set_source_rgba(0.20, 0.22, 0.32, q); c.fill_preserve()
            c.set_source_rgba(*acc, q); c.set_line_width(5); c.stroke()
            _pic(c, "face", x, y - 10, 170, 170, q * 0.9)
            c.new_path(); c.arc(x + 150, y + 120, 34, math.pi, 2 * math.pi); c.set_source_rgba(*GOLD, q); c.set_line_width(10); c.stroke()
            _rrect(c, x + 104, y + 116, 92, 76, 12); c.set_source_rgba(*GOLD, q); c.fill()
            c.new_path(); c.arc(x + 150, y + 148, 9, 0, 2 * math.pi); c.set_source_rgba(0.15, 0.12, 0.05, q); c.fill()
        if labels:
            _t(c, title, x, H * 0.46 + 230, 40, (*sc.INK, q * dim))
    if pick == "locked" and labels:
        b = ease_out(prog(lt, 2.4, 3.0))
        x = W * 0.70
        _rrect(c, x - 260, H * 0.46 + 270, 520, 60, 18); c.set_source_rgba(*GOLD, 0.92 * b); c.fill()
        _t(c, "WHAT THE YALE TEAM SUSPECTS", x, H * 0.46 + 312, 30, (0.06, 0.08, 0.14, b))


# ------------------------------------------------------------------ reasons: the checklist
REASONS = [("A BRAIN STILL UNDER CONSTRUCTION", "new neurons keep rewiring the hippocampus"),
           ("NO WORDS YET", "a memory without words is hard to find again"),
           ("NO 'ME' YET", "a sense of self appears around 18 months to 2 years"),
           ("NO WAY BACK IN", "the memories may still be there, just out of reach")]


def reasons(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = REASONS[:upto] if upto else REASONS
    x0, y0, rh = W * 0.14, H * 0.16, 150
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i))
        if q <= 0: continue
        y = y0 + rh * i
        _rrect(c, x0, y, 86, 86, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 43, y + 62, 54, (*acc, q))
        if labels:
            _t(c, h1, x0 + 130, y + 46, 50, (*sc.INK, q), align="l")
            _t(c, h2, x0 + 130, y + 92, 32, (*sc.SUB, q), align="l", font=sc.BODY)


VIZ = {"missing": missing, "growth": growth, "scanner": scanner, "hippo": hippo, "ages": ages, "recall": recall,
       "rewire": rewire, "survey": survey, "words": words, "fates": fates, "reasons": reasons}
