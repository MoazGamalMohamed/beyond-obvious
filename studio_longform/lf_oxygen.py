# -*- coding: utf-8 -*-
"""Oxygen-for-5-seconds visuals drawn in cairo (used by topics/oxygen.py via viz=..., options in vopt={...}).

  clock5    - a 5-second countdown ring. vopt done=True: the ring completes and "OXYGEN RETURNS".
  flames    - a row of flames (candle, campfire, gas ring, forest fire). vopt out=True: all go out together.
  atoms     - O2 molecules drifting among N2; they vanish. vopt tease=True: "GAS ... OR EVERY ATOM?"
  airmix    - a 100-dot grid of air: 78 nitrogen, 21 oxygen, 1 argon. vopt gone=True: the 21 vanish, pressure gauge
              1013 -> ~800 hPa.
  ear       - an ear cross-section: the eardrum bulges outwards as outside pressure drops ("POP").
  lungs     - lungs with oxygen leaving the air sacs, blood still red. vopt timer=True: pilots' ~15 s vs our 5 s.
  engines   - a jet engine with flame, going out. vopt relight=True: relight checklist, flame returns.
  grid      - a power-station turbine and a light bulb. vopt spin=True: the turbine keeps spinning; the bulb flickers.
  myths     - three claim cards (concrete crumbles / metal welds / sky goes black), each stamped FALSE. vopt upto=N.
  ozone     - Earth's limb with the ozone layer blocking UV arrows. vopt open=True: the layer vanishes, UV gets through,
              "5 s" vs "minutes to burn".
  pies      - three bars: Earth's crust ~46 %, water ~89 %, your body ~65 % oxygen by weight. vopt upto=N.
  seagas    - an ocean surface turning into rising hydrogen bubbles.
  crumble   - a block of rock (silicon-oxygen lattice) falling apart. vopt city=True: buildings sink into dust.
  rocketmix - H2 and O2 molecules mixed. vopt flash=True: a flash and water droplets forming.
  versus    - two columns: "GAS ONLY: a scare" vs "EVERY ATOM: the end".
  history   - oxygen in the air over 4.5 billion years. vopt upto=1 early Earth only, 2 adds the Great Oxidation Event
              and red-striped rock.
  orecap    - recap rows. vopt upto=N.
Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

O2C = (0.44, 0.89, 1.00)      # oxygen cyan
N2C = (0.62, 0.66, 0.80)      # nitrogen grey-blue
ARC = (0.80, 0.62, 1.00)      # argon violet
H2C = (1.00, 0.80, 0.40)      # hydrogen amber
FIRE = (1.00, 0.60, 0.25)
FIRE2 = (1.00, 0.85, 0.35)
RED = (1.00, 0.36, 0.36)
GREEN = (0.49, 0.89, 0.63)
UV = (0.75, 0.45, 1.00)
WHITE = (0.96, 0.97, 1.00)
GREY = (0.60, 0.64, 0.72)
ROCK = (0.55, 0.50, 0.46)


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


def _mol(c, x, y, r, col, a, ang=0.0, two=True):
    """A two-atom molecule (or single atom)."""
    if a <= 0: return
    dx, dy = r * 0.75 * math.cos(ang), r * 0.75 * math.sin(ang)
    pts = [(x - dx, y - dy), (x + dx, y + dy)] if two else [(x, y)]
    for px, py in pts:
        g = cairo.RadialGradient(px - r * 0.3, py - r * 0.3, r * 0.1, px, py, r)
        g.add_color_stop_rgba(0, min(1, col[0] + 0.3), min(1, col[1] + 0.3), min(1, col[2] + 0.3), a)
        g.add_color_stop_rgba(1, col[0] * 0.6, col[1] * 0.6, col[2] * 0.6, a)
        c.arc(px, py, r, 0, 2 * math.pi); c.set_source(g); c.fill()


def _flame(c, x, y, s, a, lt, seed=0):
    if a <= 0: return
    fl = 1 + 0.08 * math.sin(lt * 11 + seed) + 0.05 * math.sin(lt * 17 + seed * 2)
    for col, k in ((FIRE, 1.0), (FIRE2, 0.6)):
        c.save(); c.translate(x, y); c.scale(s * k, s * k * fl)
        c.new_path(); c.move_to(0, 0)
        c.curve_to(-60, -10, -50, -90, 0, -170 + 10 * math.sin(lt * 9 + seed))
        c.curve_to(50, -90, 60, -10, 0, 0); c.close_path()
        c.set_source_rgba(*col, a); c.fill(); c.restore()
    _glow(c, x, y - 60 * s, 140 * s, FIRE, 0.45 * a)


def _smoke(c, x, y, s, a, lt):
    if a <= 0: return
    for k in range(5):
        f = ((lt * 0.4 + k / 5.0) % 1.0)
        c.arc(x + 20 * math.sin(lt + k) * s, y - 40 * s - 200 * s * f, (14 + 30 * f) * s, 0, 2 * math.pi)
        c.set_source_rgba(0.6, 0.62, 0.66, 0.35 * a * (1 - f)); c.fill()


def _stars(c, a, seed=3, n=120):
    rng = random.Random(seed)
    for k in range(n):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H * 0.8), rng.uniform(0.8, 2.2)
        c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a * rng.uniform(0.3, 0.9)); c.fill()


# ------------------------------------------------------------------ clock5
def clock5(c, lt, dur, key="cold", labels=True, done=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy, r = W * 0.5, H * 0.42, 260
    c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.10 * a); c.set_line_width(36); c.stroke()
    f = 1.0 if done else clamp(lt / max(dur, 1.0), 0, 1)
    c.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * f); c.set_source_rgba(*O2C, a); c.set_line_width(36); c.set_line_cap(1); c.stroke()
    n = 5 - int(5 * f) if not done else 0
    _t(c, str(max(n, 0)), cx, cy + 90, 260, (*WHITE, a))
    if labels:
        if done:
            q = ease_out(prog(lt, 0.3, 1.0))
            _glow(c, cx, cy, 420, O2C, 0.4 * q * a)
            _t(c, "OXYGEN RETURNS", cx, cy + r + 110, 60, (*O2C, q * a))
        else:
            _t(c, "SECONDS WITHOUT OXYGEN", cx, cy + r + 110, 52, (*sc.INK, a))


# ------------------------------------------------------------------ flames
FLAMES = [("CANDLE", 0.45), ("CAMPFIRE", 1.0), ("GAS STOVE", 0.55), ("FOREST FIRE", 1.3)]


def flames(c, lt, dur, key="week", labels=True, out=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    off = ease(prog(lt, 1.2, 1.5)) if out else 0.0
    base = H * 0.66
    for i, (name, s) in enumerate(FLAMES):
        x = W * (0.16 + 0.226 * i)
        if i == 0:
            _rrect(c, x - 24, base - 4, 48, 150, 10); c.set_source_rgba(0.95, 0.92, 0.85, a); c.fill()
            fy = base - 4
        elif i == 1:
            for k in (-1, 1):
                c.save(); c.translate(x, base + 70); c.rotate(k * 0.35)
                _rrect(c, -110, -14, 220, 28, 10); c.set_source_rgba(0.45, 0.28, 0.16, a); c.fill(); c.restore()
            fy = base + 60
        elif i == 2:
            _rrect(c, x - 130, base + 40, 260, 40, 10); c.set_source_rgba(0.30, 0.32, 0.36, a); c.fill()
            fy = base + 40
            for k in range(-3, 4):
                _flame(c, x + k * 30, fy, 0.18, a * (1 - off) * 0.9, lt, seed=k)
            if out: _smoke(c, x, fy, 0.6, off * a, lt)
            if labels: _t(c, name, x, base + 215, 34, (*sc.INK, a))
            continue
        else:
            for k in range(4):
                tx = x - 120 + k * 80
                c.new_path(); c.move_to(tx, base + 90); c.line_to(tx - 34, base + 90); c.line_to(tx - 17, base - 60); c.close_path()
                c.set_source_rgba(0.12, 0.25, 0.16, a); c.fill()
            fy = base + 90
        _flame(c, x, fy, s, a * (1 - off), lt, seed=i)
        if out: _smoke(c, x, fy - 20, s, off * a, lt)
        if labels: _t(c, name, x, base + 215, 34, (*sc.INK, a))
    if labels and out:
        _t(c, "ALL OUT, AT ONCE", W / 2, H * 0.14, 64, (*O2C, off * a))


# ------------------------------------------------------------------ atoms
def atoms(c, lt, dur, key="cold", labels=True, tease=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    rnd = random.Random(31)
    fade = ease(prog(lt, 1.0, 2.0))
    for i in range(70):
        x0 = rnd.uniform(0, W); y0 = rnd.uniform(H * 0.05, H * 0.78); vx = rnd.uniform(-40, 40); vy = rnd.uniform(-20, 20)
        x = (x0 + vx * lt) % W; y = H * 0.05 + ((y0 - H * 0.05 + vy * lt) % (H * 0.73))
        is_o = i % 5 == 0
        col = O2C if is_o else N2C
        alpha = a * (1 - fade) if is_o else a * 0.8
        _mol(c, x, y, 16, col, alpha, ang=lt * 0.8 + i)
        if is_o and 0 < fade < 1:
            _glow(c, x, y, 60, O2C, (1 - abs(fade - 0.5) * 2) * a)
    if labels:
        if tease:
            q = ease_out(prog(lt, 1.6, 2.2))
            _rrect(c, W * 0.20, H * 0.30, W * 0.60, 220, 40); c.set_source_rgba(0, 0, 0, 0.55 * q * a); c.fill()
            _t(c, "JUST THE GAS?", W * 0.5, H * 0.30 + 90, 64, (*O2C, q * a))
            _t(c, "OR EVERY ATOM?", W * 0.5, H * 0.30 + 175, 64, (*RED, q * a))
        else:
            _t(c, "EVERY OXYGEN ATOM, EVERYWHERE", W / 2, H * 0.10, 52, (*O2C, a))


# ------------------------------------------------------------------ airmix
def airmix(c, lt, dur, key="hour", labels=True, gone=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, y0, s = W * 0.10, H * 0.14, 62
    vanish = ease(prog(lt, 0.8, 1.6)) if gone else 0.0
    for i in range(100):
        r, k = divmod(i, 10)
        x = x0 + k * s; y = y0 + r * s
        if i < 78: col, al = N2C, a
        elif i < 99: col, al = O2C, a * (1 - vanish)
        else: col, al = ARC, a
        _mol(c, x, y, 20, col, al, ang=0.6)
    if labels:
        lx = W * 0.62
        _t(c, "NITROGEN  78%", lx, H * 0.22, 54, (*N2C, a), align="l")
        _t(c, "OXYGEN  21%", lx, H * 0.32, 54, (*O2C, a * (1 - 0.7 * vanish)), align="l")
        _t(c, "ARGON + OTHERS  ~1%", lx, H * 0.42, 40, (*ARC, a), align="l")
    if gone:
        q = ease_out(prog(lt, 1.4, 2.2))
        gx, gy, gr = W * 0.74, H * 0.64, 120
        c.arc(gx, gy, gr, math.pi, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.12 * q * a); c.set_line_width(26); c.stroke()
        f = lerp(1013, 800, ease(prog(lt, 1.6, 2.6)))
        ang = math.pi + math.pi * (f - 600) / 600
        _arrow(c, gx, gy, gx + (gr - 20) * math.cos(ang), gy + (gr - 20) * math.sin(ang), O2C, q * a, lw=8)
        _t(c, "%d hPa" % round(f, -1), gx, gy + 70, 50, (*WHITE, q * a))
        _b(c, "air pressure", gx, gy + 112, 30, (*sc.SUB, q * a))


# ------------------------------------------------------------------ ear
def ear(c, lt, dur, key="hour", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy = W * 0.46, H * 0.44
    # ear canal (left) -> eardrum -> middle ear (right) -> tube down to the throat
    _rrect(c, cx - 560, cy - 70, 520, 140, 60); c.set_source_rgba(0.90, 0.66, 0.56, a); c.fill()
    c.arc(cx + 160, cy, 200, 0, 2 * math.pi); c.set_source_rgba(0.35, 0.16, 0.18, a); c.fill()
    c.save(); c.translate(cx + 160, cy + 150); c.rotate(0.5)
    _rrect(c, -24, 0, 48, 260, 24); c.set_source_rgba(0.35, 0.16, 0.18, a); c.fill(); c.restore()
    bulge = ease(prog(lt, 0.6, 1.4)) * (1 - 0.7 * ease(prog(lt, 3.0, 3.6)))
    c.new_path(); c.move_to(cx - 40, cy - 150); c.curve_to(cx - 40 - 120 * bulge, cy - 60, cx - 40 - 120 * bulge, cy + 60, cx - 40, cy + 150)
    c.set_source_rgba(1.0, 0.85, 0.70, a); c.set_line_width(12); c.stroke()
    for k in range(3):
        f = ((lt * 0.8 + k / 3.0) % 1.0)
        _arrow(c, cx + 100, cy - 60 + 60 * k, cx + 100 - 160 * f * bulge - 10, cy - 60 + 60 * k, O2C, a * bulge * (1 - f), lw=5, head=16)
    if labels:
        _b(c, "outside", cx - 420, cy - 110, 32, (*sc.SUB, a))
        _b(c, "air trapped inside", cx + 160, cy - 230, 32, (*sc.SUB, a))
        _t(c, "EARDRUM", cx - 40, cy + 220, 40, (*sc.INK, a))
        q = ease_out(prog(lt, 3.0, 3.4))
        c.save(); c.translate(W * 0.80, H * 0.22); c.rotate(math.radians(-8)); c.scale(0.7 + 0.3 * q, 0.7 + 0.3 * q)
        _t(c, "POP!", 0, 0, 150, (*O2C, q * a)); c.restore()


# ------------------------------------------------------------------ lungs
def lungs(c, lt, dur, key="hour", labels=True, timer=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy = W * (0.32 if timer else 0.5), H * 0.44
    for side in (-1, 1):
        c.save(); c.translate(cx + side * 130, cy); c.scale(side, 1)
        c.new_path(); c.move_to(-20, -220); c.curve_to(150, -230, 200, 60, 170, 230); c.curve_to(110, 260, 20, 240, -10, 200)
        c.curve_to(-30, 80, -30, -100, -20, -220); c.close_path()
        c.set_source_rgba(0.95, 0.55, 0.60, 0.85 * a); c.fill(); c.restore()
    c.rectangle(cx - 16, cy - 360, 32, 160); c.set_source_rgba(0.85, 0.80, 0.80, a); c.fill()
    rnd = random.Random(12)
    for i in range(16):
        x = cx + rnd.choice((-1, 1)) * rnd.uniform(60, 230); y = cy + rnd.uniform(-150, 200)
        f = ((lt * 0.6 + rnd.uniform(0, 1)) % 1.0)
        _mol(c, x + 80 * f * (1 if x > cx else -1), y - 60 * f, 9, O2C, a * (1 - f), ang=i)
    # blood vessel stays red
    c.new_path(); c.move_to(cx - 40, cy + 300)
    c.curve_to(cx - 200, cy + 260, cx - 260, cy + 120, cx - 200, cy - 20)
    c.set_source_rgba(0.85, 0.12, 0.18, a); c.set_line_width(16); c.stroke()
    if labels:
        _t(c, "BLOOD STILL CARRIES OXYGEN", cx, cy + 360, 40, (0.95, 0.35, 0.40, a))
    if timer:
        q = ease_out(prog(lt, 0.6, 1.4))
        x0, y0 = W * 0.60, H * 0.30
        for k, (lab, sec, col) in enumerate((("PILOTS, LOST CABIN PRESSURE", 15, GREY), ("OUR WHAT IF", 5, O2C))):
            y = y0 + 220 * k
            _b(c, lab, x0, y - 30, 32, (*sc.SUB, q * a), align="l")
            w = 640 * sec / 15.0 * ease(prog(lt, 0.8 + 0.4 * k, 1.8 + 0.4 * k))
            _rrect(c, x0, y, max(w, 1), 70, 20); c.set_source_rgba(*col, q * a); c.fill()
            _t(c, ("15+ s" if sec == 15 else "5 s"), x0 + max(w, 1) + 20, y + 54, 48, (*col, q * a), align="l")


# ------------------------------------------------------------------ engines
def engines(c, lt, dur, key="week", labels=True, relight=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy = W * 0.42, H * 0.40
    # sky + clouds sliding
    for k in range(5):
        x = (W + 300) - ((lt * 140 + k * 420) % (W + 600))
        c.save(); c.translate(x, H * 0.15 + 120 * (k % 3)); c.scale(1.8, 0.7); c.arc(0, 0, 80, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(1, 1, 1, 0.10 * a); c.fill()
    # engine body
    _rrect(c, cx - 300, cy - 110, 520, 220, 100); c.set_source_rgba(0.78, 0.80, 0.84, a); c.fill()
    c.save(); c.translate(cx - 300, cy); c.scale(0.4, 1.0); c.arc(0, 0, 110, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.15, 0.17, 0.22, a); c.fill()
    spin = lt * (2.0 if relight else 6.0 * (1 - ease(prog(lt, 0.5, 2.5))) + 0.6)
    for k in range(8):
        ang = spin + k * math.pi / 4
        c.move_to(cx - 300, cy); c.line_to(cx - 300 + 40 * math.cos(ang), cy + 100 * math.sin(ang))
    c.set_source_rgba(0.75, 0.78, 0.84, a); c.set_line_width(5); c.stroke()
    if relight:
        on = ease(prog(lt, 2.0, 2.6))
    else:
        on = 1 - ease(prog(lt, 0.4, 0.8))
    for k in range(3):
        L = (220 + 40 * math.sin(lt * 20 + k)) * on
        c.save(); c.translate(cx + 220, cy); c.scale(1.0, 0.35 - 0.08 * k)
        g = cairo.LinearGradient(0, 0, L, 0)
        g.add_color_stop_rgba(0, *FIRE2, 0.9 * a * on); g.add_color_stop_rgba(1, *FIRE, 0.0)
        c.arc(0, 0, max(L, 1), -0.5, 0.5); c.line_to(0, 0); c.close_path(); c.set_source(g); c.fill(); c.restore()
    if labels:
        _t(c, "JET ENGINE", cx - 40, cy - 150, 44, (*sc.INK, a))
        if relight:
            _rrect(c, W * 0.66, H * 0.16, 560, 300, 30); c.set_source_rgba(0, 0, 0, 0.55 * a); c.fill()
            _t(c, "RELIGHT CHECKLIST", W * 0.66 + 280, H * 0.16 + 70, 40, (*FIRE2, a))
            for k, line in enumerate(("Glide", "Ignition ON", "Relight")):
                q = ease_out(prog(lt, 0.6 + 0.5 * k, 1.0 + 0.5 * k))
                _b(c, ("[x]  " if q > 0.5 else "[ ]  ") + line, W * 0.66 + 60, H * 0.16 + 140 + 54 * k, 34, (*sc.INK, a), align="l")
            _t(c, "BACK ON", cx + 400, cy + 200, 52, (*FIRE2, on * a))
        else:
            _t(c, "FLAME OUT", cx + 400, cy + 200, 56, (*RED, (1 - on) * a))


# ------------------------------------------------------------------ grid
def grid(c, lt, dur, key="week", labels=True, spin=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    tx, ty = W * 0.30, H * 0.44
    # turbine wheel
    rot = lt * (3.0 if spin else 3.0 * (1 - 0.15 * ease(prog(lt, 0.5, 3.0))))
    c.arc(tx, ty, 230, 0, 2 * math.pi); c.set_source_rgba(0.20, 0.22, 0.28, a); c.fill()
    for k in range(12):
        ang = rot + k * math.pi / 6
        c.save(); c.translate(tx, ty); c.rotate(ang)
        c.new_path(); c.move_to(30, -12); c.line_to(210, -40); c.line_to(210, 10); c.line_to(30, 12); c.close_path()
        c.set_source_rgba(0.70, 0.74, 0.82, a); c.fill(); c.restore()
    c.arc(tx, ty, 40, 0, 2 * math.pi); c.set_source_rgba(0.9, 0.9, 0.95, a); c.fill()
    # burner under it
    if not spin:
        out = ease(prog(lt, 0.5, 0.9))
        for k in range(-2, 3):
            _flame(c, tx + k * 60, ty + 330, 0.30, a * (1 - out), lt, seed=k)
    # bulb
    bx, by = W * 0.72, H * 0.40
    flick = 1.0
    if spin:
        f = lt % 3.0
        flick = 0.55 + 0.45 * (1 if f > 0.5 else abs(math.sin(lt * 30)))
    _glow(c, bx, by, 260, FIRE2, 0.55 * flick * a)
    c.arc(bx, by, 90, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.95, 0.70, flick * a); c.fill()
    _rrect(c, bx - 40, by + 80, 80, 70, 10); c.set_source_rgba(0.6, 0.62, 0.66, a); c.fill()
    if labels:
        if spin:
            _t(c, "KEEPS SPINNING", tx, ty - 290, 48, (*O2C, a))
            _t(c, "FLICKER", bx, by + 230, 48, (*FIRE2, a))
        else:
            _t(c, "~6 IN 10", tx, ty - 290, 64, (*FIRE, a))
            _b(c, "units of the world's power come from burning fuel", tx, ty - 236, 30, (*sc.INK, a))


# ------------------------------------------------------------------ myths
MYTHS = [("CONCRETE CRUMBLES", "its oxygen is locked in the minerals"),
         ("METAL WELDS ITSELF", "every metal keeps its oxide skin"),
         ("THE SKY GOES BLACK", "nitrogen keeps it blue, just paler")]


def myths(c, lt, dur, key="year", labels=True, upto=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "THREE CLAIMS FROM THE INTERNET", W / 2, H * 0.10, 48, (*sc.INK, a))
    n = len(MYTHS) if upto is None else upto
    for i, (claim, why) in enumerate(MYTHS):
        x = W * (0.20 + 0.30 * i); y = H * 0.20
        _rrect(c, x - 250, y, 500, 520, 36); c.set_source_rgba(0.06, 0.07, 0.12, 0.85 * a); c.fill_preserve()
        c.set_source_rgba(*GREY, 0.5 * a); c.set_line_width(3); c.stroke()
        if labels: _t(c, claim, x, y + 90, 40, (*sc.INK, a))
        # little picture
        px, py = x, y + 230
        if i == 0:
            for r in range(3):
                for k in range(4):
                    _rrect(c, px - 160 + k * 82, py - 60 + r * 46, 76, 40, 4); c.set_source_rgba(*ROCK, a); c.fill()
        elif i == 1:
            for k in (-1, 1):
                _rrect(c, px - 140 + (k + 1) * 90, py - 40, 120, 80, 12); c.set_source_rgba(0.72, 0.74, 0.78, a); c.fill()
        else:
            g = cairo.LinearGradient(0, py - 80, 0, py + 80)
            g.add_color_stop_rgba(0, 0.35, 0.60, 0.95, a); g.add_color_stop_rgba(1, 0.70, 0.85, 1.0, a)
            _rrect(c, px - 160, py - 80, 320, 160, 20); c.set_source(g); c.fill()
        if i < n:
            q = ease_out(prog(lt, 0.4, 1.0)) if (upto is not None and i == n - 1) else a
            c.save(); c.translate(x, y + 360); c.rotate(math.radians(-10)); c.scale(0.8 + 0.2 * q, 0.8 + 0.2 * q)
            _rrect(c, -150, -50, 300, 100, 14); c.set_source_rgba(*RED, q * a); c.set_line_width(8); c.stroke()
            _t(c, "FALSE", 0, 30, 76, (*RED, q * a)); c.restore()
            if labels: _b(c, why, x, y + 470, 26, (*sc.SUB, q * a))


# ------------------------------------------------------------------ ozone
def ozone(c, lt, dur, key="year", labels=True, open=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 0.5 * a, seed=9)
    cx, cy, R = W * 0.5, H * 1.55, H * 1.05
    c.arc(cx, cy, R, 0, 2 * math.pi); c.set_source_rgba(0.10, 0.30, 0.55, a); c.fill()
    c.arc(cx, cy, R + 40, math.pi, 2 * math.pi); c.set_source_rgba(0.45, 0.75, 1.0, 0.18 * a); c.set_line_width(80); c.stroke()
    gone = ease(prog(lt, 0.6, 1.4)) if open else 0.0
    c.arc(cx, cy, R + 95, math.pi, 2 * math.pi); c.set_source_rgba(*O2C, 0.75 * a * (1 - gone)); c.set_line_width(22); c.stroke()
    for k in range(7):
        x = W * (0.14 + 0.12 * k)
        f = ((lt * 0.7 + k / 7.0) % 1.0)
        top = H * 0.02
        stop = H * 0.32 if gone < 0.5 else H * 0.60
        y = lerp(top, stop, f)
        c.new_path()
        for j in range(20):
            yy = lerp(top, y, j / 19.0)
            c.line_to(x + 14 * math.sin(j * 1.4 + lt * 6), yy)
        c.set_source_rgba(*UV, a * 0.85); c.set_line_width(5); c.stroke()
    if labels:
        _t(c, "OZONE LAYER", W * 0.86, H * 0.36, 40, (*O2C, a * (1 - gone)), align="r")
        _t(c, "ULTRAVIOLET", W * 0.08, H * 0.10, 40, (*UV, a), align="l")
        if open:
            q = ease_out(prog(lt, 1.6, 2.4))
            _rrect(c, W * 0.30, H * 0.62, W * 0.40, 150, 30); c.set_source_rgba(0, 0, 0, 0.6 * q * a); c.fill()
            _t(c, "5 SECONDS  vs  MINUTES TO BURN", W * 0.5, H * 0.62 + 95, 48, (*WHITE, q * a))


# ------------------------------------------------------------------ pies (bars)
PIES = [("EARTH'S CRUST", 46, ROCK), ("WATER", 89, (0.35, 0.65, 1.0)), ("YOUR BODY", 65, (0.95, 0.60, 0.60))]


def pies(c, lt, dur, key="k1000", labels=True, upto=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = PIES[:upto] if upto else PIES
    x0, y0, bw = W * 0.30, H * 0.20, W * 0.52
    if labels: _t(c, "HOW MUCH IS OXYGEN? (BY WEIGHT)", W / 2, H * 0.10, 44, (*sc.INK, a))
    for i, (lab, pct, col) in enumerate(rows):
        new = upto is not None and i >= (1 if upto == 3 and i > 0 else upto - 1)
        q = ease_out(prog(lt, 0.3 + 0.5 * (i - (1 if upto == 3 else 0)), 1.1 + 0.5 * (i - (1 if upto == 3 else 0)))) if new else a
        y = y0 + 190 * i
        _rrect(c, x0, y, bw, 110, 24); c.set_source_rgba(*col, 0.35 * a); c.fill()
        w = bw * pct / 100.0 * q
        _rrect(c, x0, y, max(w, 1), 110, 24); c.set_source_rgba(*O2C, a); c.fill()
        if labels:
            _t(c, lab, x0 - 30, y + 74, 44, (*sc.INK, a), align="r")
            _t(c, "%d%%" % pct, x0 + max(w, 1) - 20, y + 80, 64, (0.04, 0.10, 0.16, q * a), align="r")


# ------------------------------------------------------------------ seagas
def seagas(c, lt, dur, key="k1000", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    turn = ease(prog(lt, 0.6, 3.0))
    lvl = lerp(H * 0.45, H * 0.80, turn)
    c.new_path(); c.move_to(0, lvl)
    for x in range(0, W + 1, 30): c.line_to(x, lvl + 14 * math.sin(x * 0.01 + lt * 2))
    c.line_to(W, H); c.line_to(0, H); c.close_path()
    c.set_source_rgba(0.12, 0.38, 0.70, a); c.fill()
    rnd = random.Random(17)
    for i in range(90):
        x = rnd.uniform(0, W); ph = rnd.uniform(0, 1)
        f = (lt * 0.35 + ph) % 1.0
        y = lerp(lvl, H * 0.02, f)
        if rnd.random() < turn:
            _mol(c, x + 20 * math.sin(lt + i), y, 12, H2C, a * (1 - f) * 0.9, ang=i + lt)
    if labels:
        _t(c, "WATER  ->  HYDROGEN GAS", W / 2, H * 0.12, 56, (*H2C, turn * a))


# ------------------------------------------------------------------ crumble
def crumble(c, lt, dur, key="k1000", labels=True, city=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    f = ease(prog(lt, 0.8, 3.0))
    rnd = random.Random(5)
    if city:
        ground = H * 0.62
        for i in range(9):
            x = W * 0.08 + i * 200; h = rnd.uniform(180, 420)
            sink = f * (h + 40) * rnd.uniform(0.6, 1.0)
            c.save(); c.rectangle(0, 0, W, ground); c.clip()
            c.rectangle(x, ground - h + sink, 150, h); c.set_source_rgba(0.30, 0.34, 0.44, a); c.fill()
            for k in range(int(h / 50)):
                c.rectangle(x + 20, ground - h + sink + 20 + k * 50, 110, 20); c.set_source_rgba(1.0, 0.85, 0.5, 0.5 * a); c.fill()
            c.restore()
    else:
        ground = H * 0.20
    # rock lattice / dust
    for i in range(260):
        gx = (i % 26) * 70 + 30; gy = ground + 30 + (i // 26) * 32
        if gy > H * 0.80: continue
        dx = rnd.uniform(-1, 1) * 120 * f; dy = rnd.uniform(0, 1) * 160 * f
        r = lerp(14, 5, f)
        col = (0.55, 0.50, 0.46) if (i % 3) else O2C
        alpha = a * (1 - f) if col == O2C else a
        c.arc(gx + dx, gy + dy, r, 0, 2 * math.pi); c.set_source_rgba(*col, alpha); c.fill()
    if labels:
        _t(c, "SOLID ROCK  ->  LOOSE DUST", W / 2, H * 0.10, 52, (*sc.INK, a))


# ------------------------------------------------------------------ rocketmix
def rocketmix(c, lt, dur, key="million", labels=True, flash=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    rnd = random.Random(23)
    bang = ease(prog(lt, 1.0, 1.4)) if flash else 0.0
    for i in range(80):
        x = (rnd.uniform(0, W) + 30 * math.sin(lt * 0.7 + i)) % W; y = rnd.uniform(H * 0.06, H * 0.78)
        col = O2C if i % 3 == 0 else H2C
        if flash and bang > 0.5:
            c.arc(x, y, 9, 0, 2 * math.pi); c.set_source_rgba(0.55, 0.80, 1.0, a * 0.8); c.fill()
        else:
            _mol(c, x, y, 14, col, a, ang=lt + i)
    if flash:
        _glow(c, W / 2, H * 0.42, 1200 * bang, (1.0, 0.95, 0.80), a * (1 - abs(bang - 0.5) * 1.6))
    if labels:
        if flash:
            _t(c, "BACK TO WATER, IN A FLASH", W / 2, H * 0.12, 56, (*WHITE, ease_out(prog(lt, 1.6, 2.2)) * a))
        else:
            _t(c, "HYDROGEN + OXYGEN = ROCKET FUEL", W / 2, H * 0.12, 54, (*H2C, a))


# ------------------------------------------------------------------ versus
def versus(c, lt, dur, key="million", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    for i, (head, lines, col) in enumerate((("GAS ONLY", ("ears pop", "every flame goes out", "a strange five seconds"), O2C),
                                             ("EVERY ATOM", ("oceans become gas", "rock turns to dust", "the end of the world"), RED))):
        q = ease_out(prog(lt, 0.3 + 0.8 * i, 1.0 + 0.8 * i))
        x = W * (0.29 + 0.42 * i)
        _rrect(c, x - 330, H * 0.14, 660, 560, 40); c.set_source_rgba(*col, 0.12 * q * a); c.fill_preserve()
        c.set_source_rgba(*col, q * a); c.set_line_width(5); c.stroke()
        _t(c, head, x, H * 0.14 + 110, 72, (*col, q * a))
        for k, ln in enumerate(lines):
            _b(c, ln, x, H * 0.14 + 240 + 90 * k, 40, (*sc.INK, q * a))
    _t(c, "VS", W / 2, H * 0.44, 64, (*WHITE, a))


# ------------------------------------------------------------------ history
def history(c, lt, dur, key="payoff", labels=True, upto=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, yb, yt = W * 0.12, W * 0.88, H * 0.70, H * 0.18
    c.set_source_rgba(*GREY, 0.8 * a); c.set_line_width(4); c.move_to(x0, yt); c.line_to(x0, yb); c.line_to(x1, yb); c.stroke()
    if labels:
        _b(c, "4.5 billion years ago", x0, yb + 50, 30, (*sc.SUB, a), align="l")
        _b(c, "today", x1, yb + 50, 30, (*sc.SUB, a), align="r")
        c.save(); c.translate(x0 - 40, (yt + yb) / 2); c.rotate(-math.pi / 2)
        _b(c, "OXYGEN IN THE AIR", 0, 0, 30, (*sc.SUB, a)); c.restore()
    goe = 1 - 2.4 / 4.5
    stop = 1.0 if (upto is None or upto >= 2) else goe
    q = ease(prog(lt, 0.3, 2.0))
    c.new_path()
    for i in range(201):
        f = i / 200.0 * stop
        if f > q * stop + 1e-6: break
        if f < goe: v = 0.02
        elif f < goe + 0.10: v = 0.02 + 0.10 * (f - goe) / 0.10
        elif f < 0.88: v = 0.12 + 0.05 * math.sin(f * 20)
        else: v = 0.12 + 0.88 * (f - 0.88) / 0.12 * 0.85
        (c.move_to if i == 0 else c.line_to)(lerp(x0, x1, f), lerp(yb, yt, v))
    c.set_source_rgba(*O2C, a); c.set_line_width(7); c.stroke()
    if labels:
        if upto == 1:
            _t(c, "ALMOST NONE", lerp(x0, x1, 0.25), yb - 60, 48, (*O2C, a))
        if upto is None or upto >= 2:
            gx = lerp(x0, x1, goe)
            c.set_source_rgba(*FIRE, a); c.set_line_width(3); c.move_to(gx, yt); c.line_to(gx, yb); c.stroke()
            _t(c, "GREAT OXIDATION EVENT", gx, yt - 20, 40, (*FIRE, a))
            _b(c, "~2.4 billion years ago", gx, yt + 26, 30, (*sc.INK, a))
            # red-striped rock
            for k in range(6):
                c.rectangle(W * 0.16, H * 0.24 + k * 34, 340, 34)
                c.set_source_rgba(*((0.70, 0.22, 0.18) if k % 2 == 0 else (0.30, 0.30, 0.34)), a); c.fill()
            _b(c, "banded iron rock", W * 0.16 + 170, H * 0.24 + 6 * 34 + 40, 30, (*sc.INK, a))


# ------------------------------------------------------------------ recap
RECROWS = [
    ("EVERY EAR POPS", "a fifth of the air vanishes: like jumping 2 km up"),
    ("EVERY FLAME GOES OUT", "fires, engines and burners stop together"),
    ("THE OZONE SHIELD FLICKERS", "but 5 s of UV is not enough to burn"),
    ("EVERY ATOM VERSION", "oceans, rock and two thirds of you are gone"),
]


def orecap(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = GREEN
    rows = RECROWS[:upto] if upto else RECROWS
    x0, y0, rh = W * 0.12, H * 0.14, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    _t(c, "FIVE SECONDS WITHOUT OXYGEN", x0, y0 - 10, 42, (*sc.INK, a), align="l")
    for i, (h1, h2) in enumerate(rows):
        first_new = 0 if upto else 3
        q = ease_out(prog(lt, 0.3 + 0.6 * (i - first_new), 0.8 + 0.6 * (i - first_new))) if i >= first_new else a
        if q <= 0: continue
        y = y0 + 30 + rh * i
        _rrect(c, x0, y, 86, 86, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 43, y + 62, 54, (*acc, q))
        _t(c, h1, x0 + 130, y + 46, 48, (*sc.INK, q), align="l")
        _b(c, h2, x0 + 130, y + 90, 30, (*sc.SUB, q), align="l")


VIZ = {"clock5": clock5, "flames": flames, "atoms": atoms, "airmix": airmix, "ear": ear, "lungs": lungs,
       "engines": engines, "grid": grid, "myths": myths, "ozone": ozone, "pies": pies, "seagas": seagas,
       "crumble": crumble, "rocketmix": rocketmix, "versus": versus, "history": history, "orecap": orecap}
