# -*- coding: utf-8 -*-
"""Crying visuals drawn in cairo (used by topics/bo_cry.py via viz=..., options in vopt={...}).
All keys start with "cy_" so they never clash with other lf_* modules (lf_viz.draw takes the first match).

  cy_eye     - one big eye with a tear forming and rolling. stage=1 adds a warm glow. shift=px moves it (thumbnail).
  cy_moments - when we cry: loss, films, pain, joy. happy=True: weddings, reunions, winning; label=True adds
               "dimorphous expression".
  cy_film    - the tear film. stage=0 a thin film on the eye (thinner than a hair), 1 its three layers (oil, water,
               mucus), 2 inside the water: salt and lysozyme breaking bacteria (Fleming, 1922).
  cy_gland   - front view of the eye. stage=0 the tear gland and blinking (~15 a minute), 1 drainage into the nose.
  cy_kinds   - three cards: everyday (basal), reflex, emotional. vopt upto=N.
  cy_onion   - a cut onion, irritant gas rising to the eye, reflex tears.
  cy_animals - stage=0 animals share everyday + reflex tears, emotional unproven; 1 crocodile tears while eating.
  cy_baby    - stage=0 newborn crying with no tears (first tears ~1-3 months), 1 a cry carries far, a tear doesn't.
  cy_darwin  - Darwin's 1872 book: weeping as a by-product. q=True: "what are tears for?"
  cy_faces   - the 2009 photo test. stage=0 the same face with and without tears, 1 how people read each.
  cy_range   - who can see a tear: only people close by. both=True adds the scream that reaches far.
  cy_blur    - the world through tears: blurred vision, "I'm not a threat".
  cy_help    - tearful vs tearless face: more connection, more willing to help (schematic bars, no values).
  cy_sniff   - the 2023 tears study. stage=0 tears collected during sad films, 1 tears vs salt water (blind, no
               smell), 2 the 2011 study: testosterone a little lower.
  cy_game    - stage=0 the revenge game, 1 about 44 % less revenge after sniffing tears, 2 rodents + caution.
  cy_mood    - mood after a sad film (schematic). stage=0 the dip right after, 1 the lift ~90 minutes later.
  cy_comfort - stage=0 comfort helps (~3,000 crying episodes), 1 shame and judgement: less relief.
  cy_world   - stage=0 37 countries, women report crying more in every one; 1 wealthier, more individualistic
               countries report more crying (schematic trend).
  cy_recap   - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band (y > ~900) free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc
from lf_betel import (_t, _b, _rrect, _glow, _arrow, _chip, GOLD, ORANGE, RED, CYAN, BLUE, PINK,
                      GREEN, LILAC, GREY, WHITE, DARK)

TEAR = (0.56, 0.83, 1.00)
SKIN = (0.95, 0.78, 0.64)
SKIN2 = (0.80, 0.58, 0.44)
HAIR = (0.24, 0.16, 0.12)
INK = (0.05, 0.06, 0.10)
IRIS = (0.34, 0.56, 0.86)
ROSE = (1.00, 0.54, 0.60)
OIL = (1.00, 0.80, 0.36)
MUCUS = (0.78, 0.66, 1.00)
NAVY = (0.05, 0.07, 0.15)

_rng = random.Random(4127)
BOKEH = [(_rng.random(), _rng.random() * 0.85, 20 + 70 * _rng.random(), _rng.random() * 6.28) for _ in range(26)]


# ------------------------------------------------------------------ helpers
def _bg(c, lt, a=1.0, warm=False):
    g = cairo.LinearGradient(0, 0, 0, H)
    top, bot = ((0.09, 0.05, 0.08), (0.16, 0.08, 0.12)) if warm else ((0.03, 0.05, 0.12), (0.06, 0.09, 0.20))
    g.add_color_stop_rgba(0, *top, a); g.add_color_stop_rgba(1, *bot, a)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    col = ROSE if warm else TEAR
    for (x, y, r, ph) in BOKEH:
        k = 0.5 + 0.5 * math.sin(lt * 0.7 + ph)
        _glow(c, x * W + 20 * math.sin(lt * 0.2 + ph), y * H, r, col, 0.10 * a * k)


def _drop(c, x, y, s, col, a):
    """A tear drop, point up, round bottom centred at (x, y)."""
    if a <= 0: return
    c.move_to(x, y - 1.7 * s)
    c.curve_to(x + 0.25 * s, y - 1.0 * s, x + s, y - 0.55 * s, x + s, y)
    c.arc(x, y, s, 0, math.pi)
    c.curve_to(x - s, y - 0.55 * s, x - 0.25 * s, y - 1.0 * s, x, y - 1.7 * s)
    c.close_path()
    g = cairo.LinearGradient(x - s, y - s, x + s, y + s)
    g.add_color_stop_rgba(0, 0.85, 0.95, 1.0, 0.95 * a); g.add_color_stop_rgba(1, *col, 0.85 * a)
    c.set_source(g); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 0.55 * a); c.set_line_width(max(1.5, s * 0.08)); c.stroke()
    c.arc(x - 0.35 * s, y - 0.2 * s, 0.22 * s, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.75 * a); c.fill()


def _tick(c, x, y, s, col, a):
    c.set_source_rgba(*col, a); c.set_line_width(s * 0.22); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(x - 0.5 * s, y); c.line_to(x - 0.12 * s, y + 0.4 * s); c.line_to(x + 0.55 * s, y - 0.45 * s); c.stroke()


def _cross(c, x, y, s, col, a):
    c.set_source_rgba(*col, a); c.set_line_width(s * 0.22); c.set_line_cap(1)
    c.move_to(x - 0.45 * s, y - 0.45 * s); c.line_to(x + 0.45 * s, y + 0.45 * s)
    c.move_to(x + 0.45 * s, y - 0.45 * s); c.line_to(x - 0.45 * s, y + 0.45 * s); c.stroke()


def _qmark(c, x, y, s, col, a):
    _t(c, "?", x, y + s * 0.36, s, (*col, a))


def _heart(c, x, y, s, col, a):
    c.move_to(x, y + 0.9 * s)
    c.curve_to(x - 1.4 * s, y - 0.1 * s, x - 0.9 * s, y - 1.2 * s, x, y - 0.45 * s)
    c.curve_to(x + 0.9 * s, y - 1.2 * s, x + 1.4 * s, y - 0.1 * s, x, y + 0.9 * s)
    c.close_path(); c.set_source_rgba(*col, a); c.fill()


def _ell(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()


def _face(c, x, y, r, a, mood="sad", tears=0.0, lt=0.0, skin=SKIN, hair=HAIR, mark=False):
    """A simple face. mood: sad, calm, cry (open mouth, eyes shut), happy, frown. tears 0..1 = tear size.
    mark=True draws a dashed outline where a removed tear was."""
    if a <= 0: return
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*skin, a); c.fill()
    c.arc(x, y, r, math.pi + 0.15, 2 * math.pi - 0.15)
    c.curve_to(x + r * 0.5, y - r * 0.66, x - r * 0.5, y - r * 0.66, x - r * math.cos(0.15), y - r * math.sin(0.15))
    c.close_path(); c.set_source_rgba(*hair, a); c.fill()
    ex, ey = r * 0.36, y + r * 0.02
    for sx in (-1, 1):
        cx = x + sx * ex
        if mood == "cry":
            c.set_source_rgba(*INK, a); c.set_line_width(r * 0.06); c.set_line_cap(1)
            c.arc(cx, ey - r * 0.02, r * 0.12, math.pi * 0.15, math.pi * 0.85); c.stroke()
        else:
            _ell(c, cx, ey, r * 0.15, r * 0.10); c.set_source_rgba(1, 1, 1, a); c.fill()
            c.arc(cx, ey + r * 0.01, r * 0.075, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
            c.arc(cx - r * 0.025, ey - r * 0.02, r * 0.022, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
        c.set_source_rgba(*hair, a); c.set_line_width(r * 0.055); c.set_line_cap(1)
        if mood in ("sad", "cry"):      # inner ends of the brows raised
            c.move_to(cx - sx * r * 0.16, ey - r * 0.26); c.line_to(cx + sx * r * 0.14, ey - r * 0.18)
        elif mood == "frown":           # inner ends lowered
            c.move_to(cx - sx * r * 0.16, ey - r * 0.16); c.line_to(cx + sx * r * 0.14, ey - r * 0.26)
        else:
            c.move_to(cx - r * 0.15, ey - r * 0.22); c.line_to(cx + r * 0.15, ey - r * 0.22)
        c.stroke()
    my = y + r * 0.50
    c.set_source_rgba(*INK, a); c.set_line_width(r * 0.055); c.set_line_cap(1)
    if mood == "cry":
        _ell(c, x, my, r * 0.20, r * 0.15); c.set_source_rgba(0.35, 0.08, 0.10, a); c.fill()
    elif mood == "happy":
        c.arc(x, my - r * 0.14, r * 0.24, math.pi * 0.2, math.pi * 0.8); c.stroke()
    elif mood in ("sad", "frown"):
        c.arc(x, my + r * 0.16, r * 0.20, math.pi * 1.22, math.pi * 1.78); c.stroke()
    else:
        c.move_to(x - r * 0.16, my); c.line_to(x + r * 0.16, my); c.stroke()
    if tears > 0:
        for sx, ph in ((-1, 0.0), (1, 0.45)):
            u = (lt * 0.35 + ph) % 1.0
            tx = x + sx * (ex - r * 0.04); ty0 = ey + r * 0.14
            c.set_source_rgba(*TEAR, 0.35 * a * tears); c.set_line_width(r * 0.05); c.set_line_cap(1)
            c.move_to(tx, ty0); c.line_to(tx + sx * r * 0.02, ty0 + r * 0.42 * u + r * 0.05); c.stroke()
            _drop(c, tx + sx * r * 0.02, ty0 + r * 0.42 * u + r * 0.08, r * 0.07 * tears, TEAR, a * (1 - 0.6 * u))
    if mark:
        c.set_dash([8, 8]); c.set_source_rgba(1, 1, 1, 0.55 * a); c.set_line_width(3)
        for sx in (-1, 1):
            tx = x + sx * (ex - r * 0.04); _ell(c, tx, ey + r * 0.40, r * 0.07, r * 0.26); c.stroke()
        c.set_dash([])


def _person(c, x, y, s, col, a, face=None, lt=0.0):
    """A simple standing figure, head centre (x, y), size s = head radius."""
    if a <= 0: return
    _rrect(c, x - 1.2 * s, y + 1.25 * s, 2.4 * s, 3.2 * s, 1.0 * s); c.set_source_rgba(*col, a); c.fill()
    if face: _face(c, x, y, s, a, mood=face, tears=0.0, lt=lt)
    else:
        c.arc(x, y, s, 0, 2 * math.pi); c.set_source_rgba(*SKIN, a); c.fill()


def _eye(c, x, y, w, a, lt, tear=True, look=0.0):
    """A big almond eye of half-width w with lids, iris, tear line and a tear."""
    h = w * 0.55
    def almond():
        c.move_to(x - w, y); c.curve_to(x - w * 0.5, y - h, x + w * 0.5, y - h, x + w, y)
        c.curve_to(x + w * 0.5, y + h * 0.95, x - w * 0.5, y + h * 0.95, x - w, y); c.close_path()
    _glow(c, x, y, w * 1.6, TEAR, 0.18 * a)
    c.save(); almond(); c.clip()
    c.rectangle(x - w, y - h, 2 * w, 2 * h); c.set_source_rgba(0.97, 0.95, 0.94, a); c.fill()
    ix = x + look * w * 0.2
    g = cairo.RadialGradient(ix, y, w * 0.05, ix, y, w * 0.38)
    g.add_color_stop_rgba(0, 0.70, 0.86, 1.0, a); g.add_color_stop_rgba(0.6, *IRIS, a); g.add_color_stop_rgba(1, 0.12, 0.22, 0.42, a)
    c.arc(ix, y, w * 0.38, 0, 2 * math.pi); c.set_source(g); c.fill()
    c.arc(ix, y, w * 0.16, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.arc(ix - w * 0.10, y - w * 0.10, w * 0.06, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.9 * a); c.fill()
    if tear:   # a pool of tears along the lower lid
        c.rectangle(x - w, y + h * 0.72, 2 * w, h * 0.3); c.set_source_rgba(*TEAR, 0.45 * a); c.fill()
    c.restore()
    almond(); c.set_source_rgba(*SKIN2, a); c.set_line_width(w * 0.05); c.stroke()
    c.set_source_rgba(*HAIR, a); c.set_line_width(w * 0.035); c.set_line_cap(1)   # lashes
    for i in range(9):
        u = (i + 0.5) / 9; px = x - w + 2 * w * u; py = y - h * 4 * u * (1 - u) * 0.98
        c.move_to(px, py); c.line_to(px + (u - 0.5) * w * 0.25, py - w * 0.16); c.stroke()
    if tear:
        u = (lt * 0.28) % 1.0
        tx = x + w * 0.55; ty = y + h * 0.75 + u * w * 1.1
        c.set_source_rgba(*TEAR, 0.35 * a); c.set_line_width(w * 0.04)
        c.move_to(tx, y + h * 0.7); c.line_to(tx + 3, ty); c.stroke()
        _drop(c, tx + 3, ty + w * 0.04, w * 0.09 * ease_out(prog(u, 0, 0.15)), TEAR, a * (1 - 0.7 * prog(u, 0.7, 1.0)))


def _card(c, x, y, w, h, col, a):
    _rrect(c, x, y, w, h, 28); c.set_source_rgba(*col, 0.14 * a); c.fill()
    _rrect(c, x, y, w, h, 28); c.set_source_rgba(*col, 0.85 * a); c.set_line_width(4); c.stroke()


# ------------------------------------------------------------------ cy_eye
def cy_eye(c, lt, dur, key="cold", labels=True, stage=0, shift=0):
    _bg(c, lt, warm=(stage == 1))
    a = ease_out(prog(lt, 0.0, 0.8))
    x = W / 2 + shift; y = H * 0.44
    if stage == 1: _glow(c, x, y, 640, ROSE, 0.35 * a)
    _eye(c, x, y, 430, a, lt + 1.5, tear=True, look=0.15 * math.sin(lt * 0.5))


# ------------------------------------------------------------------ cy_moments
def _icon(c, kind, x, y, s, a):
    if kind == "loss":      # a lily
        c.set_source_rgba(*GREEN, a); c.set_line_width(6); c.move_to(x, y + s); c.line_to(x, y); c.stroke()
        for ang in (-0.9, -0.3, 0.3, 0.9):
            c.save(); c.translate(x, y); c.rotate(ang); _ell(c, 0, -s * 0.42, s * 0.16, s * 0.45)
            c.set_source_rgba(0.96, 0.96, 1.0, a); c.fill(); c.restore()
    elif kind == "film":    # a film frame
        _rrect(c, x - s * 0.9, y - s * 0.6, s * 1.8, s * 1.2, 10); c.set_source_rgba(*GREY, a); c.fill()
        _rrect(c, x - s * 0.62, y - s * 0.4, s * 1.24, s * 0.8, 6); c.set_source_rgba(*NAVY, a); c.fill()
        for k in range(5):
            for yy in (y - s * 0.52, y + s * 0.46):
                c.rectangle(x - s * 0.8 + k * s * 0.36, yy - 5, s * 0.16, 10); c.set_source_rgba(*NAVY, a); c.fill()
        c.move_to(x - s * 0.15, y - s * 0.22); c.line_to(x + s * 0.25, y); c.line_to(x - s * 0.15, y + s * 0.22)
        c.close_path(); c.set_source_rgba(*GOLD, a); c.fill()
    elif kind == "pain":    # a plaster
        c.save(); c.translate(x, y); c.rotate(-0.6)
        _rrect(c, -s * 0.95, -s * 0.3, s * 1.9, s * 0.6, s * 0.3); c.set_source_rgba(0.93, 0.75, 0.58, a); c.fill()
        _rrect(c, -s * 0.35, -s * 0.3, s * 0.7, s * 0.6, 6); c.set_source_rgba(0.98, 0.88, 0.76, a); c.fill()
        c.restore()
    elif kind == "joy" or kind == "win":   # a trophy
        c.move_to(x - s * 0.55, y - s * 0.7); c.line_to(x + s * 0.55, y - s * 0.7)
        c.curve_to(x + s * 0.55, y + s * 0.1, x + s * 0.2, y + s * 0.25, x, y + s * 0.25)
        c.curve_to(x - s * 0.2, y + s * 0.25, x - s * 0.55, y + s * 0.1, x - s * 0.55, y - s * 0.7)
        c.close_path(); c.set_source_rgba(*GOLD, a); c.fill()
        c.rectangle(x - s * 0.08, y + s * 0.2, s * 0.16, s * 0.4); c.fill()
        _rrect(c, x - s * 0.4, y + s * 0.6, s * 0.8, s * 0.22, 6); c.fill()
        c.set_line_width(8)
        c.arc(x - s * 0.55, y - s * 0.35, s * 0.25, math.pi * 0.5, math.pi * 1.5); c.stroke()
        c.arc(x + s * 0.55, y - s * 0.35, s * 0.25, -math.pi * 0.5, math.pi * 0.5); c.stroke()
    elif kind == "wedding":  # two rings
        c.set_line_width(s * 0.14)
        c.arc(x - s * 0.3, y, s * 0.45, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.stroke()
        c.arc(x + s * 0.3, y, s * 0.45, 0, 2 * math.pi); c.set_source_rgba(0.90, 0.92, 0.98, a); c.stroke()
        c.move_to(x - s * 0.3, y - s * 0.62); c.line_to(x - s * 0.18, y - s * 0.78); c.line_to(x - s * 0.3, y - s * 0.94)
        c.line_to(x - s * 0.42, y - s * 0.78); c.close_path(); c.set_source_rgba(*CYAN, a); c.fill()
    elif kind == "reunion":  # two figures hugging
        _person(c, x - s * 0.32, y - s * 0.35, s * 0.3, ROSE, a)
        _person(c, x + s * 0.32, y - s * 0.35, s * 0.3, BLUE, a)
        _heart(c, x, y - s * 0.95, s * 0.2, PINK, a)


def cy_moments(c, lt, dur, key="cold", labels=True, happy=False, label=False):
    _bg(c, lt, warm=happy)
    items = ([("wedding", "WEDDINGS"), ("reunion", "REUNIONS"), ("win", "WINNING")] if happy else
             [("loss", "LOSS"), ("film", "FILMS"), ("pain", "PAIN"), ("joy", "JOY")])
    n = len(items); gap = W * (0.78 / n)
    y0 = H * (0.36 if label else 0.42)
    for i, (k, name) in enumerate(items):
        q = ease_out(prog(lt, 0.2 + 0.45 * i, 0.9 + 0.45 * i))
        x = W * 0.11 + gap * (i + 0.5)
        _card(c, x - gap * 0.42, y0 - 210, gap * 0.84, 420, ROSE if happy else TEAR, q)
        _icon(c, k, x, y0 - 40, 110, q)
        _drop(c, x + gap * 0.28, y0 - 150, 18, TEAR, q)
        if labels: _t(c, name, x, y0 + 150, 52, (*WHITE, q))
    if label and labels:
        q = ease_out(prog(lt, 1.6, 2.4))
        _t(c, "A DIMORPHOUS EXPRESSION", W / 2, H * 0.72, 66, (*GOLD, q))
        _b(c, "A reaction that looks like the opposite feeling", W / 2, H * 0.79, 38, (*WHITE, q))


# ------------------------------------------------------------------ cy_film
def cy_film(c, lt, dur, key="hour", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.7))
    if stage == 0:
        cx, cy, R = W * 0.36, H * 0.95 + 520, 1000          # a big curve of eye surface
        c.arc(cx, cy, R, math.pi * 1.25, math.pi * 1.75); c.set_line_width(60); c.set_source_rgba(0.95, 0.93, 0.92, a); c.stroke()
        f = ease(prog(lt, 0.6, 2.2))
        c.arc(cx, cy, R + 36, math.pi * 1.25, math.pi * (1.25 + 0.5 * f)); c.set_line_width(12)
        c.set_source_rgba(*TEAR, 0.9 * a); c.stroke()
        q = ease_out(prog(lt, 1.8, 2.6))
        hx, hy = W * 0.80, H * 0.34                              # a hair, end-on, for scale
        c.arc(hx, hy, 70, 0, 2 * math.pi); c.set_source_rgba(*HAIR, q); c.fill()
        c.arc(hx, hy, 70, 0, 2 * math.pi); c.set_source_rgba(0.6, 0.45, 0.3, q); c.set_line_width(4); c.stroke()
        c.rectangle(hx - 70, hy + 140, 140, 10); c.set_source_rgba(*TEAR, q); c.fill()
        if labels:
            _t(c, "THE TEAR FILM", W * 0.36, H * 0.20, 64, (*TEAR, a))
            _b(c, "Always on your eye", W * 0.36, H * 0.27, 38, (*WHITE, a))
            _b(c, "A HAIR", hx, hy - 100, 34, (*WHITE, q))
            _b(c, "THE TEAR FILM", hx, hy + 200, 34, (*TEAR, q))
            _t(c, "THINNER THAN A HAIR", hx, hy + 270, 46, (*GOLD, q))
    elif stage == 1:
        x0, x1 = W * 0.16, W * 0.70
        layers = [("OIL", "stops it drying out", OIL, 70), ("WATER", "the thick middle", TEAR, 220),
                  ("MUCUS", "holds it onto the eye", MUCUS, 70)]
        y = H * 0.18
        for i, (name, sub, col, h) in enumerate(layers):
            q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.9 + 0.6 * i))
            wob = [6 * math.sin(lt * 1.5 + k * 0.7 + i) for k in range(13)]
            c.move_to(x0, y + wob[0])
            for k in range(1, 13): c.line_to(x0 + (x1 - x0) * k / 12, y + wob[k])
            c.line_to(x1, y + h); c.line_to(x0, y + h); c.close_path()
            c.set_source_rgba(*col, 0.75 * q); c.fill()
            if labels:
                _t(c, name, x1 + 50, y + h / 2 + 6, 54, (*col, q), align="l")
                _b(c, sub, x1 + 50, y + h / 2 + 52, 32, (*WHITE, q), align="l")
            y += h + 14
        c.rectangle(x0, y, x1 - x0, 150); c.set_source_rgba(0.95, 0.93, 0.92, a); c.fill()
        if labels: _t(c, "THE EYE", (x0 + x1) / 2, y + 92, 48, (*INK, a))
    else:
        x0, y0, w, h = W * 0.10, H * 0.14, W * 0.62, H * 0.66
        _rrect(c, x0, y0, w, h, 40); c.set_source_rgba(*TEAR, 0.16 * a); c.fill()
        r = random.Random(7)
        for k in range(22):                                   # salt crystals
            sx, sy = x0 + 40 + r.random() * (w - 80), y0 + 40 + r.random() * (h - 80)
            if sx < x0 + 240 and sy < y0 + 120: sy += 140
            c.save(); c.translate(sx + 6 * math.sin(lt + k), sy); c.rotate(r.random())
            c.rectangle(-9, -9, 18, 18); c.set_source_rgba(1, 1, 1, 0.7 * a); c.fill(); c.restore()
        bx, by = x0 + w * 0.62, y0 + h * 0.48                 # a bacterium being cut open
        cut = ease(prog(lt, 1.2, 3.0))
        for sx in (-1, 1):
            c.save(); c.translate(bx + sx * 30 * cut, by + sx * 10 * cut); c.rotate(0.3 + sx * 0.25 * cut)
            _rrect(c, -110 if sx < 0 else 4, -46, 106, 92, 46); c.set_source_rgba(*GREEN, (1 - 0.4 * cut) * a); c.fill()
            c.restore()
        lx = lerp(x0 + w * 0.22, bx - 150, ease(prog(lt, 0.4, 1.4)))   # lysozyme
        c.move_to(lx, by); c.arc(lx, by, 70, 0.5, 2 * math.pi - 0.5); c.close_path()
        c.set_source_rgba(*GOLD, a); c.fill()
        if labels:
            _b(c, "SALT", x0 + 120, y0 + 70, 36, (*WHITE, a))
            _t(c, "LYSOZYME", lx, by + 130, 44, (*GOLD, a))
            _t(c, "BACTERIA", bx, by - 90, 44, (*GREEN, a))
            q = ease_out(prog(lt, 2.4, 3.2))
            _t(c, "FLEMING, 1922", W * 0.86, H * 0.40, 56, (*GOLD, q))
            _b(c, "years before", W * 0.86, H * 0.47, 36, (*WHITE, q))
            _b(c, "penicillin (1928)", W * 0.86, H * 0.52, 36, (*WHITE, q))


# ------------------------------------------------------------------ cy_gland
def cy_gland(c, lt, dur, key="hour", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.7))
    x, y, w = W * 0.37, H * 0.42, 280
    blink = 0.0
    if stage == 0:
        ph = (lt % 4.0)
        blink = clamp(1 - abs(ph - 2.0) / 0.18)              # a blink every 4 s
    bx0, by0, bw, bh = x - w * 1.9, y - w * 1.2, w * 3.8, w * 2.5
    _rrect(c, bx0, by0, bw, bh, 110); c.set_source_rgba(*SKIN, 0.92 * a); c.fill()
    px, py = x - w * 0.92, y + w * 0.06                       # inner corner (puncta)
    nx = px - 150                                              # the side of the nose
    c.move_to(nx + 30, by0 + 40); c.curve_to(nx + 10, y + 60, nx - 40, y + 230, nx - 30, y + 280)
    c.curve_to(nx - 10, y + 320, nx + 60, y + 320, nx + 90, y + 290)
    c.set_source_rgba(*SKIN2, a); c.set_line_width(9); c.set_line_cap(1); c.stroke()
    _ell(c, nx + 30, y + 285, 30, 14); c.set_source_rgba(*SKIN2, 0.8 * a); c.fill()
    _eye(c, x, y, w, a, lt, tear=False)
    if blink > 0:
        c.save(); c.move_to(x - w, y); c.curve_to(x - w * 0.5, y - w * 0.55, x + w * 0.5, y - w * 0.55, x + w, y)
        c.curve_to(x + w * 0.5, y + w * 0.52, x - w * 0.5, y + w * 0.52, x - w, y); c.close_path(); c.clip()
        c.rectangle(x - w, y - w * 0.6, 2 * w, w * 1.15 * blink); c.set_source_rgba(*SKIN2, a); c.fill(); c.restore()
    gx, gy = x + w * 0.95, y - w * 0.80                        # tear gland, upper outer corner
    _ell(c, gx, gy, 110, 52); c.set_source_rgba(*PINK, 0.9 * a); c.fill()
    lx = bx0 + bw + 50                                         # labels sit right of the face panel
    if stage == 0:
        for k in range(4):
            u = (lt * 0.5 + k * 0.25) % 1.0
            _drop(c, lerp(gx - 40, x - w * 0.5, u), lerp(gy + 40, y - w * 0.3, u) + 50 * math.sin(u * 3), 12, TEAR, a * (1 - u))
        if labels:
            c.set_source_rgba(*PINK, a); c.set_line_width(4); c.move_to(gx + 110, gy); c.line_to(lx - 20, gy); c.stroke()
            _t(c, "TEAR GLAND", lx, gy + 18, 52, (*PINK, a), align="l")
            _b(c, "makes the watery layer", lx, gy + 70, 34, (*WHITE, a), align="l")
            q = ease_out(prog(lt, 1.2, 2.0))
            _t(c, "~15 BLINKS", lx, y + 150, 60, (*GOLD, q), align="l")
            _b(c, "A MINUTE, EACH ONE", lx, y + 205, 34, (*WHITE, q), align="l")
            _b(c, "SPREADS A FRESH COAT", lx, y + 250, 34, (*WHITE, q), align="l")
    else:
        f = ease(prog(lt, 0.6, 2.4))
        ex, ey = nx + 40, y + 250                              # duct runs down beside the nose
        c.set_source_rgba(*TEAR, 0.85 * a); c.set_line_width(18); c.set_line_cap(1)
        c.move_to(px, py); c.line_to(px - 60, py + 20); c.line_to(lerp(px - 60, ex, f), lerp(py + 20, ey, f)); c.stroke()
        for k in range(3):
            u = (lt * 0.6 + k / 3) % 1.0
            if u < f: _drop(c, lerp(px - 60, ex, u), lerp(py + 20, ey, u), 11, (0.9, 0.97, 1), a)
        for dy in (0, -24):
            c.arc(px + 4, py + dy, 9, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
        if labels:
            q = ease_out(prog(lt, 1.0, 1.8))
            c.set_source_rgba(*TEAR, q); c.set_line_width(4); c.move_to(px + 20, py - 12)
            c.line_to(px + 120, by0 - 30); c.line_to(lx - 20, by0 - 30); c.stroke()
            _t(c, "TWO TINY DRAIN HOLES", lx, by0 - 12, 48, (*TEAR, q), align="l")
            q2 = ease_out(prog(lt, 2.2, 3.0))
            _t(c, "STRAIGHT INTO THE NOSE", lx, y + 200, 58, (*GOLD, q2), align="l")
            _b(c, "why crying gives you", lx, y + 255, 34, (*WHITE, q2), align="l")
            _b(c, "a runny nose", lx, y + 298, 34, (*WHITE, q2), align="l")


# ------------------------------------------------------------------ cy_kinds
def _onion(c, x, y, s, a, cut=False):
    _ell(c, x, y, s, s * 0.9); c.set_source_rgba(0.80, 0.50, 0.62, a); c.fill()
    c.set_source_rgba(0.95, 0.80, 0.86, a); c.set_line_width(s * 0.05)
    for k in (0.75, 0.5, 0.25):
        _ell(c, x, y, s * k, s * 0.9 * k); c.stroke() if cut else c.new_path()
    if not cut:
        c.move_to(x - s * 0.1, y - s * 0.85); c.line_to(x, y - s * 1.3); c.line_to(x + s * 0.1, y - s * 0.85)
        c.close_path(); c.set_source_rgba(*GREEN, a); c.fill()


KINDS = [("EVERYDAY", "always on: keeps the eye wet", TEAR),
         ("REFLEX", "smoke, dust, wind, onions", GOLD),
         ("EMOTIONAL", "from feelings alone", ROSE)]


def cy_kinds(c, lt, dur, key="hour", labels=True, upto=3):
    _bg(c, lt)
    for i, (name, sub, col) in enumerate(KINDS[:upto]):
        new = (i == upto - 1)
        q = ease_out(prog(lt, 0.3, 1.0)) if new else 1.0
        x = W * (0.20 + 0.30 * i)
        _card(c, x - 250, H * 0.16, 500, 560, col, q)
        _t(c, str(i + 1), x, H * 0.16 + 90, 64, (*col, q))
        if i == 0: _eye(c, x, H * 0.43, 140, q, lt, tear=False)
        elif i == 1: _onion(c, x, H * 0.45, 100, q)
        else:
            _heart(c, x, H * 0.43, 95, ROSE, q); _drop(c, x + 110, H * 0.50, 22, TEAR, q)
        if labels:
            _t(c, name, x, H * 0.16 + 440, 54, (*WHITE, q))
            _b(c, sub, x, H * 0.16 + 500, 30, (*WHITE, 0.85 * q))
    if upto >= 3 and labels:
        q = ease_out(prog(lt, 1.6, 2.4))
        _chip(c, "HUMANS ONLY?", W * 0.80, H * 0.80, ROSE, q, size=46)


# ------------------------------------------------------------------ cy_onion
def cy_onion(c, lt, dur, key="hour", labels=True):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.7))
    ox, oy = W * 0.30, H * 0.64
    _ell(c, ox, oy + 120, 330, 40); c.set_source_rgba(0.55, 0.38, 0.24, a); c.fill()       # a board
    _onion(c, ox, oy, 150, a, cut=True)
    c.set_source_rgba(0.85, 0.88, 0.95, a); c.set_line_width(16); c.set_line_cap(1)          # knife
    c.move_to(ox - 40, oy - 230); c.line_to(ox + 260, oy - 200); c.stroke()
    _rrect(c, ox + 250, oy - 222, 130, 40, 14); c.set_source_rgba(0.25, 0.18, 0.14, a); c.fill()
    for k in range(7):                                       # irritant gas drifting to the eye
        u = (lt * 0.35 + k / 7) % 1.0
        gx = lerp(ox + 40 * math.sin(k), W * 0.70, u); gy = lerp(oy - 160, H * 0.30, u) + 30 * math.sin(u * 7 + k)
        _glow(c, gx, gy, 70, (0.80, 1.0, 0.55), 0.55 * a * math.sin(u * math.pi))
    _eye(c, W * 0.74, H * 0.30, 210, a, lt, tear=True)
    if labels:
        q = ease_out(prog(lt, 1.0, 1.8))
        _t(c, "IRRITANT GAS", W * 0.52, H * 0.56, 50, (0.80, 1.0, 0.55, q))
        q2 = ease_out(prog(lt, 2.2, 3.0))
        _t(c, "REFLEX TEARS WASH IT OUT", W * 0.74, H * 0.62, 50, (*GOLD, q2))


# ------------------------------------------------------------------ cy_animals
def _dog(c, x, y, s, col, a):
    _ell(c, x, y, s * 1.1, s * 0.5); c.set_source_rgba(*col, a); c.fill()
    c.arc(x + s * 1.05, y - s * 0.55, s * 0.42, 0, 2 * math.pi); c.fill()
    _ell(c, x + s * 1.45, y - s * 0.45, s * 0.28, s * 0.18); c.fill()
    _ell(c, x + s * 0.85, y - s * 0.55, s * 0.14, s * 0.32); c.fill()
    for dx in (-0.8, -0.45, 0.5, 0.85):
        c.rectangle(x + dx * s - s * 0.08, y + s * 0.2, s * 0.16, s * 0.75); c.fill()
    c.set_line_width(s * 0.12); c.set_line_cap(1); c.move_to(x - s * 1.05, y - s * 0.1)
    c.curve_to(x - s * 1.4, y - s * 0.4, x - s * 1.4, y - s * 0.7, x - s * 1.3, y - s * 0.8); c.set_source_rgba(*col, a); c.stroke()


def _elephant(c, x, y, s, col, a):
    _ell(c, x, y, s * 1.2, s * 0.75); c.set_source_rgba(*col, a); c.fill()
    c.arc(x + s * 1.15, y - s * 0.45, s * 0.55, 0, 2 * math.pi); c.fill()
    for dx in (-0.8, -0.35, 0.35, 0.8):
        c.rectangle(x + dx * s - s * 0.16, y + s * 0.3, s * 0.32, s * 0.85); c.fill()
    c.set_line_width(s * 0.22); c.set_line_cap(1); c.move_to(x + s * 1.55, y - s * 0.3)
    c.curve_to(x + s * 1.75, y + s * 0.2, x + s * 1.6, y + s * 0.6, x + s * 1.8, y + s * 0.95); c.stroke()
    _ell(c, x + s * 0.95, y - s * 0.35, s * 0.35, s * 0.5); c.set_source_rgba(*[v * 0.8 for v in col], a); c.fill()


def _cat(c, x, y, s, col, a):
    _ell(c, x, y, s * 0.6, s * 0.75); c.set_source_rgba(*col, a); c.fill()
    c.arc(x, y - s * 0.95, s * 0.42, 0, 2 * math.pi); c.fill()
    for sx in (-1, 1):
        c.move_to(x + sx * s * 0.38, y - s * 1.1); c.line_to(x + sx * s * 0.3, y - s * 1.6); c.line_to(x + sx * s * 0.05, y - s * 1.3)
        c.close_path(); c.fill()
    c.set_line_width(s * 0.14); c.set_line_cap(1); c.move_to(x + s * 0.5, y + s * 0.5)
    c.curve_to(x + s * 1.1, y + s * 0.5, x + s * 1.1, y - s * 0.2, x + s * 0.9, y - s * 0.4); c.stroke()


def _croc(c, x, y, s, a, lt):
    col = (0.36, 0.56, 0.30)
    jaw = 0.18 + 0.12 * (0.5 + 0.5 * math.sin(lt * 3))
    c.set_source_rgba(*col, a)
    c.move_to(x - s * 2.2, y); c.curve_to(x - s * 1.4, y - s * 0.55, x, y - s * 0.5, x + s * 0.4, y - s * 0.35)
    c.line_to(x + s * 2.0, y - s * 0.35 - s * jaw * 2.2); c.line_to(x + s * 2.0, y - s * 0.1 - s * jaw * 2.2)
    c.line_to(x + s * 0.45, y - s * 0.05); c.line_to(x + s * 2.0, y + s * 0.05); c.line_to(x + s * 2.0, y + s * 0.25)
    c.line_to(x + s * 0.3, y + s * 0.35); c.curve_to(x - s * 0.5, y + s * 0.5, x - s * 1.6, y + s * 0.4, x - s * 2.2, y)
    c.close_path(); c.fill()
    c.set_source_rgba(1, 1, 1, a)                                     # teeth
    for k in range(6):
        tx = x + s * (0.6 + 0.24 * k)
        c.move_to(tx, y - s * 0.02); c.line_to(tx + s * 0.06, y - s * 0.14); c.line_to(tx + s * 0.12, y - s * 0.02); c.fill()
    for dx in (-1.3, 0.0):
        c.rectangle(x + dx * s - s * 0.1, y + s * 0.3, s * 0.2, s * 0.45); c.set_source_rgba(*col, a); c.fill()
    c.arc(x + s * 0.35, y - s * 0.5, s * 0.16, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
    c.arc(x + s * 0.37, y - s * 0.52, s * 0.07, 0, 2 * math.pi); c.set_source_rgba(0.95, 0.85, 0.30, a); c.fill()
    u = (lt * 0.4) % 1.0
    _drop(c, x + s * 0.40, y - s * 0.30 + u * s * 0.5, s * 0.08, TEAR, a * (1 - u))
    ex = x + s * 2.0 + 10
    c.rectangle(ex, y - s * 0.12 - s * jaw, s * 0.5, s * 0.16); c.set_source_rgba(0.80, 0.55, 0.40, a); c.fill()   # a bite of food


def cy_animals(c, lt, dur, key="week", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.7))
    if stage == 0:
        cols = [("EVERYDAY", TEAR), ("REFLEX", GOLD), ("EMOTIONAL", ROSE)]
        x0 = W * 0.42
        for j, (name, col) in enumerate(cols):
            if labels: _t(c, name, x0 + j * 330 + 140, H * 0.16, 46, (*col, a))
        rows = [("DOG", _dog, 60), ("ELEPHANT", _elephant, 55), ("CAT", _cat, 55)]
        for i, (name, fn, s) in enumerate(rows):
            q = ease_out(prog(lt, 0.3 + 0.4 * i, 0.9 + 0.4 * i))
            y = H * (0.32 + 0.20 * i)
            _rrect(c, W * 0.05, y - 80, W * 0.90, 150, 30); c.set_source_rgba(1, 1, 1, 0.05 * q); c.fill()
            fn(c, W * 0.13, y + (25 if fn is _cat else 0), s, (0.80, 0.82, 0.90), q)
            if labels: _t(c, name, W * 0.30, y + 16, 46, (*WHITE, q))
            _tick(c, x0 + 140, y, 56, GREEN, q); _tick(c, x0 + 470, y, 56, GREEN, q)
            _qmark(c, x0 + 800, y, 90, ROSE, q * ease_out(prog(lt, 1.8, 2.4)))
        if labels:
            q = ease_out(prog(lt, 2.4, 3.2))
            _t(c, "EMOTIONAL TEARS: NEVER SHOWN IN ANY ANIMAL", W / 2, H * 0.845, 50, (*GOLD, q))
    else:
        _croc(c, W * 0.40, H * 0.50, 190, a, lt)
        if labels:
            q = ease_out(prog(lt, 0.8, 1.6))
            _t(c, "CROCODILE TEARS ARE REAL", W / 2, H * 0.16, 70, (*GOLD, q))
            _b(c, "alligators and caimans, filmed while feeding (2007)", W / 2, H * 0.23, 36, (*WHITE, q))
            q2 = ease_out(prog(lt, 2.4, 3.2))
            _chip(c, "PLUMBING, NOT GUILT", W / 2, H * 0.82, ROSE, q2, size=46)


# ------------------------------------------------------------------ cy_baby
def _waves(c, x, y, lt, a, n=4, rmax=420, col=GOLD, span=0.8):
    for k in range(n):
        u = (lt * 0.5 + k / n) % 1.0
        c.arc(x, y, 60 + rmax * u, -span, span); c.set_source_rgba(*col, a * (1 - u)); c.set_line_width(10); c.stroke()


def cy_baby(c, lt, dur, key="week", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.7))
    if stage == 0:
        bx, by = W * 0.34, H * 0.42
        _ell(c, bx, by + 240, 200, 120); c.set_source_rgba(0.75, 0.85, 1.0, a); c.fill()      # a blanket
        _face(c, bx, by, 200, a, mood="cry", lt=lt, hair=(0.85, 0.70, 0.55))
        _waves(c, bx + 210, by + 80, lt, a, rmax=380)
        if labels:
            _t(c, "LOUD, BUT NO TEARS", W * 0.34, H * 0.12, 58, (*GOLD, a))
            q = ease_out(prog(lt, 1.4, 2.2))
            x0, x1, ty = W * 0.62, W * 0.94, H * 0.66                     # a timeline in months
            c.set_source_rgba(*WHITE, q); c.set_line_width(5); c.move_to(x0, ty); c.line_to(x1, ty); c.stroke()
            for m in range(5):
                xm = lerp(x0, x1, m / 4); c.move_to(xm, ty - 14); c.line_to(xm, ty + 14); c.stroke()
                _b(c, str(m), xm, ty + 56, 34, (*WHITE, q))
            _b(c, "MONTHS", (x0 + x1) / 2, ty + 110, 32, (*WHITE, 0.8 * q))
            _rrect(c, lerp(x0, x1, 0.25), ty - 30, (x1 - x0) * 0.5, 60, 20); c.set_source_rgba(*TEAR, 0.35 * q); c.fill()
            _drop(c, lerp(x0, x1, 0.5), ty - 90, 28, TEAR, q)
            _t(c, "FIRST TEARS", lerp(x0, x1, 0.5), ty - 160, 48, (*TEAR, q))
    else:
        bx, by = W * 0.20, H * 0.46
        _face(c, bx, by, 130, a, mood="cry", lt=lt, hair=(0.85, 0.70, 0.55))
        _waves(c, bx + 140, by + 50, lt, a, n=5, rmax=900, span=0.5)
        c.rectangle(W * 0.70, H * 0.18, 12, H * 0.56); c.set_source_rgba(*GREY, 0.8 * a); c.fill()       # a wall
        _person(c, W * 0.84, H * 0.40, 60, BLUE, a, face="calm", lt=lt)
        if labels:
            _t(c, "A CRY TRAVELS", W * 0.42, H * 0.14, 58, (*GOLD, a))
            _b(c, "it reaches the next room", W * 0.84, H * 0.72, 34, (*WHITE, a))
            q = ease_out(prog(lt, 2.0, 2.8))
            _drop(c, W * 0.50, H * 0.70, 30, TEAR, q)
            _t(c, "BUT A SILENT TEAR?", W * 0.50, H * 0.81, 54, (*TEAR, q))


# ------------------------------------------------------------------ cy_darwin
def cy_darwin(c, lt, dur, key="week", labels=True, q=False):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.7))
    bx, by, bw, bh = W * 0.12, H * 0.14, 520, 680
    c.save(); c.translate(bx + bw / 2, by + bh / 2); c.rotate(-0.04 + 0.01 * math.sin(lt * 0.6))
    _rrect(c, -bw / 2, -bh / 2, bw, bh, 18); c.set_source_rgba(0.42, 0.22, 0.16, a); c.fill()
    _rrect(c, -bw / 2 + 28, -bh / 2 + 28, bw - 56, bh - 56, 10); c.set_source_rgba(0.85, 0.70, 0.40, 0.8 * a)
    c.set_line_width(4); c.stroke()
    if labels:
        for i, ln in enumerate(("THE EXPRESSION", "OF THE EMOTIONS", "IN MAN AND", "ANIMALS")):
            _t(c, ln, 0, -170 + i * 62, 46, (0.95, 0.85, 0.55, a))
        _b(c, "CHARLES DARWIN", 0, 170, 32, (0.95, 0.85, 0.55, a))
        _b(c, "1872", 0, 230, 34, (0.95, 0.85, 0.55, a))
    c.restore()
    if not q:
        k = ease_out(prog(lt, 1.0, 1.8))
        _eye(c, W * 0.70, H * 0.36, 190, k, lt, tear=True)
        if labels:
            _t(c, "WEEPING:", W * 0.70, H * 0.66, 56, (*WHITE, k))
            _t(c, "A BY-PRODUCT, NO USE?", W * 0.70, H * 0.74, 56, (*GOLD, k))
    else:
        k = ease_out(prog(lt, 0.4, 1.2))
        _qmark(c, W * 0.70, H * 0.42, 300 + 10 * math.sin(lt * 2), GOLD, k)
        _drop(c, W * 0.79, H * 0.36, 40, TEAR, k)
        if labels: _t(c, "WHAT ARE TEARS FOR?", W * 0.70, H * 0.74, 60, (*WHITE, k))


# ------------------------------------------------------------------ cy_faces
def cy_faces(c, lt, dur, key="year", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.7))
    for i, (tears, name, verdict, col) in enumerate(((1.0, "WITH TEARS", "CLEARLY SAD", ROSE),
                                                     (0.0, "TEARS REMOVED", "WORRIED? PUZZLED? CALM?", GREY))):
        x = W * (0.28 + 0.44 * i); y = H * 0.42
        q = a if i == 0 else ease_out(prog(lt, 0.8, 1.6))
        _rrect(c, x - 300, y - 300, 600, 600, 40); c.set_source_rgba(1, 1, 1, 0.06 * q); c.fill()
        _face(c, x, y, 220, q, mood="sad", tears=tears, lt=lt, mark=(tears == 0 and stage == 0))
        if labels:
            _t(c, name, x, y - 330, 50, (*WHITE, q))
            if stage == 1:
                k = ease_out(prog(lt, 0.4 + 0.8 * i, 1.2 + 0.8 * i))
                _t(c, verdict, x, y + 360, 50, (*col, k))
    if labels and stage == 0:
        q = ease_out(prog(lt, 2.0, 2.8))
        _t(c, "SAME PHOTO, TEARS DIGITALLY ERASED (2009)", W / 2, H * 0.84, 44, (*GOLD, q))


# ------------------------------------------------------------------ cy_range
def cy_range(c, lt, dur, key="year", labels=True, both=False):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.7))
    x, y = W * 0.50, H * 0.46
    if both:
        for k in range(4):
            u = (lt * 0.35 + k / 4) % 1.0
            c.arc(x, y, 300 + 700 * u, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 0.6 * a * (1 - u)); c.set_line_width(8); c.stroke()
    c.arc(x, y, 270, 0, 2 * math.pi); c.set_source_rgba(*TEAR, 0.12 * a); c.fill()
    c.arc(x, y, 270, 0, 2 * math.pi); c.set_source_rgba(*TEAR, 0.7 * a); c.set_line_width(5); c.stroke()
    _person(c, x, y - 40, 70, ROSE, a)
    _face(c, x, y - 40, 70, a, mood="sad", tears=1.0, lt=lt)
    _person(c, x + 200, y - 30, 50, BLUE, a, face="calm")
    for (fx, fy) in ((W * 0.10, H * 0.40), (W * 0.90, H * 0.30), (W * 0.86, H * 0.68)):
        _person(c, fx, fy, 38, GREY, 0.8 * a, face="calm")
        if not both: _qmark(c, fx, fy - 90, 70, GREY, a)
    if labels:
        _t(c, "TEARS: SEEN ONLY UP CLOSE", x, y + 350, 50, (*TEAR, a))
        if both:
            q = ease_out(prog(lt, 1.0, 1.8))
            _t(c, "A SCREAM: HEARD FAR AWAY", x, H * 0.10, 50, (*GOLD, q))


# ------------------------------------------------------------------ cy_blur
def cy_blur(c, lt, dur, key="year", labels=True):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.7))
    b = 4 + 28 * ease(prog(lt, 0.6, 2.4))
    def scene(dx, dy, al):
        _person(c, W * 0.30 + dx, H * 0.36 + dy, 80, BLUE, al, face="calm")
        _person(c, W * 0.62 + dx, H * 0.30 + dy, 70, GREEN, al, face="calm")
        _cloud = [(W * 0.82, H * 0.18), (W * 0.15, H * 0.15)]
        for (cx, cy) in _cloud:
            c.arc(cx + dx, cy + dy, 60, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.5 * al); c.fill()
    for k in range(8):
        ang = k * math.pi / 4
        scene(b * math.cos(ang), b * math.sin(ang), a * 0.22)
    g = cairo.RadialGradient(W / 2, H * 0.42, 200, W / 2, H * 0.42, 1000)          # the wet lens edge
    g.add_color_stop_rgba(0, *TEAR, 0); g.add_color_stop_rgba(1, *TEAR, 0.35 * a)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for k in range(3):
        u = (lt * 0.3 + k / 3) % 1.0
        _drop(c, W * (0.2 + 0.3 * k), H * (0.05 + 0.6 * u), 30, TEAR, 0.6 * a * (1 - u))
    if labels:
        _t(c, "TEARS BLUR YOUR OWN VISION", W / 2, H * 0.66, 58, (*WHITE, a))
        q = ease_out(prog(lt, 2.0, 2.8))
        _t(c, "\"I'M NOT A THREAT. I NEED YOU.\"", W / 2, H * 0.76, 54, (*GOLD, q))


# ------------------------------------------------------------------ cy_help
def cy_help(c, lt, dur, key="year", labels=True):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.7))
    _face(c, W * 0.18, H * 0.30, 120, a, mood="sad", tears=1.0, lt=lt)
    _face(c, W * 0.18, H * 0.66, 120, a, mood="sad", tears=0.0, lt=lt)
    if labels:
        _b(c, "TEARFUL", W * 0.18, H * 0.30 + 175, 32, (*ROSE, a))
        _b(c, "NO TEARS", W * 0.18, H * 0.66 + 175, 32, (*GREY, a))
    f = ease(prog(lt, 0.6, 2.2))
    for j, (name, col) in enumerate((("FEEL CONNECTED", PINK), ("WILLING TO HELP", GOLD))):
        x0 = W * 0.34; y = H * (0.22 + 0.10 * j)
        for i, (yy, frac) in enumerate(((H * 0.22, 1.0), (H * 0.58, 0.62))):
            yb = yy + j * 110
            _rrect(c, x0, yb, (W * 0.50) * frac * f, 70, 20); c.set_source_rgba(*col, (0.9 if i == 0 else 0.45) * a); c.fill()
            if labels: _b(c, name, x0 + 24, yb + 48, 32, (*INK, a * f), align="l")
    if labels:
        q = ease_out(prog(lt, 2.4, 3.2))
        _t(c, "MORE", W * 0.90, H * 0.34, 60, (*GOLD, q))


# ------------------------------------------------------------------ cy_sniff
def _vial(c, x, y, s, col, a, name=None):
    _rrect(c, x - s * 0.35, y - s, s * 0.7, s * 2, s * 0.3); c.set_source_rgba(1, 1, 1, 0.18 * a); c.fill()
    _rrect(c, x - s * 0.35, y - s * 0.1, s * 0.7, s * 1.1, s * 0.3); c.set_source_rgba(*col, 0.75 * a); c.fill()
    _rrect(c, x - s * 0.35, y - s, s * 0.7, s * 2, s * 0.3); c.set_source_rgba(1, 1, 1, 0.7 * a); c.set_line_width(4); c.stroke()
    _rrect(c, x - s * 0.42, y - s * 1.22, s * 0.84, s * 0.26, 8); c.set_source_rgba(*GREY, a); c.fill()
    if name: _t(c, name, x, y + s * 1.45, 42, (*WHITE, a))


def cy_sniff(c, lt, dur, key="k1000", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.7))
    if stage == 0:
        sx, sy = W * 0.10, H * 0.16
        _rrect(c, sx, sy, 640, 380, 20); c.set_source_rgba(0.12, 0.14, 0.22, a); c.fill()       # a screen
        _rrect(c, sx + 20, sy + 20, 600, 340, 12); c.set_source_rgba(0.25, 0.32, 0.52, a); c.fill()
        _face(c, sx + 320, sy + 190, 110, a, mood="sad", tears=0.0, lt=lt, skin=(0.85, 0.80, 0.90), hair=(0.3, 0.3, 0.45))
        _face(c, W * 0.55, H * 0.42, 150, a, mood="sad", tears=1.0, lt=lt)
        q = ease_out(prog(lt, 1.2, 2.0))
        _vial(c, W * 0.80, H * 0.44, 130, TEAR, q)
        _arrow(c, W * 0.63, H * 0.52, W * 0.74, H * 0.52, TEAR, q)
        if labels:
            _b(c, "A SAD FILM", sx + 320, sy + 430, 36, (*WHITE, a))
            _t(c, "REAL EMOTIONAL TEARS", W * 0.80, H * 0.72, 46, (*TEAR, q))
            _b(c, "Israel, 2023", W * 0.80, H * 0.78, 34, (*WHITE, q))
    elif stage == 1:
        _vial(c, W * 0.30, H * 0.40, 130, TEAR, a, "TEARS" if labels else None)
        _vial(c, W * 0.70, H * 0.40, 130, (0.90, 0.92, 0.96), a, "SALT WATER" if labels else None)
        q = ease_out(prog(lt, 1.2, 2.0))
        if labels:
            _chip(c, "NO SMELL", W * 0.50, H * 0.30, GREY, q, size=42)
            _chip(c, "NOBODY KNEW WHICH", W * 0.50, H * 0.82, GOLD, ease_out(prog(lt, 2.0, 2.8)), size=42)
    else:
        _vial(c, W * 0.22, H * 0.42, 120, TEAR, a)
        x0, x1, yb = W * 0.42, W * 0.86, H * 0.70
        c.set_source_rgba(*WHITE, a); c.set_line_width(4); c.move_to(x0, yb); c.line_to(x1, yb); c.stroke()
        f = ease(prog(lt, 0.8, 2.2))
        for i, (frac, col, name) in enumerate(((1.0, GREY, "SALT WATER"), (0.88, TEAR, "TEARS"))):
            xb = x0 + 60 + i * 230; hb = H * 0.42 * (1 - (1 - frac) * f)
            _rrect(c, xb, yb - hb, 160, hb, 14); c.set_source_rgba(*col, 0.9 * a); c.fill()
            if labels: _b(c, name, xb + 80, yb + 46, 30, (*WHITE, a))
        if labels:
            _t(c, "2011: SNIFFING TEARS", W * 0.50, H * 0.12, 58, (*GOLD, a))
            _b(c, "TESTOSTERONE", x1 - 70, H * 0.40, 34, (*WHITE, a))
            _t(c, "A LITTLE LOWER", x1 - 70, H * 0.46, 42, (*TEAR, ease_out(prog(lt, 2.2, 3.0))))


# ------------------------------------------------------------------ cy_game
def _rodent(c, x, y, s, a):
    col = (0.70, 0.62, 0.56)
    _ell(c, x, y, s * 1.1, s * 0.55); c.set_source_rgba(*col, a); c.fill()
    _ell(c, x + s * 1.0, y - s * 0.1, s * 0.55, s * 0.40); c.fill()
    c.arc(x + s * 0.80, y - s * 0.50, s * 0.18, 0, 2 * math.pi); c.fill()
    c.arc(x + s * 1.25, y - s * 0.20, s * 0.07, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.arc(x + s * 1.55, y - s * 0.05, s * 0.08, 0, 2 * math.pi); c.set_source_rgba(*PINK, a); c.fill()
    c.set_source_rgba(*col, a); c.set_line_width(s * 0.08); c.set_line_cap(1)
    c.move_to(x - s * 1.05, y + s * 0.1); c.curve_to(x - s * 1.6, y + s * 0.3, x - s * 1.8, y - s * 0.3, x - s * 2.1, y - s * 0.1); c.stroke()


def cy_game(c, lt, dur, key="k1000", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.7))
    if stage == 0:
        sx, sy, sw, sh = W * 0.14, H * 0.12, W * 0.72, H * 0.62
        _rrect(c, sx, sy, sw, sh, 30); c.set_source_rgba(0.10, 0.12, 0.20, a); c.fill()
        _rrect(c, sx, sy, sw, sh, 30); c.set_source_rgba(*LILAC, 0.8 * a); c.set_line_width(5); c.stroke()
        _person(c, sx + sw * 0.22, sy + sh * 0.28, 70, BLUE, a, face="frown")
        _person(c, sx + sw * 0.78, sy + sh * 0.28, 70, RED, a, face="happy")
        u = (lt * 0.5) % 1.0                                     # a coin taken from the player
        cx = lerp(sx + sw * 0.30, sx + sw * 0.70, u); cy = sy + sh * 0.22 - 80 * math.sin(u * math.pi)
        c.arc(cx, cy, 30, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill()
        if labels:
            _b(c, "YOU", sx + sw * 0.22, sy + sh * 0.93, 36, (*WHITE, a))
            _b(c, "OPPONENT", sx + sw * 0.78, sy + sh * 0.93, 36, (*WHITE, a))
            _t(c, "TAKES YOUR MONEY", sx + sw * 0.50, sy + sh * 0.56, 46, (*GOLD, a))
            q = ease_out(prog(lt, 1.6, 2.4))
            _chip(c, "TAKE REVENGE?", W / 2, H * 0.83, RED, q, size=46)
    elif stage == 1:
        x0, yb = W * 0.24, H * 0.76
        c.set_source_rgba(*WHITE, a); c.set_line_width(4); c.move_to(x0 - 40, yb); c.line_to(W * 0.80, yb); c.stroke()
        f = ease(prog(lt, 0.6, 2.2))
        for i, (frac, col, name) in enumerate(((1.0, GREY, "AFTER SALT WATER"), (0.56, TEAR, "AFTER TEARS"))):
            xb = x0 + i * 420; hb = H * 0.52 * (1 - (1 - frac) * f)
            _rrect(c, xb, yb - hb, 260, hb, 18); c.set_source_rgba(*col, 0.9 * a); c.fill()
            if labels: _b(c, name, xb + 130, yb + 50, 34, (*WHITE, a))
        if labels:
            _t(c, "REVENGE IN THE GAME", W * 0.50, H * 0.12, 54, (*WHITE, a))
            q = ease_out(prog(lt, 2.2, 3.0))
            _t(c, "ABOUT 44% LESS", W * 0.84, H * 0.42, 66, (*GOLD, q))
            _b(c, "and calmer aggression", W * 0.84, H * 0.49, 34, (*WHITE, q))
            _b(c, "areas in brain scans", W * 0.84, H * 0.54, 34, (*WHITE, q))
    else:
        _rodent(c, W * 0.30, H * 0.46, 120, a)
        for k in range(5):
            u = (lt * 0.4 + k / 5) % 1.0
            _glow(c, W * 0.30 + 160 + 400 * u, H * 0.40 - 40 * math.sin(u * 4 + k), 40, TEAR, 0.6 * a * math.sin(u * math.pi))
        _rodent(c, W * 0.74, H * 0.46, 150, a)
        if labels:
            _b(c, "tear chemicals", W * 0.52, H * 0.30, 34, (*TEAR, a))
            q = ease_out(prog(lt, 1.2, 2.0))
            _t(c, "\"PLEASE DON'T HURT ME\"", W / 2, H * 0.68, 60, (*GOLD, q))
            q2 = ease_out(prog(lt, 2.4, 3.2))
            _chip(c, "ONE STUDY: NEEDS REPEATING", W / 2, H * 0.82, GREY, q2, size=40)


# ------------------------------------------------------------------ cy_mood
def cy_mood(c, lt, dur, key="million", labels=True, stage=0):
    _bg(c, lt, warm=True)
    a = ease_out(prog(lt, 0.0, 0.7))
    x0, x1, yb, y0 = W * 0.12, W * 0.88, H * 0.48, H * 0.14
    c.set_source_rgba(*WHITE, 0.8 * a); c.set_line_width(4)
    c.move_to(x0, y0); c.line_to(x0, H * 0.80); c.move_to(x0, H * 0.80); c.line_to(x1, H * 0.80); c.stroke()
    c.set_dash([14, 12]); c.set_source_rgba(*GREY, 0.8 * a); c.move_to(x0, yb); c.line_to(x1, yb); c.stroke(); c.set_dash([])
    pts = [(0.0, 0.0), (0.12, 0.0), (0.28, 0.0), (0.38, 0.22), (0.46, 0.24), (0.62, 0.06), (0.78, -0.12), (1.0, -0.12)]
    end = 0.46 if stage == 0 else 1.0
    f = ease(prog(lt, 0.4, 2.6))
    lim = (0.12 + (end - 0.12) * f) if stage == 0 else (0.46 + (1.0 - 0.46) * f)
    c.set_source_rgba(*ROSE, a); c.set_line_width(10); c.set_line_cap(1); c.set_line_join(1)
    first = True
    for i in range(201):
        u = i / 200
        if u > lim: break
        for j in range(len(pts) - 1):
            if pts[j][0] <= u <= pts[j + 1][0]:
                v = (u - pts[j][0]) / (pts[j + 1][0] - pts[j][0]); v = v * v * (3 - 2 * v)
                d = lerp(pts[j][1], pts[j + 1][1], v); break
        x = lerp(x0, x1, u); y = yb + d * (H * 0.80 - y0)
        (c.move_to if first else c.line_to)(x, y); first = False
    c.stroke()
    c.rectangle(lerp(x0, x1, 0.12), y0, (x1 - x0) * 0.16, H * 0.80 - y0); c.set_source_rgba(*LILAC, 0.10 * a); c.fill()
    if labels:
        _b(c, "MOOD", x0 - 20, y0 - 20, 32, (*WHITE, a), align="l")
        _b(c, "TIME", x1 + 20, H * 0.80 + 12, 32, (*WHITE, a), align="l")
        _b(c, "SAD FILM", lerp(x0, x1, 0.20), y0 + 50, 32, (*LILAC, a))
        _b(c, "BEFORE THE FILM", lerp(x0, x1, 0.05) + 10, yb - 24, 28, (*GREY, a), align="l")
        q = ease_out(prog(lt, 2.0, 2.8))
        _t(c, "WORSE RIGHT AFTER", lerp(x0, x1, 0.42), yb + 0.24 * (H * 0.80 - y0) + 90, 44, (*ROSE, q if stage == 0 else a))
        if stage == 1:
            q2 = ease_out(prog(lt, 2.6, 3.4))
            _t(c, "~90 MINUTES LATER: BETTER", lerp(x0, x1, 0.80), yb - 140, 46, (*GOLD, q2))
    if labels:
        _b(c, "Schematic, after Gračanin et al. 2015", x1, y0 - 20, 26, (*WHITE, 0.6 * a), align="r")


# ------------------------------------------------------------------ cy_comfort
def cy_comfort(c, lt, dur, key="million", labels=True, stage=0):
    _bg(c, lt, warm=True)
    a = ease_out(prog(lt, 0.0, 0.7))
    if stage == 0:
        x, y = W * 0.38, H * 0.40
        _person(c, x, y, 90, ROSE, a)
        _face(c, x, y, 90, a, mood="sad", tears=1.0, lt=lt)
        _person(c, x + 210, y - 20, 90, BLUE, a, face="calm")
        c.set_source_rgba(*BLUE, a); c.set_line_width(40); c.set_line_cap(1)          # an arm round the shoulder
        c.move_to(x + 160, y + 160); c.curve_to(x + 60, y + 100, x - 40, y + 110, x - 90, y + 150); c.stroke()
        _heart(c, x + 105, y - 170, 40 + 4 * math.sin(lt * 3), PINK, a)
        if labels:
            q = ease_out(prog(lt, 1.0, 1.8))
            _t(c, "~3,000 REAL CRYING EPISODES", W * 0.72, H * 0.30, 50, (*GOLD, q), align="c")
            _b(c, "most likely to feel better:", W * 0.72, H * 0.40, 36, (*WHITE, q))
            _t(c, "WITH COMFORT", W * 0.72, H * 0.48, 60, (*PINK, q))
    else:
        x, y = W * 0.50, H * 0.34
        _person(c, x, y, 90, ROSE, a)
        _face(c, x, y, 90, a, mood="sad", tears=1.0, lt=lt)
        for (fx, fy) in ((W * 0.18, H * 0.30), (W * 0.82, H * 0.30), (W * 0.20, H * 0.66), (W * 0.80, H * 0.66)):
            _person(c, fx, fy, 56, GREY, 0.85 * a, face="frown")
        if labels:
            q = ease_out(prog(lt, 1.2, 2.0))
            _t(c, "ASHAMED OR JUDGED", W / 2, H * 0.12, 58, (*GREY, a))
            _t(c, "MUCH LESS RELIEF", W / 2, H * 0.84, 58, (*GOLD, q))


# ------------------------------------------------------------------ cy_world
def cy_world(c, lt, dur, key="million", labels=True, stage=0):
    _bg(c, lt, warm=True)
    a = ease_out(prog(lt, 0.0, 0.7))
    if stage == 0:
        r = random.Random(37)
        for i in range(37):
            col, row = i % 10, i // 10
            x = W * 0.10 + col * W * 0.082; y = H * 0.24 + row * H * 0.15
            q = ease_out(prog(lt, 0.2 + i * 0.04, 0.6 + i * 0.04))
            _rrect(c, x, y, W * 0.07, H * 0.12, 14); c.set_source_rgba(1, 1, 1, 0.07 * q); c.fill()
            hw, hm = 0.85, 0.50                                  # schematic: the same pattern in every country
            base = y + H * 0.11
            c.rectangle(x + 22, base - H * 0.09 * hw, 34, H * 0.09 * hw); c.set_source_rgba(*PINK, q); c.fill()
            c.rectangle(x + 72, base - H * 0.09 * hm, 34, H * 0.09 * hm); c.set_source_rgba(*BLUE, q); c.fill()
        if labels:
            _t(c, "37 COUNTRIES", W / 2, H * 0.13, 62, (*WHITE, a))
            c.rectangle(W * 0.34, H * 0.85 - 26, 30, 30); c.set_source_rgba(*PINK, a); c.fill()
            _b(c, "WOMEN", W * 0.34 + 46, H * 0.85, 34, (*WHITE, a), align="l")
            c.rectangle(W * 0.52, H * 0.85 - 26, 30, 30); c.set_source_rgba(*BLUE, a); c.fill()
            _b(c, "MEN (reported crying)", W * 0.52 + 46, H * 0.85, 34, (*WHITE, a), align="l")
    else:
        x0, x1, y0, y1 = W * 0.16, W * 0.84, H * 0.16, H * 0.74
        c.set_source_rgba(*WHITE, 0.8 * a); c.set_line_width(4)
        c.move_to(x0, y0); c.line_to(x0, y1); c.line_to(x1, y1); c.stroke()
        f = ease(prog(lt, 0.6, 2.2))
        _arrow(c, x0 + 60, y1 - 60, lerp(x0 + 60, x1 - 60, f), lerp(y1 - 60, y0 + 60, f), GOLD, a, lw=12, head=36)
        if labels:
            _b(c, "WEALTHIER, MORE INDIVIDUALISTIC", (x0 + x1) / 2, y1 + 60, 36, (*WHITE, a))
            c.save(); c.translate(x0 - 50, (y0 + y1) / 2); c.rotate(-math.pi / 2)
            _b(c, "MORE CRYING REPORTED", 0, 0, 36, (*WHITE, a)); c.restore()
            q = ease_out(prog(lt, 2.4, 3.2))
            _t(c, "TEARS FOLLOW THE RULES AROUND US", W / 2, H * 0.88, 48, (*GOLD, q))


# ------------------------------------------------------------------ cy_recap
RECAP = [("THREE KINDS OF TEARS. TWO ARE SHARED", TEAR),
         ("EMOTIONAL TEARS SEEM TO BE HUMAN", ROSE),
         ("A CLOSE-RANGE CALL FOR HELP", GOLD),
         ("A CHEMICAL MESSAGE, AND COMFORT", LILAC)]


def cy_recap(c, lt, dur, key="payoff", labels=True, upto=4):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.5))
    for i, (txt, col) in enumerate(RECAP[:upto]):
        qi = a if i < upto - 2 else a * ease_out(prog(lt, 0.3 + 0.8 * (i - max(0, upto - 2)), 0.9 + 0.8 * (i - max(0, upto - 2))))
        y = H * 0.18 + i * H * 0.16
        _rrect(c, W * 0.08, y - 54, W * 0.84, 100, 26); c.set_source_rgba(*col, 0.16 * qi); c.fill()
        _drop(c, W * 0.08 + 64, y + 6, 26, col, qi)
        if labels: _t(c, txt, W * 0.08 + 130, y + 16, 46, (*WHITE, qi), align="l")


VIZ = {"cy_eye": cy_eye, "cy_moments": cy_moments, "cy_film": cy_film, "cy_gland": cy_gland, "cy_kinds": cy_kinds,
       "cy_onion": cy_onion, "cy_animals": cy_animals, "cy_baby": cy_baby, "cy_darwin": cy_darwin,
       "cy_faces": cy_faces, "cy_range": cy_range, "cy_blur": cy_blur, "cy_help": cy_help, "cy_sniff": cy_sniff,
       "cy_game": cy_game, "cy_mood": cy_mood, "cy_comfort": cy_comfort, "cy_world": cy_world, "cy_recap": cy_recap}
