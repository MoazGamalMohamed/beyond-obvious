# -*- coding: utf-8 -*-
"""Mosquito what-if visuals drawn in cairo (used by topics/mosquito.py via viz=..., options in vopt={...}).
All keys start with "mq_" so they never clash with other lf_* modules (lf_viz.draw takes the first match).

  mq_swarm   - a night marsh. stage=0 a buzzing swarm and the midnight clock, 1 close-up swarm, 2 the same evening,
               quiet and empty, 3 one mosquito next to a grain of rice; shift=px moves it sideways (thumbnail).
  mq_deadly  - the toll. upto=1 "the deadliest animal to humans", 2 + malaria (2023), 3 + dengue (2024).
  mq_species - ~3,500 species as dots. few=True lights up the few dozen that spread most human disease.
  mq_female  - female vs male. stage=0 only females bite, both drink nectar; 1 the blood meal (2-3x her weight).
  mq_hunt    - how she finds you: CO2 from 10+ m, then body heat, then skin smell.
  mq_buzz    - the whine: wingbeats, male and female tones matching.
  mq_carry   - germs riding along. chain=True a bite chain from person to person.
  mq_rank    - deaths per year: sharks, snakes, mosquitoes.
  mq_canal   - Panama. stage=0 the French attempt (1881-1889), 1 the US mosquito control and the 1914 opening.
  mq_drop    - the morning after. stage=0 new malaria infections fall to zero, 1 diseases crossed off, 2 lives saved.
  mq_food    - who eats them. stage=0 larvae (fish, dragonfly nymphs, tadpoles), 1 adults (birds, bats, spiders,
               dragonflies), 2 the elephant mosquito whose larvae eat other larvae.
  mq_arctic  - the tundra. stage=0 the summer cloud, 1 migrating birds and caribou changing route.
  mq_orchid  - a mosquito carrying orchid pollen; pitcher=True larvae living inside a pitcher plant.
  mq_web     - a food web around mosquitoes. few=True only the killers are removed, the web stays whole.
  mq_tools   - tool cards: spraying, Wolbachia, gene drive, step-by-step testing. vopt upto=0..3.
  mq_trial   - Yogyakarta: dengue cases -77 %, hospital admissions -86 %.
  mq_cage    - gene drive in cages: populations collapse within ~7-11 generations.
  mq_recap   - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc
from lf_betel import (_t, _b, _rrect, _glow, _arrow, _sky, _chip, GOLD, ORANGE, RED, CYAN, BLUE, PINK,
                      GREEN, LILAC, GREY, WHITE, DARK)

TEAL = (0.62, 0.89, 0.75)
LEAF = (0.49, 0.89, 0.63)
WATER = (0.16, 0.36, 0.52)
BLOOD = (0.86, 0.16, 0.20)
INK = (0.05, 0.06, 0.10)
SAND = (0.86, 0.78, 0.60)

_rng = random.Random(3500)
SWARM = [(_rng.gauss(0, 1), _rng.gauss(0, 0.6), _rng.random() * 6.28, 0.5 + _rng.random()) for _ in range(90)]


def _mosq(c, x, y, s, a, ang=0.0, ph=0.0, col=(0.20, 0.20, 0.24), fat=0.0, female=True):
    """A side-view mosquito facing +x: thin legs, slim body, two blurred wings, long proboscis.
    fat=0..1 swells the abdomen red (a blood meal)."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_line_cap(1)
    c.set_source_rgba(*col, a); c.set_line_width(2.2)
    for k, (bx, sx) in enumerate(((-6, -1), (2, 0), (10, 1))):       # three pairs of long legs
        c.move_to(bx, 6); c.curve_to(bx + 10 * sx - 8, 26, bx + 14 * sx - 14, 40, bx + 20 * sx - 26, 62); c.stroke()
        c.move_to(bx + 2, 6); c.curve_to(bx + 12 * sx + 6, 24, bx + 18 * sx + 10, 40, bx + 24 * sx + 20, 60); c.stroke()
    ab = 1.0 + 0.9 * fat                                               # abdomen
    c.save(); c.translate(-26, 2); c.rotate(-0.12); c.scale(1.0, 0.32 * ab)
    c.arc(0, 0, 24, 0, 2 * math.pi); c.restore()
    if fat > 0:
        g = cairo.LinearGradient(-50, 0, 0, 0); g.add_color_stop_rgba(0, *BLOOD, a); g.add_color_stop_rgba(1, *col, a)
        c.set_source(g)
    else:
        c.set_source_rgba(*col, a)
    c.fill()
    for k in range(4):                                                 # stripes (Aedes-like)
        c.move_to(-40 + k * 9, -6 * ab); c.line_to(-40 + k * 9, 6 * ab)
    c.set_source_rgba(0.95, 0.95, 0.95, 0.55 * a); c.set_line_width(1.6); c.stroke()
    c.arc(4, 0, 9, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()   # thorax
    c.arc(16, -2, 5.5, 0, 2 * math.pi); c.fill()                          # head
    c.move_to(20, 0); c.line_to(48, 10); c.set_line_width(2.0); c.stroke()  # proboscis
    if not female:                                                     # bushy antennae
        for k in range(5):
            c.move_to(18, -5); c.line_to(26 + k * 2, -18 + k * 4)
        c.set_line_width(1.2); c.stroke()
    else:
        c.move_to(18, -5); c.line_to(30, -14); c.set_line_width(1.2); c.stroke()
    wob = 0.45 * math.sin(ph * 60.0)                                   # wings (fast flap, blurred)
    for w in (-0.35 + wob, -0.15 - wob):
        c.save(); c.translate(2, -6); c.rotate(math.pi + 0.9 + w); c.scale(1.0, 0.28)
        c.arc(22, 0, 22, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.82, 0.90, 1.0, 0.35 * a); c.fill_preserve()
        c.set_source_rgba(0.82, 0.90, 1.0, 0.55 * a); c.set_line_width(1.0); c.stroke()
    c.restore()


def _person(c, x, y, s, col, a):
    """A simple standing person (head + rounded body), feet at y."""
    if a <= 0: return
    c.arc(x, y - 150 * s, 26 * s, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
    _rrect(c, x - 34 * s, y - 118 * s, 68 * s, 118 * s, 26 * s); c.fill()


def _germ(c, x, y, r, col, a):
    if a <= 0: return
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
    for k in range(8):
        an = k * math.pi / 4
        c.move_to(x + r * math.cos(an), y + r * math.sin(an)); c.line_to(x + 1.5 * r * math.cos(an), y + 1.5 * r * math.sin(an))
    c.set_line_width(max(1.5, r * 0.18)); c.stroke()


def _marsh(c, lt, a=1.0, moon=True):
    _sky(c, lt, a, top=(0.02, 0.05, 0.07), bot=(0.05, 0.12, 0.14))
    if moon:
        _glow(c, W * 0.82, H * 0.18, 160, (0.9, 0.95, 1.0), 0.35 * a)
        c.arc(W * 0.82, H * 0.18, 46, 0, 2 * math.pi); c.set_source_rgba(0.93, 0.95, 0.98, a); c.fill()
    c.rectangle(0, H * 0.70, W, H * 0.30); c.set_source_rgba(0.04, 0.10, 0.12, a); c.fill()
    for k in range(9):                                                 # water glints
        y = H * 0.74 + k * 22
        c.move_to(W * (0.1 + 0.08 * (k % 4)) + 30 * math.sin(lt + k), y); c.rel_line_to(160, 0)
        c.set_source_rgba(0.6, 0.8, 0.9, 0.10 * a); c.set_line_width(3); c.stroke()
    rr = random.Random(7)
    for k in range(70):                                                # reeds
        x = rr.random() * W; h = 80 + rr.random() * 170; sway = 6 * math.sin(lt * 1.3 + k)
        c.move_to(x, H * 0.72); c.curve_to(x, H * 0.72 - h * 0.5, x + sway, H * 0.72 - h * 0.8, x + sway * 1.6, H * 0.72 - h)
        c.set_source_rgba(0.06, 0.16, 0.12, a); c.set_line_width(4); c.stroke()


# ------------------------------------------------------------------ mq_swarm
def mq_swarm(c, lt, dur, key="cold", labels=True, stage=0, shift=0):
    _marsh(c, lt, 1.0, moon=stage != 3)
    a = ease_out(prog(lt, 0.0, 0.6))
    if stage in (0, 1):
        cx, cy = W * 0.5 + shift, H * 0.44
        sp = 260 if stage == 0 else 380
        sz = 0.9 if stage == 0 else 1.5
        n = 60 if stage == 0 else 34
        for i, (gx, gy, ph, v) in enumerate(SWARM[:n]):
            x = cx + gx * sp + 40 * math.sin(lt * v * 1.7 + ph)
            y = cy + gy * sp * 0.6 + 30 * math.cos(lt * v * 2.1 + ph)
            _mosq(c, x, y, sz * (0.7 + 0.3 * v), a * 0.95, ang=0.25 * math.sin(lt + ph), ph=lt + ph, col=(0.12, 0.13, 0.16))
        if labels and stage == 0:
            q = ease_out(prog(lt, 0.4, 1.2))
            _rrect(c, W / 2 - 170, H * 0.06, 340, 120, 30); c.set_source_rgba(*INK, 0.75 * q); c.fill()
            _t(c, "00:00", W / 2, H * 0.06 + 92, 96, (*RED, q))
    elif stage == 2:
        q = ease_out(prog(lt, 0.3, 1.5))
        for k, x in enumerate((W * 0.36, W * 0.46, W * 0.58)):           # people outside on a summer evening
            _person(c, x, H * 0.72, 1.4 - 0.15 * (k == 1), (0.10, 0.12, 0.14), a)
        _glow(c, W * 0.47, H * 0.66, 160, ORANGE, 0.5 * a)              # campfire
        if labels:
            _chip(c, "NO BUZZING. NO BITES.", W / 2, H * 0.14, TEAL, q, size=46)
    else:
        q = ease_out(prog(lt, 0.3, 1.2))
        _rrect(c, W * 0.22, H * 0.20, W * 0.56, H * 0.52, 40); c.set_source_rgba(*INK, 0.7 * a); c.fill()
        _mosq(c, W * 0.42, H * 0.44, 3.4, a, ph=lt, col=(0.85, 0.86, 0.90))
        c.save(); c.translate(W * 0.64, H * 0.50); c.rotate(0.3); c.scale(1.0, 0.36)   # grain of rice
        c.arc(0, 0, 120, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0.97, 0.95, 0.88, q); c.fill()
        if labels:
            _b(c, "MOSQUITO: ~2 MG", W * 0.40, H * 0.68, 36, (*WHITE, a))
            _b(c, "GRAIN OF RICE: ~25 MG", W * 0.64, H * 0.68, 36, (*SAND, q))


# ------------------------------------------------------------------ mq_deadly
def _card(c, x, y, w, h, col, a):
    _rrect(c, x, y, w, h, 28); c.set_source_rgba(*col, 0.14 * a); c.fill()
    _rrect(c, x, y, w, h, 28); c.set_source_rgba(*col, 0.85 * a); c.set_line_width(3); c.stroke()


def mq_deadly(c, lt, dur, key="cold", labels=True, upto=1):
    _sky(c, lt, 1.0, top=(0.05, 0.02, 0.03), bot=(0.10, 0.04, 0.05))
    a = ease_out(prog(lt, 0.0, 0.6))
    if upto == 1:
        _mosq(c, W * 0.5, H * 0.40, 5.0, a, ph=lt, col=(0.82, 0.84, 0.88))
        if labels:
            q = ease_out(prog(lt, 0.6, 1.4))
            _t(c, "THE DEADLIEST ANIMAL", W / 2, H * 0.74, 84, (*RED, q))
            _b(c, "TO HUMANS, BY THE DISEASES IT SPREADS", W / 2, H * 0.81, 40, (*WHITE, q))
        return
    rows = [("MALARIA (2023)", "~263 MILLION CASES", "~597,000 DEATHS", RED),
            ("DENGUE (2024)", "14+ MILLION REPORTED CASES", "A RECORD YEAR", ORANGE)]
    for i, (nm, l1, l2, col) in enumerate(rows[:upto - 1]):
        qi = a if i < upto - 2 else a * ease_out(prog(lt, 0.3, 1.1))
        y = H * 0.12 + i * H * 0.32
        _card(c, W * 0.10, y, W * 0.80, H * 0.26, col, qi)
        _mosq(c, W * 0.20, y + H * 0.13, 2.2, qi, ph=lt, col=(0.85, 0.86, 0.90))
        if labels:
            _t(c, nm, W * 0.32, y + 74, 56, (*col, qi), align="l")
            _b(c, l1, W * 0.32, y + 142, 44, (*WHITE, qi), align="l")
            _b(c, l2, W * 0.32, y + 200, 44, (*WHITE, qi), align="l")
    if labels and upto == 3:
        q = ease_out(prog(lt, 1.2, 2.0))
        _b(c, "PLUS ZIKA, YELLOW FEVER, CHIKUNGUNYA ...", W / 2, H * 0.80, 40, (*GOLD, q))


# ------------------------------------------------------------------ mq_species
def mq_species(c, lt, dur, key="hour", labels=True, few=False):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.6))
    cols, rows = 70, 50                                                  # 3,500 dots
    x0, y0, dx = W * 0.5 - 35 * 16, H * 0.16, 16
    rr = random.Random(41); hot = set(rr.sample(range(cols * rows), 40))
    f = ease(prog(lt, 0.2, 2.2))
    q = ease_out(prog(lt, 1.2, 2.2))
    for k in range(cols * rows):
        i, j = k % cols, k // cols
        if j * cols > f * cols * rows and not few: continue
        x, y = x0 + i * dx, y0 + j * 11.5
        if few and k in hot:
            c.arc(x, y, 4.0 + 2.0 * q, 0, 2 * math.pi); c.set_source_rgba(*RED, a); c.fill()
        else:
            c.arc(x, y, 3.2, 0, 2 * math.pi); c.set_source_rgba(*GREY, (0.25 if few else 0.6) * a); c.fill()
    if labels:
        if few:
            _t(c, "~3,500 SPECIES", W / 2, H * 0.10, 56, (*GREY, a))
            _t(c, "A FEW DOZEN SPREAD MOST HUMAN DISEASE", W / 2, H * 0.80, 54, (*RED, q))
        else:
            _t(c, "~3,500 MOSQUITO SPECIES", W / 2, H * 0.10, 60, (*TEAL, a))
            _b(c, "(EACH DOT IS ONE SPECIES)", W / 2, H * 0.80, 34, (*GREY, q))


# ------------------------------------------------------------------ mq_female
def _flower(c, x, y, r, col, a):
    for k in range(6):
        an = k * math.pi / 3
        c.arc(x + r * 0.8 * math.cos(an), y + r * 0.8 * math.sin(an), r * 0.55, 0, 2 * math.pi)
        c.set_source_rgba(*col, a); c.fill()
    c.arc(x, y, r * 0.45, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill()


def _drop(c, x, y, r, a):
    c.move_to(x, y - r * 1.6); c.curve_to(x + r * 1.1, y - r * 0.3, x + r, y + r, x, y + r)
    c.curve_to(x - r, y + r, x - r * 1.1, y - r * 0.3, x, y - r * 1.6); c.set_source_rgba(*BLOOD, a); c.fill()


def mq_female(c, lt, dur, key="hour", labels=True, stage=0):
    _sky(c, lt, 1.0, top=(0.03, 0.05, 0.04), bot=(0.06, 0.10, 0.07))
    a = ease_out(prog(lt, 0.0, 0.6))
    if stage == 0:
        for x, fem, nm, col in ((W * 0.28, True, "FEMALE", PINK), (W * 0.72, False, "MALE", CYAN)):
            _mosq(c, x - 40, H * 0.42, 3.2, a, ph=lt, col=(0.85, 0.86, 0.90), female=fem)
            if labels: _t(c, nm, x, H * 0.16, 64, (*col, a))
        q = ease_out(prog(lt, 0.8, 1.6))
        _drop(c, W * 0.28, H * 0.66, 30, q); _flower(c, W * 0.40, H * 0.68, 34, PINK, q)
        _flower(c, W * 0.72, H * 0.68, 34, LILAC, q)
        if labels:
            _b(c, "BLOOD (FOR EGGS) + NECTAR", W * 0.28, H * 0.82, 38, (*WHITE, q))
            _b(c, "NECTAR ONLY: NEVER BITES", W * 0.72, H * 0.82, 38, (*WHITE, q))
    else:
        f = ease(prog(lt, 0.4, 3.0))
        _mosq(c, W * 0.46, H * 0.44, 4.6, a, ph=lt, col=(0.85, 0.86, 0.90), fat=f)
        if labels:
            _t(c, "BLOOD MEAL", W / 2, H * 0.13, 64, (*RED, a))
            _t(c, "UP TO 2-3x HER OWN WEIGHT", W / 2, H * 0.80, 56, (*WHITE, ease_out(prog(lt, 1.5, 2.3))))


# ------------------------------------------------------------------ mq_hunt
def mq_hunt(c, lt, dur, key="hour", labels=True):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.6))
    px, py = W * 0.84, H * 0.76
    _person(c, px, py, 2.6, (0.80, 0.62, 0.50), a)
    zones = [(W * 0.20, "CO2 YOU BREATHE OUT", "10+ METRES AWAY", CYAN, 0.4),
             (W * 0.46, "BODY HEAT", "CLOSER", ORANGE, 1.4),
             (W * 0.66, "SKIN SMELL", "LANDING", PINK, 2.4)]
    for k in range(10):                                                 # CO2 plume drifting left from the face
        t = (lt * 0.35 + k / 10.0) % 1.0
        x = lerp(px - 40, W * 0.08, t); y = H * 0.30 + 40 * math.sin(t * 9 + k)
        c.arc(x, y, 18 + 40 * t, 0, 2 * math.pi); c.set_source_rgba(*CYAN, 0.14 * (1 - t) * a); c.fill()
    mx = lerp(W * 0.12, W * 0.74, ease(prog(lt, 0.4, max(3.0, dur * 0.7))))
    _mosq(c, mx, H * 0.36 + 16 * math.sin(lt * 5), 1.8, a, ph=lt, col=(0.85, 0.86, 0.90))
    for x, l1, l2, col, t0 in zones:
        q = ease_out(prog(lt, t0, t0 + 0.8))
        c.move_to(x, H * 0.48); c.line_to(x, H * 0.62); c.set_source_rgba(*col, 0.6 * q); c.set_line_width(4); c.stroke()
        if labels:
            _t(c, l1, x, H * 0.69, 40, (*col, q))
            _b(c, l2, x, H * 0.75, 32, (*WHITE, q))


# ------------------------------------------------------------------ mq_buzz
def mq_buzz(c, lt, dur, key="hour", labels=True):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.6))
    m = ease(prog(lt, 1.5, 4.0))                                         # tones converge
    for row, (nm, col, f0) in enumerate((("FEMALE", PINK, 4.0), ("MALE", CYAN, 6.0))):
        y = H * 0.30 + row * H * 0.30
        fr = lerp(f0, 5.0, m)
        _mosq(c, W * 0.10, y, 1.6, a, ph=lt + row, col=(0.85, 0.86, 0.90), female=row == 0)
        c.move_to(W * 0.18, y)
        for i in range(400):
            x = lerp(W * 0.18, W * 0.92, i / 399)
            c.line_to(x, y + 60 * math.sin(i / 399 * fr * 2 * math.pi * 4 - lt * 8))
        c.set_source_rgba(*col, a); c.set_line_width(4); c.stroke()
        if labels: _t(c, nm, W * 0.18, y - 86, 40, (*col, a), align="l")
    if labels:
        _t(c, "HUNDREDS OF WINGBEATS A SECOND", W / 2, H * 0.12, 56, (*WHITE, a))
        _b(c, "MATCHING TONES BEFORE MATING", W / 2, H * 0.84, 40, (*GOLD, ease_out(prog(lt, 3.0, 3.8))))


# ------------------------------------------------------------------ mq_carry
def mq_carry(c, lt, dur, key="week", labels=True, chain=False):
    _sky(c, lt, 1.0, top=(0.05, 0.02, 0.03), bot=(0.10, 0.04, 0.05))
    a = ease_out(prog(lt, 0.0, 0.6))
    if not chain:
        _mosq(c, W * 0.46, H * 0.42, 5.0, a, ph=lt, col=(0.85, 0.86, 0.90))
        q = ease_out(prog(lt, 0.8, 1.6))
        for k, (dx, dy) in enumerate(((-120, 20), (-60, 50), (-150, -20))):
            _germ(c, W * 0.46 + dx + 6 * math.sin(lt * 3 + k), H * 0.43 + dy, 14, (0.55, 0.95, 0.45), q)
        if labels:
            _t(c, "PARASITES + VIRUSES RIDE ALONG", W / 2, H * 0.80, 56, (*GREEN, q))
        return
    xs = [W * 0.14, W * 0.38, W * 0.62, W * 0.86]
    for i, x in enumerate(xs):
        qi = a * ease_out(prog(lt, 0.3 + 0.9 * i, 0.9 + 0.9 * i))
        sick = i == 0 or prog(lt, 0.9 + 0.9 * i, 1.3 + 0.9 * i) > 0.5
        _person(c, x, H * 0.74, 1.8, (0.85, 0.40, 0.40) if sick else (0.70, 0.74, 0.80), qi)
        if sick: _germ(c, x, H * 0.74 - 200, 14, (0.55, 0.95, 0.45), qi)
        if i < 3:
            q2 = ease_out(prog(lt, 0.7 + 0.9 * i, 1.3 + 0.9 * i))
            c.save(); c.set_dash([12, 12])
            c.move_to(x + 40, H * 0.40); c.curve_to(x + 120, H * 0.22, xs[i + 1] - 120, H * 0.22, xs[i + 1] - 40, H * 0.40)
            c.set_source_rgba(*GOLD, 0.7 * q2); c.set_line_width(4); c.stroke(); c.restore()
            _mosq(c, (x + xs[i + 1]) / 2, H * 0.24, 1.2, q2, ph=lt, col=(0.85, 0.86, 0.90))
    if labels:
        _t(c, "BITE, WAIT A FEW DAYS, BITE AGAIN", W / 2, H * 0.10, 52, (*GOLD, a))


# ------------------------------------------------------------------ mq_rank
def mq_rank(c, lt, dur, key="week", labels=True):
    _sky(c, lt, 1.0, top=(0.05, 0.02, 0.03), bot=(0.10, 0.04, 0.05))
    a = ease_out(prog(lt, 0.0, 0.6))
    rows = [("SHARKS", 10, "~10", GREY), ("SNAKES", 100000, "~100,000", GOLD), ("MOSQUITOES", 600000, "600,000+", RED)]
    x0, wmax = W * 0.28, W * 0.62
    for i, (nm, v, txt, col) in enumerate(rows):
        qi = a * ease_out(prog(lt, 0.3 + 1.0 * i, 1.1 + 1.0 * i))
        y = H * 0.22 + i * H * 0.19
        _rrect(c, x0, y, wmax, 70, 20); c.set_source_rgba(*WHITE, 0.07 * qi); c.fill()
        w = max(8, wmax * v / 650000) * ease(prog(lt, 0.3 + 1.0 * i, 1.4 + 1.0 * i))
        _rrect(c, x0, y, w, 70, 20); c.set_source_rgba(*col, 0.9 * qi); c.fill()
        if labels:
            _t(c, nm, x0 - 30, y + 50, 46, (*col, qi), align="r")
            _b(c, txt, x0 + w + 20 if w < wmax * 0.7 else x0 + w - 20, y + 50, 40,
               (*WHITE, qi) if w < wmax * 0.7 else (*INK, qi), align="l" if w < wmax * 0.7 else "r")
    if labels:
        _t(c, "HUMAN DEATHS PER YEAR", W / 2, H * 0.12, 56, (*WHITE, a))
        _b(c, "(MOSQUITOES: THROUGH THE DISEASES THEY CARRY, ROUNDED)", W / 2, H * 0.84, 32, (*GREY, a))


# ------------------------------------------------------------------ mq_canal
def mq_canal(c, lt, dur, key="week", labels=True, stage=0):
    _sky(c, lt, 1.0, top=(0.03, 0.08, 0.14), bot=(0.04, 0.16, 0.26))
    a = ease_out(prog(lt, 0.0, 0.6))
    c.move_to(0, H * 0.30)                                               # the isthmus as a green band
    for i in range(41):
        x = W * i / 40; c.line_to(x, H * (0.30 + 0.05 * math.sin(i * 0.5)))
    for i in range(40, -1, -1):
        x = W * i / 40; c.line_to(x, H * (0.62 + 0.05 * math.sin(i * 0.4 + 1)))
    c.close_path(); c.set_source_rgba(0.16, 0.42, 0.24, a); c.fill()
    if labels:
        _b(c, "CARIBBEAN SEA", W * 0.12, H * 0.25, 34, (*CYAN, a))
        _b(c, "PACIFIC OCEAN", W * 0.82, H * 0.76, 34, (*CYAN, a))
    cx = W * 0.5
    if stage == 0:
        f = ease(prog(lt, 0.3, 2.0))
        c.move_to(cx - 30, H * 0.30); c.line_to(cx - 30 + 40 * f, lerp(H * 0.30, H * 0.47, f))
        c.set_source_rgba(*CYAN, a); c.set_line_width(12); c.stroke()
        _glow(c, cx, H * 0.45, 180, (0.55, 0.95, 0.45), 0.25 * a)
        for k in range(18):
            _mosq(c, cx - 220 + (k % 6) * 90 + 20 * math.sin(lt * 2 + k), H * 0.36 + (k // 6) * 70, 0.6, a, ph=lt + k)
        if labels:
            q = ease_out(prog(lt, 1.0, 1.8))
            _t(c, "FRANCE, 1881-1889", W / 2, H * 0.12, 60, (*WHITE, a))
            _t(c, "20,000+ WORKERS DIED", W / 2, H * 0.77, 64, (*RED, q))
            _b(c, "MOSTLY YELLOW FEVER AND MALARIA", W / 2, H * 0.83, 36, (*WHITE, q))
    else:
        f = ease(prog(lt, 1.5, 3.5))
        c.move_to(cx - 30, H * 0.30); c.line_to(cx - 30 + 60 * f, lerp(H * 0.30, H * 0.64, f))
        c.set_source_rgba(*CYAN, a); c.set_line_width(12); c.stroke()
        steps = ["DRAIN STANDING WATER", "COVER WATER BARRELS", "SCREEN WINDOWS"]
        for i, s in enumerate(steps):
            q = ease_out(prog(lt, 0.3 + 0.5 * i, 0.9 + 0.5 * i))
            if labels: _chip(c, s, W * (0.20 + 0.30 * i), H * 0.17, TEAL, q, size=36)
        if labels:
            q = ease_out(prog(lt, 3.0, 3.8))
            _t(c, "CANAL OPENS: 1914", W / 2, H * 0.80, 64, (*GOLD, q))
            _t(c, "USA, 1904-1914", W / 2, H * 0.08, 60, (*WHITE, a))


# ------------------------------------------------------------------ mq_drop
def mq_drop(c, lt, dur, key="year", labels=True, stage=0):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.6))
    if stage == 0:
        x0, x1, y0, y1 = W * 0.14, W * 0.88, H * 0.74, H * 0.22
        c.move_to(x0, y1 - 20); c.line_to(x0, y0); c.line_to(x1, y0); c.set_source_rgba(*WHITE, 0.5 * a); c.set_line_width(3); c.stroke()
        f = ease(prog(lt, 0.5, max(3.0, dur * 0.7)))
        c.move_to(x0, y1 + 40)
        n = 120
        for i in range(int(n * f) + 1):
            t = i / n; x = lerp(x0, x1, t)
            y = y1 + 40 + (y0 - y1 - 40) * (1 - math.exp(-5 * max(0.0, t - 0.15))) * (t > 0.15) + 14 * math.sin(t * 40) * math.exp(-4 * t)
            c.line_to(x, y)
        c.set_source_rgba(*RED, a); c.set_line_width(7); c.stroke()
        c.save(); c.set_dash([10, 12]); c.move_to(lerp(x0, x1, 0.15), y1 - 20); c.line_to(lerp(x0, x1, 0.15), y0)
        c.set_source_rgba(*TEAL, 0.8 * a); c.set_line_width(3); c.stroke(); c.restore()
        if labels:
            _b(c, "MIDNIGHT", lerp(x0, x1, 0.15), y1 - 36, 32, (*TEAL, a))
            _t(c, "NEW MALARIA INFECTIONS", x0 + 20, H * 0.12, 50, (*RED, a), align="l")
            _b(c, "MONTHS", x1, y0 + 50, 32, (*GREY, a), align="r")
            _b(c, "(SKETCH, NOT DATA)", x1, H * 0.12, 28, (*GREY, a), align="r")
    elif stage == 1:
        dz = ["MALARIA", "DENGUE", "ZIKA", "YELLOW FEVER"]
        for i, d in enumerate(dz):
            y = H * 0.20 + i * H * 0.15
            q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.9 + 0.6 * i))
            if labels: _t(c, d, W * 0.50, y + 30, 64, (*WHITE, a), align="c")
            w = 260 + len(d) * 18
            c.move_to(W * 0.5 - w, y + 8); c.line_to(lerp(W * 0.5 - w, W * 0.5 + w, q), y + 8)
            c.set_source_rgba(*RED, 0.9 * a); c.set_line_width(8); c.stroke()
    else:
        f = ease(prog(lt, 0.3, 3.0))
        for k in range(10):
            for j in range(4):
                i = j * 10 + k
                q = ease_out(prog(f * 40, i, i + 1))
                _person(c, W * (0.15 + 0.075 * k), H * (0.36 + 0.15 * j), 0.45, TEAL, q * a)
        if labels:
            _t(c, "MILLIONS OF LIVES", W / 2, H * 0.12, 64, (*TEAL, a))
            _b(c, "OVER A DECADE (ROUGH ESTIMATE)", W / 2, H * 0.86, 34, (*GREY, a))


# ------------------------------------------------------------------ mq_food
def _fish(c, x, y, s, col, a, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.save(); c.scale(1.0, 0.45); c.arc(0, 0, 50, 0, 2 * math.pi); c.restore()
    c.move_to(-45, 0); c.line_to(-80, -24); c.line_to(-80, 24); c.close_path()
    c.set_source_rgba(*col, a); c.fill()
    c.arc(26, -6, 5, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.restore()


def _larva(c, x, y, s, a, lt):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 0)
    for i in range(12):
        c.line_to(i * 4 * math.cos(0.3 * math.sin(lt * 4 + i * 0.6)), i * 4)
    c.set_source_rgba(0.75, 0.78, 0.70, a); c.set_line_width(4); c.stroke()
    c.arc(0, 0, 5, 0, 2 * math.pi); c.fill()
    c.restore()


def _bird(c, x, y, s, col, a, ph=0.0):
    w = 0.5 * math.sin(ph)
    c.move_to(x - 40 * s, y - 12 * s * w); c.curve_to(x - 20 * s, y - 24 * s, x - 6 * s, y - 6 * s, x, y)
    c.curve_to(x + 6 * s, y - 6 * s, x + 20 * s, y - 24 * s, x + 40 * s, y - 12 * s * w)
    c.set_source_rgba(*col, a); c.set_line_width(5 * s); c.stroke()


def _dragonfly(c, x, y, s, col, a):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-50, 0); c.line_to(30, 0); c.set_source_rgba(*col, a); c.set_line_width(6); c.stroke()
    c.arc(34, 0, 7, 0, 2 * math.pi); c.fill()
    for (dx, sg) in ((10, -1), (10, 1), (-4, -1), (-4, 1)):
        c.save(); c.translate(dx, 0); c.scale(0.35, 1.0); c.arc(0, sg * 26, 26, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.8, 0.9, 1.0, 0.35 * a); c.fill()
    c.restore()


def mq_food(c, lt, dur, key="k1000", labels=True, stage=0):
    a = ease_out(prog(lt, 0.0, 0.6))
    if stage in (0, 2):
        g = cairo.LinearGradient(0, 0, 0, H)
        g.add_color_stop_rgba(0, 0.05, 0.22, 0.30, 1); g.add_color_stop_rgba(1, 0.02, 0.08, 0.12, 1)
        c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
        c.move_to(0, H * 0.10); c.line_to(W, H * 0.10); c.set_source_rgba(0.6, 0.85, 1.0, 0.4 * a); c.set_line_width(3); c.stroke()
        rr = random.Random(9)
        for k in range(22):
            _larva(c, W * (0.08 + 0.84 * rr.random()), H * 0.12 + 6 * math.sin(lt * 2 + k), 1.6, a, lt + k)
    if stage == 0:
        preds = [(W * 0.22, "FISH", (0.95, 0.70, 0.30)), (W * 0.50, "DRAGONFLY NYMPHS", (0.55, 0.80, 0.45)),
                 (W * 0.78, "TADPOLES", (0.60, 0.55, 0.40))]
        for i, (x, nm, col) in enumerate(preds):
            q = a * ease_out(prog(lt, 0.4 + 0.6 * i, 1.0 + 0.6 * i))
            if i == 0:
                _fish(c, x, H * 0.52 + 10 * math.sin(lt * 2), 1.6, col, q)
            elif i == 1:
                c.save(); c.translate(x, H * 0.52); c.scale(1.6, 1.6)
                c.save(); c.scale(1.0, 0.35); c.arc(0, 0, 60, 0, 2 * math.pi); c.restore()
                c.set_source_rgba(*col, q); c.fill()
                c.arc(58, 0, 14, 0, 2 * math.pi); c.fill()
                for sx in (-30, 0, 30):
                    c.move_to(sx, 10); c.line_to(sx - 16, 40); c.move_to(sx, -10); c.line_to(sx - 16, -40)
                c.set_line_width(3); c.stroke(); c.restore()
            else:
                c.arc(x, H * 0.52, 38, 0, 2 * math.pi); c.set_source_rgba(*col, q); c.fill()
                c.move_to(x - 30, H * 0.52); c.curve_to(x - 80, H * 0.48 + 20 * math.sin(lt * 6), x - 110, H * 0.56, x - 140, H * 0.52)
                c.set_line_width(10); c.stroke()
            _arrow(c, x, H * 0.40, x, H * 0.22, WHITE, 0.6 * q, lw=4, head=16)
            if labels: _t(c, nm, x, H * 0.72, 44, (*WHITE, q))
        if labels: _t(c, "LARVAE ARE FOOD", W / 2, H * 0.86, 56, (*GOLD, a))
    elif stage == 1:
        _sky(c, lt, 1.0, top=(0.05, 0.08, 0.16), bot=(0.10, 0.14, 0.22))
        _mosq(c, W * 0.5, H * 0.44, 2.4, a, ph=lt, col=(0.85, 0.86, 0.90))
        preds = [(W * 0.18, H * 0.26, "BIRDS"), (W * 0.82, H * 0.26, "BATS"), (W * 0.18, H * 0.66, "SPIDERS"),
                 (W * 0.82, H * 0.66, "DRAGONFLIES")]
        for i, (x, y, nm) in enumerate(preds):
            q = a * ease_out(prog(lt, 0.3 + 0.5 * i, 0.9 + 0.5 * i))
            if nm == "BIRDS": _bird(c, x, y, 2.0, (0.85, 0.85, 0.90), q, lt * 6)
            elif nm == "BATS":
                _bird(c, x, y, 2.0, (0.55, 0.45, 0.60), q, lt * 8)
                c.arc(x, y + 4, 10, 0, 2 * math.pi); c.set_source_rgba(0.55, 0.45, 0.60, q); c.fill()
            elif nm == "SPIDERS":
                for r in (30, 55, 80):
                    c.arc(x, y, r, 0, 2 * math.pi)
                for k in range(8):
                    c.move_to(x, y); c.line_to(x + 90 * math.cos(k * math.pi / 4), y + 90 * math.sin(k * math.pi / 4))
                c.set_source_rgba(0.85, 0.85, 0.90, 0.5 * q); c.set_line_width(2); c.stroke()
                c.arc(x, y, 12, 0, 2 * math.pi); c.set_source_rgba(0.85, 0.85, 0.90, q); c.fill()
            else:
                _dragonfly(c, x, y, 1.6, (0.40, 0.75, 0.95), q)
            _arrow(c, x + (110 if x < W / 2 else -110), y, lerp(x, W * 0.5, 0.55), lerp(y, H * 0.44, 0.55), WHITE, 0.5 * q, lw=4, head=16)
            if labels: _t(c, nm, x, y + 120, 40, (*WHITE, q))
        if labels:
            q = ease_out(prog(lt, 2.4, 3.2))
            _t(c, "A SNACK, NOT THE WHOLE MENU", W / 2, H * 0.12, 52, (*GOLD, q))
    else:
        q = ease_out(prog(lt, 0.4, 1.2))
        c.save(); c.translate(W * 0.40, H * 0.52); c.scale(3.0, 3.0)            # big predatory larva
        c.move_to(0, 0)
        for i in range(16): c.line_to(i * 6, 6 * math.sin(lt * 3 + i * 0.5))
        c.set_source_rgba(0.85, 0.55, 0.40, a); c.set_line_width(9); c.stroke()
        c.arc(-4, 0, 10, 0, 2 * math.pi); c.fill(); c.restore()
        _larva(c, W * 0.30, H * 0.42, 2.2, q, lt)
        if labels:
            _t(c, "ELEPHANT MOSQUITO", W / 2, H * 0.30, 60, (*GOLD, a))
            _b(c, "ADULTS NEVER BITE. LARVAE EAT OTHER MOSQUITO LARVAE.", W / 2, H * 0.80, 38, (*WHITE, q))


# ------------------------------------------------------------------ mq_arctic
def mq_arctic(c, lt, dur, key="k1000", labels=True, stage=0):
    _sky(c, lt, 1.0, top=(0.30, 0.45, 0.62), bot=(0.70, 0.78, 0.82))
    a = ease_out(prog(lt, 0.0, 0.6))
    c.rectangle(0, H * 0.62, W, H * 0.38); c.set_source_rgba(0.38, 0.44, 0.30, a); c.fill()
    rr = random.Random(5)
    for k in range(30):                                                  # melt ponds
        x, y = rr.random() * W, H * (0.66 + 0.24 * rr.random())
        c.save(); c.translate(x, y); c.scale(1.0, 0.25); c.arc(0, 0, 40 + 50 * rr.random(), 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.55, 0.72, 0.85, 0.8 * a); c.fill()
    if stage == 0:
        rr = random.Random(11)
        f = ease(prog(lt, 0.3, 3.0))
        for k in range(int(900 * f)):
            x = W * rr.random(); y = H * (0.18 + 0.48 * rr.random() ** 0.7)
            c.arc(x + 6 * math.sin(lt * 4 + k), y, 2.2, 0, 2 * math.pi); c.set_source_rgba(0.10, 0.10, 0.12, 0.65 * a); c.fill()
        if labels: _chip(c, "ARCTIC SUMMER: CLOUDS OF MOSQUITOES", W / 2, H * 0.10, INK, a, size=40)
    else:
        for k in range(14):                                                # birds flying north
            x = (W * (0.05 + 0.06 * k) + lt * 60) % W
            _bird(c, x, H * (0.18 + 0.05 * (k % 3)), 0.9, (0.12, 0.12, 0.14), a, lt * 6 + k)
        f = ease(prog(lt, 0.8, 3.8))                                       # caribou detour around the swarm
        _glow(c, W * 0.5, H * 0.72, 200, (0.1, 0.1, 0.12), 0.9 * a)
        if labels: _b(c, "SWARM", W * 0.5, H * 0.73, 32, (*WHITE, a))
        pts = [(W * 0.08, H * 0.80), (W * 0.30, H * 0.80), (W * 0.42, H * 0.58), (W * 0.58, H * 0.58), (W * 0.70, H * 0.80), (W * 0.92, H * 0.80)]
        c.save(); c.set_dash([16, 12]); c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.set_source_rgba(*GOLD, 0.9 * a); c.set_line_width(5); c.stroke(); c.restore()
        for k in range(5):
            t = clamp(f - k * 0.04)
            seg = min(4, int(t * 5)); u = t * 5 - seg
            x, y = lerp(pts[seg][0], pts[seg + 1][0], u), lerp(pts[seg][1], pts[seg + 1][1], u)
            c.save(); c.translate(x, y - 20)
            _rrect(c, -30, -16, 60, 26, 10); c.set_source_rgba(0.42, 0.30, 0.20, a); c.fill()
            c.arc(34, -20, 11, 0, 2 * math.pi); c.fill()
            c.move_to(34, -30); c.line_to(26, -52); c.move_to(38, -30); c.line_to(48, -52)
            for lx in (-22, -10, 12, 24): c.move_to(lx, 8); c.line_to(lx, 30)
            c.set_line_width(3); c.stroke(); c.restore()
        if labels:
            _chip(c, "BIRDS FLY NORTH TO FEED THEIR CHICKS", W / 2, H * 0.08, INK, a, size=36)
            _b(c, "CARIBOU ROUTE", W * 0.18, H * 0.88, 32, (*GOLD, a))


# ------------------------------------------------------------------ mq_orchid
def mq_orchid(c, lt, dur, key="k1000", labels=True, pitcher=False):
    _sky(c, lt, 1.0, top=(0.03, 0.06, 0.04), bot=(0.06, 0.12, 0.08))
    a = ease_out(prog(lt, 0.0, 0.6))
    if not pitcher:
        c.move_to(W * 0.62, H * 0.90); c.curve_to(W * 0.62, H * 0.6, W * 0.60, H * 0.4, W * 0.62, H * 0.18)
        c.set_source_rgba(*LEAF, a); c.set_line_width(8); c.stroke()
        for k in range(5):
            y = H * (0.22 + 0.11 * k); x = W * 0.62 + (40 if k % 2 else -40)
            c.save(); c.translate(x, y); c.rotate(0.6 if k % 2 else -0.6); c.scale(1.0, 0.55)
            c.arc(0, 0, 34, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0.85, 0.95, 0.70, a); c.fill()
        f = ease(prog(lt, 0.3, 3.0))
        mx, my = lerp(W * 0.25, W * 0.57, f), H * 0.40 + 20 * math.sin(lt * 4)
        _mosq(c, mx, my, 2.4, a, ph=lt, col=(0.85, 0.86, 0.90))
        q = ease_out(prog(lt, 2.4, 3.0))
        c.arc(mx + 60, my - 10, 9, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill()
        if labels:
            _t(c, "MOSQUITOES POLLINATE FLOWERS TOO", W / 2, H * 0.10, 52, (*LEAF, a))
            _b(c, "POLLEN", mx + 60, my - 90, 30, (*GOLD, a))
            c.move_to(mx + 60, my - 80); c.line_to(mx + 60, my - 24); c.set_source_rgba(*GOLD, 0.7 * a); c.set_line_width(3); c.stroke()
            _b(c, "BLUNT-LEAF ORCHID", W * 0.80, H * 0.86, 34, (*WHITE, q))
    else:
        cx = W * 0.5
        c.move_to(cx - 140, H * 0.22); c.curve_to(cx - 220, H * 0.55, cx - 180, H * 0.86, cx, H * 0.88)
        c.curve_to(cx + 180, H * 0.86, cx + 220, H * 0.55, cx + 140, H * 0.22); c.close_path()
        c.set_source_rgba(0.55, 0.20, 0.25, a); c.fill_preserve(); c.set_source_rgba(0.85, 0.45, 0.45, a); c.set_line_width(6); c.stroke()
        c.move_to(cx - 172, H * 0.50); c.curve_to(cx - 190, H * 0.70, cx - 150, H * 0.84, cx, H * 0.85)
        c.curve_to(cx + 150, H * 0.84, cx + 190, H * 0.70, cx + 172, H * 0.50); c.close_path()
        c.set_source_rgba(0.35, 0.55, 0.40, 0.75 * a); c.fill()
        for k in range(7):
            _larva(c, cx - 110 + 36 * k, H * 0.56 + 8 * math.sin(lt * 2 + k), 1.3, a, lt + k)
        if labels:
            _t(c, "PITCHER PLANT", cx, H * 0.12, 56, (*PINK, a))
            q = ease_out(prog(lt, 0.8, 1.6))
            _b(c, "LARVAE LIVE ONLY IN THIS WATER", cx + 560, H * 0.46, 34, (*WHITE, q))
            _b(c, "AND HELP BREAK DOWN ITS PREY", cx + 560, H * 0.52, 34, (*WHITE, q))
            _arrow(c, cx + 420, H * 0.58, cx + 200, H * 0.64, WHITE, 0.7 * q, lw=4, head=16)


# ------------------------------------------------------------------ mq_web
WEB = [("FISH", -0.36, -0.06), ("FROGS", -0.30, 0.22), ("DRAGONFLIES", -0.22, -0.26), ("BIRDS", 0.22, -0.26),
       ("BATS", 0.36, -0.04), ("SPIDERS", 0.26, 0.24), ("FLOWERS", -0.02, 0.30)]


def mq_web(c, lt, dur, key="k1000", labels=True, few=False):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.6))
    cx, cy = W * 0.5, H * 0.47
    gone = ease(prog(lt, 1.0, 2.5))
    for nm, dx, dy in WEB:
        x, y = cx + dx * W, cy + dy * H
        if few:
            c.move_to(cx, cy); c.line_to(x, y); c.set_source_rgba(*TEAL, 0.7 * a); c.set_line_width(4); c.stroke()
        else:
            c.save(); c.set_dash([10, 12]); c.move_to(cx, cy); c.line_to(x, y)
            c.set_source_rgba(*WHITE, (0.7 - 0.45 * gone) * a); c.set_line_width(4); c.stroke(); c.restore()
        _rrect(c, x - 120, y - 38, 240, 64, 24); c.set_source_rgba(*INK, 0.85 * a); c.fill()
        _rrect(c, x - 120, y - 38, 240, 64, 24); c.set_source_rgba(*TEAL, 0.8 * a); c.set_line_width(3); c.stroke()
        if labels: _t(c, nm, x, y + 8, 30, (*WHITE, a))
    if few:
        _glow(c, cx, cy, 160, TEAL, 0.5 * a)
        _mosq(c, cx, cy, 2.2, a, ph=lt, col=(0.85, 0.86, 0.90))
        q = ease_out(prog(lt, 0.8, 1.6))
        if labels:
            _t(c, "HARMLESS SPECIES STAY", W / 2, H * 0.10, 52, (*TEAL, a))
            _b(c, "ONLY THE FEW KILLER SPECIES GO", W / 2, H * 0.155, 32, (*RED, q))
    else:
        _mosq(c, cx, cy, 2.2, a * (1 - gone), ph=lt, col=(0.85, 0.86, 0.90))
        if labels:
            q = ease_out(prog(lt, 2.2, 3.0))
            _t(c, "WOULD OTHER INSECTS FILL THE GAP?", W / 2, H * 0.10, 52, (*GOLD, q))
            _b(c, "?", cx, cy + 30, 110, (*GOLD, q))


# ------------------------------------------------------------------ mq_tools
TOOLS = [("SPRAY EVERY SWAMP", "IMPOSSIBLE, KILLS OTHER INSECTS", GREY),
         ("WOLBACHIA", "A BACTERIUM THAT BLOCKS THE VIRUS", CYAN),
         ("GENE DRIVE", "A CHANGE THAT SPREADS IN ONE SPECIES", LILAC),
         ("TEST STEP BY STEP", "A RELEASE CAN'T EASILY BE CALLED BACK", GOLD)]


def mq_tools(c, lt, dur, key="million", labels=True, upto=0):
    _sky(c, lt, 1.0, top=(0.04, 0.03, 0.08), bot=(0.08, 0.06, 0.14))
    a = ease_out(prog(lt, 0.0, 0.6))
    for i, (nm, sub, col) in enumerate(TOOLS[:upto + 1]):
        qi = a if i < upto else a * ease_out(prog(lt, 0.3, 1.1))
        y = H * 0.08 + i * H * 0.20
        _card(c, W * 0.12, y, W * 0.76, H * 0.16, col, qi)
        c.arc(W * 0.12 + 80, y + H * 0.08, 34, 0, 2 * math.pi); c.set_source_rgba(*col, qi); c.fill()
        if labels:
            _t(c, str(i + 1), W * 0.12 + 80, y + H * 0.08 + 14, 40, (*INK, qi))
            _t(c, nm, W * 0.12 + 150, y + 70, 48, (*col, qi), align="l")
            _b(c, sub, W * 0.12 + 150, y + 128, 34, (*WHITE, qi), align="l")
        if i == 0:
            q = ease_out(prog(lt, 0.9, 1.5)) if upto == 0 else 1.0
            c.move_to(W * 0.84 - 40, y + 40); c.line_to(W * 0.84 + 20, y + H * 0.16 - 40)
            c.move_to(W * 0.84 + 20, y + 40); c.line_to(W * 0.84 - 40, y + H * 0.16 - 40)
            c.set_source_rgba(*RED, q * qi); c.set_line_width(10); c.stroke()


# ------------------------------------------------------------------ mq_trial
def mq_trial(c, lt, dur, key="million", labels=True):
    _sky(c, lt, 1.0, top=(0.04, 0.03, 0.08), bot=(0.08, 0.06, 0.14))
    a = ease_out(prog(lt, 0.0, 0.6))
    groups = [("DENGUE CASES", 23, "-77 %"), ("HOSPITAL ADMISSIONS", 14, "-86 %")]
    base = H * 0.74; hmax = H * 0.46
    for g, (nm, v, txt) in enumerate(groups):
        gx = W * (0.30 + 0.40 * g)
        f = ease(prog(lt, 0.5 + 0.8 * g, 1.6 + 0.8 * g))
        for k, (val, col, lab) in enumerate(((100, GREY, "WITHOUT"), (lerp(100, v, f), CYAN, "WITH WOLBACHIA"))):
            x = gx - 185 + k * 220
            h = hmax * val / 100
            _rrect(c, x, base - h, 150, h, 14); c.set_source_rgba(*col, 0.9 * a); c.fill()
            if labels: _b(c, lab, x + 75, base + 40, 26, (*col, a))
        if labels:
            _t(c, nm, gx, H * 0.20, 40, (*WHITE, a))
            _t(c, txt, gx + 110, base - hmax * v / 100 - 30, 56, (*CYAN, ease_out(prog(lt, 1.6 + 0.8 * g, 2.2 + 0.8 * g))))
    if labels:
        _t(c, "YOGYAKARTA, INDONESIA", W / 2, H * 0.10, 56, (*GOLD, a))
        _b(c, "(UTARINI ET AL., NEJM 2021)", W / 2, H * 0.86, 30, (*GREY, a))


# ------------------------------------------------------------------ mq_cage
def mq_cage(c, lt, dur, key="million", labels=True):
    _sky(c, lt, 1.0, top=(0.04, 0.03, 0.08), bot=(0.08, 0.06, 0.14))
    a = ease_out(prog(lt, 0.0, 0.6))
    pop = [100, 100, 98, 92, 80, 62, 40, 20, 8, 2, 0, 0]
    x0, base, hmax, bw = W * 0.12, H * 0.74, H * 0.48, W * 0.06
    f = prog(lt, 0.4, max(3.5, dur * 0.7))
    for i, v in enumerate(pop):
        q = ease_out(prog(f * len(pop), i, i + 1))
        x = x0 + i * W * 0.064
        h = hmax * v / 100 * q
        if h > 1:
            _rrect(c, x, base - h, bw, h, 10); c.set_source_rgba(*LILAC, 0.9 * a); c.fill()
        if labels: _b(c, str(i + 1), x + bw / 2, base + 40, 28, (*GREY, a * (0.3 + 0.7 * q)))
    c.save(); c.set_dash([10, 12])
    for gx in (7, 11):
        x = x0 + (gx - 1) * W * 0.064 + bw / 2
        c.move_to(x, H * 0.25); c.line_to(x, base)
    c.set_source_rgba(*GOLD, 0.7 * a); c.set_line_width(3); c.stroke(); c.restore()
    if labels:
        _t(c, "CAGED MALARIA MOSQUITOES (LAB, 2018)", W / 2, H * 0.10, 50, (*WHITE, a))
        _b(c, "GENERATION", x0 + 5.5 * W * 0.064 + bw / 2, base + 84, 30, (*GREY, a))
        q = ease_out(prog(lt, 3.0, 3.8))
        _t(c, "GONE IN ~7-11 GENERATIONS", W * 0.70, H * 0.19, 44, (*GOLD, q))
        _b(c, "(SHAPE SIMPLIFIED)", W * 0.70, H * 0.23, 26, (*GREY, q))


# ------------------------------------------------------------------ mq_recap
RECAP = [("MALARIA AND DENGUE MOSTLY GONE", GREEN), ("FISH, BIRDS AND THE ARCTIC LOSE FOOD", GOLD),
         ("MOST HUNTERS ADAPT, NO GUARANTEE", CYAN), ("TARGET THE FEW SPECIES THAT KILL", RED)]


def mq_recap(c, lt, dur, key="payoff", labels=True, upto=4):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    for i, (txt, col) in enumerate(RECAP[:upto]):
        qi = a if i < upto - 2 else a * ease_out(prog(lt, 0.3 + 0.8 * (i - max(0, upto - 2)), 0.9 + 0.8 * (i - max(0, upto - 2))))
        y = H * 0.18 + i * H * 0.16
        _rrect(c, W * 0.08, y - 50, W * 0.84, 92, 24); c.set_source_rgba(*col, 0.16 * qi); c.fill()
        c.arc(W * 0.08 + 60, y - 4, 26, 0, 2 * math.pi); c.set_source_rgba(*col, qi); c.fill()
        _t(c, str(i + 1), W * 0.08 + 60, y + 12, 36, (*INK, qi))
        _t(c, txt, W * 0.08 + 120, y + 14, 42, (*WHITE, qi), align="l")


VIZ = {"mq_swarm": mq_swarm, "mq_deadly": mq_deadly, "mq_species": mq_species, "mq_female": mq_female,
       "mq_hunt": mq_hunt, "mq_buzz": mq_buzz, "mq_carry": mq_carry, "mq_rank": mq_rank, "mq_canal": mq_canal,
       "mq_drop": mq_drop, "mq_food": mq_food, "mq_arctic": mq_arctic, "mq_orchid": mq_orchid, "mq_web": mq_web,
       "mq_tools": mq_tools, "mq_trial": mq_trial, "mq_cage": mq_cage, "mq_recap": mq_recap}
