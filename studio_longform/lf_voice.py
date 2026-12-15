# -*- coding: utf-8 -*-
"""Own-voice visuals drawn in cairo (used by topics/bo_voice.py via viz=..., options in vopt={...}).

  recorder  - a phone voice-memo screen playing back your voice (waveform + play head). vopt cringe=True: "THAT'S ME?!"
  voicehead - side view of a head. vopt path="air" | "bone" | "both" (default both) shows how your own voice reaches
              your inner ear: through the air around your head, and through the bones of your skull.
              mic=True adds a microphone that only catches the air path.
  folds     - the vocal folds opening and closing, slowed down, with "about 100 to 250 times a second".
  speeds    - sound in air (about 340 m/s) vs in bone (thousands of m/s): a two-lane race.
  spectrum  - loudness vs pitch: "what you hear" (bass lifted by the bone path) vs "the recording" (air only).
              vopt upto=1: the recording only.
  reflex    - the middle ear: eardrum, three tiny bones and the stapedius muscle, which tightens when you speak
              and turns your own voice down. vopt stage=1: the ear bones only.
  plugtest  - try it: plug your ears and hum. The bass gets louder (the occlusion effect).
  selfmirror- your photo vs your mirror image: you prefer the mirror, your friends prefer the photo (1977 study).
  study     - the 2013 voice-rating study: people rated their own voice, not knowing it was theirs, higher than
              strangers did. Bars are illustrative (no numbers shown).
  canal     - the inner ear with its three balance canals; a tiny gap in the bone over one of them lets some people
              hear their own eyes move (superior canal dehiscence, described 1998). vopt stage=1: healthy ear.
  bonephones- bone-conduction headphones on the cheekbones, and Beethoven's rod between teeth and piano.
  vtips     - how to get used to your voice. vopt upto=N.
  vrecap    - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
ORANGE = (1.00, 0.54, 0.30)
RED = (1.00, 0.36, 0.28)
CYAN = (0.45, 0.85, 1.00)
PINK = (1.00, 0.50, 0.70)
GREEN = (0.45, 0.86, 0.50)
GREY = (0.60, 0.64, 0.72)
WHITE = (0.96, 0.97, 1.00)
SKIN = (0.93, 0.74, 0.60)
BONE = (0.95, 0.92, 0.82)
AIRC = CYAN       # air path colour
BONEC = GOLD      # bone path colour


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


def _wave(c, x0, x1, y, amp, lt, col, a, lw=4, seed=1, bass=1.0, treble=1.0, speed=3.0):
    """A speech-like waveform between x0 and x1 (envelope of syllables)."""
    if a <= 0: return
    rnd = random.Random(seed)
    sy = [rnd.uniform(0.3, 1.0) for _ in range(40)]
    c.new_path()
    n = int(x1 - x0) // 3
    for i in range(n + 1):
        x = x0 + i * 3; f = i / max(n, 1)
        env = sy[int(f * 39)] * abs(math.sin(f * math.pi * 9 + 0.3))
        v = bass * math.sin(x * 0.05 + lt * speed) + 0.6 * treble * math.sin(x * 0.31 + lt * speed * 2.3)
        yy = y + amp * env * v / (bass + 0.6 * treble)
        (c.move_to if i == 0 else c.line_to)(x, yy)
    c.set_source_rgba(*col, a); c.set_line_width(lw); c.set_line_join(1); c.stroke()


# ------------------------------------------------------------------ head (profile, facing right)
def _head_path(c):
    c.new_path()
    c.move_to(-150, -10)
    c.curve_to(-170, -150, -40, -215, 60, -200)       # back of head over the crown
    c.curve_to(120, -190, 150, -140, 145, -70)        # forehead
    c.curve_to(150, -45, 160, -30, 182, 0)            # brow to nose tip
    c.curve_to(186, 8, 170, 16, 156, 18)              # under the nose
    c.curve_to(162, 30, 164, 40, 158, 48)             # upper lip
    c.curve_to(164, 58, 160, 70, 152, 76)             # lower lip
    c.curve_to(158, 100, 146, 118, 120, 122)          # chin
    c.curve_to(90, 126, 60, 128, 46, 140)             # under the jaw
    c.line_to(44, 260); c.line_to(-96, 260)           # neck
    c.curve_to(-96, 190, -120, 120, -150, -10)        # back of the neck
    c.close_path()


def _head(c, cx, cy, s, a, skull=0.0, ear=True):
    """Head centred at (cx, cy), scale s. skull>0 draws the skull inside, see-through."""
    c.save(); c.translate(cx, cy); c.scale(s, s)
    _head_path(c); c.set_source_rgba(*SKIN, (0.95 - 0.55 * skull) * a); c.fill_preserve()
    c.set_source_rgba(0.20, 0.14, 0.12, a); c.set_line_width(5); c.stroke()
    # hair
    c.new_path(); c.move_to(-152, -20); c.curve_to(-172, -160, -40, -222, 62, -204); c.curve_to(110, -198, 136, -170, 140, -130)
    c.curve_to(80, -160, -40, -150, -100, -40); c.close_path()
    c.set_source_rgba(0.24, 0.16, 0.12, (1 - 0.6 * skull) * a); c.fill()
    if skull > 0:
        c.new_path(); c.move_to(-130, 0); c.curve_to(-150, -130, -40, -185, 55, -175)
        c.curve_to(110, -168, 128, -120, 124, -60); c.curve_to(128, -30, 132, 10, 120, 30)
        c.curve_to(126, 70, 120, 100, 96, 104); c.curve_to(60, 108, 20, 100, 0, 70)
        c.curve_to(-40, 70, -100, 60, -130, 0); c.close_path()
        c.set_source_rgba(*BONE, 0.28 * skull * a); c.fill_preserve()
        c.set_source_rgba(*BONE, 0.85 * skull * a); c.set_line_width(7); c.stroke()
    # eye
    c.save(); c.translate(102, -72); c.scale(1.0, 0.7); c.arc(0, 0, 13, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(1, 1, 1, a); c.fill()
    c.arc(108, -72, 7, 0, 2 * math.pi); c.set_source_rgba(0.08, 0.08, 0.12, a); c.fill()
    if ear:
        c.save(); c.translate(-40, -10); c.scale(0.75, 1.0); c.arc(0, 0, 40, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.88, 0.64, 0.52, a); c.fill_preserve(); c.set_source_rgba(0.20, 0.14, 0.12, a); c.set_line_width(4); c.stroke()
        c.arc(-36, -6, 11, 0, 2 * math.pi); c.set_source_rgba(0.30, 0.18, 0.15, a); c.fill()
    c.restore()


def _cochlea(c, x, y, r, col, a):
    c.new_path()
    for i in range(80):
        f = i / 79.0; ang = f * 5.0 * math.pi; rr = r * (1 - 0.8 * f)
        (c.move_to if i == 0 else c.line_to)(x + rr * math.cos(ang), y + rr * math.sin(ang))
    c.set_source_rgba(*col, a); c.set_line_width(5); c.stroke()


# head anchor points (unscaled, relative to the head centre)
MOUTH = (165, 60)
LARYNX = (0, 200)
INNER = (-8, -6)       # inner ear (cochlea)
EARHOLE = (-68, -10)


def _P(cx, cy, s, p):
    return cx + p[0] * s, cy + p[1] * s


def voicehead(c, lt, dur, key="hour", labels=True, path="both", mic=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy, s = W * 0.40, H * 0.44, 1.55
    show_bone = path in ("bone", "both") and not mic
    _head(c, cx, cy, s, a, skull=1.0 if show_bone else 0.25)
    ix, iy = _P(cx, cy, s, INNER); lx, ly = _P(cx, cy, s, LARYNX); mx, my = _P(cx, cy, s, MOUTH)
    ex, ey = _P(cx, cy, s, EARHOLE)
    _cochlea(c, ix, iy, 20, PINK, a)
    # voice box glow
    _glow(c, lx, ly, 80 + 10 * math.sin(lt * 12), ORANGE, a)
    if path in ("air", "both") or mic:
        q = ease_out(prog(lt, 0.3, 1.0))
        for k in range(5):                                   # waves leaving the mouth
            f = ((lt * 0.8 + k / 5.0) % 1.0)
            c.arc(mx, my, 30 + 260 * f, -0.9, 0.9)
            c.set_source_rgba(*AIRC, q * a * (1 - f)); c.set_line_width(5); c.stroke()
        if not mic:                                          # the long way round, through the air to the ear
            pts = [(mx + 40, my + 10), (mx + 140, my - 220), (cx, cy - 400), (ex - 230, cy - 230), (ex - 120, ey - 20), (ex - 10, ey)]
            k2 = ease(prog(lt, 0.8, 2.6))
            c.new_path(); c.move_to(*pts[0])
            c.curve_to(pts[1][0], pts[1][1], pts[2][0] + 200, pts[2][1], pts[2][0], pts[2][1])
            c.curve_to(pts[2][0] - 200, pts[2][1], pts[3][0], pts[3][1], pts[4][0], pts[4][1])
            c.line_to(*pts[5])
            c.set_dash([18, 14], -lt * 60); c.set_source_rgba(*AIRC, 0.9 * k2 * a); c.set_line_width(7); c.stroke(); c.set_dash([])
            if labels and k2 > 0:
                _t(c, "THROUGH THE AIR", cx + 330, cy - 330, 44, (*AIRC, k2 * a))
    if show_bone:
        k3 = ease(prog(lt, 0.6 if path == "bone" else 2.0, 1.6 if path == "bone" else 3.2))
        # vibration travelling through the skull: glowing dots from the voice box to the inner ear
        for k in range(14):
            f = ((lt * 1.2 + k / 14.0) % 1.0)
            x = lerp(lx, ix, f) + 26 * math.sin(f * math.pi * 2 + k); y = lerp(ly, iy, f)
            c.arc(x, y, 9, 0, 2 * math.pi); c.set_source_rgba(*BONEC, k3 * a * 0.95); c.fill()
        for r in (60, 110, 160):                               # the whole skull buzzing
            c.arc(lx, ly - 120, r + 8 * math.sin(lt * 10), 0, 2 * math.pi)
            c.set_source_rgba(*BONEC, 0.18 * k3 * a); c.set_line_width(4); c.stroke()
        if labels and k3 > 0:
            _t(c, "THROUGH YOUR BONES", cx - 520, cy + 280, 44, (*BONEC, k3 * a))
    if mic:
        q = ease_out(prog(lt, 0.4, 1.0))
        x0, y0 = W * 0.80, my
        _rrect(c, x0 - 34, y0 - 70, 68, 120, 34); c.set_source_rgba(*GREY, q * a); c.fill()
        c.set_source_rgba(0.2, 0.22, 0.28, q * a)
        for k in range(5):
            c.rectangle(x0 - 34, y0 - 50 + 18 * k, 68, 4); c.fill()
        c.rectangle(x0 - 6, y0 + 50, 12, 140); c.fill()
        if labels:
            _t(c, "A MICROPHONE", x0, y0 - 110, 44, (*AIRC, q * a))
            _b(c, "only hears the air", x0, y0 + 250, 34, (*sc.SUB, q * a))
    if labels:
        _b(c, "INNER EAR", ix - 60, iy + 120, 30, (*PINK, a))
        _b(c, "VOICE BOX", lx + 170, ly + 40, 28, (*ORANGE, a))


# ------------------------------------------------------------------ recorder
def recorder(c, lt, dur, key="cold", labels=True, cringe=False, shift=0):
    a = ease_out(prog(lt, 0.0, 0.5))
    px, py, pw, ph = W * 0.5 - 260 + shift, H * 0.08, 520, 760
    CX = W / 2 + shift
    _rrect(c, px, py, pw, ph, 56); c.set_source_rgba(0.08, 0.09, 0.12, a); c.fill_preserve()
    c.set_source_rgba(*GREY, a); c.set_line_width(5); c.stroke()
    _rrect(c, px + 24, py + 24, pw - 48, ph - 48, 40); c.set_source_rgba(0.13, 0.14, 0.20, a); c.fill()
    _b(c, "VOICE MEMO", CX, py + 110, 34, (*sc.SUB, a))
    _t(c, "Me, talking", CX, py + 170, 46, (*sc.INK, a))
    _wave(c, px + 60, px + pw - 60, py + 360, 120, lt, CYAN, a, lw=4, seed=3, bass=0.4, treble=1.0)
    f = (lt / max(dur, 1.0)) % 1.0
    hx = lerp(px + 60, px + pw - 60, f)
    c.set_source_rgba(*RED, a); c.set_line_width(4); c.move_to(hx, py + 230); c.line_to(hx, py + 490); c.stroke()
    c.arc(CX, py + 610, 56, 0, 2 * math.pi); c.set_source_rgba(*WHITE, a); c.fill()
    c.set_source_rgba(0.13, 0.14, 0.20, a); c.rectangle(CX - 22, py + 586, 14, 48); c.rectangle(CX + 8, py + 586, 14, 48); c.fill()
    if cringe:
        q = ease_out(prog(lt, 0.6, 1.0))
        c.save(); c.translate(CX + 200 if shift else W * 0.78, H * 0.30); c.rotate(math.radians(8)); c.scale(0.6 + 0.4 * q, 0.6 + 0.4 * q)
        _t(c, "THAT'S ME?!", 0, 0, 90, (*GOLD, q * a)); c.restore()


# ------------------------------------------------------------------ folds
def folds(c, lt, dur, key="hour", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy = W * 0.38, H * 0.44
    c.arc(cx, cy, 250, 0, 2 * math.pi); c.set_source_rgba(0.45, 0.16, 0.20, a); c.fill()   # throat, seen from above
    open_ = 0.5 + 0.5 * math.sin(lt * 2 * math.pi * 1.6)       # slowed right down
    gap = 8 + 60 * open_
    for side in (-1, 1):
        c.new_path(); c.move_to(cx, cy - 200)
        c.curve_to(cx + side * (gap + 40), cy - 120, cx + side * (gap + 40), cy + 120, cx, cy + 200)
        c.curve_to(cx + side * 200, cy + 120, cx + side * 200, cy - 120, cx, cy - 200)
        c.set_source_rgba(0.98, 0.86, 0.84, a); c.fill()
    c.save(); c.translate(cx, cy); c.scale(max(gap, 4) / 60.0, 1.0); c.arc(0, 0, 60, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.08, 0.02, 0.04, a); c.fill()
    if labels:
        _t(c, "YOUR VOCAL FOLDS", cx, cy - 300, 48, (*sc.INK, a))
        q = ease_out(prog(lt, 0.8, 1.4))
        _t(c, "100-250", W * 0.74, H * 0.40, 120, (*GOLD, q * a))
        _b(c, "times a second", W * 0.74, H * 0.40 + 70, 40, (*sc.INK, q * a))
        _b(c, "(shown here slowed right down)", cx, cy + 300, 30, (*sc.SUB, a))


# ------------------------------------------------------------------ speeds
def speeds(c, lt, dur, key="hour", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1 = W * 0.16, W * 0.86
    rows = [("AIR", "about 340 m/s", AIRC, 340.0), ("BONE", "a few thousand m/s", BONEC, 3500.0)]
    for i, (lab, sub, col, v) in enumerate(rows):
        y = H * 0.34 + 230 * i
        c.set_source_rgba(*GREY, 0.35 * a); c.set_line_width(3); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
        f = min(1.0, max(0.0, lt - 0.6) * v / 3500.0 * 1.2)
        x = lerp(x0, x1, ease_out(f))
        _glow(c, x, y, 50, col, a)
        c.arc(x, y, 18, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
        if labels:
            _t(c, lab, x0, y - 50, 56, (*col, a), align="l")
            _b(c, sub, x0 + 200, y - 54, 34, (*sc.SUB, a), align="l")
    if labels:
        q = ease_out(prog(lt, 2.0, 2.6))
        _t(c, "ABOUT TEN TIMES FASTER", W / 2, H * 0.82 - 30, 54, (*GOLD, q * a))


# ------------------------------------------------------------------ spectrum
def spectrum(c, lt, dur, key="week", labels=True, upto=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, yb, yt = W * 0.14, W * 0.86, H * 0.74, H * 0.18
    c.set_source_rgba(*GREY, 0.8 * a); c.set_line_width(4)
    c.move_to(x0, yt); c.line_to(x0, yb); c.line_to(x1, yb); c.stroke()
    if labels:
        _b(c, "LOW (BASS)", x0, yb + 50, 30, (*sc.SUB, a), align="l")
        _b(c, "HIGH (TREBLE)", x1, yb + 50, 30, (*sc.SUB, a), align="r")
        _b(c, "PITCH", (x0 + x1) / 2, yb + 50, 30, (*sc.SUB, a))
        c.save(); c.translate(x0 - 40, (yt + yb) / 2); c.rotate(-math.pi / 2)
        _b(c, "LOUDNESS", 0, 0, 30, (*sc.SUB, a)); c.restore()

    def curve(bass, col, q, label, ly):
        c.new_path()
        for i in range(101):
            f = i / 100.0
            v = 0.55 * math.exp(-((f - 0.35) / 0.32) ** 2) + 0.12 + bass * math.exp(-((f - 0.12) / 0.14) ** 2)
            x = lerp(x0, x1, f); y = lerp(yb, yt, v * q)
            (c.move_to if i == 0 else c.line_to)(x, y)
        c.set_source_rgba(*col, a); c.set_line_width(7); c.stroke()
        if labels: _t(c, label, x1 - 20, ly, 44, (*col, a), align="r")

    q1 = ease_out(prog(lt, 0.3, 1.2))
    curve(0.0, AIRC, q1, "THE RECORDING (AIR ONLY)", yt + 120)
    if not upto or upto > 1:
        q2 = ease_out(prog(lt, 1.0, 2.0))
        curve(0.42 * q2, BONEC, q1, "WHAT YOU HEAR (AIR + BONE)", yt + 50)
        if labels and q2 > 0:
            _t(c, "+ BASS", lerp(x0, x1, 0.12), lerp(yb, yt, 0.95), 48, (*BONEC, q2 * a))


# ------------------------------------------------------------------ reflex
def reflex(c, lt, dur, key="year", labels=True, stage=2):
    c.save(); c.translate(W * 0.46, H * 0.46); c.scale(1.4, 1.4); c.translate(-W * 0.46, -H * 0.46)
    _reflex(c, lt, dur, key, labels, stage)
    c.restore()


def _reflex(c, lt, dur, key, labels, stage):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy = W * 0.46, H * 0.46
    # ear canal + eardrum
    c.rectangle(W * 0.08, cy - 50, cx - 220 - W * 0.08, 100); c.set_source_rgba(0.55, 0.36, 0.30, a); c.fill()
    vib = 6 * math.sin(lt * 20)
    c.save(); c.translate(cx - 220 + vib * 0.5, cy); c.scale(0.35, 1.0); c.arc(0, 0, 110, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.95, 0.80, 0.75, a); c.fill()
    # three ossicles: hammer, anvil, stirrup
    damp = ease(prog(lt, 1.2, 2.2)) if stage >= 2 else 0.0
    v2 = vib * (1 - 0.7 * damp)
    c.set_source_rgba(*BONE, a); c.set_line_width(26); c.set_line_cap(1)
    c.move_to(cx - 200, cy + 40); c.line_to(cx - 120, cy - 80 + v2); c.stroke()             # hammer
    c.move_to(cx - 120, cy - 80 + v2); c.line_to(cx - 20, cy - 60 + v2); c.line_to(cx - 10, cy + 30 + v2); c.stroke()   # anvil
    c.set_line_width(14)
    c.move_to(cx - 10, cy + 30 + v2); c.line_to(cx + 60, cy + 10 + v2); c.line_to(cx + 60, cy + 70 + v2); c.close_path(); c.stroke()  # stirrup
    _cochlea(c, cx + 240, cy + 30, 120, PINK, a)
    if labels:
        _b(c, "EARDRUM", cx - 220, cy - 150, 32, (*sc.SUB, a))
        _b(c, "THREE TINY BONES", cx - 180, cy + 200, 32, (*sc.SUB, a))
        _b(c, "INNER EAR", cx + 240, cy - 130, 32, (*PINK, a))
    if stage >= 2:
        # stapedius muscle pulling the stirrup
        c.set_source_rgba(*RED, a); c.set_line_width(16 + 6 * damp)
        c.move_to(cx + 60, cy + 70 + v2); c.line_to(cx + 60 + 10 * (1 - damp), cy + 200); c.stroke()
        if labels:
            q = ease_out(prog(lt, 0.6, 1.2))
            _t(c, "STAPEDIUS MUSCLE", cx + 120, cy + 250, 40, (*RED, q * a), align="l")
            _t(c, "WHEN YOU SPEAK: VOLUME DOWN", W / 2, H * 0.20, 46, (*GOLD, damp * a))


# ------------------------------------------------------------------ plugtest
def plugtest(c, lt, dur, key="year", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    plug = ease(prog(lt, 1.0, 1.8))
    cx, cy, s = W * 0.30, H * 0.46, 1.2
    _head(c, cx, cy, s, a, skull=0.0)
    ex, ey = _P(cx, cy, s, EARHOLE)
    # finger pressing into the ear
    fx = lerp(ex - 260, ex - 30, plug)
    _rrect(c, fx - 220, ey - 26, 240, 52, 26); c.set_source_rgba(*SKIN, a); c.fill_preserve()
    c.set_source_rgba(0.20, 0.14, 0.12, a); c.set_line_width(4); c.stroke()
    mx, my = _P(cx, cy, s, MOUTH)
    _b(c, "mmmmm", mx + 120, my, 44, (*sc.INK, a), align="l")
    # bass meter
    x0, y0 = W * 0.66, H * 0.18
    lev = 0.35 + 0.5 * plug + 0.05 * math.sin(lt * 9)
    _rrect(c, x0, y0, 140, 520, 20); c.set_source_rgba(0.16, 0.17, 0.24, a); c.fill()
    hh = 500 * lev
    _rrect(c, x0 + 10, y0 + 510 - hh, 120, hh, 14); c.set_source_rgba(*BONEC, a); c.fill()
    if labels:
        _t(c, "BASS", x0 + 70, y0 - 30, 44, (*BONEC, a))
        _t(c, "EARS PLUGGED: LOUDER" if plug > 0.5 else "EARS OPEN", x0 + 70, y0 + 600, 40, (*sc.INK, a))


# ------------------------------------------------------------------ mirror
def _face(c, x, y, s, a, flip=False):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    c.arc(0, 0, 110, 0, 2 * math.pi); c.set_source_rgba(*SKIN, a); c.fill()
    c.new_path(); c.arc(0, -10, 116, math.pi * 1.05, math.pi * 1.95); c.curve_to(110, -90, 40, -70, -20, -100); c.close_path()
    c.set_source_rgba(0.24, 0.16, 0.12, a); c.fill()                 # a side parting: the face is not symmetric
    for ex in (-40, 40):
        c.arc(ex, -10, 12, 0, 2 * math.pi); c.set_source_rgba(0.1, 0.1, 0.14, a); c.fill()
    c.move_to(-36, 46); c.curve_to(-10, 66, 30, 60, 46, 36); c.set_source_rgba(0.5, 0.2, 0.2, a); c.set_line_width(6); c.stroke()  # lopsided smile
    c.arc(62, 20, 7, 0, 2 * math.pi); c.set_source_rgba(0.55, 0.35, 0.28, a); c.fill()   # a freckle on one side
    c.restore()


def mirror(c, lt, dur, key="k1000", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    for i, (lab, who, flip, col) in enumerate((("YOUR PHOTO", "your friends prefer this one", False, CYAN),
                                              ("YOUR MIRROR IMAGE", "you prefer this one", True, GOLD))):
        q = ease_out(prog(lt, 0.2 + 0.8 * i, 0.8 + 0.8 * i))
        x = W * (0.30 + 0.40 * i); y = H * 0.42
        _rrect(c, x - 220, y - 220, 440, 440, 30); c.set_source_rgba(0.14, 0.15, 0.22, q * a); c.fill_preserve()
        c.set_source_rgba(*col, q * a); c.set_line_width(6); c.stroke()
        _face(c, x, y, 1.3, q * a, flip=flip)
        if labels:
            _t(c, lab, x, y - 260, 46, (*col, q * a))
            _b(c, who, x, y + 290, 34, (*sc.INK, q * a))
    if labels:
        _b(c, "Mita, Dermer & Knight, 1977", W / 2, H * 0.84 - 40, 28, (*sc.SUB, a))


# ------------------------------------------------------------------ study
def study(c, lt, dur, key="k1000", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    yb = H * 0.74
    if labels:
        _t(c, "HOW ATTRACTIVE IS THIS VOICE?", W / 2, H * 0.14, 50, (*sc.INK, a))
        _b(c, "your own voice, played back without telling you it's yours (2013 study)", W / 2, H * 0.14 + 52, 30, (*sc.SUB, a))
    bars = [("STRANGERS' RATING", 0.48, CYAN), ("YOUR RATING", 0.72, GOLD)]
    for i, (lab, v, col) in enumerate(bars):
        q = ease_out(prog(lt, 0.5 + 0.7 * i, 1.4 + 0.7 * i))
        x = W * (0.36 + 0.28 * i); h = (yb - H * 0.30) * v * q
        _rrect(c, x - 110, yb - h, 220, h, 18); c.set_source_rgba(*col, a); c.fill()
        if labels: _t(c, lab, x, yb + 60, 40, (*col, a))
    c.set_source_rgba(*GREY, a); c.set_line_width(4); c.move_to(W * 0.20, yb); c.line_to(W * 0.80, yb); c.stroke()
    if labels:
        _b(c, "(illustration: the bars show the direction, not exact scores)", W / 2, yb + 110, 26, (*sc.SUB, a))


# ------------------------------------------------------------------ canal
def canal(c, lt, dur, key="million", labels=True, stage=2):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy = W * 0.42, H * 0.48
    _cochlea(c, cx - 160, cy + 120, 120, PINK, a)
    cols = (CYAN, GREEN, GOLD)
    for k, (rx, ry, rot) in enumerate(((130, 160, 0.0), (150, 110, 0.9), (120, 120, -0.8))):
        c.save(); c.translate(cx + 120 + 40 * k, cy - 60 - 20 * k); c.rotate(rot); c.scale(rx / 100.0, ry / 100.0)
        c.arc(0, 0, 100, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*cols[k], a); c.set_line_width(18); c.stroke()
    if labels:
        _t(c, "BALANCE CANALS", cx + 200, cy - 280, 44, (*sc.INK, a))
        _t(c, "HEARING", cx - 160, cy + 300, 44, (*PINK, a))
    if stage >= 2:
        q = ease_out(prog(lt, 0.8, 1.6))
        # bone layer over the top canal, with a hole in it
        c.set_source_rgba(*BONE, a); c.set_line_width(22)
        c.arc(cx + 120, cy - 60, 175, math.pi * 1.15, math.pi * 1.45); c.stroke()
        c.arc(cx + 120, cy - 60, 175, math.pi * 1.62, math.pi * 1.95); c.stroke()
        _glow(c, cx + 120 + 175 * math.cos(math.pi * 1.53), cy - 60 + 175 * math.sin(math.pi * 1.53), 70 * q, RED, a)
        if labels:
            _t(c, "A TINY GAP IN THE BONE", W * 0.80, H * 0.20, 44, (*RED, q * a))
            k2 = ease_out(prog(lt, 2.0, 2.6))
            for j, s in enumerate(("your own eyes moving", "your heartbeat", "your voice: booming")):
                _b(c, "you can hear: " + s if j == 0 else s, W * 0.80, H * 0.30 + 56 * j, 34, (*sc.INK, k2 * a))


# ------------------------------------------------------------------ bonephones
def bonephones(c, lt, dur, key="million", labels=True, beethoven=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    if not beethoven:
        cx, cy, s = W * 0.40, H * 0.46, 1.4
        _head(c, cx, cy, s, a, skull=0.6)
        px, py = cx - 20 * s, cy + 10 * s
        c.set_source_rgba(0.15, 0.15, 0.18, a); c.set_line_width(14)
        c.arc(cx - 30 * s, cy - 30 * s, 190 * s, math.pi * 0.85, math.pi * 1.62); c.stroke()
        _rrect(c, px - 26, py - 40, 52, 80, 20); c.set_source_rgba(0.15, 0.15, 0.18, a); c.fill()
        for r in (40, 80, 120):
            c.arc(px, py, r + 6 * math.sin(lt * 10), 0, 2 * math.pi); c.set_source_rgba(*BONEC, 0.3 * a); c.set_line_width(4); c.stroke()
        if labels:
            _t(c, "BONE-CONDUCTION HEADPHONES", W / 2, H * 0.10, 48, (*sc.INK, a))
            _b(c, "they sit on your cheekbone, not in your ear", W * 0.76, H * 0.46, 32, (*BONEC, a))
    else:
        # piano + rod held in the teeth
        x0, y0 = W * 0.50, H * 0.40
        _rrect(c, x0, y0, 700, 260, 20); c.set_source_rgba(0.10, 0.08, 0.08, a); c.fill()
        for k in range(14):
            c.rectangle(x0 + 20 + 48 * k, y0 + 260, 44, 110); c.set_source_rgba(*WHITE, a); c.fill()
        cx, cy, s = W * 0.22, H * 0.44, 1.2
        _head(c, cx, cy, s, a, skull=0.5)
        mx, my = _P(cx, cy, s, MOUTH)
        c.set_source_rgba(0.55, 0.42, 0.30, a); c.set_line_width(12); c.move_to(mx - 20, my); c.line_to(x0 + 30, y0 + 60); c.stroke()
        for k in range(10):
            f = ((lt * 1.0 + k / 10.0) % 1.0)
            c.arc(lerp(x0 + 30, mx - 20, f), lerp(y0 + 60, my, f), 8, 0, 2 * math.pi); c.set_source_rgba(*BONEC, a); c.fill()
        if labels:
            _t(c, "BEETHOVEN'S ROD (AS THE STORY GOES)", W / 2, H * 0.12, 46, (*sc.INK, a))


# ------------------------------------------------------------------ vtips / vrecap
TROWS = [("RECORD YOURSELF", "a minute a day, on a good microphone"),
         ("PLAY IT BACK, OFTEN", "the strangeness fades with exposure"),
         ("LISTEN ON HEADPHONES", "not a tiny phone speaker"),
         ("REMEMBER", "everyone else already knows this voice")]
RECROWS = [("TWO ROADS TO YOUR EAR", "air from your mouth, and vibrations through your skull"),
           ("BONE ADDS BASS", "so you sound deeper and fuller to yourself"),
           ("YOUR EARS TURN YOU DOWN", "a tiny muscle tightens while you speak"),
           ("A RECORDING IS AIR ONLY", "closer to what everyone else hears")]


def _rows(c, lt, title, rows, upto, key):
    acc = sc.pal(key)[1]
    rows = rows[:upto] if upto else rows
    x0, y0, rh = W * 0.14, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    _t(c, title, x0, y0 - 30, 40, (*sc.INK, a), align="l")
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i)) if (upto is None or i == len(rows) - 1) else a
        if q <= 0: continue
        y = y0 + 30 + rh * i
        _rrect(c, x0, y, 86, 86, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 43, y + 62, 54, (*acc, q))
        _t(c, h1, x0 + 130, y + 46, 48, (*sc.INK, q), align="l")
        _b(c, h2, x0 + 130, y + 90, 30, (*sc.SUB, q), align="l")


def vtips(c, lt, dur, key="payoff", labels=True, upto=None):
    _rows(c, lt, "HOW TO MAKE PEACE WITH YOUR VOICE", TROWS, upto, key)


def vrecap(c, lt, dur, key="payoff", labels=True, upto=None):
    _rows(c, lt, "WHY YOUR VOICE SOUNDS WEIRD ON RECORDINGS", RECROWS, upto, key)


VIZ = {"recorder": recorder, "voicehead": voicehead, "folds": folds, "speeds": speeds, "spectrum": spectrum,
       "reflex": reflex, "plugtest": plugtest, "selfmirror": mirror, "study": study, "canal": canal,
       "bonephones": bonephones, "vtips": vtips, "vrecap": vrecap}
