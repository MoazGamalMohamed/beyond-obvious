# -*- coding: utf-8 -*-
"""Vision visuals drawn in cairo (used by topics/bo_vision.py via viz=..., options in vopt={...}).

  gaze      - a sentence being read: the gaze ring jumps from stop to stop (~3 jumps a second) and leaves a
              trace, the way eye trackers record reading. A counter keeps the score.
  blackout  - what the eyes send vs what you see: sharp frames with smeared frames between them (the jumps);
              the smears switch off, then the sharp frames close up into one seamless strip.
  mirror    - the mirror test: in the mirror your eyes never seem to move; a friend watching sees them move.
  clock     - the stopped-clock illusion: a ticking clock and two time lines, real seconds vs felt seconds
              (the first second after a glance can feel up to half a second longer).
  eyeball   - a cross-section of the eye: light focused on the fovea, the optic nerve leaving the back of the
              eye through a patch with no light sensors (the blind spot).
  blindtest - an on-screen blind-spot test card (close the left eye, stare at the +, move closer).
  fovea     - a real photo seen the way the eye samples it: a small sharp, colourful spot where you look,
              blurred and greyish everywhere else; then the full picture your brain shows you (img=<query>).
  daybar    - one waking day (16 h) and the slices of it hidden by blinks and by eye jumps.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
TEAL = (0.20, 0.82, 0.75)
RED = (1.00, 0.36, 0.30)
PAPER = (0.97, 0.96, 0.92)
DARK = (0.06, 0.07, 0.14)


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()                                   # text leaves a current point; never let a later arc join it


def _rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def _ring(c, x, y, r, col, a, lw=6):
    c.new_path(); c.set_source_rgba(*col, a); c.set_line_width(lw); c.arc(x, y, r, 0, 2 * math.pi); c.stroke()


def _glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    c.new_path(); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


# ------------------------------------------------------------------ gaze: reading in jumps
_READ = ["Your eyes never glide across a page.", "They jump, stop, and jump again,", "about three times every second."]


def gaze(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    x0, y0, lh, size = 250, H * 0.33, 132, 74
    _rrect(c, x0 - 70, y0 - 110, W - 2 * (x0 - 70), 3 * lh + 90, 26)
    c.set_source_rgba(*PAPER, 0.96); c.fill()
    for i, ln in enumerate(_READ):
        sc.text(c, ln, x0, y0 + i * lh, size, sc.BODY, (*DARK, 1.0))
    # fixation points: every ~3rd word, a stop every 0.33 s (real reading rhythm)
    pts = []
    for i, ln in enumerate(_READ):
        n = 4 if i < 2 else 3
        for k in range(n):
            pts.append((x0 + 60 + (k + 0.35) * (W - 2 * x0 - 120) / n, y0 + i * lh - 24))
    step = 0.33
    t = max(0.0, lt - 0.6)
    idx = min(len(pts) - 1, int(t / step))
    frac = (t - idx * step) / step
    # trace of earlier stops
    c.set_line_width(4)
    for j in range(1, idx + 1):
        (ax, ay), (bx, by) = pts[j - 1], pts[j]
        c.set_source_rgba(*acc, 0.55); c.move_to(ax, ay); c.line_to(bx, by); c.stroke()
    for j in range(idx):
        c.set_source_rgba(*acc, 0.35); c.arc(pts[j][0], pts[j][1], 16, 0, 2 * math.pi); c.fill()
    # the gaze ring: sits still, then snaps to the next stop in the last ~12% of the interval
    x, y = pts[idx]
    if idx + 1 < len(pts) and frac > 0.88:
        q = ease((frac - 0.88) / 0.12); x = lerp(pts[idx][0], pts[idx + 1][0], q); y = lerp(pts[idx][1], pts[idx + 1][1], q)
    _glow(c, x, y, 70, acc, 0.35)
    _ring(c, x, y, 34, acc, 1.0, 7)
    if labels:
        a = ease_out(prog(lt, 0.8, 1.4))
        jumps = min(idx, len(pts) - 1)
        _t(c, "JUMPS: %d" % jumps, W - x0 + 40, y0 + 3 * lh + 70, 54, (*acc, a), align="r")
        _t(c, "≈ 3 EVERY SECOND", x0 - 40, y0 + 3 * lh + 70, 54, (*sc.INK, a), align="l")


# ------------------------------------------------------------------ blackout: the edited film
def _mini_scene(c, x, y, w, h, shift, smear=0.0):
    c.save(); c.rectangle(x, y, w, h); c.clip()
    reps = 7 if smear > 0 else 1
    for r in range(reps):
        dx = (r - reps // 2) * smear * w * 0.12
        a = 1.0 if reps == 1 else 0.24
        c.push_group()
        g = cairo.LinearGradient(0, y, 0, y + h)
        g.add_color_stop_rgb(0, 0.42, 0.70, 0.98); g.add_color_stop_rgb(1, 0.82, 0.92, 1.0)
        c.set_source(g); c.rectangle(x, y, w, h); c.fill()
        ox = x - shift * w + dx
        c.set_source_rgb(1.0, 0.84, 0.30); c.arc(ox + w * 1.2, y + h * 0.30, h * 0.14, 0, 2 * math.pi); c.fill()
        for (px, ph, col) in ((0.2, 0.42, (0.26, 0.62, 0.36)), (0.9, 0.55, (0.20, 0.52, 0.30)), (1.7, 0.40, (0.30, 0.66, 0.40))):
            c.move_to(ox + (px - 0.6) * w, y + h); c.curve_to(ox + (px - 0.2) * w, y + h * (1 - ph), ox + (px + 0.2) * w, y + h * (1 - ph), ox + (px + 0.6) * w, y + h)
            c.close_path(); c.set_source_rgb(*col); c.fill()
        c.set_source_rgb(0.45, 0.30, 0.18); c.rectangle(ox + w * 0.62, y + h * 0.48, w * 0.03, h * 0.3); c.fill()
        c.set_source_rgb(0.16, 0.48, 0.26); c.arc(ox + w * 0.635, y + h * 0.44, h * 0.13, 0, 2 * math.pi); c.fill()
        c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(4); c.rectangle(x, y, w, h); c.stroke()


def blackout(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    fw, fh, gap = 190, 130, 20
    seq = ["F", "S", "F", "S", "F", "S", "F"]
    shifts = [0.0, 0.22, 0.45, 0.68]
    n = len(seq); total = n * fw + (n - 1) * gap
    xa = (W - total) / 2 + 110
    ya, yb = H * 0.24, H * 0.55
    off = ease(prog(lt, 1.2, 2.0))                       # smears switch off
    k = 0
    for i, s in enumerate(seq):
        x = xa + i * (fw + gap)
        a = ease_out(prog(lt, 0.1 + 0.08 * i, 0.5 + 0.08 * i))
        if a <= 0: continue
        c.push_group()
        if s == "F":
            _mini_scene(c, x, ya, fw, fh, shifts[k]); k += 1
        else:
            _mini_scene(c, x, ya, fw, fh, shifts[k - 1] + 0.11, smear=1.0)
            if off > 0:
                c.set_source_rgba(0, 0, 0, 0.96 * off); c.rectangle(x, ya, fw, fh); c.fill()
                if off > 0.6 and labels:
                    _t(c, "OFF", x + fw / 2, ya + fh / 2 + 16, 44, (*RED, off))
        c.pop_group_to_source(); c.paint_with_alpha(a)
    # bottom strip: the sharp frames close up into one seamless film
    b = ease(prog(lt, 2.4, 3.4))
    if b > 0:
        tot_b = 4 * fw
        for j in range(4):
            x_start = xa + 2 * j * (fw + gap)
            x_end = (W - tot_b) / 2 + 110 + j * fw
            _mini_scene(c, lerp(x_start, x_end, b), yb, fw, fh, shifts[j])
    if labels:
        la = ease_out(prog(lt, 0.3, 0.9))
        _t(c, "WHAT YOUR", xa - 40, ya + 62, 40, (*sc.INK, la), align="r")
        _t(c, "EYES SEND", xa - 40, ya + 108, 40, (*sc.INK, la), align="r")
        lb = ease_out(prog(lt, 2.6, 3.2))
        xb = (W - 4 * fw) / 2 + 110
        _t(c, "WHAT YOU", xb - 40, yb + 62, 40, (*acc, lb), align="r")
        _t(c, "SEE", xb - 40, yb + 108, 40, (*acc, lb), align="r")
        lc = ease_out(prog(lt, 1.6, 2.2))
        _t(c, "THE JUMPS ARE SMEARED, SO THE BRAIN SWITCHES THEM OFF", W / 2, ya - 34, 34, (*sc.SUB, lc))


# ------------------------------------------------------------------ eyes (shared by mirror)
def _eye(c, x, y, w, look, blur=0.0):
    """One eye: almond outline, white, iris + pupil shifted by look (-1..1)."""
    h = w * 0.46
    c.save()
    c.move_to(x - w / 2, y); c.curve_to(x - w / 4, y - h, x + w / 4, y - h, x + w / 2, y)
    c.curve_to(x + w / 4, y + h, x - w / 4, y + h, x - w / 2, y); c.close_path()
    c.set_source_rgb(0.98, 0.97, 0.95); c.fill_preserve(); c.save(); c.clip()
    reps = 5 if blur > 0 else 1
    for r in range(reps):
        ix = x + look * w * 0.26 + (r - reps // 2) * blur * w * 0.07
        a = 1.0 if reps == 1 else 0.3
        c.set_source_rgba(0.22, 0.52, 0.46, a); c.arc(ix, y, h * 0.62, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(0.06, 0.06, 0.08, a); c.arc(ix, y, h * 0.30, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(1, 1, 1, 0.9 * a); c.arc(ix + h * 0.18, y - h * 0.2, h * 0.11, 0, 2 * math.pi); c.fill()
    c.restore()
    c.set_source_rgb(0.20, 0.13, 0.10); c.set_line_width(7); c.stroke()
    c.restore()


def mirror(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    pw, ph = 700, 470
    cx = (W / 2 - 390, W / 2 + 390); cy = H * 0.40
    period = 1.3
    t = max(0.0, lt - 0.8); n = int(t / period); f = (t - n * period) / period
    side = 1 if n % 2 == 0 else -1
    prev = -side
    for i, x in enumerate(cx):
        a = ease_out(prog(lt, 0.1 + 0.2 * i, 0.6 + 0.2 * i))
        if a <= 0: continue
        c.push_group()
        if i == 0:                                        # the mirror: gold frame, silvery glass
            _rrect(c, x - pw / 2 - 22, cy - ph / 2 - 22, pw + 44, ph + 44, 40); c.set_source_rgb(0.78, 0.60, 0.26); c.fill()
            g = cairo.LinearGradient(x - pw / 2, cy - ph / 2, x + pw / 2, cy + ph / 2)
            g.add_color_stop_rgb(0, 0.74, 0.84, 0.92); g.add_color_stop_rgb(0.5, 0.88, 0.93, 0.97); g.add_color_stop_rgb(1, 0.66, 0.77, 0.86)
            _rrect(c, x - pw / 2, cy - ph / 2, pw, ph, 28); c.set_source(g); c.fill()
            look = side if lt > 0.8 else 0.0                # snaps: no frame ever shows the move
            blur = 0.0
        else:                                             # a friend's view: the move is visible
            _rrect(c, x - pw / 2, cy - ph / 2, pw, ph, 28); c.set_source_rgb(0.90, 0.88, 0.84); c.fill()
            q = ease(clamp(f / 0.10)) if lt > 0.8 else 1.0
            look = lerp(prev, side, q) if lt > 0.8 else 0.0
            blur = 1.0 if 0 < f < 0.10 and lt > 0.8 else 0.0
        c.set_source_rgb(0.93, 0.78, 0.62); c.arc(x, cy + 15, 200, 0, 2 * math.pi); c.fill()     # face
        _eye(c, x - 95, cy - 10, 150, look, blur); _eye(c, x + 95, cy - 10, 150, look, blur)
        c.set_source_rgb(0.20, 0.13, 0.10); c.set_line_width(9)
        for ex in (-95, 95):
            c.move_to(x + ex - 70, cy - 85); c.curve_to(x + ex - 30, cy - 105, x + ex + 30, cy - 105, x + ex + 70, cy - 88); c.stroke()
        c.pop_group_to_source(); c.paint_with_alpha(a)
    if labels:
        la = ease_out(prog(lt, 0.3, 0.8))
        _t(c, "YOU, IN THE MIRROR", cx[0], cy - ph / 2 - 50, 46, (*sc.INK, la))
        _t(c, "A FRIEND WATCHING", cx[1], cy - ph / 2 - 50, 46, (*sc.INK, la))
        lb = ease_out(prog(lt, 2.4, 3.0))
        _t(c, "NO MOVEMENT, EVER", cx[0], cy + ph / 2 + 70, 44, (*acc, lb))
        _t(c, "THE EYES CLEARLY MOVE", cx[1], cy + ph / 2 + 70, 44, (*TEAL, lb))


# ------------------------------------------------------------------ clock: the stopped-clock illusion
def clock(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    cx, cy, R = W * 0.29, H * 0.42, 250
    c.set_source_rgb(*PAPER); c.arc(cx, cy, R, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(0.16, 0.16, 0.20); c.set_line_width(14); c.arc(cx, cy, R, 0, 2 * math.pi); c.stroke()
    for i in range(60):
        ang = i * math.pi / 30; big = i % 5 == 0
        r0 = R - (38 if big else 20)
        c.set_line_width(8 if big else 3)
        c.move_to(cx + r0 * math.sin(ang), cy - r0 * math.cos(ang)); c.line_to(cx + (R - 12) * math.sin(ang), cy - (R - 12) * math.cos(ang)); c.stroke()
    def hand(ang, ln, wd, col):
        c.set_source_rgb(*col); c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(cx - 0.15 * ln * math.sin(ang), cy + 0.15 * ln * math.cos(ang)); c.line_to(cx + ln * math.sin(ang), cy - ln * math.cos(ang)); c.stroke()
    hand(math.radians(10 * 30 + 9), R * 0.52, 16, (0.16, 0.16, 0.20))
    hand(math.radians(9 * 6), R * 0.78, 11, (0.16, 0.16, 0.20))
    s = int(lt); sub = lt - s
    over = 1 + 0.25 * math.sin(math.pi * clamp(sub / 0.12)) if sub < 0.12 else 1.0
    sa = math.radians((s + min(1.0, sub / 0.08) - 1) * 6 if sub < 0.08 else s * 6)
    hand(sa, R * 0.86 * over / max(over, 1.0), 5, (0.90, 0.16, 0.14))
    c.set_source_rgb(0.90, 0.16, 0.14); c.arc(cx, cy, 14, 0, 2 * math.pi); c.fill()
    # the glance: a gaze ring jumps onto the clock at 0.6 s
    g = ease(prog(lt, 0.55, 0.65))
    gx, gy = lerp(cx + 560, cx, g), lerp(cy - 120, cy, g)
    if lt < 1.4:
        _ring(c, gx, gy, 40, acc, 1.0 - 0.6 * prog(lt, 0.8, 1.4), 7)
    if not labels:
        return
    # two time lines: real seconds vs felt seconds
    x0, x1 = W * 0.52, W * 0.93
    unit = (x1 - x0) / 3.6
    for row, (lab, y, felt) in enumerate((("REAL", H * 0.30, False), ("WHAT YOU FEEL", H * 0.52, True))):
        a = ease_out(prog(lt, 1.0 + 0.5 * row, 1.6 + 0.5 * row))
        if a <= 0: continue
        _t(c, lab, x0, y - 40, 40, (*(acc if felt else sc.INK), a), align="l")
        lens = [1.5, 1, 1] if felt else [1, 1, 1]
        x = x0
        for k, ln in enumerate(lens):
            w = unit * ln
            col = acc if felt and k == 0 else (0.80, 0.84, 0.92)
            _rrect(c, x + 4, y, w - 8, 50, 10); c.set_source_rgba(*col, 0.9 * a); c.fill()
            if felt and k == 0:
                c.save(); _rrect(c, x + 4 + unit, y, unit * 0.5 - 8, 50, 10); c.clip()
                c.set_source_rgba(0.06, 0.07, 0.14, 0.35 * a); c.set_line_width(5)
                for hx in range(-60, int(unit), 18):
                    c.move_to(x + unit + hx, y + 60); c.line_to(x + unit + hx + 60, y - 10); c.stroke()
                c.restore()
            _t(c, "1 s", x + w / 2, y + 36, 30, (0.06, 0.07, 0.14, a))
            x += w
    b = ease_out(prog(lt, 2.4, 3.0))
    if b > 0:
        _t(c, "FIRST SECOND: UP TO ½ s LONGER", (x0 + x1) / 2, H * 0.52 + 130, 38, (*acc, b))


# ------------------------------------------------------------------ eyeball: fovea and blind spot
def eyeball(c, lt, dur, key="k1000", labels=True, focus="both"):
    acc = sc.pal(key)[1]
    cx, cy, R = W * 0.45, H * 0.42, 300
    ra = ease(prog(lt, 0.4, 1.4))
    ox, oy = W * 0.06, H * 0.42
    star = (1.0, 0.86, 0.35)
    fx, fy = cx + R - 4, cy                                   # fovea at the back centre
    lx = cx - R * 0.62                                         # lens
    # eyeball
    c.set_source_rgb(0.96, 0.95, 0.93); c.arc(cx, cy, R, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(0.74, 0.88, 0.98, 0.92); c.arc(cx - R * 0.86, cy, R * 0.36, math.pi * 0.55, math.pi * 1.45); c.fill()   # cornea
    # retina along the back wall
    c.set_source_rgb(0.86, 0.32, 0.26); c.set_line_width(18)
    c.arc(cx, cy, R - 12, -math.pi * 0.42, math.pi * 0.42); c.stroke()
    # optic nerve: leaves the back below the fovea (side view)
    na = math.radians(16)
    nx, ny = cx + (R - 6) * math.cos(na), cy + (R - 6) * math.sin(na)
    c.set_source_rgb(0.95, 0.85, 0.55)
    c.move_to(nx - 10, ny - 34); c.curve_to(nx + 120, ny - 40, nx + 230, ny + 10, nx + 330, ny + 70)
    c.line_to(nx + 300, ny + 140); c.curve_to(nx + 200, ny + 80, nx + 110, ny + 40, nx - 10, ny + 36); c.close_path(); c.fill()
    c.set_source_rgb(0.96, 0.95, 0.93); c.arc(nx - 2, ny, 34, 0, 2 * math.pi); c.fill()   # the disc: no retina here
    # lens
    c.save(); c.translate(lx, cy); c.scale(0.42, 1.0)
    c.set_source_rgba(0.55, 0.78, 0.92, 0.9); c.arc(0, 0, 120, 0, 2 * math.pi); c.fill(); c.restore()
    c.set_source_rgba(0.10, 0.12, 0.20, 0.9); c.set_line_width(8); c.arc(cx, cy, R, 0, 2 * math.pi); c.stroke()
    # light from a far object (left), bent by the lens onto the fovea
    c.set_source_rgb(*star); c.arc(ox, oy, 22, 0, 2 * math.pi); c.fill()
    for dy in (-110, -55, 0, 55, 110):
        c.set_source_rgba(*star, 0.75); c.set_line_width(4)
        c.move_to(ox, oy); c.line_to(lerp(ox, lx, min(1, ra * 2)), lerp(oy, cy + dy, min(1, ra * 2))); c.stroke()
        if ra > 0.5:
            q = (ra - 0.5) * 2
            c.move_to(lx, cy + dy); c.line_to(lerp(lx, fx, q), lerp(cy + dy, fy, q)); c.stroke()
    pulse = 0.5 + 0.5 * math.sin(lt * 5)
    if not labels:
        return
    a = ease_out(prog(lt, 1.4, 2.0))
    if a > 0 and focus in ("both", "fovea"):
        _glow(c, fx, fy - 4, 46, acc, 0.6 * a)
        c.set_source_rgba(*acc, a); c.set_line_width(4)
        c.move_to(fx + 8, fy - 20); c.line_to(fx + 120, cy - R * 0.70); c.line_to(fx + 300, cy - R * 0.70); c.stroke()
        _t(c, "FOVEA", fx + 130, cy - R * 0.70 - 18, 46, (*acc, a), align="l")
        _t(c, "SHARP, FULL COLOUR", fx + 130, cy - R * 0.70 + 36, 30, (*sc.INK, a), align="l")
    b = ease_out(prog(lt, 2.2, 2.8))
    if b > 0 and focus in ("both", "blind"):
        _ring(c, nx - 2, ny, 44 + 6 * pulse, RED, b, 7)
        c.set_source_rgba(*RED, b); c.set_line_width(4)
        c.move_to(nx - 2, ny + 46); c.line_to(nx + 30, ny + 200); c.line_to(nx + 90, ny + 200); c.stroke()
        _t(c, "BLIND SPOT", nx + 100, ny + 216, 46, (*RED, b), align="l")
        _t(c, "NO LIGHT SENSORS WHERE THE NERVE LEAVES", nx + 100, ny + 262, 28, (*sc.INK, b), align="l")


# ------------------------------------------------------------------ blindtest: try it on the screen
def blindtest(c, lt, dur, key="k1000", labels=True):
    cw, ch = W * 0.80, H * 0.50
    x, y = (W - cw) / 2, H * 0.10
    a = ease_out(prog(lt, 0.0, 0.5))
    _rrect(c, x, y, cw, ch, 30); c.set_source_rgba(1, 1, 1, a); c.fill()
    px, py = x + cw * 0.22, y + ch / 2
    c.set_source_rgba(0.05, 0.05, 0.08, a); c.set_line_width(14)
    c.move_to(px - 44, py); c.line_to(px + 44, py); c.move_to(px, py - 44); c.line_to(px, py + 44); c.stroke()
    c.arc(x + cw * 0.78, py, 46, 0, 2 * math.pi); c.fill()
    steps = ["CLOSE YOUR LEFT EYE", "STARE AT THE +", "SLOWLY MOVE CLOSER OR FARTHER"]
    for i, s in enumerate(steps):
        b = ease_out(prog(lt, 0.8 + 1.4 * i, 1.4 + 1.4 * i))
        if b > 0:
            _t(c, "%d.  %s" % (i + 1, s), W / 2, y + ch + 80 + 66 * i, 50, (*(GOLD if i == 2 else sc.INK), b))


# ------------------------------------------------------------------ fovea: a photo as the eye samples it
_SOFT = {}


def _soft(img):
    """Blurred, mostly grey copy of a cached photo (the eye's view away from where you look)."""
    if img in _SOFT:
        return _SOFT[img][0]
    import lf_media as med
    from PIL import Image, ImageFilter, ImageEnhance
    im = Image.open(med.path_for(img)).convert("RGB")
    iw, ih = im.size; s = max(W / iw, H / ih)
    im = im.resize((int(iw * s + 0.5), int(ih * s + 0.5)), Image.LANCZOS)
    l, t = (im.size[0] - W) // 2, (im.size[1] - H) // 2
    im = im.crop((l, t, l + W, t + H))
    im = ImageEnhance.Color(im.filter(ImageFilter.GaussianBlur(16))).enhance(0.15)
    r, g, b = im.split(); bgra = Image.merge("RGBA", (b, g, r, Image.new("L", im.size, 255)))
    buf = bytearray(bgra.tobytes())
    surf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W, H, cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, W))
    _SOFT[img] = (surf, buf)
    return surf


def fovea(c, lt, dur, key="million", labels=True, img=None, pts=None):
    import lf_media as med
    if not img or not med.has(img):
        return
    sharp, soft = med._surface(img), _soft(img)
    c.set_source_surface(soft, 0, 0); c.paint()
    pts = pts or [(0.30, 0.38), (0.62, 0.30), (0.72, 0.62), (0.40, 0.66), (0.52, 0.45)]
    reveal = ease(prog(lt, dur * 0.70, dur * 0.70 + 1.0))
    step = max(0.9, (dur * 0.70 - 0.4) / len(pts))
    t = max(0.0, lt - 0.4); i = min(len(pts) - 1, int(t / step)); f = (t - i * step) / step
    x, y = pts[i][0] * W, pts[i][1] * H
    if i + 1 < len(pts) and f > 0.9:
        q = ease((f - 0.9) / 0.1); x = lerp(x, pts[i + 1][0] * W, q); y = lerp(y, pts[i + 1][1] * H, q)
    R = 150
    g = cairo.RadialGradient(x, y, R * 0.55, x, y, R)
    g.add_color_stop_rgba(0, 0, 0, 0, 1); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source_surface(sharp, 0, 0); c.mask(g)
    if reveal > 0:
        c.set_source_surface(sharp, 0, 0); c.paint_with_alpha(reveal)
    if labels and reveal < 1:
        a = ease_out(prog(lt, 0.8, 1.3)) * (1 - reveal)
        _ring(c, x, y, R + 6, GOLD, 0.8 * a, 5)
        _t(c, "WHERE YOU LOOK", x, y - R - 26, 36, (*GOLD, a))
    if labels and reveal > 0:
        _t(c, "WHAT YOUR BRAIN SHOWS YOU", W / 2, H * 0.12, 56, (*sc.INK, reveal))


# ------------------------------------------------------------------ daybar: a waking day, edited
def daybar(c, lt, dur, key="payoff", labels=True):
    acc = sc.pal(key)[1]
    x0, x1, y, h = 200, W - 200, H * 0.36, 110
    a = ease_out(prog(lt, 0.0, 0.6))
    _rrect(c, x0, y, x1 - x0, h, 22); c.set_source_rgba(0.80, 0.86, 0.95, 0.9 * a); c.fill()
    for hr in range(0, 17, 2):
        xx = x0 + (x1 - x0) * hr / 16
        if hr < 14: _t(c, "%d h" % hr, xx, y + h + 46, 28, (*sc.SUB, a))
    _t(c, "ONE WAKING DAY: 16 HOURS", x0, y - 30, 44, (*sc.INK, a), align="l")
    span = x1 - x0
    segs = [(25 / 960, TEAL, "BLINKS: 20 TO 30 MIN", 1.0), (60 / 960, acc, "EYE JUMPS: AN HOUR OR MORE", 1.8)]
    xr = x1
    for frac, col, lab, t0 in segs:
        q = ease(prog(lt, t0, t0 + 0.7))
        if q <= 0: continue
        w = span * frac * q
        c.save(); _rrect(c, x0, y, x1 - x0, h, 22); c.clip()
        c.set_source_rgb(*col); c.rectangle(xr - w, y, w, h); c.fill(); c.restore()
        if labels:
            if col == TEAL:                                  # blinks: above the bar, at its right end
                _t(c, lab, x1, y - 30, 40, (*col, q), align="r")
            else:                                            # eye jumps: below, with a leader
                c.set_source_rgba(*col, q); c.set_line_width(4)
                c.move_to(xr - w / 2, y + h); c.line_to(xr - w / 2, y + h + 92); c.stroke()
                _t(c, lab, xr - w / 2 - 16, y + h + 124, 40, (*col, q), align="r")
        xr -= span * frac
    b = ease_out(prog(lt, 2.8, 3.4))
    if labels and b > 0:
        _t(c, "WELL OVER AN HOUR A DAY, EDITED OUT", W / 2, H * 0.17, 60, (*acc, b))


VIZ = {"gaze": gaze, "blackout": blackout, "mirror": mirror, "clock": clock, "eyeball": eyeball,
       "blindtest": blindtest, "fovea": fovea, "daybar": daybar}
