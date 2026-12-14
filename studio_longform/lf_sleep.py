# -*- coding: utf-8 -*-
"""Sleep paralysis visuals drawn in cairo (used by topics/bo_sleep.py via viz=..., options in vopt={...}).

  bedroom     - a dark bedroom from the side: a sleeper on their back, eyes open, can't move. vopt shadow=True adds
                a vague dark figure in the doorway (the "intruder"); weight=True adds a pressing shape on the chest.
  hypnogram   - one night of sleep: about five 90-minute cycles, REM blocks (red) growing longer towards morning.
                vopt mark="rem" highlights the REM blocks, mark="last" the long last one.
  atonia      - the REM off-switch: brainstem (pons and medulla) sends a "stop" signal down the spinal cord to the
                muscles; eye muscles and the diaphragm stay on. vopt stage=1 switch only, 2 adds the exceptions.
  overlap     - two circles, "AWAKE MIND" and "REM BODY": sleep paralysis is the overlap.
  catdream    - Michel Jouvet's 1965 cats: with the switch damaged, a sleeping cat stalks and pounces in its dream.
  prevalence  - 100 people, about 8 have had it at least once (Sharpless & Barber 2011: 7.6 %); students 28 %.
                vopt group="students" switches to the student grid.
  threekinds  - the three kinds of experience (Cheyne and colleagues): intruder, chest pressure, floating.
                vopt upto=N.
  sleepnames  - names around the world: the Mare (Old English, the "mare" in nightmare), the Old Hag
                (Newfoundland), kanashibari (Japan, "bound in metal"), the Pisadeira (Brazil, "she who steps"),
                al-Jathoom (Arabic, "the one who sits"). vopt upto=N.
  triggers    - what makes it more likely: too little sleep, irregular hours and jet lag, sleeping on your back,
                stress. vopt upto=N.
  sptimer     - how long it lasts: usually seconds, rarely more than a couple of minutes.
  breakfree   - what to do: remember it's harmless and ends, move one small thing (a toe, a finger), slow breathing,
                eyes. vopt upto=N.
  slrecap     - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
PINK = (1.00, 0.52, 0.66)
CYAN = (0.45, 0.85, 1.00)
RED = (1.00, 0.38, 0.32)
GREEN = (0.45, 0.86, 0.50)
GREY = (0.60, 0.64, 0.72)
NIGHT = (0.06, 0.07, 0.14)
SKIN = (0.93, 0.80, 0.68)


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()


def _rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def _sleeper(c, x, y, s, a, eyes_open=True, lt=0.0):
    """A person lying on their back in bed, head on the left. (x, y) = head centre."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    # pillow
    _rrect(c, -95, -10, 150, 70, 30); c.set_source_rgba(0.82, 0.85, 0.95, 0.9 * a); c.fill()
    # body under the blanket
    c.new_path(); c.move_to(40, 50); c.curve_to(120, -20, 520, -25, 640, 30); c.line_to(640, 60); c.line_to(40, 60); c.close_path()
    c.set_source_rgba(0.30, 0.38, 0.70, a); c.fill()
    for k in range(4):                                  # blanket folds
        c.move_to(150 + 110 * k, 10); c.curve_to(170 + 110 * k, 30, 160 + 110 * k, 45, 175 + 110 * k, 58)
        c.set_source_rgba(0.20, 0.26, 0.52, a); c.set_line_width(4); c.stroke()
    # head (profile, face up)
    c.arc(0, 0, 48, 0, 2 * math.pi); c.set_source_rgba(*SKIN, a); c.fill()
    c.arc(-8, -6, 50, math.pi * 0.95, math.pi * 1.75); c.set_source_rgba(0.25, 0.16, 0.12, a); c.set_line_width(22); c.stroke()
    # nose
    c.move_to(18, -44); c.line_to(30, -62); c.line_to(34, -46); c.set_source_rgba(*SKIN, a); c.fill()
    # eye
    if eyes_open:
        c.save(); c.translate(8, -30); c.scale(1.0, 0.75); c.arc(0, 0, 12, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(1, 1, 1, a); c.fill()
        dx = 3 * math.sin(lt * 2.3)                     # the eyes are the one thing that still moves
        c.arc(8 + dx, -31, 6, 0, 2 * math.pi); c.set_source_rgba(0.08, 0.08, 0.12, a); c.fill()
    else:
        c.move_to(-2, -30); c.curve_to(4, -24, 12, -24, 18, -30); c.set_source_rgba(0.2, 0.15, 0.12, a); c.set_line_width(3); c.stroke()
    c.restore()


def _room(c, a, key):
    """Dark bedroom: wall, window with moonlight, floor, bed frame, door on the right."""
    c.set_source_rgba(*NIGHT, a); c.rectangle(0, 0, W, H); c.fill()
    # window + moonlight wedge
    wx, wy = W * 0.18, H * 0.16
    _rrect(c, wx, wy, 260, 300, 10); c.set_source_rgba(0.16, 0.22, 0.40, a); c.fill()
    c.arc(wx + 180, wy + 90, 34, 0, 2 * math.pi); c.set_source_rgba(0.95, 0.95, 0.85, 0.9 * a); c.fill()
    c.set_source_rgba(0.05, 0.06, 0.12, a); c.set_line_width(10)
    c.move_to(wx + 130, wy); c.line_to(wx + 130, wy + 300); c.move_to(wx, wy + 150); c.line_to(wx + 260, wy + 150); c.stroke()
    g = cairo.LinearGradient(wx, wy, wx + 500, H * 0.80)
    g.add_color_stop_rgba(0, 0.75, 0.82, 1.0, 0.10 * a); g.add_color_stop_rgba(1, 0.75, 0.82, 1.0, 0.0)
    c.move_to(wx, wy + 300); c.line_to(wx + 260, wy + 300); c.line_to(wx + 900, H * 0.80); c.line_to(wx + 300, H * 0.80); c.close_path()
    c.set_source(g); c.fill()
    # floor
    c.rectangle(0, H * 0.80, W, H * 0.20); c.set_source_rgba(0.04, 0.05, 0.09, a); c.fill()
    # door (right), slightly open: dark gap
    dx = W * 0.80
    c.rectangle(dx, H * 0.22, 200, H * 0.58); c.set_source_rgba(0.10, 0.11, 0.20, a); c.fill()
    c.rectangle(dx, H * 0.22, 60, H * 0.58); c.set_source_rgba(0.01, 0.01, 0.03, a); c.fill()
    # bed frame
    _rrect(c, W * 0.28, H * 0.58, 820, 40, 12); c.set_source_rgba(0.30, 0.20, 0.14, a); c.fill()
    c.rectangle(W * 0.28, H * 0.58, 26, H * 0.22); c.rectangle(W * 0.28 + 794, H * 0.62, 26, H * 0.18); c.fill()
    _rrect(c, W * 0.28 - 20, H * 0.40, 40, H * 0.40, 10); c.fill()


def _shadow_figure(c, x, y, h, a, lt):
    """A vague dark standing shape (no face, no features): what people describe as the 'intruder'."""
    if a <= 0: return
    sway = 4 * math.sin(lt * 1.3)
    g = cairo.RadialGradient(x + sway, y - h * 0.55, 10, x + sway, y - h * 0.55, h * 0.7)
    g.add_color_stop_rgba(0, 0.0, 0.0, 0.0, 0.95 * a); g.add_color_stop_rgba(0.6, 0.0, 0.0, 0.02, 0.7 * a)
    g.add_color_stop_rgba(1, 0.0, 0.0, 0.02, 0.0)
    c.new_path()
    c.arc(x + sway, y - h * 0.86, h * 0.10, 0, 2 * math.pi)
    c.move_to(x - h * 0.16, y); c.curve_to(x - h * 0.20, y - h * 0.5, x - h * 0.12, y - h * 0.74, x + sway, y - h * 0.76)
    c.curve_to(x + h * 0.12, y - h * 0.74, x + h * 0.20, y - h * 0.5, x + h * 0.16, y); c.close_path()
    c.set_source(g); c.fill()


# ------------------------------------------------------------------ bedroom
def bedroom(c, lt, dur, key="cold", labels=True, shadow=False, weight=False, clock=True):
    a = ease_out(prog(lt, 0.0, 0.6))
    _room(c, a, key)
    _sleeper(c, W * 0.33, H * 0.53, 1.0, a, eyes_open=True, lt=lt)
    if clock:                                           # bedside clock: 3:07 AM
        cx, cy = W * 0.21, H * 0.58
        c.rectangle(cx - 90, cy + 30, 180, H * 0.80 - cy - 30); c.set_source_rgba(0.24, 0.16, 0.11, a); c.fill()
        _rrect(c, cx - 70, cy - 30, 140, 60, 10); c.set_source_rgba(0.08, 0.08, 0.10, a); c.fill()
        _t(c, "3:07", cx, cy + 18, 44, (1.0, 0.30, 0.25, a * (0.75 + 0.25 * math.sin(lt * 3))))
    if shadow:
        q = ease(prog(lt, 0.8, 2.6))
        _shadow_figure(c, W * 0.84, H * 0.80, 560, 0.95 * q, lt)
    if weight:
        q = ease(prog(lt, 0.6, 1.8))
        cx, cy = W * 0.33 + 220, H * 0.53 - 20
        g = cairo.RadialGradient(cx, cy, 10, cx, cy, 190)
        g.add_color_stop_rgba(0, 0, 0, 0, 0.85 * q); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.arc(cx, cy, 190, 0, 2 * math.pi); c.set_source(g); c.fill()
        for k in range(3):                              # pressure arrows
            x = cx - 70 + 70 * k; y0 = cy - 170 - 10 * math.sin(lt * 3 + k)
            c.move_to(x, y0); c.line_to(x, y0 + 80); c.set_source_rgba(*RED, 0.8 * q); c.set_line_width(7); c.stroke()
            c.move_to(x - 16, y0 + 66); c.line_to(x, y0 + 92); c.line_to(x + 16, y0 + 66); c.stroke()
    if labels and lt > 1.2:
        q = ease_out(prog(lt, 1.2, 1.8))
        _t(c, "AWAKE.  EYES OPEN.  CAN'T MOVE.", W / 2, 110, 46, (*sc.INK, q))


# ------------------------------------------------------------------ hypnogram
# one typical night, (stage, minutes): 0 wake, 1 REM, 2 N1, 3 N2, 4 N3 (deep)
NIGHT_SEQ = [(0, 10), (2, 8), (3, 20), (4, 40), (3, 12), (1, 10),
             (2, 5), (3, 25), (4, 30), (3, 15), (1, 20),
             (2, 5), (3, 35), (4, 15), (3, 15), (1, 25),
             (2, 5), (3, 45), (3, 10), (1, 35),
             (2, 5), (3, 30), (1, 50), (0, 10)]
YLEV = {0: 0, 1: 1, 2: 2, 3: 3, 4: 4}
YLAB = ["AWAKE", "REM (DREAMS)", "LIGHT", "MEDIUM", "DEEP"]


def hypnogram(c, lt, dur, key="hour", labels=True, mark=None):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, y0, dy = W * 0.20, W * 0.90, H * 0.24, 95
    total = sum(m for _, m in NIGHT_SEQ)
    if labels:
        _t(c, "ONE NIGHT OF SLEEP", W / 2, 120, 46, (*sc.INK, a))
        for i, lab in enumerate(YLAB):
            col = RED if i == 1 else sc.SUB
            _t(c, lab, x0 - 30, y0 + dy * i + 10, 26, (*col, a), align="r")
        for hr in range(0, 9):
            x = x0 + (x1 - x0) * hr * 60 / total
            if x > x1 + 1: break
            _t(c, "%dh" % hr, x, y0 + dy * 4 + 70, 24, (*sc.SUB, a))
    c.set_source_rgba(*GREY, 0.25 * a); c.set_line_width(2)
    for i in range(5):
        c.move_to(x0, y0 + dy * i); c.line_to(x1, y0 + dy * i); c.stroke()
    q = ease(prog(lt, 0.3, 3.5))
    t_end = total * q
    t = 0.0; px, py = None, None
    nrem = 0
    for st, m in NIGHT_SEQ:
        if t >= t_end: break
        seg_end = min(t + m, t_end)
        xa = x0 + (x1 - x0) * t / total; xb = x0 + (x1 - x0) * seg_end / total
        y = y0 + dy * YLEV[st]
        if st == 1:
            nrem += 1
            hi = (mark == "rem") or (mark == "last" and nrem == 5)
            _rrect(c, xa, y - 18, max(xb - xa, 4), 36, 8)
            c.set_source_rgba(*RED, (0.95 if hi or mark is None else 0.45) * a); c.fill()
            if hi and labels and seg_end == t + m:
                _t(c, "%d MIN" % m, (xa + xb) / 2, y - 34, 26, (*RED, a))
        c.set_source_rgba(*acc, a); c.set_line_width(5)
        if px is not None:
            c.move_to(px, py); c.line_to(xa, y); c.stroke()
        c.move_to(xa, y); c.line_to(xb, y); c.stroke()
        px, py = xb, y
        t += m
    if labels and mark == "rem":
        q2 = ease_out(prog(lt, 3.6, 4.2))
        _t(c, "A CYCLE EVERY 90 MINUTES OR SO.  DREAMS GET LONGER TOWARDS MORNING", W / 2, H * 0.84, 30, (*GOLD, q2))


# ------------------------------------------------------------------ atonia
def _body_outline(c, x, y, s, a, col):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*col, a); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.arc(0, -330, 60, 0, 2 * math.pi); c.stroke()                     # head
    c.move_to(0, -270); c.line_to(0, -40); c.stroke()                  # spine
    c.move_to(-110, -220); c.line_to(110, -220); c.stroke()            # shoulders
    c.move_to(-110, -220); c.line_to(-140, -60); c.move_to(110, -220); c.line_to(140, -60); c.stroke()
    c.move_to(-60, -40); c.line_to(60, -40); c.move_to(-60, -40); c.line_to(-70, 180); c.move_to(60, -40); c.line_to(70, 180); c.stroke()
    c.restore()


def atonia(c, lt, dur, key="hour", labels=True, stage=2):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x, y, s = W * 0.36, H * 0.70, 1.25
    _body_outline(c, x, y, s, a * 0.9, GREY)
    # brainstem dot
    bx, by = x, y - 285 * s
    q1 = ease_out(prog(lt, 0.4, 1.0))
    c.arc(bx, by, 22, 0, 2 * math.pi); c.set_source_rgba(*acc, q1); c.fill()
    # stop signal travelling down the spine and out to arms and legs
    q2 = ease(prog(lt, 1.0, 2.6))
    if q2 > 0:
        c.set_source_rgba(*RED, 0.9); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(bx, by + 20); c.line_to(bx, lerp(by + 20, y - 40 * s, q2)); c.stroke()
        if q2 >= 1:
            q3 = ease(prog(lt, 2.6, 3.4))
            for (ax, ay, ex, ey) in ((0, -220, -140, -60), (0, -220, 140, -60), (0, -40, -70, 180), (0, -40, 70, 180)):
                c.move_to(x + ax * s, y + ay * s); c.line_to(x + lerp(ax, ex, q3) * s, y + lerp(ay, ey, q3) * s); c.stroke()
    if labels:
        _t(c, "THE DREAM SWITCH", W / 2, 120, 46, (*sc.INK, a))
        _t(c, "BRAINSTEM", bx + 150, by + 10, 30, (*acc, q1), align="l")
        q = ease_out(prog(lt, 2.6, 3.2))
        _t(c, "MUSCLES: OFF", x + 230, y - 20, 44, (*RED, q), align="l")
        _t(c, "SO YOU DON'T ACT OUT YOUR DREAMS", x + 230, y + 30, 28, (*sc.SUB, q), align="l", font=sc.BODY)
    if stage >= 2:
        q = ease_out(prog(lt, 3.4, 4.0))
        ex, ey = x + 22 * s, y - 340 * s
        c.arc(ex, ey, 14, 0, 2 * math.pi); c.set_source_rgba(*GREEN, q); c.fill()
        dx, dy = x, y - 120 * s
        _rrect(c, dx - 90, dy - 14, 180, 28, 14); c.set_source_rgba(*GREEN, 0.85 * q); c.fill()
        if labels:
            _t(c, "EYES: ON", W * 0.62, H * 0.28, 40, (*GREEN, q), align="l")
            _t(c, "BREATHING (DIAPHRAGM): ON", W * 0.62, H * 0.36, 34, (*GREEN, q), align="l")


# ------------------------------------------------------------------ overlap
def overlap(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    q = ease(prog(lt, 0.3, 1.8))
    r = 300
    cx1, cx2, cy = W / 2 - lerp(420, 180, q), W / 2 + lerp(420, 180, q), H * 0.52
    for cx, col in ((cx1, CYAN), (cx2, RED)):
        c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgba(*col, 0.22 * a); c.fill_preserve()
        c.set_source_rgba(*col, a); c.set_line_width(6); c.stroke()
    if labels:
        _t(c, "AWAKE MIND", cx1 - 140, cy - 20, 44, (*CYAN, a))
        _t(c, "SEES, HEARS, THINKS", cx1 - 140, cy + 30, 26, (*sc.SUB, a), font=sc.BODY)
        _t(c, "REM BODY", cx2 + 140, cy - 20, 44, (*RED, a))
        _t(c, "MUSCLES OFF", cx2 + 140, cy + 30, 26, (*sc.SUB, a), font=sc.BODY)
        q2 = ease_out(prog(lt, 1.9, 2.5))
        _t(c, "SLEEP", W / 2, cy - 10, 40, (*GOLD, q2))
        _t(c, "PARALYSIS", W / 2, cy + 36, 40, (*GOLD, q2))
        _t(c, "TWO STATES AT ONCE", W / 2, 120, 46, (*sc.INK, a))


# ------------------------------------------------------------------ catdream
def _cat(c, x, y, s, a, pose):
    """pose 0 = curled asleep, 1 = head up, 2 = crouch, 3 = pounce (stretched, front paws out)."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    col = (0.85, 0.62, 0.38)
    c.set_source_rgba(*col, a)
    if pose == 0:
        c.save(); c.scale(1.0, 0.55); c.arc(0, -90, 120, 0, 2 * math.pi); c.restore(); c.fill()
        c.arc(-95, -50, 50, 0, 2 * math.pi); c.fill()
        for e in (-1, 1):
            c.move_to(-95 + 22 * e - 14, -88); c.line_to(-95 + 22 * e, -122); c.line_to(-95 + 22 * e + 14, -88); c.fill()
        c.move_to(-120, -48); c.line_to(-100, -46); c.move_to(-86, -48); c.line_to(-66, -46)
        c.set_source_rgba(0.1, 0.08, 0.06, a); c.set_line_width(4); c.stroke()
    else:
        stretch = {1: 0.0, 2: -0.1, 3: 0.35}[pose]
        lift = {1: 0, 2: 25, 3: -40}[pose]
        c.save(); c.translate(0, lift); c.scale(1.0 + stretch, 0.6); c.arc(0, -120, 130, 0, 2 * math.pi); c.restore(); c.fill()
        hx, hy = (150 + 60 * stretch * 3, -110 + lift - (40 if pose == 1 else 0))
        c.arc(hx, hy, 55, 0, 2 * math.pi); c.fill()
        for e in (-1, 1):
            c.move_to(hx + 24 * e - 16, hy - 40); c.line_to(hx + 24 * e, hy - 82); c.line_to(hx + 24 * e + 16, hy - 40); c.fill()
        for lx in (-90, -50, 70, 110):
            ext = 70 * stretch * 3 if (pose == 3 and lx > 0) else 0
            c.move_to(lx + ext * 0.5, -70 + lift); c.line_to(lx + ext, -5 + lift * 0.3 - (ext * 0.4))
            c.set_source_rgba(*col, a); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        c.move_to(-130, -130 + lift); c.curve_to(-230, -160, -230, -260, -180, -300)
        c.set_line_width(20); c.stroke()
        for e in (-1, 1):                               # eyes closed: still asleep
            c.move_to(hx + 20 * e - 10, hy - 8); c.line_to(hx + 20 * e + 10, hy - 6)
            c.set_source_rgba(0.1, 0.08, 0.06, a); c.set_line_width(4); c.stroke()
    c.restore()


def catdream(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    gy = H * 0.76
    c.set_source_rgba(*GREY, 0.5 * a); c.set_line_width(4); c.move_to(W * 0.08, gy); c.line_to(W * 0.92, gy); c.stroke()
    ph = lt % 6.0
    pose = 0 if ph < 1.5 else (1 if ph < 2.8 else (2 if ph < 4.0 else 3))
    _cat(c, W * 0.42, gy, 1.2, a, pose)
    for k in range(3):                                  # Zzz
        z = (lt * 0.6 + k / 3.0) % 1.0
        _t(c, "Z", W * 0.42 + 40 + 120 * z, gy - 330 - 220 * z, 40 + 30 * z, (*sc.SUB, a * (1 - z)))
    if labels:
        _t(c, "SWITCH BROKEN: THE DREAM GETS ACTED OUT", W / 2, 120, 44, (*sc.INK, a))
        q = ease_out(prog(lt, 1.0, 1.6))
        _t(c, "FAST ASLEEP, EYES SHUT", W * 0.74, H * 0.42, 34, (*acc, q))
        _t(c, "MICHEL JOUVET'S CATS, 1965", W * 0.74, H * 0.50, 28, (*sc.SUB, q), font=sc.BODY)


# ------------------------------------------------------------------ prevalence
def prevalence(c, lt, dur, key="million", labels=True, group="all"):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    n_hit = 8 if group == "all" else 28
    step = 78; x0, y0 = W / 2 - 9.5 * step, H * 0.30
    rnd = random.Random(7 if group == "all" else 11)
    hits = set(rnd.sample(range(100), n_hit))
    for i in range(100):
        r, col_ = divmod(i, 20)
        x, y = x0 + col_ * step, y0 + r * 125
        q = ease_out(prog(lt, 0.2 + i * 0.012, 0.5 + i * 0.012))
        if q <= 0: continue
        hit = i in hits and lt > 1.8
        col = RED if hit else GREY
        c.arc(x, y - 30, 16, 0, 2 * math.pi); c.set_source_rgba(*col, (1.0 if hit else 0.55) * q); c.fill()
        _rrect(c, x - 22, y - 8, 44, 56, 16); c.fill()
    if labels:
        q = ease_out(prog(lt, 1.9, 2.5))
        if group == "all":
            _t(c, "ABOUT 8 IN 100 PEOPLE", W / 2, 120, 46, (*sc.INK, a))
            _t(c, "HAVE HAD IT AT LEAST ONCE", W / 2, H * 0.90, 32, (*RED, q))
        else:
            _t(c, "STUDENTS: ABOUT 28 IN 100", W / 2, 120, 46, (*sc.INK, a))
            _t(c, "SHORT, IRREGULAR SLEEP", W / 2, H * 0.90, 32, (*RED, q))


# ------------------------------------------------------------------ threekinds
KINDS = [("THE INTRUDER", "SOMEONE IS IN THE ROOM"), ("THE WEIGHT", "SOMETHING PRESSES ON YOUR CHEST"),
         ("THE FLOAT", "SPINNING, FALLING, LEAVING YOUR BODY")]


def threekinds(c, lt, dur, key="year", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = KINDS[:upto] if upto else KINDS
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "WHAT PEOPLE SEE AND FEEL", W / 2, 120, 46, (*sc.INK, a))
    for j, (h1, h2) in enumerate(rows):
        x = W * (0.20 + 0.30 * j); y = H * 0.48
        q = ease_out(prog(lt, 0.3 + 0.6 * j, 0.9 + 0.6 * j))
        if q <= 0: continue
        _rrect(c, x - 250, y - 210, 500, 420, 30); c.set_source_rgba(*acc, 0.10 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        if j == 0:
            _shadow_figure(c, x, y + 110, 260, 0.9 * q, lt)
            c.set_source_rgba(1, 1, 1, 0.0)
        elif j == 1:
            _rrect(c, x - 140, y + 40, 280, 50, 20); c.set_source_rgba(0.30, 0.38, 0.70, q); c.fill()
            for k in range(3):
                xx = x - 70 + 70 * k; yy = y - 110 + 8 * math.sin(lt * 3 + k)
                c.move_to(xx, yy); c.line_to(xx, yy + 110); c.set_source_rgba(*RED, q); c.set_line_width(8); c.stroke()
                c.move_to(xx - 18, yy + 92); c.line_to(xx, yy + 122); c.line_to(xx + 18, yy + 92); c.stroke()
        else:
            ang = lt * 1.2
            c.save(); c.translate(x, y + 10); c.rotate(0.25 * math.sin(ang))
            _rrect(c, -120, -26, 240, 52, 24); c.set_source_rgba(0.30, 0.38, 0.70, q); c.fill()
            c.arc(-140, 0, 30, 0, 2 * math.pi); c.set_source_rgba(*SKIN, q); c.fill(); c.restore()
            for k in range(3):
                c.arc(x, y + 10, 140 + 20 * k, ang + k, ang + k + 1.2); c.set_source_rgba(*CYAN, 0.6 * q); c.set_line_width(4); c.stroke()
        if labels:
            _t(c, h1, x, y + 270, 40, (*acc, q))
            _t(c, h2, x, y + 315, 24, (*sc.SUB, q), font=sc.BODY)


# ------------------------------------------------------------------ sleepnames
NAMES = [("THE MARE", "OLD ENGLISH: THE 'MARE' IN NIGHTMARE"), ("THE OLD HAG", "NEWFOUNDLAND, CANADA"),
         ("KANASHIBARI", "JAPAN: 'BOUND IN METAL'"), ("THE PISADEIRA", "BRAZIL: 'SHE WHO STEPS'"),
         ("AL-JATHOOM", "ARABIC: 'THE ONE WHO SITS'")]


def sleepnames(c, lt, dur, key="k1000", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = NAMES[:upto] if upto else NAMES
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "SAME EXPERIENCE, DIFFERENT NAMES", W / 2, 120, 46, (*sc.INK, a))
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.5 * i, 0.8 + 0.5 * i))
        if q <= 0: continue
        y = H * 0.22 + 135 * i
        x = W * 0.20
        _rrect(c, x, y, W * 0.60, 112, 24); c.set_source_rgba(*acc, 0.12 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(3); c.stroke()
        if labels:
            _t(c, h1, x + 40, y + 72, 52, (*acc, q), align="l")
            _t(c, h2, x + W * 0.60 - 40, y + 68, 28, (*sc.INK, q), align="r", font=sc.BODY)


# ------------------------------------------------------------------ triggers
TRIG = [("TOO LITTLE SLEEP", 0.92), ("IRREGULAR HOURS, JET LAG", 0.80), ("SLEEPING ON YOUR BACK", 0.66), ("STRESS", 0.58)]


def triggers(c, lt, dur, key="million", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = TRIG[:upto] if upto else TRIG
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "WHAT MAKES IT MORE LIKELY", W / 2, 120, 46, (*sc.INK, a))
    for i, (lab, f) in enumerate(rows):
        q = ease(prog(lt, 0.3 + 0.6 * i, 1.1 + 0.6 * i))
        if q <= 0: continue
        y = H * 0.25 + 150 * i
        x = W * 0.16
        _rrect(c, x, y, W * 0.68, 90, 20); c.set_source_rgba(*GREY, 0.15); c.fill()
        _rrect(c, x, y, W * 0.68 * f * q, 90, 20); c.set_source_rgba(*acc, 0.85); c.fill()
        if labels: _t(c, lab, x + 36, y + 62, 46, (0.05, 0.06, 0.10, q), align="l")
    if labels and not upto:
        q = ease_out(prog(lt, 3.0, 3.6))
        _t(c, "ALL OF THEM PUSH REM INTO THE EDGES OF WAKING", W / 2, H * 0.88, 30, (*GOLD, q))


# ------------------------------------------------------------------ sptimer
def sptimer(c, lt, dur, key="payoff", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy, r = W / 2, H * 0.52, 250
    c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgba(*GREY, 0.25 * a); c.set_line_width(26); c.stroke()
    q = ease(prog(lt, 0.4, 3.0))
    c.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.5 * q)   # two minutes on a four-minute dial
    c.set_source_rgba(*acc, a); c.stroke()
    secs = int(120 * q)
    _t(c, "%d:%02d" % (secs // 60, secs % 60), cx, cy + 40, 120, (*sc.INK, a))
    if labels:
        _t(c, "HOW LONG IT LASTS", W / 2, 120, 46, (*sc.INK, a))
        q2 = ease_out(prog(lt, 3.0, 3.6))
        _t(c, "USUALLY SECONDS.  RARELY MORE THAN A COUPLE OF MINUTES", W / 2, H * 0.90, 32, (*GOLD, q2))


# ------------------------------------------------------------------ breakfree
FREE = [("IT'S SAFE, AND IT ENDS", "YOUR BREATHING IS AUTOMATIC"), ("MOVE ONE SMALL THING", "A TOE, A FINGER, YOUR TONGUE"),
        ("SLOW YOUR BREATHING", "CALM BREAKS THE LOOP OF FEAR"), ("USE YOUR EYES", "BLINK, LOOK AROUND")]


def breakfree(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = FREE[:upto] if upto else FREE
    x0, y0, rh = W * 0.16, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "HOW TO BREAK OUT", x0, y0 - 30, 44, (*sc.INK, a), align="l")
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


# ------------------------------------------------------------------ slrecap
SLROWS = [("A SAFETY SWITCH", "REM SLEEP TURNS YOUR MUSCLES OFF"), ("A TIMING GLITCH", "YOU WAKE BEFORE THE SWITCH TURNS BACK ON"),
          ("A DREAM, EYES OPEN", "THE VISITOR IS DREAM IMAGERY IN A REAL ROOM"), ("HARMLESS, AND IT PASSES", "SLEEP MORE, AND MORE REGULARLY")]


def slrecap(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = SLROWS[:upto] if upto else SLROWS
    x0, y0, rh = W * 0.14, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "WHAT SLEEP PARALYSIS REALLY IS", x0, y0 - 30, 40, (*sc.INK, a), align="l")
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


VIZ = {"bedroom": bedroom, "hypnogram": hypnogram, "atonia": atonia, "overlap": overlap, "catdream": catdream,
       "prevalence": prevalence, "threekinds": threekinds, "sleepnames": sleepnames, "triggers": triggers,
       "sptimer": sptimer, "breakfree": breakfree, "slrecap": slrecap}
