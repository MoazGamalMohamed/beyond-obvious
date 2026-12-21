# -*- coding: utf-8 -*-
"""Taller-in-the-morning visuals drawn in cairo (used by topics/bo_taller.py via viz=..., options in vopt={...}).
All keys start with "tl_" so they never clash with other lf_* modules (lf_viz.draw takes the first match).

  tl_ruler  - the same person against a height chart, morning and night. vopt stage=0 morning only, 1 both + gap;
              shift=px moves it sideways (thumbnail).
  tl_spine  - side view of the spine: vertebrae with the discs between them. vopt glow=1 lights the discs;
              quarter=True adds the "about 1/4 of the length" bracket.
  tl_disc   - a disc cut open: gel core inside fibre rings. vopt stage=0 the doughnut, 1 the criss-cross layers,
              2 the core filling with water ("about 4/5 water").
  tl_blood  - blood vessels reaching the bones but stopping at the disc ("NO BLOOD VESSELS").
  tl_sponge - a disc between two bones: night=1 water soaks in, night=0 weight presses and water seeps out.
  tl_stack  - five discs under a day/night sky. vopt day=1 squeezed (thinner), day=0 refilled;
              breathe=True cycles day and night in a loop.
  tl_gauge  - disc pressure bars (Wilke 1999): lying 1x, standing 5x, sitting bent 11x, lifting 23x. vopt upto=N.
  tl_clock  - height over 24 hours: fast drop after waking, slow fall, night refill. vopt upto=1 morning, 2 full day.
  tl_feet   - a foot in the morning and a slightly swollen foot at night.
  tl_space  - an astronaut floating by the station window. vopt stage=0 the "9 cm?!" worry, 1 no weight on the spine,
              2 growing up to ~3 %, 3 back on Earth (gravity returns, back-ache icon).
  tl_kanai  - a notebook: "+9 cm?" -> the capsule seat -> crossed out, "+2 cm". vopt stage=0..2.
  tl_water  - a young disc core and an older, drier one (water level). vopt stage=0 young only, 1 both.
  tl_age    - height across a lifetime (men/women, rounded). vopt why=True adds "discs, posture, bones".
  tl_recap  - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
ORANGE = (1.00, 0.54, 0.30)
RED = (1.00, 0.36, 0.28)
CYAN = (0.45, 0.85, 1.00)
BLUE = (0.36, 0.62, 1.00)
PINK = (1.00, 0.56, 0.62)
GREEN = (0.55, 0.92, 0.45)
LILAC = (0.72, 0.65, 1.00)
GREY = (0.60, 0.64, 0.72)
WHITE = (0.96, 0.97, 1.00)
BONE = (0.95, 0.90, 0.78)
DISC = (0.55, 0.80, 1.00)
GEL = (0.62, 0.90, 1.00)
FIBRE = (0.98, 0.78, 0.62)
SKIN = (0.98, 0.78, 0.62)
BLOODR = (0.88, 0.20, 0.25)


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()


def _b(c, s, x, y, size, rgba, align="c"):
    _t(c, s, x, y, size, rgba, align=align, font=sc.BODY)


def _rrect(c, x, y, w, h, r):
    r = max(0.1, min(r, w / 2, h / 2))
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


def _cross(c, x, y, s, a):
    c.set_source_rgba(*RED, a); c.set_line_width(10); c.set_line_cap(1)
    c.move_to(x - s, y - s); c.line_to(x + s, y + s); c.move_to(x + s, y - s); c.line_to(x - s, y + s); c.stroke()


def _drop(c, x, y, r, col, a):
    c.new_path(); c.move_to(x, y - 1.6 * r)
    c.curve_to(x + 0.6 * r, y - 0.6 * r, x + r, y, x, y + r)
    c.curve_to(x - r, y, x - 0.6 * r, y - 0.6 * r, x, y - 1.6 * r); c.close_path()
    c.set_source_rgba(*col, a); c.fill()


def _person(c, x, foot, h, a, col=WHITE, pose=0.0):
    """A simple standing figure of height h (pixels) with its feet at y=foot."""
    head = h * 0.13
    c.set_source_rgba(*col, a)
    c.arc(x, foot - h + head, head, 0, 2 * math.pi); c.fill()
    c.set_line_width(h * 0.07); c.set_line_cap(1)
    neck = foot - h + 2 * head + h * 0.02
    hip = foot - h * 0.47
    c.move_to(x, neck); c.line_to(x, hip); c.stroke()
    c.move_to(x, hip); c.line_to(x - h * 0.09, foot); c.move_to(x, hip); c.line_to(x + h * 0.09, foot); c.stroke()
    c.move_to(x, neck + h * 0.05); c.line_to(x - h * 0.17, neck + h * 0.28 - pose * h * 0.25)
    c.move_to(x, neck + h * 0.05); c.line_to(x + h * 0.17, neck + h * 0.28 - pose * h * 0.25); c.stroke()


def _sun(c, x, y, r, a, lt=0.0):
    _glow(c, x, y, r * 2.4, GOLD, 0.45 * a)
    c.set_source_rgba(*GOLD, a); c.set_line_width(r * 0.14); c.set_line_cap(1)
    for i in range(10):
        ang = i * math.pi / 5 + lt * 0.3
        c.move_to(x + 1.3 * r * math.cos(ang), y + 1.3 * r * math.sin(ang)); c.line_to(x + 1.7 * r * math.cos(ang), y + 1.7 * r * math.sin(ang))
    c.stroke(); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def _moon(c, x, y, r, a):
    _glow(c, x, y, r * 2.2, LILAC, 0.35 * a)
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.arc_negative(x + 0.45 * r, y - 0.25 * r, 0.85 * r, 2 * math.pi, 0)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgba(*WHITE, a); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)


# ------------------------------------------------------------------ tl_ruler
def tl_ruler(c, lt, dur, key="cold", labels=True, stage=1, shift=0):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx = W * 0.5 + shift; foot = H * 0.78; hmax = H * 0.56
    # height chart
    x0 = cx - 330; x1 = cx + 330
    c.set_source_rgba(*WHITE, 0.10 * a); c.rectangle(x0, foot - hmax - 60, x1 - x0, hmax + 60); c.fill()
    for i in range(0, 21):
        y = foot - i * (hmax + 40) / 20
        ln = 60 if i % 5 == 0 else 30
        c.set_source_rgba(*WHITE, 0.55 * a); c.set_line_width(3 if i % 5 == 0 else 2)
        c.move_to(x0, y); c.line_to(x0 + ln, y); c.move_to(x1, y); c.line_to(x1 - ln, y); c.stroke()
    c.set_source_rgba(*WHITE, 0.8 * a); c.set_line_width(4); c.move_to(x0 - 30, foot); c.line_to(x1 + 30, foot); c.stroke()
    q = ease(prog(lt, 0.6, 1.6)) if stage >= 1 else 0.0
    gap = 34                                              # exaggerated on purpose so the change can be seen
    # morning figure
    mx = cx - (150 * q)
    _person(c, mx, foot, hmax, a, col=GOLD)
    if labels:
        _sun(c, mx, foot - hmax - 120, 30, a, lt)
        _b(c, "MORNING", mx, foot + 60, 38, (*GOLD, a))
    if stage >= 1:
        nx = cx + 150 * q
        _person(c, nx, foot, hmax - gap, a * q, col=LILAC)
        if labels:
            _moon(c, nx, foot - hmax - 120, 28, a * q)
            _b(c, "NIGHT", nx, foot + 60, 38, (*LILAC, a * q))
        yt, yb = foot - hmax, foot - hmax + gap
        c.set_source_rgba(*WHITE, 0.6 * a * q); c.set_line_width(2); c.set_dash([10, 8])
        c.move_to(mx - 80, yt); c.line_to(nx + 140, yt); c.move_to(nx - 60, yb); c.line_to(nx + 140, yb); c.stroke(); c.set_dash([])
        if labels:
            qq = ease_out(prog(lt, 1.4, 2.0))
            _arrow(c, nx + 120, yt - 50, nx + 120, yt - 2, GOLD, a * qq, lw=4, head=14)
            _arrow(c, nx + 120, yb + 50, nx + 120, yb + 2, GOLD, a * qq, lw=4, head=14)
            _t(c, "~1 CM", nx + 220, yt + gap / 2 + 16, 46, (*GOLD, a * qq))


# ------------------------------------------------------------------ spine
def _vertebra(c, x, y, w, h, a, col=BONE):
    _rrect(c, x - w / 2, y - h / 2, w, h, h * 0.25); c.set_source_rgba(*col, a); c.fill_preserve()
    c.set_source_rgba(0.45, 0.40, 0.32, a); c.set_line_width(2.5); c.stroke()
    # spinous process (towards the back = right)
    c.move_to(x + w / 2 - 4, y - h * 0.2); c.line_to(x + w / 2 + w * 0.55, y + h * 0.15); c.line_to(x + w / 2 - 4, y + h * 0.35)
    c.close_path(); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(0.45, 0.40, 0.32, a); c.stroke()


def _spine_points(n=24):
    """Centres of n vertebrae along an S-curve (neck at the top), with sizes growing downwards."""
    pts = []
    top, bot = H * 0.10, H * 0.80
    for i in range(n):
        f = i / (n - 1)
        y = lerp(top, bot, f)
        x = W * 0.42 + 45 * math.sin(f * 2 * math.pi + 0.6)
        w = lerp(70, 150, f ** 0.8); h = lerp(14, 26, f)
        pts.append((x, y, w, h))
    return pts


def tl_spine(c, lt, dur, key="hour", labels=True, glow=0, quarter=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    pts = _spine_points()
    g = ease(prog(lt, 0.4, 1.4)) if glow else 0.0
    # skull hint
    c.set_source_rgba(*BONE, 0.35 * a); c.arc(pts[0][0] - 10, pts[0][1] - 70, 60, math.pi * 0.9, math.pi * 2.1); c.set_line_width(6); c.stroke()
    for i in range(len(pts) - 1):
        x0_, y0_, w0, h0 = pts[i]; x1_, y1_, w1, h1 = pts[i + 1]
        dx, dy = (x0_ + x1_) / 2, (y0_ + y1_) / 2
        dw = (w0 + w1) / 2 * 0.9; dh = (y1_ - y0_) - (h0 + h1) / 2
        _rrect(c, dx - dw / 2, dy - dh / 2, dw, max(dh, 3), 4)
        c.set_source_rgba(*lerp_col(GREY, DISC, g), a); c.fill()
        if g > 0: _glow(c, dx, dy, dw * 0.6, DISC, 0.25 * g * a)
    for (x, y, w, h) in pts:
        _vertebra(c, x, y, w, h, a)
    # pelvis hint
    c.set_source_rgba(*BONE, 0.35 * a); c.set_line_width(8)
    c.arc(pts[-1][0], pts[-1][1] + 80, 120, math.pi * 1.1, math.pi * 1.9); c.stroke()
    if labels:
        q = ease_out(prog(lt, 0.8, 1.4))
        _t(c, "VERTEBRAE", W * 0.70, H * 0.30, 46, (*BONE, a))
        _arrow(c, W * 0.62, H * 0.32, pts[8][0] + pts[8][2] / 2 + 40, pts[8][1], BONE, a, lw=4, head=14)
        if glow:
            _t(c, "23 DISCS", W * 0.70, H * 0.52, 52, (*DISC, a * q))
            i = 14; dx = (pts[i][0] + pts[i + 1][0]) / 2; dy = (pts[i][1] + pts[i + 1][1]) / 2
            _arrow(c, W * 0.62, H * 0.53, dx + 80, dy, DISC, a * q, lw=4, head=14)
        if quarter:
            qq = ease_out(prog(lt, 1.0, 1.8))
            xb = W * 0.24
            c.set_source_rgba(*GOLD, a * qq); c.set_line_width(5)
            c.move_to(xb + 20, H * 0.10); c.line_to(xb, H * 0.10); c.line_to(xb, H * 0.80); c.line_to(xb + 20, H * 0.80); c.stroke()
            _t(c, "DISCS: ABOUT", xb - 30, H * 0.42, 40, (*GOLD, a * qq), align="r")
            _t(c, "1/4 OF THE LENGTH", xb - 30, H * 0.48, 40, (*GOLD, a * qq), align="r")


def lerp_col(c0, c1, f):
    return tuple(lerp(u, v, f) for u, v in zip(c0, c1))


# ------------------------------------------------------------------ tl_disc
def tl_disc(c, lt, dur, key="hour", labels=True, stage=0):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy = W * 0.42, H * 0.45
    R = 300; r = 130
    # fibre rings
    for k in range(9, 0, -1):
        rr = r + (R - r) * k / 9
        c.save(); c.translate(cx, cy); c.scale(1.0, 0.62)
        c.arc(0, 0, rr, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*lerp_col(FIBRE, (0.85, 0.55, 0.45), (k % 2) * 0.5), a); c.fill()
        c.save(); c.translate(cx, cy); c.scale(1.0, 0.62); c.arc(0, 0, rr, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.55, 0.32, 0.25, a * 0.7); c.set_line_width(2); c.stroke()
    if stage >= 1:                                        # criss-cross fibres in alternate layers
        q = ease(prog(lt, 0.4, 1.6))
        c.save(); c.translate(cx, cy); c.scale(1.0, 0.62)
        for k in range(1, 9):
            r0 = r + (R - r) * k / 9; r1 = r + (R - r) * (k + 1) / 9
            sgn = 1 if k % 2 else -1
            for j in range(36):
                ang = j * 2 * math.pi / 36
                c.move_to(r0 * math.cos(ang), r0 * math.sin(ang))
                c.line_to(r1 * math.cos(ang + sgn * 0.12), r1 * math.sin(ang + sgn * 0.12))
            c.set_source_rgba(0.50, 0.25, 0.18, 0.55 * a * q); c.set_line_width(2.2); c.stroke()
        c.restore()
    # gel core
    wob = 1 + 0.02 * math.sin(lt * 2.4)
    c.save(); c.translate(cx, cy); c.scale(wob, 0.62 / wob); c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*GEL, 0.9 * a); c.fill()
    _glow(c, cx, cy, r * 1.2, GEL, 0.35 * a)
    if stage >= 2:                                        # water filling the core
        q = ease(prog(lt, 0.6, 2.2))
        rnd = random.Random(4)
        for i in range(int(36 * q)):
            ang = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(0, 0.8) * r
            _drop(c, cx + d * math.cos(ang), cy + 0.6 * d * math.sin(ang) + 6 * math.sin(lt * 2 + i), 9, BLUE, 0.85 * a)
    if labels:
        q1 = ease_out(prog(lt, 0.8, 1.4))
        _t(c, "GEL CORE", W * 0.78, H * 0.30, 48, (*GEL, a * q1))
        _arrow(c, W * 0.70, H * 0.32, cx + 60, cy - 20, GEL, a * q1, lw=4, head=14)
        _t(c, "FIBRE RINGS", W * 0.78, H * 0.62, 48, (*FIBRE, a * q1))
        _arrow(c, W * 0.70, H * 0.60, cx + R * 0.75, cy + 60, FIBRE, a * q1, lw=4, head=14)
        if stage == 1:
            _b(c, "EACH LAYER CROSSES THE NEXT", W * 0.5, H * 0.13, 40, (*WHITE, a * ease_out(prog(lt, 1.2, 1.8))))
        if stage >= 2:
            _t(c, "ABOUT 4/5 WATER", W * 0.5, H * 0.13, 56, (*BLUE, a * ease_out(prog(lt, 1.6, 2.2))))


# ------------------------------------------------------------------ tl_blood
def _bone_block(c, x, y, w, h, a):
    _rrect(c, x - w / 2, y - h / 2, w, h, 18); c.set_source_rgba(*BONE, a); c.fill_preserve()
    c.set_source_rgba(0.45, 0.40, 0.32, a); c.set_line_width(3); c.stroke()


def _disc_block(c, x, y, w, h, a, fill=1.0):
    _rrect(c, x - w / 2, y - h / 2, w, h, h / 2); c.set_source_rgba(*FIBRE, a); c.fill()
    _rrect(c, x - w * 0.28, y - h * 0.36, w * 0.56, h * 0.72, h * 0.36); c.set_source_rgba(*lerp_col(GREY, GEL, fill), a); c.fill()


def tl_blood(c, lt, dur, key="week", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx = W * 0.45
    _bone_block(c, cx, H * 0.24, 520, 150, a)
    _disc_block(c, cx, H * 0.43, 560, 90, a)
    _bone_block(c, cx, H * 0.62, 520, 150, a)
    q = ease(prog(lt, 0.4, 2.2))
    # vessels branching into the bones, stopping at the disc edges
    for (yb, sgn) in ((H * 0.24, 1), (H * 0.62, -1)):
        for j in range(5):
            x = cx - 220 + 110 * j
            y0 = yb - sgn * 60; y1 = lerp(y0, yb + sgn * 64, q)
            c.set_source_rgba(*BLOODR, a); c.set_line_width(7); c.set_line_cap(1)
            c.move_to(x, y0); c.curve_to(x + 20, y0, x - 20, (y0 + y1) / 2, x, y1); c.stroke()
    if labels:
        qq = ease_out(prog(lt, 2.0, 2.6))
        _cross(c, cx + 330, H * 0.43, 30, a * qq)
        _t(c, "NO BLOOD VESSELS", W * 0.80, H * 0.44, 46, (*RED, a * qq))
        _b(c, "BONE", cx - 300, H * 0.24 + 12, 36, (*BONE, a), align="r"); _b(c, "DISC", cx - 310, H * 0.43 + 12, 36, (*FIBRE, a), align="r")
        _b(c, "BONE", cx - 300, H * 0.62 + 12, 36, (*BONE, a), align="r")


# ------------------------------------------------------------------ tl_sponge
def tl_sponge(c, lt, dur, key="week", labels=True, night=1):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx = W * 0.45
    q = ease(prog(lt, 0.3, max(dur - 0.5, 1.0)))
    fill = q if night else 1 - 0.6 * q
    dh = lerp(70, 110, fill)
    _bone_block(c, cx, H * 0.43 - dh / 2 - 70, 520, 140, a)
    _disc_block(c, cx, H * 0.43, 560, dh, a, fill)
    _bone_block(c, cx, H * 0.43 + dh / 2 + 70, 520, 140, a)
    rnd = random.Random(9)
    for i in range(22):
        ph = (lt * 0.5 + rnd.uniform(0, 1)) % 1
        xs = cx + rnd.uniform(-240, 240)
        if night:   # drops travel from the bone into the disc
            yy = lerp(H * 0.43 - dh / 2 - 130, H * 0.43, ph) if i % 2 else lerp(H * 0.43 + dh / 2 + 130, H * 0.43, ph)
        else:       # drops squeezed out sideways
            yy = H * 0.43 + rnd.uniform(-20, 20); xs = cx + (1 if i % 2 else -1) * lerp(260, 460, ph)
        _drop(c, xs, yy, 9, BLUE, a * (1 - ph) * 0.9)
    if labels:
        if night:
            _moon(c, W * 0.82, H * 0.18, 40, a)
            _t(c, "WATER SOAKS IN", W * 0.80, H * 0.45, 46, (*BLUE, a))
        else:
            for k in range(3):
                _arrow(c, cx - 160 + 160 * k, H * 0.06, cx - 160 + 160 * k, H * 0.43 - dh / 2 - 150, GOLD, a, lw=7, head=22)
            _t(c, "WEIGHT PRESSES", W * 0.80, H * 0.20, 44, (*GOLD, a))
            _t(c, "WATER SEEPS OUT", W * 0.80, H * 0.62, 44, (*BLUE, a))


# ------------------------------------------------------------------ tl_stack
def tl_stack(c, lt, dur, key="week", labels=True, day=1, breathe=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    if breathe:
        ph = 0.5 - 0.5 * math.cos(lt * 2 * math.pi / 4.0)     # 0 night .. 1 day, 4 s cycle
    else:
        ph = ease(prog(lt, 0.3, max(dur - 0.6, 1.0))) if day else 1 - ease(prog(lt, 0.3, max(dur - 0.6, 1.0)))
    # sky
    skytop = lerp_col((0.06, 0.07, 0.20), (0.35, 0.62, 0.95), ph)
    c.rectangle(0, 0, W, H * 0.84); c.set_source_rgba(*skytop, 0.35 * a); c.fill()
    if ph > 0.05: _sun(c, W * 0.82, H * 0.17, 42, a * ph, lt)
    if ph < 0.95: _moon(c, W * 0.82, H * 0.17, 40, a * (1 - ph))
    cx = W * 0.42; y = H * 0.80
    bone_h = 64
    for i in range(6):
        _bone_block(c, cx, y - bone_h / 2, 420, bone_h, a)
        y -= bone_h
        if i < 5:
            dh = lerp(48, 26, ph)
            _disc_block(c, cx, y - dh / 2, 450, dh, a, 1 - 0.6 * ph)
            y -= dh
    top_y = y
    if labels:
        full = H * 0.80 - (6 * bone_h + 5 * 48)
        c.set_source_rgba(*WHITE, 0.6 * a); c.set_line_width(2); c.set_dash([10, 8])
        c.move_to(cx - 300, full); c.line_to(cx + 330, full); c.stroke(); c.set_dash([])
        _b(c, "MORNING HEIGHT", cx + 470, full + 12, 32, (*WHITE, 0.8 * a))
        _t(c, "DAY: SQUEEZED" if ph > 0.5 else "NIGHT: REFILLED", W * 0.82, H * 0.36, 46,
           (*(GOLD if ph > 0.5 else BLUE), a))


# ------------------------------------------------------------------ tl_gauge
GAUGE = (("LYING|DOWN", 1.0, BLUE), ("STANDING|", 5.0, GREEN), ("SITTING,|BENT FORWARD", 11.0, GOLD),
         ("LIFTING,|ROUND BACK", 23.0, RED))


def tl_gauge(c, lt, dur, key="year", labels=True, upto=4):
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1 = W * 0.30, W * 0.86; yb = H * 0.74
    if upto == 0:     # the sensor inside the disc
        cx, cy = W * 0.5, H * 0.42
        _bone_block(c, cx, cy - 120, 520, 140, a); _disc_block(c, cx, cy, 560, 90, a); _bone_block(c, cx, cy + 120, 520, 140, a)
        _glow(c, cx, cy, 60, GOLD, 0.7 * a * (0.6 + 0.4 * math.sin(lt * 4)))
        c.arc(cx, cy, 14, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill()
        c.set_source_rgba(*GOLD, a); c.set_line_width(4); c.move_to(cx, cy); c.curve_to(cx + 200, cy, cx + 260, cy - 200, cx + 420, cy - 220); c.stroke()
        if labels:
            _t(c, "PRESSURE SENSOR", W * 0.5, H * 0.12, 54, (*GOLD, a))
            _b(c, "INSIDE ONE VOLUNTEER'S LOWER BACK, 1999", W * 0.5, H * 0.70, 36, (*WHITE, a))
        return
    n = min(upto, 4)
    bw = (x1 - x0) / 4
    for i in range(n):
        nm, v, col = GAUGE[i]
        q = ease(prog(lt, 0.3 + 0.5 * (i - (n - 2 if n > 2 else 0)), 1.3 + 0.5 * (i - (n - 2 if n > 2 else 0)))) if i >= n - 2 else 1.0
        hgt = (yb - H * 0.12) * v / 23.0 * q
        bx = x0 + bw * i + bw * 0.15
        _rrect(c, bx, yb - max(hgt, 4), bw * 0.7, max(hgt, 4), 10); c.set_source_rgba(*col, a); c.fill()
        if labels:
            _t(c, "%dx" % int(v) if v > 1 else "1x", bx + bw * 0.35, yb - hgt - 20, 48, (*col, a * q))
            for j, part in enumerate(nm.split("|")):
                if part: _b(c, part, bx + bw * 0.35, yb + 46 + 36 * j, 28, (*WHITE, a))
    c.set_source_rgba(*WHITE, 0.7 * a); c.set_line_width(4); c.move_to(x0, yb); c.line_to(x1, yb); c.stroke()
    if labels:
        _t(c, "PRESSURE", W * 0.15, H * 0.40, 46, (*WHITE, a))
        _t(c, "IN A DISC", W * 0.15, H * 0.46, 46, (*WHITE, a))
        _b(c, "LYING DOWN = 1", W * 0.15, H * 0.53, 30, (*BLUE, a))


# ------------------------------------------------------------------ tl_clock
def tl_clock(c, lt, dur, key="year", labels=True, upto=2):
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1 = W * 0.12, W * 0.88; ytop, ybot = H * 0.20, H * 0.66
    # hours axis: 7 am wake, 11 pm sleep, 7 am wake
    def hx(hrs): return lerp(x0, x1, hrs / 24.0)
    def hy(f): return lerp(ytop, ybot, f)       # f: 0 tallest .. 1 shortest
    c.set_source_rgba(*WHITE, 0.6 * a); c.set_line_width(3); c.move_to(x0, ybot + 40); c.line_to(x1, ybot + 40); c.stroke()
    c.rectangle(hx(16), ytop - 40, hx(24) - hx(16), ybot - ytop + 80); c.set_source_rgba(*LILAC, 0.10 * a); c.fill()
    def curve(hrs):
        if hrs <= 16:   # awake 0..16 h: fast early loss then slow
            return 0.55 * (1 - math.exp(-hrs / 1.2)) + 0.45 * hrs / 16.0
        return 1.0 - (1 - math.exp(-(hrs - 16) / 2.5)) / (1 - math.exp(-8 / 2.5))
    end = 2.0 if upto == 1 else 24.0
    q = ease(prog(lt, 0.3, max(dur - 0.8, 1.0)))
    hmax = lerp(0.0, end, q) if upto == 1 else lerp(2.0, 24.0, q)
    c.new_path()
    steps = 200
    for i in range(steps + 1):
        hh = hmax * i / steps
        (c.move_to if i == 0 else c.line_to)(hx(hh), hy(curve(hh)))
    c.set_source_rgba(*GOLD, a); c.set_line_width(8); c.set_line_cap(1); c.stroke()
    c.arc(hx(hmax), hy(curve(hmax)), 12, 0, 2 * math.pi); c.fill()
    if labels:
        for hh, lab in ((0, "WAKE UP"), (16, "BEDTIME"), (24, "WAKE UP")):
            _b(c, lab, hx(hh), ybot + 90, 30, (*WHITE, a))
        _b(c, "TALLEST", x0 - 10, ytop - 30, 30, (*GOLD, a), align="l")
        if upto == 1:
            qq = ease_out(prog(lt, 1.2, 1.8))
            c.rectangle(hx(0), ytop - 20, hx(1.5) - hx(0), ybot - ytop + 40); c.set_source_rgba(*GOLD, 0.12 * a * qq); c.fill()
            _t(c, "FIRST HOUR: BIG DROP", W * 0.55, H * 0.13, 50, (*GOLD, a * qq))
        else:
            _t(c, "NIGHT REFILL", hx(20), ytop - 50, 40, (*LILAC, a * ease_out(prog(lt, 2.4, 3.0))))


# ------------------------------------------------------------------ tl_feet
def _foot(c, x, y, s, a, col=SKIN):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-60, -160); c.line_to(-40, -40); c.curve_to(-30, 10, 60, 20, 150, 10)
    c.curve_to(190, 5, 190, -40, 150, -50); c.curve_to(90, -60, 30, -80, 20, -160); c.close_path()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(0.55, 0.35, 0.28, a); c.set_line_width(4 / s); c.stroke()
    c.restore()


def tl_feet(c, lt, dur, key="year", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    q = ease(prog(lt, 0.8, 2.2))
    _foot(c, W * 0.30, H * 0.62, 1.6, a)
    _foot(c, W * 0.66, H * 0.62, 1.6 * (1 + 0.06 * q), a)
    if labels:
        _sun(c, W * 0.30, H * 0.16, 34, a, lt)
        _moon(c, W * 0.66, H * 0.16, 32, a)
        _b(c, "MORNING", W * 0.30, H * 0.72, 38, (*GOLD, a))
        _b(c, "NIGHT: A LITTLE BIGGER", W * 0.66 + 40, H * 0.72, 38, (*LILAC, a * q))
        for k in range(3):
            _drop(c, W * 0.66 + 80 + 40 * k, H * 0.30 + ((lt * 60 + 50 * k) % 160), 10, BLUE, 0.7 * a * q)


# ------------------------------------------------------------------ tl_space
def _astronaut(c, x, y, s, a, rot=0.0, stretch=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    L = 1 + stretch
    _rrect(c, -55, -90 * L, 110, 180 * L, 40); c.set_source_rgba(*WHITE, a); c.fill_preserve()
    c.set_source_rgba(0.45, 0.50, 0.60, a); c.set_line_width(4); c.stroke()
    c.arc(0, -90 * L - 55, 62, 0, 2 * math.pi); c.set_source_rgba(*WHITE, a); c.fill_preserve(); c.stroke()
    c.arc(0, -90 * L - 55, 42, 0, 2 * math.pi); c.set_source_rgba(0.15, 0.25, 0.45, a); c.fill()
    _glow(c, -12, -90 * L - 68, 18, CYAN, 0.6 * a)
    for sd in (-1, 1):
        c.set_source_rgba(*WHITE, a); c.set_line_width(34); c.set_line_cap(1)
        c.move_to(sd * 40, 90 * L - 20); c.line_to(sd * 50, 90 * L + 110); c.stroke()
        c.move_to(sd * 50, -60 * L); c.line_to(sd * 120, -10 * L); c.stroke()
    c.restore()


def tl_space(c, lt, dur, key="k1000", labels=True, stage=1):
    a = ease_out(prog(lt, 0.0, 0.5))
    rnd = random.Random(2)
    for i in range(120):
        c.arc(rnd.uniform(0, W), rnd.uniform(0, H * 0.84), rnd.uniform(0.8, 2.4), 0, 2 * math.pi)
        c.set_source_rgba(*WHITE, a * rnd.uniform(0.3, 0.9)); c.fill()
    # Earth limb
    g = cairo.RadialGradient(W * 0.5, H * 2.2, H * 1.2, W * 0.5, H * 2.2, H * 1.55)
    g.add_color_stop_rgba(0, 0.10, 0.35, 0.75, a); g.add_color_stop_rgba(0.9, 0.35, 0.70, 1.0, a); g.add_color_stop_rgba(1, 0.35, 0.70, 1.0, 0)
    c.arc(W * 0.5, H * 2.2, H * 1.55, 0, 2 * math.pi); c.set_source(g); c.fill()
    st = 0.0
    if stage == 2: st = 0.06 * ease(prog(lt, 0.4, 2.4))
    if stage == 0: st = 0.03
    if stage == 3: st = 0.06 * (1 - ease(prog(lt, 0.4, 2.0)))
    ax, ay = W * 0.40, H * 0.42 + 14 * math.sin(lt * 1.1)
    _astronaut(c, ax, ay, 1.0, a, rot=0.15 * math.sin(lt * 0.6), stretch=st)
    if labels:
        if stage == 0:
            _t(c, "+9 CM?!", W * 0.72, H * 0.36, 90, (*GOLD, a * ease_out(prog(lt, 0.8, 1.4))))
        elif stage == 1:
            for k in range(3):
                _cross(c, W * 0.70 + 90 * k - 90, H * 0.22, 18, a * ease_out(prog(lt, 0.8 + 0.2 * k, 1.2 + 0.2 * k)))
            _t(c, "NO WEIGHT ON THE SPINE", W * 0.72, H * 0.36, 48, (*CYAN, a))
        elif stage == 2:
            _t(c, "UP TO ~3% TALLER", W * 0.72, H * 0.36, 60, (*GOLD, a * ease_out(prog(lt, 1.0, 1.6))))
            _arrow(c, W * 0.55, H * 0.52, W * 0.55, H * 0.20, GOLD, a * ease_out(prog(lt, 0.8, 1.4)), lw=6, head=20)
        else:
            _t(c, "BACK ON EARTH", W * 0.72, H * 0.30, 52, (*CYAN, a))
            _t(c, "SLIPPED DISCS: ~4x", W * 0.72, H * 0.40, 52, (*RED, a * ease_out(prog(lt, 2.0, 2.6))))


# ------------------------------------------------------------------ tl_kanai
def _seat(c, x, y, s, a, col=GREY):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-120, -260); c.curve_to(-160, -100, -140, 40, -60, 80); c.line_to(160, 80)
    c.curve_to(190, 60, 190, 20, 160, 10); c.line_to(-40, 0); c.curve_to(-80, -80, -70, -200, -40, -260); c.close_path()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*WHITE, a); c.set_line_width(4); c.stroke()
    c.restore()


def tl_kanai(c, lt, dur, key="k1000", labels=True, stage=0):
    a = ease_out(prog(lt, 0.0, 0.5))
    if stage == 1:
        _seat(c, W * 0.40, H * 0.60, 1.5, a)
        _astronaut(c, W * 0.40, H * 0.38, 0.75, a * 0.85, rot=-0.15, stretch=0.10)
        if labels:
            _t(c, "SEAT SHAPED TO", W * 0.74, H * 0.36, 52, (*WHITE, a))
            _t(c, "EACH BODY", W * 0.74, H * 0.43, 52, (*WHITE, a))
            _t(c, "WILL HE FIT?", W * 0.74, H * 0.55, 60, (*GOLD, a * ease_out(prog(lt, 1.4, 2.0))))
        return
    # notebook page
    px, py, pw, ph = W * 0.30, H * 0.12, W * 0.40, H * 0.62
    _rrect(c, px, py, pw, ph, 18); c.set_source_rgba(0.98, 0.96, 0.88, a); c.fill()
    for i in range(1, 9):
        c.set_source_rgba(0.55, 0.70, 0.90, 0.5 * a); c.set_line_width(2)
        c.move_to(px + 30, py + i * ph / 9); c.line_to(px + pw - 30, py + i * ph / 9); c.stroke()
    _t(c, "HEIGHT AFTER 3 WEEKS IN ORBIT", px + pw / 2, py + ph * 0.16, 34, (0.15, 0.18, 0.30, a))
    _t(c, "+9 CM", px + pw / 2, py + ph * 0.48, 130, (*RED, a))
    if stage == 2:
        q = ease(prog(lt, 0.6, 1.4))
        c.set_source_rgba(0.15, 0.18, 0.30, a * q); c.set_line_width(10)
        c.move_to(px + pw * 0.22, py + ph * 0.42); c.line_to(lerp(px + pw * 0.22, px + pw * 0.78, q), py + ph * 0.42); c.stroke()
        _t(c, "+2 CM", px + pw / 2, py + ph * 0.80, 120, (0.10, 0.55, 0.25, a * ease_out(prog(lt, 1.4, 2.0))))
    if labels:
        _b(c, "JAN 2018", px + pw + 150, py + 80, 40, (*WHITE, a))


# ------------------------------------------------------------------ tl_water
def tl_water(c, lt, dur, key="million", labels=True, stage=1):
    a = ease_out(prog(lt, 0.0, 0.5))
    items = [("YOUNG", 0.85, W * (0.5 if stage == 0 else 0.32))]
    if stage >= 1: items.append(("OLDER", 0.62, W * 0.68))
    for k, (nm, lvl, cx) in enumerate(items):
        qa = a if k == 0 else a * ease_out(prog(lt, 0.6, 1.2))
        cy = H * 0.44; R = 190
        c.save(); c.translate(cx, cy); c.scale(1.0, 0.62); c.arc(0, 0, R, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*FIBRE, qa); c.fill()
        r = 120 if k == 0 else 105
        c.save(); c.translate(cx, cy); c.scale(1.0, 0.62); c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*(GEL if k == 0 else (0.72, 0.76, 0.80)), qa); c.fill()
        # water gauge beside it
        gx = cx + 230; gy0, gy1 = H * 0.24, H * 0.64
        _rrect(c, gx - 22, gy0, 44, gy1 - gy0, 20); c.set_source_rgba(*WHITE, 0.25 * qa); c.fill()
        fl = lvl * (gy1 - gy0)
        _rrect(c, gx - 22, gy1 - fl, 44, fl, 20); c.set_source_rgba(*BLUE, qa); c.fill()
        if labels:
            _t(c, nm, cx, H * 0.72, 46, (*WHITE, qa))
            _b(c, "WATER", gx, gy0 - 24, 28, (*BLUE, qa))


# ------------------------------------------------------------------ tl_age
def tl_age(c, lt, dur, key="million", labels=True, why=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1 = W * 0.14, W * 0.74; ytop, ybot = H * 0.18, H * 0.66
    def ax(age): return lerp(x0, x1, (age - 20) / 60.0)
    def ay(loss): return lerp(ytop, ybot, loss / 9.0)
    c.set_source_rgba(*WHITE, 0.6 * a); c.set_line_width(3)
    c.move_to(x0, ytop); c.line_to(x0, ybot); c.line_to(x1, ybot); c.stroke()
    for age in (20, 40, 60, 80):
        _b(c, str(age), ax(age), ybot + 44, 32, (*WHITE, a))
    _b(c, "AGE", (x0 + x1) / 2, ybot + 90, 30, (*WHITE, 0.8 * a))
    for cm in (0, 4, 8):
        _b(c, "-%d CM" % cm if cm else "0", x0 - 20, ay(cm) + 10, 28, (*WHITE, 0.8 * a), align="r")
    q = ease(prog(lt, 0.4, max(dur - 1.0, 1.2)))
    for nm, pts, col in (("MEN", ((20, 0), (40, 0.3), (60, 1.6), (70, 3.0), (80, 5.0)), BLUE),
                         ("WOMEN", ((20, 0), (40, 0.4), (60, 2.4), (70, 5.0), (80, 8.0)), PINK)):
        c.new_path()
        amax = lerp(20, 80, q)
        drawn = [(x, y) for (x, y) in pts if x <= amax]
        for i, (age, loss) in enumerate(drawn):
            (c.move_to if i == 0 else c.line_to)(ax(age), ay(loss))
        nxt = next(((x, y) for (x, y) in pts if x > amax), None)
        if nxt and drawn:
            pa, pl = drawn[-1]; f = (amax - pa) / (nxt[0] - pa); c.line_to(ax(amax), ay(lerp(pl, nxt[1], f)))
        c.set_source_rgba(*col, a); c.set_line_width(8); c.set_line_cap(1); c.set_line_join(1); c.stroke()
        if labels and q > 0.85:
            _t(c, "%s: ~%d CM" % (nm, pts[-1][1]), ax(80) + 30, ay(pts[-1][1]) + 14, 40, (*col, a), align="l")
    if labels:
        _b(c, "HEIGHT LOST SINCE YOUNG ADULTHOOD", (x0 + x1) / 2, ytop - 50, 34, (*WHITE, a))
        if why:
            qq = ease_out(prog(lt, 0.8, 1.4))
            for k, (txt, col) in enumerate((("DRIER DISCS", GEL), ("POSTURE", GOLD), ("BONES", BONE))):
                _t(c, txt, W * 0.30, H * 0.30 + 60 * k, 44, (*col, a * qq), align="l")


# ------------------------------------------------------------------ tl_recap
RECAP = [("23 DISCS: GEL INSIDE FIBRE RINGS", DISC), ("DAY: GRAVITY SQUEEZES WATER OUT (~1 CM)", GOLD),
         ("NIGHT: THEY DRINK IT BACK. SPACE: YOU GROW", LILAC)]


def tl_recap(c, lt, dur, key="payoff", labels=True, upto=3):
    a = ease_out(prog(lt, 0.0, 0.5))
    for i, (txt, col) in enumerate(RECAP[:upto]):
        qi = a if i < upto - 1 else a * ease_out(prog(lt, 0.3, 0.9))
        y = H * 0.22 + i * H * 0.16
        _rrect(c, W * 0.12, y - 50, W * 0.76, 92, 24); c.set_source_rgba(*col, 0.16 * qi); c.fill()
        c.arc(W * 0.12 + 60, y - 4, 26, 0, 2 * math.pi); c.set_source_rgba(*col, qi); c.fill()
        _t(c, str(i + 1), W * 0.12 + 60, y + 12, 36, (0.05, 0.06, 0.12, qi))
        _t(c, txt, W * 0.12 + 120, y + 14, 44, (*WHITE, qi), align="l")


VIZ = {"tl_ruler": tl_ruler, "tl_spine": tl_spine, "tl_disc": tl_disc, "tl_blood": tl_blood, "tl_sponge": tl_sponge,
       "tl_stack": tl_stack, "tl_gauge": tl_gauge, "tl_clock": tl_clock, "tl_feet": tl_feet, "tl_space": tl_space,
       "tl_kanai": tl_kanai, "tl_water": tl_water, "tl_age": tl_age, "tl_recap": tl_recap}
