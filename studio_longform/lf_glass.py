# -*- coding: utf-8 -*-
"""Glass-floor fear visuals drawn in cairo (used by topics/bo_glass.py via viz=..., options in vopt={...}).
All keys start with "gl_" so they never clash with other lf_* modules (lf_viz.draw takes the first match).

  gl_ledge   - a skyscraper with a glass box sticking out. stage=0 the box and the drop, 1 a person frozen in the box
               (racing heart), 2 the numbers (103rd floor, 412 m, 1.3 m), 3 the person standing up straight, calm;
               shift=px moves it sideways (thumbnail).
  gl_layers  - laminated floor cross-section. stage=0 three glass layers + plastic film (~3.8 cm), 1 the top layer
               cracks, the pieces stay stuck, the others hold.
  gl_weight  - an elephant-sized load (~5 tonnes) on one box.
  gl_crack   - 2014. stage=0 a spider web of cracks seen from above, 1 only the thin coating cracked; the glass is fine.
  gl_roads   - the two routes from the eye. stage=0 both roads, 1 the fast road to the amygdala (alarm), 2 the slow road
               through the cortex, 3 alarm first, thought second.
  gl_body    - the freeze response: heart, sweat, locked muscles, crouch. walk=True short, slow steps vs normal steps.
  gl_senses  - balance from three sources: eyes, inner ear, muscles and joints. ear=True a close-up of the inner ear
               (loops for turning, crystals for tilt).
  gl_sway    - stage=0 near things shift when you sway, 1 far things barely move, 2 more sway when everything is far
               (1980), 3 look at something close.
  gl_glass   - feet say floor, eyes say nothing. frost=True a frosted edge and pattern give the eyes a floor.
  gl_cliff   - the visual cliff (1960). stage=0 the set-up (shallow and deep side under one sheet of glass), 1 baby in the
               middle and mom calling (pat=True the baby pats the glass), 2 the result: 27 of 36 shallow, 3 deep.
  gl_animals - kid goats, lambs, chicks avoid the deep side from the start.
  gl_crawl   - heart rate over the drop. stage=0 not crawling yet: slows (curious), 1 crawling for weeks: speeds up.
  gl_falls   - ~684,000 deaths from falls a year; only road traffic kills more among accidental injuries.
  gl_people  - 100 people: about 1 in 3 uneasy at heights, about 6 with a phobia.
  gl_steps   - exposure: a little higher each time.
  gl_vr      - 2018 VR therapy: fear down by about two-thirds.
  gl_recap   - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc
from lf_betel import (_t, _b, _rrect, _glow, _arrow, _sky, _chip, GOLD, ORANGE, RED, CYAN, BLUE, PINK,
                      GREEN, LILAC, GREY, WHITE, DARK)

GLASS = (0.56, 0.90, 1.00)
INK = (0.05, 0.06, 0.10)
SKIN = (0.93, 0.74, 0.60)
TOWER = (0.16, 0.18, 0.24)
FILM = (1.00, 0.84, 0.40)

_rng = random.Random(412)
BLDG = [(_rng.random(), 0.25 + 0.75 * _rng.random()) for _ in range(46)]


def _person(c, x, y, s, a, col=SKIN, frozen=0.0, arms=0.0, crouch=0.0):
    """A side-ish stick person standing with feet at y. frozen 0..1 bends the knees; arms 0..1 raises the arms."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    k = 0.35 * frozen + 0.5 * crouch
    hip = -100 + 30 * k
    c.set_line_cap(1); c.set_line_join(1)
    c.set_source_rgba(*col, a); c.set_line_width(14)
    for sd in (-1, 1):                                   # legs
        c.move_to(0, hip); c.line_to(sd * 14 + 18 * k, -50 + 10 * k); c.line_to(sd * 18, 0); c.stroke()
    c.move_to(0, hip); c.line_to(-6 * k, hip - 70); c.stroke()            # body
    sh = hip - 62
    for sd in (-1, 1):                                   # arms
        ang = math.radians(100 - 70 * arms) * sd
        c.move_to(0, sh); c.line_to(48 * math.sin(ang), sh + 48 * math.cos(abs(ang)) - 10); c.stroke()
    c.arc(-6 * k, hip - 100, 22, 0, 2 * math.pi); c.fill()
    c.restore()


def _heart(c, x, y, r, a, col=RED):
    c.move_to(x, y + r * 0.9)
    c.curve_to(x - r * 1.4, y - r * 0.1, x - r * 0.7, y - r * 1.2, x, y - r * 0.45)
    c.curve_to(x + r * 0.7, y - r * 1.2, x + r * 1.4, y - r * 0.1, x, y + r * 0.9)
    c.set_source_rgba(*col, a); c.fill()


def _drop(c, x, y, r, a, col=CYAN):
    c.move_to(x, y - r * 1.6); c.curve_to(x + r * 1.1, y - r * 0.3, x + r, y + r, x, y + r)
    c.curve_to(x - r, y + r, x - r * 1.1, y - r * 0.3, x, y - r * 1.6); c.set_source_rgba(*col, a); c.fill()


def _card(c, x, y, w, h, col, a):
    _rrect(c, x, y, w, h, 28); c.set_source_rgba(*col, 0.14 * a); c.fill()
    _rrect(c, x, y, w, h, 28); c.set_source_rgba(*col, 0.85 * a); c.set_line_width(3); c.stroke()


def _city(c, y0, a, x0=0, x1=W):
    """Tiny city blocks far below, from y0 down."""
    g = cairo.LinearGradient(0, y0, 0, H); g.add_color_stop_rgba(0, 0.10, 0.12, 0.18, a); g.add_color_stop_rgba(1, 0.05, 0.06, 0.10, a)
    c.rectangle(x0, y0, x1 - x0, H - y0); c.set_source(g); c.fill()
    rr = random.Random(9)
    for k in range(160):
        x = x0 + (x1 - x0) * rr.random(); y = y0 + 10 + (H - y0) * rr.random() ** 0.8
        c.rectangle(x, y, 4 + 10 * rr.random(), 3 + 6 * rr.random())
        c.set_source_rgba(1.0, 0.85, 0.5, (0.25 + 0.5 * rr.random()) * a); c.fill()


# ------------------------------------------------------------------ gl_ledge
def gl_ledge(c, lt, dur, key="cold", labels=True, stage=0, shift=0):
    _sky(c, lt, 1.0, top=(0.10, 0.16, 0.30), bot=(0.30, 0.38, 0.52))
    a = ease_out(prog(lt, 0.0, 0.6))
    gy = H * 0.86
    _city(c, gy, a)
    for i, (u, hgt) in enumerate(BLDG):                  # far skyline
        x = W * u; h = H * 0.10 * hgt
        c.rectangle(x, gy - h, 26 + 20 * (i % 3), h); c.set_source_rgba(0.12, 0.14, 0.20, a); c.fill()
    bx0, bx1 = W * 0.16 + shift, W * 0.34 + shift
    c.rectangle(bx0, H * 0.06, bx1 - bx0, gy - H * 0.06); c.set_source_rgba(*TOWER, a); c.fill()
    for k in range(40):                                  # window rows
        y = H * 0.08 + k * 22
        if y > gy: break
        c.rectangle(bx0 + 10, y, bx1 - bx0 - 20, 8); c.set_source_rgba(0.35, 0.45, 0.60, 0.35 * a); c.fill()
    ly = H * 0.36; bw, bh = 190, 240                     # the glass box at the 103rd floor
    c.rectangle(bx1, ly - bh, bw, bh); c.set_source_rgba(*GLASS, 0.18 * a); c.fill()
    c.rectangle(bx1, ly - bh, bw, bh); c.set_source_rgba(*GLASS, 0.9 * a); c.set_line_width(4); c.stroke()
    c.move_to(bx1, ly); c.line_to(bx1 + bw, ly); c.set_source_rgba(*GLASS, a); c.set_line_width(8); c.stroke()
    _glow(c, bx1 + bw / 2, ly - bh / 2, 160, GLASS, 0.25 * a)
    if stage in (1, 3):
        fr = 1.0 if stage == 1 else 0.0
        jit = 2.5 * math.sin(lt * 30) if stage == 1 else 0.0
        _person(c, bx1 + bw / 2 + jit, ly - 4, 0.95, a, frozen=fr, arms=0.7 if stage == 1 else 0.15)
        if stage == 1:
            beat = 1 + 0.18 * max(0.0, math.sin(lt * 9))
            _heart(c, bx1 + bw + 90, ly - bh + 10, 26 * beat, a)
            if labels: _b(c, "LEGS WON'T MOVE", bx1 + bw + 90, ly - bh + 90, 34, (*WHITE, a), align="l")
    if stage in (0, 2):
        q = ease(prog(lt, 0.5, 2.2))
        c.save(); c.set_dash([14, 12]); c.move_to(bx1 + bw / 2, ly + 10); c.line_to(bx1 + bw / 2, lerp(ly + 10, gy, q))
        c.set_source_rgba(*GOLD, 0.9 * a); c.set_line_width(4); c.stroke(); c.restore()
        if labels and stage == 0:
            _t(c, "412 M", bx1 + bw / 2 + 30, lerp(ly, gy, 0.55), 72, (*GOLD, a * q), align="l")
    if stage == 2 and labels:
        q1, q2, q3 = (ease_out(prog(lt, 0.3 + 0.6 * i, 0.9 + 0.6 * i)) for i in range(3))
        _t(c, "103RD FLOOR", bx1 + bw + 40, ly - bh / 2 + 18, 52, (*WHITE, q1), align="l")
        _arrow(c, bx1 + 6, ly + 40, bx1 + bw - 6, ly + 40, GLASS, q2, lw=4, head=14)
        _arrow(c, bx1 + bw - 6, ly + 40, bx1 + 6, ly + 40, GLASS, q2, lw=4, head=14)
        _b(c, "~1.3 M", bx1 + bw / 2, ly + 86, 34, (*GLASS, q2))
        _t(c, "412 M", bx1 + bw / 2 + 30, lerp(ly, gy, 0.55), 72, (*GOLD, q3), align="l")


# ------------------------------------------------------------------ gl_layers
def gl_layers(c, lt, dur, key="hour", labels=True, stage=0):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.6))
    x0, x1 = W * 0.16, W * 0.70
    ys = [H * 0.30, H * 0.44, H * 0.58]
    th, fh = 92, 18
    for i, y in enumerate(ys):
        qi = a * ease_out(prog(lt, 0.2 + 0.35 * i, 0.7 + 0.35 * i))
        g = cairo.LinearGradient(0, y, 0, y + th)
        g.add_color_stop_rgba(0, *GLASS, 0.55 * qi); g.add_color_stop_rgba(1, *GLASS, 0.25 * qi)
        c.rectangle(x0, y, x1 - x0, th); c.set_source(g); c.fill()
        c.rectangle(x0, y, x1 - x0, th); c.set_source_rgba(*GLASS, qi); c.set_line_width(3); c.stroke()
        if i < 2:
            c.rectangle(x0, y + th + 4, x1 - x0, fh); c.set_source_rgba(*FILM, 0.8 * qi); c.fill()
    if stage == 1:
        q = ease_out(prog(lt, 0.6, 1.4))
        cx, cy = (x0 + x1) / 2, ys[0] + th / 2
        rr = random.Random(5)
        c.set_source_rgba(*WHITE, q * a); c.set_line_width(3)
        for k in range(9):
            ang = k * 2 * math.pi / 9 + rr.random() * 0.3
            L = 60 + 160 * rr.random()
            c.move_to(cx, cy); c.line_to(cx + L * math.cos(ang), cy + min(th / 2 - 4, abs(L * math.sin(ang))) * (1 if math.sin(ang) > 0 else -1))
            c.stroke()
    if labels:
        lx = x1 + 50
        _t(c, "GLASS", lx, ys[0] + 60, 40, (*GLASS, a), align="l")
        _t(c, "PLASTIC FILM", lx, ys[0] + th + 30, 36, (*FILM, a), align="l")
        _t(c, "GLASS", lx, ys[1] + 60, 40, (*GLASS, a), align="l")
        _t(c, "GLASS", lx, ys[2] + 60, 40, (*GLASS, a), align="l")
        c.move_to(x0 - 40, ys[0]); c.line_to(x0 - 40, ys[2] + th); c.set_source_rgba(*GOLD, a); c.set_line_width(4); c.stroke()
        _t(c, "~3.8 CM", x0 - 60, (ys[0] + ys[2] + th) / 2 + 14, 40, (*GOLD, a), align="r")
        if stage == 0:
            _t(c, "THREE LAYERS, BONDED INTO ONE", W / 2, H * 0.16, 54, (*WHITE, a))
        else:
            q = ease_out(prog(lt, 1.2, 2.0))
            _t(c, "TOP LAYER CRACKS: PIECES STAY STUCK", W / 2, H * 0.16, 50, (*WHITE, q))
            _t(c, "THE OTHER LAYERS HOLD", W / 2, H * 0.84, 50, (*GREEN, q))


# ------------------------------------------------------------------ gl_weight
def _elephant(c, x, y, s, a, col=(0.62, 0.64, 0.70)):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*col, a)
    c.save(); c.scale(1.0, 0.68); c.arc(0, -150, 120, 0, 2 * math.pi); c.restore(); c.fill()
    for lx in (-80, -30, 40, 85):
        _rrect(c, lx - 20, -90, 40, 90, 14); c.fill()
    c.arc(120, -140, 62, 0, 2 * math.pi); c.fill()
    c.move_to(165, -120); c.curve_to(210, -80, 200, -20, 182, 0); c.set_line_width(26); c.set_line_cap(1); c.stroke()
    c.save(); c.scale(0.8, 1.0); c.arc(120, -150, 48, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.50, 0.52, 0.58, a); c.fill()
    c.arc(140, -158, 7, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.restore()


def gl_weight(c, lt, dur, key="hour", labels=True):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.6))
    fy = H * 0.70
    c.rectangle(W * 0.18, fy - 300, W * 0.52, 300); c.set_source_rgba(*GLASS, 0.12 * a); c.fill()
    c.rectangle(W * 0.18, fy - 300, W * 0.52, 300); c.set_source_rgba(*GLASS, 0.8 * a); c.set_line_width(4); c.stroke()
    c.move_to(W * 0.18, fy); c.line_to(W * 0.70, fy); c.set_source_rgba(*GLASS, a); c.set_line_width(10); c.stroke()
    dy = -120 * (1 - ease_out(prog(lt, 0.4, 1.4)))
    _elephant(c, W * 0.40, fy - 6 + dy, 1.1, a)
    if labels:
        q = ease_out(prog(lt, 1.2, 2.0))
        _t(c, "~5 TONNES", W * 0.84, H * 0.42, 90, (*GOLD, q))
        _b(c, "PER BOX", W * 0.84, H * 0.50, 40, (*WHITE, q))
        _b(c, "(ABOUT ONE LARGE ELEPHANT)", W * 0.44, H * 0.82, 36, (*GREY, q))


# ------------------------------------------------------------------ gl_crack
def gl_crack(c, lt, dur, key="hour", labels=True, stage=0):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.6))
    if stage == 0:
        x0, y0, s = W * 0.30, H * 0.14, H * 0.62
        c.rectangle(x0, y0, s * 1.3, s); c.set_source_rgba(*GLASS, 0.14 * a); c.fill()
        c.rectangle(x0, y0, s * 1.3, s); c.set_source_rgba(*GLASS, 0.8 * a); c.set_line_width(4); c.stroke()
        q = ease_out(prog(lt, 0.4, 1.6))
        cx, cy = x0 + s * 0.6, y0 + s * 0.5
        rr = random.Random(14)
        c.set_source_rgba(*WHITE, 0.9 * a); c.set_line_width(2.5)
        for k in range(14):
            ang = k * 2 * math.pi / 14 + 0.2 * rr.random()
            L = (120 + 200 * rr.random()) * q
            c.move_to(cx, cy); c.line_to(cx + L * math.cos(ang), cy + L * math.sin(ang)); c.stroke()
        for r in (40, 90, 150):
            for k in range(14):
                a0 = k * 2 * math.pi / 14
                c.move_to(cx + r * q * math.cos(a0), cy + r * q * math.sin(a0))
                c.line_to(cx + r * q * math.cos(a0 + 2 * math.pi / 14), cy + r * q * math.sin(a0 + 2 * math.pi / 14))
            c.stroke()
        if labels:
            _t(c, "2014: A CRACK UNDER THEIR FEET", W / 2, H * 0.08, 54, (*WHITE, a))
    else:
        x0, x1 = W * 0.18, W * 0.66
        y = H * 0.40
        lift = 70 * ease_out(prog(lt, 0.5, 1.6))
        c.rectangle(x0, y - 20 - lift, x1 - x0, 14); c.set_source_rgba(1.0, 0.95, 0.80, 0.85 * a); c.fill()
        rr = random.Random(3)
        c.set_source_rgba(*INK, a); c.set_line_width(2)
        for k in range(12):
            xx = x0 + (x1 - x0) * rr.random(); c.move_to(xx, y - 20 - lift); c.line_to(xx + 20 * rr.random() - 10, y - 6 - lift); c.stroke()
        for i in range(3):
            yy = y + i * 70
            c.rectangle(x0, yy, x1 - x0, 56); c.set_source_rgba(*GLASS, 0.35 * a); c.fill()
            c.rectangle(x0, yy, x1 - x0, 56); c.set_source_rgba(*GLASS, a); c.set_line_width(3); c.stroke()
        if labels:
            q = ease_out(prog(lt, 1.4, 2.2))
            _t(c, "THIN COATING: CRACKED", x1 + 40, y - 20 - lift + 14, 40, (1.0, 0.95, 0.80, a), align="l")
            _t(c, "GLASS: FINE", x1 + 40, y + 110, 52, (*GREEN, q), align="l")
            _t(c, "IT WAS ONLY THE ANTI-SCRATCH LAYER", W / 2, H * 0.82, 44, (*WHITE, q))


# ------------------------------------------------------------------ gl_roads
def _brain(c, x, y, s, a):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-260, 40)
    c.curve_to(-300, -120, -150, -240, 20, -230); c.curve_to(200, -225, 300, -120, 280, 10)
    c.curve_to(270, 90, 180, 130, 80, 120); c.curve_to(40, 160, -60, 150, -120, 120); c.curve_to(-200, 120, -250, 90, -260, 40)
    c.close_path(); c.set_source_rgba(1.0, 0.70, 0.74, 0.18 * a); c.fill_preserve()
    c.set_source_rgba(1.0, 0.70, 0.74, 0.8 * a); c.set_line_width(5); c.stroke()
    c.restore()


def gl_roads(c, lt, dur, key="week", labels=True, stage=0):
    _sky(c, lt, 1.0, top=(0.08, 0.04, 0.06), bot=(0.14, 0.06, 0.09))
    a = ease_out(prog(lt, 0.0, 0.6))
    if stage == 3:
        rows = [("ALARM (FAST ROAD)", RED, 0.15, 0.40), ("THOUGHT (SLOW ROAD)", CYAN, 0.15, 0.85)]
        x0, wmax = W * 0.36, W * 0.52
        for i, (nm, col, t0, t1) in enumerate(rows):
            y = H * 0.30 + i * H * 0.20
            f = ease(prog(lt, 0.3 + 0.8 * i, 1.4 + 0.8 * i))
            _rrect(c, x0, y, wmax, 66, 20); c.set_source_rgba(*WHITE, 0.06 * a); c.fill()
            _rrect(c, x0, y, wmax * t1 * f, 66, 20); c.set_source_rgba(*col, 0.9 * a); c.fill()
            if labels: _t(c, nm, x0 - 30, y + 46, 40, (*col, a), align="r")
        if labels:
            _b(c, "TIME AFTER YOU SEE THE DROP (SKETCH)", x0 + wmax / 2, H * 0.30 + 2 * H * 0.20 + 10, 30, (*GREY, a))
            _t(c, "THE ALARM RINGS FIRST", W / 2, H * 0.14, 64, (*RED, ease_out(prog(lt, 2.0, 2.8))))
        return
    bx, by, bs = W * 0.54, H * 0.48, 1.45
    _brain(c, bx, by, bs, a)
    ex, ey = W * 0.14, H * 0.46
    c.save(); c.scale(1.0, 0.6); c.arc(ex, ey / 0.6, 50, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*WHITE, a); c.fill()
    c.arc(ex + 10, ey, 20, 0, 2 * math.pi); c.set_source_rgba(0.25, 0.55, 0.80, a); c.fill()
    th = (bx - 60, by + 40)                           # thalamus (relay)
    am = (bx + 40, by + 110)                           # amygdala
    cx_ = (bx + 60, by - 230)                          # cortex
    c.arc(*th, 18, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill()
    c.save(); c.translate(*am); c.rotate(0.5); c.scale(1.0, 0.6); c.arc(0, 0, 28, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*RED, a); c.fill()
    c.move_to(ex + 50, ey); c.line_to(*th); c.set_source_rgba(*WHITE, 0.6 * a); c.set_line_width(5); c.stroke()
    fq = 1.0 if stage != 1 else ease(prog(lt, 0.3, 1.0))
    sq = 0.0 if stage < 2 else (1.0 if stage > 2 else ease(prog(lt, 0.3, 2.6)))
    if stage == 0: fq, sq = 0.4, 0.4
    c.move_to(*th); c.line_to(lerp(th[0], am[0], fq), lerp(th[1], am[1], fq))
    c.set_source_rgba(*RED, a); c.set_line_width(9); c.stroke()
    pts = [th, (bx - 160, by - 120), cx_, (bx + 200, by - 100), am]
    n = 60
    c.move_to(*th)
    for i in range(1, int(n * sq) + 1):
        u = i / n; k = min(3, int(u * 4)); v = u * 4 - k
        p0, p1 = pts[k], pts[k + 1]
        c.line_to(lerp(p0[0], p1[0], v), lerp(p0[1], p1[1], v))
    c.set_source_rgba(*CYAN, a); c.set_line_width(7); c.stroke()
    if labels:
        _b(c, "EYE", ex, ey + 70, 32, (*WHITE, a))
        if stage in (0, 1):
            q = ease_out(prog(lt, 0.6, 1.4)) if stage == 1 else a
            _t(c, "AMYGDALA: THE ALARM", am[0] + 40, am[1] + 160, 42, (*RED, q), align="l")
            _t(c, "FAST ROAD", th[0] - 80, am[1] + 160, 40, (*RED, q), align="r")
        if stage in (0, 2):
            q = ease_out(prog(lt, 1.6, 2.4)) if stage == 2 else a
            _t(c, "SLOW ROAD: THE THINKING CORTEX", W / 2, H * 0.10, 48, (*CYAN, q))


# ------------------------------------------------------------------ gl_body
def gl_body(c, lt, dur, key="week", labels=True, walk=False):
    _sky(c, lt, 1.0, top=(0.08, 0.04, 0.06), bot=(0.14, 0.06, 0.09))
    a = ease_out(prog(lt, 0.0, 0.6))
    if walk:
        for row, (nm, step, col) in enumerate((("ON THE GROUND", 150, GREY), ("HIGH UP", 80, RED))):
            y = H * 0.36 + row * H * 0.26
            n = int((W * 0.62) / step)
            f = clamp(prog(lt, 0.3, 3.0) * (1.0 if row == 0 else 0.6))
            for k in range(n):
                if k / n > f: break
                x = W * 0.30 + k * step
                c.save(); c.translate(x, y + (18 if k % 2 else -18)); c.scale(1.0, 0.45)
                c.arc(0, 0, 22, 0, 2 * math.pi); c.restore(); c.set_source_rgba(*col, 0.9 * a); c.fill()
            if labels: _t(c, nm, W * 0.26, y + 14, 44, (*col, a), align="r")
        if labels:
            _t(c, "SHORTER, SLOWER STEPS", W / 2, H * 0.14, 60, (*WHITE, a))
            _b(c, "STIFF ANKLES, EYES ON YOUR FEET", W / 2, H * 0.84, 40, (*GREY, a))
        return
    px = W * 0.30
    _person(c, px, H * 0.84, 2.4, a, frozen=1.0, arms=0.5, crouch=0.6 * ease(prog(lt, 2.0, 3.0)))
    items = [("HEART RACES", RED, 0.4), ("PALMS SWEAT", CYAN, 1.0), ("MUSCLES LOCK", GOLD, 1.6), ("YOU WANT TO CROUCH", PINK, 2.2)]
    for i, (nm, col, t0) in enumerate(items):
        q = ease_out(prog(lt, t0, t0 + 0.6))
        y = H * 0.22 + i * H * 0.16
        if i == 0:
            beat = 1 + 0.2 * max(0.0, math.sin(lt * 10))
            _heart(c, W * 0.56, y, 28 * beat, q * a)
        elif i == 1:
            _drop(c, W * 0.56, y, 18, q * a)
        else:
            c.arc(W * 0.56, y, 20, 0, 2 * math.pi); c.set_source_rgba(*col, q * a); c.fill()
        if labels: _t(c, nm, W * 0.60, y + 16, 50, (*col, q), align="l")


# ------------------------------------------------------------------ gl_senses
def gl_senses(c, lt, dur, key="year", labels=True, ear=False):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.6))
    if ear:
        cx, cy = W * 0.40, H * 0.46
        for k, (ang, col) in enumerate(((0.0, CYAN), (1.2, LILAC), (2.4, GREEN))):   # three loops
            c.save(); c.translate(cx + 90 * math.cos(ang), cy - 60 + 60 * math.sin(ang)); c.rotate(ang)
            c.scale(1.0, 0.55); c.arc(0, 0, 110, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(*col, 0.85 * a); c.set_line_width(14); c.stroke()
        c.arc(cx, cy + 90, 70, 0, 2 * math.pi); c.set_source_rgba(0.9, 0.85, 0.75, 0.3 * a); c.fill()
        rr = random.Random(2)
        for k in range(14):
            c.rectangle(cx - 50 + 100 * rr.random(), cy + 60 + 50 * rr.random(), 10, 7)
            c.set_source_rgba(*WHITE, a); c.fill()
        if labels:
            q = ease_out(prog(lt, 1.6, 2.4))
            _t(c, "LOOPS: TURNING", W * 0.66, H * 0.30, 50, (*CYAN, a), align="l")
            _t(c, "CRYSTALS: TILTING", W * 0.66, H * 0.56, 50, (*WHITE, a), align="l")
            _t(c, "TINY SLOW SWAYS ARE HARD TO FEEL", W / 2, H * 0.84, 46, (*GOLD, q))
        return
    hub = (W * 0.62, H * 0.48)
    _brain(c, hub[0], hub[1] + 40, 0.55, a)
    srcs = [("EYES", W * 0.18, H * 0.22, GOLD), ("INNER EAR", W * 0.18, H * 0.48, CYAN), ("MUSCLES + JOINTS", W * 0.18, H * 0.74, GREEN)]
    for i, (nm, x, y, col) in enumerate(srcs):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.9 + 0.6 * i))
        c.arc(x, y, 40, 0, 2 * math.pi); c.set_source_rgba(*col, q * a); c.fill()
        _arrow(c, x + 60, y, hub[0] - 170, lerp(y, hub[1], 0.6), col, q * a, lw=6, head=20)
        if labels: _t(c, nm, x - 40, y + 86, 40, (*col, q), align="l")
    if labels:
        _t(c, "BALANCE", hub[0], hub[1] + 210, 56, (*WHITE, a))


# ------------------------------------------------------------------ gl_sway
def gl_sway(c, lt, dur, key="year", labels=True, stage=0):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.6))
    if stage == 2:
        x0, wmax = W * 0.34, W * 0.50
        rows = [("NEAR THINGS IN VIEW", 0.35, GREEN), ("ONLY FAR THINGS", 0.85, RED)]
        for i, (nm, v, col) in enumerate(rows):
            y = H * 0.32 + i * H * 0.20
            f = ease(prog(lt, 0.4 + 0.8 * i, 1.4 + 0.8 * i))
            _rrect(c, x0, y, wmax, 66, 20); c.set_source_rgba(*WHITE, 0.06 * a); c.fill()
            _rrect(c, x0, y, wmax * v * f, 66, 20); c.set_source_rgba(*col, 0.9 * a); c.fill()
            if labels: _t(c, nm, x0 - 30, y + 46, 40, (*col, a), align="r")
        if labels:
            _t(c, "BODY SWAY (1980 STUDY)", W / 2, H * 0.16, 60, (*WHITE, a))
            _t(c, "HEIGHT VERTIGO", W / 2, H * 0.80, 60, (*GOLD, ease_out(prog(lt, 2.2, 3.0))))
        return
    sw = 0.06 * math.sin(lt * 1.6)
    px, py = W * 0.18, H * 0.82
    c.save(); c.translate(px, py); c.rotate(sw); _person(c, 0, 0, 2.0, a); c.restore()
    ex, ey = px + 2.0 * (-100 - 100) * math.sin(sw) * -1, py - 2.0 * 200
    if stage in (0, 3):
        tx = W * 0.40 if stage == 0 else W * 0.34
        c.rectangle(tx, H * 0.40, 26, H * 0.42); c.set_source_rgba(*(GREEN if stage == 0 else GOLD), a); c.fill()
        if stage == 3:
            c.rectangle(tx - 60, H * 0.56, 200, 14); c.fill()
        ang_near = math.atan2((H * 0.50) - ey, tx - ex)
        c.save(); c.set_dash([8, 10]); c.move_to(ex, ey); c.line_to(tx, H * 0.50)
        c.set_source_rgba(*WHITE, 0.6 * a); c.set_line_width(3); c.stroke(); c.restore()
        if labels:
            if stage == 0:
                _t(c, "NEAR THINGS SHIFT A LOT", W * 0.66, H * 0.30, 52, (*GREEN, a))
                _b(c, "YOUR BRAIN CATCHES THE SWAY", W * 0.66, H * 0.38, 38, (*WHITE, a))
            else:
                _t(c, "LOOK AT SOMETHING CLOSE", W * 0.66, H * 0.30, 52, (*GOLD, a))
                _b(c, "A RAILING, THE GLASS FRAME", W * 0.66, H * 0.38, 38, (*WHITE, a))
                _b(c, "YOUR EYES GET THEIR GRIP BACK", W * 0.66, H * 0.45, 38, (*WHITE, a))
    if stage == 0:
        for k in range(5):
            _glow(c, W * (0.55 + 0.08 * k), H * 0.70, 30, GREY, 0.3 * a)
    if stage == 1:
        c.rectangle(0, H * 0.84, W, H * 0.16); c.set_source_rgba(0.08, 0.10, 0.16, a); c.fill()
        for i, (u, hgt) in enumerate(BLDG):
            x = W * (0.30 + 0.70 * u); h = 50 * hgt
            c.rectangle(x, H * 0.84 - h, 10, h); c.set_source_rgba(0.30, 0.34, 0.45, a); c.fill()
        c.save(); c.set_dash([8, 10]); c.move_to(ex, ey); c.line_to(W * 0.86, H * 0.82)
        c.set_source_rgba(*WHITE, 0.6 * a); c.set_line_width(3); c.stroke(); c.restore()
        if labels:
            _t(c, "FAR THINGS BARELY MOVE", W * 0.62, H * 0.30, 52, (*RED, a))
            _b(c, "YOUR EYES LOSE TRACK OF YOUR SWAY", W * 0.62, H * 0.38, 38, (*WHITE, a))


# ------------------------------------------------------------------ gl_glass
def gl_glass(c, lt, dur, key="year", labels=True, frost=False):
    _sky(c, lt, 1.0, top=(0.10, 0.16, 0.30), bot=(0.30, 0.38, 0.52))
    a = ease_out(prog(lt, 0.0, 0.6))
    _city(c, H * 0.74, a)
    gx0, gx1, gy = W * 0.12, W * 0.88, H * 0.66
    c.rectangle(gx0, gy, gx1 - gx0, 20); c.set_source_rgba(*GLASS, (0.10 if not frost else 0.18) * a); c.fill()
    if frost:
        q = ease_out(prog(lt, 0.4, 1.4))
        c.rectangle(gx0, gy, 120, 20); c.rectangle(gx1 - 120, gy, 120, 20)
        c.set_source_rgba(0.92, 0.96, 1.0, 0.85 * q * a); c.fill()
        for k in range(int((gx1 - gx0) / 60)):
            c.arc(gx0 + 30 + 60 * k, gy + 10, 5, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.7 * q * a); c.fill()
        c.move_to(gx0, gy); c.line_to(gx1, gy); c.set_source_rgba(*WHITE, 0.9 * q * a); c.set_line_width(4); c.stroke()
    _person(c, W * 0.50, gy, 1.8, a, frozen=0.0 if frost else 0.6)
    if labels:
        if frost:
            _t(c, "A FLOOR TO BELIEVE IN", W / 2, H * 0.14, 60, (*GOLD, a))
            _b(c, "FROSTED EDGES AND PRINTED DOTS", W / 2, H * 0.21, 38, (*WHITE, a))
        else:
            q1, q2 = ease_out(prog(lt, 0.5, 1.2)), ease_out(prog(lt, 1.4, 2.1))
            _chip(c, "FEET: FLOOR!", W * 0.26, H * 0.18, GREEN, q1, size=44)
            _chip(c, "EYES: NOTHING!", W * 0.74, H * 0.18, RED, q2, size=44)
            _t(c, "SENSES DISAGREE = DANGER", W / 2, H * 0.90 - 60, 52, (*GOLD, ease_out(prog(lt, 2.4, 3.0))))


# ------------------------------------------------------------------ gl_cliff
def _checker(c, x0, y0, w, h, sq, a, dim=1.0):
    for i in range(int(w / sq) + 1):
        for j in range(int(h / sq) + 1):
            if (i + j) % 2: continue
            c.rectangle(x0 + i * sq, y0 + j * sq, min(sq, x0 + w - (x0 + i * sq)), min(sq, y0 + h - (y0 + j * sq)))
    c.set_source_rgba(0.90 * dim, 0.40 * dim, 0.30 * dim, a); c.fill()


def _baby(c, x, y, s, a, reach=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1.0, 0.55); c.arc(0, -60, 70, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.98, 0.84, 0.70, a); c.fill()
    c.arc(80, -80, 42, 0, 2 * math.pi); c.fill()
    c.set_line_cap(1); c.set_line_width(18)
    c.move_to(50, -40); c.line_to(80 + 40 * reach, 0); c.stroke()
    c.move_to(-40, -40); c.line_to(-60, 0); c.stroke()
    c.arc(92, -88, 5, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.restore()


def gl_cliff(c, lt, dur, key="k1000", labels=True, stage=0, pat=False):
    _sky(c, lt, 1.0, top=(0.06, 0.08, 0.06), bot=(0.10, 0.14, 0.10))
    a = ease_out(prog(lt, 0.0, 0.6))
    if stage == 2:
        for k in range(36):
            q = ease_out(prog(lt, 0.2 + 0.04 * k, 0.5 + 0.04 * k))
            x = W * 0.12 + (k % 12) * 62; y = H * 0.22 + (k // 12) * 80
            col = GREEN if k < 27 else GREY
            c.arc(x, y, 24, 0, 2 * math.pi); c.set_source_rgba(*col, q * a); c.fill()
            if k < 3:
                q3 = ease_out(prog(lt, 2.2, 2.8))
                c.arc(x, y, 31, 0, 2 * math.pi); c.set_source_rgba(*RED, q3 * a); c.set_line_width(6); c.stroke()
        if labels:
            _t(c, "27 LEFT THE MIDDLE: ALL CRAWLED ONTO THE SHALLOW SIDE", W * 0.12, H * 0.60, 42, (*GREEN, a), align="l")
            _t(c, "ONLY 3 CREPT OUT OVER THE DROP", W * 0.12, H * 0.67, 42, (*RED, ease_out(prog(lt, 2.2, 2.8))), align="l")
            _b(c, "9 STAYED IN THE MIDDLE. 36 BABIES, 6 TO 14 MONTHS OLD (1960)", W * 0.12, H * 0.76, 32, (*GREY, a), align="l")
        return
    tx0, tx1, ty = W * 0.10, W * 0.90, H * 0.40
    _checker(c, tx0, ty + 10, (tx1 - tx0) / 2, 40, 40, a)                       # shallow: right under the glass
    c.rectangle(W / 2, ty + 10, (tx1 - tx0) / 2, H * 0.40); c.set_source_rgba(0.03, 0.04, 0.03, 0.6 * a); c.fill()
    _checker(c, W / 2, ty + H * 0.34, (tx1 - tx0) / 2, 40, 40, a, dim=0.55)      # deep: far below
    c.rectangle(tx0, ty, tx1 - tx0, 10); c.set_source_rgba(*GLASS, 0.6 * a); c.fill()   # one sheet of glass over both
    c.move_to(tx0, ty); c.line_to(tx1, ty); c.set_source_rgba(*GLASS, a); c.set_line_width(3); c.stroke()
    if labels:
        _t(c, "SHALLOW SIDE", W * 0.30, H * 0.62, 50, (*WHITE, a))
        _t(c, "DEEP SIDE", W * 0.70, H * 0.62, 50, (*WHITE, a))
        _b(c, "ONE SHEET OF GLASS OVER BOTH", W / 2, H * 0.14, 42, (*GLASS, a))
    if stage == 1:
        _baby(c, W * 0.46, ty, 1.0, a, reach=0.5 + 0.5 * math.sin(lt * 4) if pat else 0.0)
        _person(c, W * 0.84, ty, 1.5, a, col=PINK, arms=0.9)
        if labels and not pat:
            _chip(c, "MOM CALLS FROM THE DEEP SIDE", W * 0.58, H * 0.24, PINK, ease_out(prog(lt, 0.6, 1.4)), size=36)
        if labels and pat:
            _chip(c, "THEY COULD FEEL THE GLASS", W * 0.46, H * 0.24, GLASS, ease_out(prog(lt, 0.6, 1.4)), size=36)


# ------------------------------------------------------------------ gl_animals
def gl_animals(c, lt, dur, key="k1000", labels=True):
    _sky(c, lt, 1.0, top=(0.06, 0.08, 0.06), bot=(0.10, 0.14, 0.10))
    a = ease_out(prog(lt, 0.0, 0.6))
    ys = H * 0.54
    for i, (nm, col, r) in enumerate((("KID GOATS", (0.80, 0.70, 0.55), 110), ("LAMBS", (0.95, 0.95, 0.90), 104),
                                      ("CHICKS", (1.0, 0.85, 0.30), 70))):
        q = ease_out(prog(lt, 0.3 + 0.5 * i, 0.9 + 0.5 * i))
        x = W * (0.22 + 0.28 * i)
        c.save(); c.translate(x, ys); c.scale(1.0, 0.7); c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*col, q * a); c.fill()
        c.arc(x + r * 0.9, ys - r * 0.6, r * 0.45, 0, 2 * math.pi); c.fill()
        if i < 2:
            for lx in (-0.5, -0.2, 0.3, 0.6):
                c.rectangle(x + lx * r, ys + r * 0.4, 10, r * 0.8); c.fill()
        else:
            c.move_to(x + r * 1.3, ys - r * 0.6); c.line_to(x + r * 1.6, ys - r * 0.5); c.line_to(x + r * 1.3, ys - r * 0.4)
            c.set_source_rgba(1.0, 0.55, 0.15, q * a); c.fill()
        c.arc(x + r * 1.05, ys - r * 0.7, 5, 0, 2 * math.pi); c.set_source_rgba(*INK, q * a); c.fill()
        if labels: _t(c, nm, x, ys + r + 110, 48, (*WHITE, q))
    if labels:
        _t(c, "AVOIDED THE DEEP SIDE", W / 2, H * 0.16, 60, (*GOLD, a))
        _b(c, "AS SOON AS THEY COULD STAND (CHICKS: WITHIN A DAY)", W / 2, H * 0.23, 36, (*WHITE, a))


# ------------------------------------------------------------------ gl_crawl
def gl_crawl(c, lt, dur, key="k1000", labels=True, stage=0):
    _sky(c, lt, 1.0, top=(0.06, 0.08, 0.06), bot=(0.10, 0.14, 0.10))
    a = ease_out(prog(lt, 0.0, 0.6))
    x0, x1, yb = W * 0.14, W * 0.86, H * 0.52
    c.move_to(x0, yb); c.line_to(x1, yb); c.set_source_rgba(*WHITE, 0.25 * a); c.set_line_width(2); c.stroke()
    f = clamp(prog(lt, 0.3, max(3.0, dur * 0.6)))
    col = CYAN if stage == 0 else RED
    c.move_to(x0, yb)
    n = 300
    for i in range(int(n * f) + 1):
        u = i / n; x = lerp(x0, x1, u)
        rate = 9 + (-3 if stage == 0 else 6) * clamp((u - 0.35) * 4)
        pulse = math.exp(-((u * rate * 2) % 1.0 - 0.15) ** 2 / 0.002)
        c.line_to(x, yb - 120 * pulse)
    c.set_source_rgba(*col, a); c.set_line_width(5); c.stroke()
    c.save(); c.set_dash([10, 12]); c.move_to(lerp(x0, x1, 0.35), H * 0.28); c.line_to(lerp(x0, x1, 0.35), H * 0.66)
    c.set_source_rgba(*GOLD, 0.8 * a); c.set_line_width(3); c.stroke(); c.restore()
    if labels:
        _b(c, "OVER THE DROP", lerp(x0, x1, 0.35), H * 0.70, 32, (*GOLD, a))
        if stage == 0:
            _t(c, "NOT CRAWLING YET", W / 2, H * 0.14, 60, (*CYAN, a))
            _b(c, "HEART SLOWS: CURIOUS", W / 2, H * 0.82, 44, (*WHITE, ease_out(prog(lt, 2.0, 2.8))))
        else:
            _t(c, "CRAWLING FOR A FEW WEEKS", W / 2, H * 0.14, 60, (*RED, a))
            _b(c, "HEART SPEEDS UP: WARY", W / 2, H * 0.82, 44, (*WHITE, ease_out(prog(lt, 2.0, 2.8))))


# ------------------------------------------------------------------ gl_falls
def gl_falls(c, lt, dur, key="million", labels=True):
    _sky(c, lt, 1.0, top=(0.08, 0.04, 0.08), bot=(0.14, 0.06, 0.12))
    a = ease_out(prog(lt, 0.0, 0.6))
    v = int(684000 * ease(prog(lt, 0.3, 2.0)) / 1000) * 1000
    if labels:
        _t(c, "~{:,}".format(v), W / 2, H * 0.36, 150, (*PINK, a))
        _b(c, "PEOPLE DIE FROM FALLS EACH YEAR (WHO)", W / 2, H * 0.46, 42, (*WHITE, a))
    rows = [("ROAD TRAFFIC", 1.19, GREY, "~1.2 MILLION"), ("FALLS", 0.684, PINK, "~684,000")]
    x0, wmax = W * 0.30, W * 0.50
    for i, (nm, val, col, txt) in enumerate(rows):
        q = ease_out(prog(lt, 1.8 + 0.5 * i, 2.6 + 0.5 * i))
        y = H * 0.56 + i * 100
        _rrect(c, x0, y, wmax * val / 1.25 * q, 60, 18); c.set_source_rgba(*col, 0.9 * a); c.fill()
        if labels:
            _t(c, nm, x0 - 30, y + 44, 40, (*col, q), align="r")
            _b(c, txt, x0 + wmax * val / 1.25 * q + 20, y + 42, 34, (*WHITE, q), align="l")
    if labels:
        _b(c, "DEATHS FROM ACCIDENTAL INJURIES, PER YEAR", W / 2, H * 0.82, 32, (*GREY, ease_out(prog(lt, 2.4, 3.0))))


# ------------------------------------------------------------------ gl_people
def gl_people(c, lt, dur, key="million", labels=True):
    _sky(c, lt, 1.0, top=(0.08, 0.04, 0.08), bot=(0.14, 0.06, 0.12))
    a = ease_out(prog(lt, 0.0, 0.6))
    q1 = ease_out(prog(lt, 1.0, 1.8)); q2 = ease_out(prog(lt, 2.4, 3.2))
    rr = random.Random(28); unease = set(rr.sample(range(100), 28)); phobia = set(list(unease)[:6])
    for k in range(100):
        x = W * 0.10 + (k % 20) * 46; y = H * 0.24 + (k // 20) * 96
        col = GREY
        al = 0.5
        if k in phobia and q2 > 0: col, al = RED, 1.0
        elif k in unease and q1 > 0: col, al = GOLD, 1.0
        c.arc(x, y - 30, 12, 0, 2 * math.pi); c.set_source_rgba(*col, al * a); c.fill()
        _rrect(c, x - 14, y - 16, 28, 40, 10); c.fill()
    if labels:
        _t(c, "100 ADULTS", W * 0.32, H * 0.14, 50, (*WHITE, a))
        _t(c, "~1 IN 3: UNEASY UP HIGH", W * 0.78, H * 0.40, 46, (*GOLD, q1))
        _t(c, "~6: A REAL PHOBIA", W * 0.78, H * 0.50, 46, (*RED, q2))
        _b(c, "(2013 SURVEY, ROUNDED)", W * 0.78, H * 0.57, 30, (*GREY, q2))


# ------------------------------------------------------------------ gl_steps
def gl_steps(c, lt, dur, key="million", labels=True):
    _sky(c, lt, 1.0, top=(0.08, 0.04, 0.08), bot=(0.14, 0.06, 0.12))
    a = ease_out(prog(lt, 0.0, 0.6))
    steps = ["A CHAIR", "A BALCONY", "A HIGH BRIDGE", "A GLASS FLOOR"]
    f = ease(prog(lt, 0.4, max(3.5, dur * 0.7)))
    for i, nm in enumerate(steps):
        x = W * (0.14 + 0.19 * i); y = H * (0.76 - 0.13 * i)
        _rrect(c, x, y, W * 0.17, H * 0.80 - y + 40, 12); c.set_source_rgba(*GLASS, (0.10 + 0.06 * i) * a); c.fill()
        c.move_to(x, y); c.line_to(x + W * 0.17, y); c.set_source_rgba(*GLASS, a); c.set_line_width(5); c.stroke()
        if labels: _b(c, nm, x + W * 0.085, y + 50, 32, (*WHITE, a))
    k = min(3, int(f * 4))
    x = W * (0.14 + 0.19 * k) + W * 0.085; y = H * (0.76 - 0.13 * k)
    _person(c, x, y, 1.0, a)
    if labels:
        _t(c, "A LITTLE HIGHER EACH TIME", W / 2, H * 0.12, 60, (*GOLD, a))


# ------------------------------------------------------------------ gl_vr
def gl_vr(c, lt, dur, key="million", labels=True):
    _sky(c, lt, 1.0, top=(0.08, 0.04, 0.08), bot=(0.14, 0.06, 0.12))
    a = ease_out(prog(lt, 0.0, 0.6))
    cx, cy = W * 0.26, H * 0.46
    _rrect(c, cx - 170, cy - 80, 340, 160, 50); c.set_source_rgba(0.20, 0.22, 0.30, a); c.fill()
    for sd in (-1, 1):
        c.arc(cx + sd * 75, cy, 50, 0, 2 * math.pi); c.set_source_rgba(*CYAN, 0.6 * a); c.fill()
    c.move_to(cx - 170, cy - 10); c.curve_to(cx - 220, cy - 10, cx - 230, cy - 150, cx, cy - 150)
    c.curve_to(cx + 230, cy - 150, cx + 220, cy - 10, cx + 170, cy - 10)
    c.set_source_rgba(0.20, 0.22, 0.30, a); c.set_line_width(16); c.stroke()
    x0, base, hmax = W * 0.54, H * 0.76, H * 0.50
    f = ease(prog(lt, 0.8, 2.6))
    for i, (nm, v, col) in enumerate((("BEFORE", 1.0, GREY), ("AFTER", lerp(1.0, 0.32, f), CYAN))):
        x = x0 + i * 260
        _rrect(c, x, base - hmax * v, 180, hmax * v, 18); c.set_source_rgba(*col, 0.9 * a); c.fill()
        if labels: _b(c, nm, x + 90, base + 46, 34, (*col, a))
    if labels:
        _t(c, "FEAR OF HEIGHTS SCORE", x0 + 220, H * 0.16, 46, (*WHITE, a))
        _t(c, "~2/3 LOWER", x0 + 350, base - hmax * 0.32 - 30, 54, (*CYAN, ease_out(prog(lt, 2.4, 3.0))))
        _b(c, "VIRTUAL REALITY, 2018 (100 PEOPLE)", cx, cy + 170, 32, (*GREY, a))


# ------------------------------------------------------------------ gl_recap
RECAP = [("THE FLOOR: 3 LAYERS, BUILT FOR ~5 TONNES", GREEN), ("THE ALARM FIRES BEFORE YOU THINK", RED),
         ("FAR VIEWS HIDE YOUR OWN SWAY", CYAN), ("CLEAR GLASS HIDES THE SURFACE", GLASS),
         ("WARINESS GROWS WHEN BABIES CRAWL", GOLD)]


def gl_recap(c, lt, dur, key="payoff", labels=True, upto=5):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    first_new = {1: 0, 4: 1, 5: 4}.get(upto, max(0, upto - 1))
    for i, (txt, col) in enumerate(RECAP[:upto]):
        qi = a if i < first_new else a * ease_out(prog(lt, 0.3 + 0.8 * (i - first_new), 0.9 + 0.8 * (i - first_new)))
        y = H * 0.14 + i * H * 0.145
        _rrect(c, W * 0.08, y - 50, W * 0.84, 92, 24); c.set_source_rgba(*col, 0.16 * qi); c.fill()
        c.arc(W * 0.08 + 60, y - 4, 26, 0, 2 * math.pi); c.set_source_rgba(*col, qi); c.fill()
        _t(c, str(i + 1), W * 0.08 + 60, y + 12, 36, (*INK, qi))
        _t(c, txt, W * 0.08 + 120, y + 14, 42, (*WHITE, qi), align="l")


VIZ = {"gl_ledge": gl_ledge, "gl_layers": gl_layers, "gl_weight": gl_weight, "gl_crack": gl_crack,
       "gl_roads": gl_roads, "gl_body": gl_body, "gl_senses": gl_senses, "gl_sway": gl_sway, "gl_glass": gl_glass,
       "gl_cliff": gl_cliff, "gl_animals": gl_animals, "gl_crawl": gl_crawl, "gl_falls": gl_falls,
       "gl_people": gl_people, "gl_steps": gl_steps, "gl_vr": gl_vr, "gl_recap": gl_recap}
