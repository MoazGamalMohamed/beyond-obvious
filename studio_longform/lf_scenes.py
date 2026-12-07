"""What If Lab long-form — cairo scene library (premium 16:9 motion graphics).

A small, reusable vocabulary of scenes + vector illustrations.  Everything is
drawn programmatically (no stock footage) in a consistent dark, cinematic
style with per-chapter accent palettes, kinetic typography, animated data
read-outs and a red-arrow attention cue.
"""
import math, re, cairo, numpy as np
from lf_core import W, H, clamp, prog, ease, ease_out, ease_in, ease_out_back, lerp

DISP, HEAD, BODY = "Anton", "Oswald", "Montserrat"

# ---------------------------------------------------------------- palettes
def _rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))

INK = _rgb("F4F7FB"); SUB = _rgb("9AA7B8")
PAL = {   # (deep bg tint, accent, accent2)
    "cold":   (_rgb("0a0f18"), _rgb("FFC24B"), _rgb("FF6B4A")),
    "hour":   (_rgb("07101c"), _rgb("4FC3FF"), _rgb("7FE7FF")),
    "week":   (_rgb("140a07"), _rgb("FF7A3C"), _rgb("FFC24B")),
    "year":   (_rgb("07140d"), _rgb("5BD892"), _rgb("B6F05E")),
    "c100":   (_rgb("0a1016"), _rgb("6FD0D6"), _rgb("9AD7E0")),
    "k1000":  (_rgb("130f08"), _rgb("E8B65A"), _rgb("F0D08A")),
    "million":(_rgb("0d0a18"), _rgb("B98CFF"), _rgb("7FA8FF")),
    "payoff": (_rgb("0a0d16"), _rgb("FFD86B"), _rgb("6FE0FF")),
}
def pal(key): return PAL.get(key, PAL["hour"])

# ---------------------------------------------------------------- text utils
def _face(c, font, bold=True):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)

_HAS = {}
def _glyph(c, font, bold, size, ch):
    """Select a face that really has this character: the display fonts (Anton, Oswald) lack Greek mu and
    Oswald lacks arrows, which cairo would draw as empty boxes. mu -> the micro sign (same shape, in Latin-1);
    anything still missing is drawn in Montserrat. Returns the character to draw."""
    if ch == "\u039c": ch = "\u00b5"      # str.upper() turns the micro sign into Greek capital Mu: no font has it
    if ch == "\u03bc" and font != BODY: ch = "\u00b5"
    _face(c, font, bold); c.set_font_size(size)
    key = (font, bold, ch)
    if key not in _HAS:
        try:
            g = c.get_scaled_font().text_to_glyphs(0, 0, ch, False)
            _HAS[key] = bool(g) and all(x.index != 0 for x in g)
        except Exception:
            _HAS[key] = True
    if not _HAS[key]:
        _face(c, BODY, True); c.set_font_size(size)
    return ch

_UNIT = re.compile(r"(?<=\d)(\s?)(µs|μs|ns|ms)\b", re.I)
def caps(s):
    """Upper-case for chips and titles, but keep time units readable: 45 µs, 59 ns (not µS / NS)."""
    out, last = [], 0
    for m in _UNIT.finditer(s):
        out.append(s[last:m.start()].upper()); out.append(m.group(1) + m.group(2).lower()); last = m.end()
    out.append(s[last:].upper())
    return "".join(out)

def tw(c, s, size, font=BODY, bold=True, track=0.0):
    w = 0.0
    for ch in s:
        w += c.text_extents(_glyph(c, font, bold, size, ch))[4]
    _face(c, font, bold); c.set_font_size(size)
    return w + track * max(0, len(s) - 1)

def text(c, s, x, y, size, font=BODY, rgba=INK, align="l", bold=True, track=0.0, alpha=1.0):
    _face(c, font, bold); c.set_font_size(size)
    width = tw(c, s, size, font, bold, track)
    if align == "c": x -= width / 2
    elif align == "r": x -= width
    col = rgba if len(rgba) == 4 else (*rgba, alpha)
    c.set_source_rgba(col[0], col[1], col[2], col[3] if len(col) == 4 else alpha)
    cx = x
    for ch in s:
        g = _glyph(c, font, bold, size, ch)
        c.move_to(cx, y); c.show_text(g)
        cx += c.text_extents(g)[4] + track
    _face(c, font, bold); c.set_font_size(size)
    return width

def wrap(c, s, size, font, maxw, bold=True):
    _face(c, font, bold); c.set_font_size(size)
    words, lines, cur = s.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if c.text_extents(test)[4] > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = test
    if cur: lines.append(cur)
    return lines

def block(c, s, cx, y, size, font=BODY, rgba=INK, maxw=1300, leading=1.22,
          align="c", bold=True, alpha=1.0):
    lines = s if isinstance(s, list) else wrap(c, s, size, font, maxw, bold)
    for i, ln in enumerate(lines):
        text(c, ln, cx, y + i * size * leading, size, font, rgba, align, bold, alpha=alpha)
    return len(lines) * size * leading

# ---------------------------------------------------------------- backdrop
def _stars(seed, n):
    r = np.random.default_rng(seed)
    return np.c_[r.random(n) * W, r.random(n) * H, r.random(n), r.random(n)]

def _blob(c, cx, cy, r, col, a):
    rg = cairo.RadialGradient(cx, cy, 0, cx, cy, r)
    rg.add_color_stop_rgba(0, col[0], col[1], col[2], a)
    rg.add_color_stop_rgba(1, col[0], col[1], col[2], 0.0)
    c.set_source(rg); c.arc(cx, cy, r, 0, 2 * math.pi); c.fill()

_STAR_CACHE = {}
def backdrop(c, key, t, seed=0, space=False):
    bg, acc, acc2 = pal(key)
    g = cairo.LinearGradient(0, 0, W, H)
    g.add_color_stop_rgb(0.0, bg[0] * 1.5, bg[1] * 1.5, bg[2] * 1.6)
    g.add_color_stop_rgb(1.0, bg[0] * 0.5, bg[1] * 0.5, bg[2] * 0.6)
    c.set_source(g); c.paint()
    # slow-drifting aurora blobs => every frame stays alive, even on text-only beats
    _blob(c, W * (0.30 + 0.10 * math.sin(t * 0.13)), H * (0.30 + 0.08 * math.cos(t * 0.11)),
          W * 0.44, acc, 0.075)
    _blob(c, W * (0.72 + 0.09 * math.cos(t * 0.10)), H * (0.66 + 0.07 * math.sin(t * 0.09)),
          W * 0.40, acc2, 0.06)
    # soft accent glow from below
    rg = cairo.RadialGradient(W * 0.5, H * 0.9, 60, W * 0.5, H * 0.9, W * 0.8)
    rg.add_color_stop_rgba(0, acc[0], acc[1], acc[2], 0.09)
    rg.add_color_stop_rgba(1, acc[0], acc[1], acc[2], 0.0)
    c.set_source(rg); c.paint()
    # drifting particles / stars
    n = 120 if space else 72
    if seed not in _STAR_CACHE: _STAR_CACHE[seed] = _stars(seed, 160)
    st = _STAR_CACHE[seed]
    for i in range(n):
        x, y, ph, sp = st[i]
        yy = (y + (t * (10 + 26 * sp))) % H if space else (y + math.sin(t * 0.5 + ph * 6) * 8) % H
        xx = (x + math.sin(t * 0.33 + ph * 6) * 22) % W
        tw_ = 0.5 + 0.5 * math.sin(t * (0.8 + sp) + ph * 6)
        rr = (1.7 if space else 1.3) * (0.5 + sp)
        c.set_source_rgba(INK[0], INK[1], INK[2], (0.55 if space else 0.30) * tw_)
        c.arc(xx, yy, rr, 0, 2 * math.pi); c.fill()
    vignette(c, 0.55)

def vignette(c, strength=0.5):
    rg = cairo.RadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, W * 0.72)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0)
    rg.add_color_stop_rgba(1, 0, 0, 0, strength)
    c.set_source(rg); c.paint()

# ---------------------------------------------------------------- overlays
BRAND = "WHAT IF LAB"     # set per film by build.py (never mixes brands)

def watermark(c):
    text(c, BRAND, W - 56, 72, 30, HEAD, (*INK, 0.5), align="r", track=3)

def progressbar(c, frac, chapters, active):
    y = H - 42; x0, x1 = 60, W - 60
    c.set_line_width(4); c.set_source_rgba(1, 1, 1, 0.14)
    c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    acc = pal(chapters[active][0])[1] if active < len(chapters) else INK
    c.set_source_rgba(*acc, 0.95)
    c.move_to(x0, y); c.line_to(lerp(x0, x1, clamp(frac)), y); c.stroke()
    n = len(chapters)
    for i, (k, _) in enumerate(chapters):
        xx = lerp(x0, x1, i / max(1, n - 1 if n > 1 else 1))
        on = i <= active
        col = pal(k)[1] if on else (0.5, 0.56, 0.66)
        c.set_source_rgba(*col, 0.95 if on else 0.5)
        c.arc(xx, y, 5.5 if i == active else 4, 0, 2 * math.pi); c.fill()

def chapter_label(c, idx, title, key):
    acc = pal(key)[1]
    text(c, f"CHAPTER {idx}", 60, H - 70, 22, HEAD, (*acc, 0.9), track=2)
    text(c, title.upper(), 60, H - 70 + 2, 22, HEAD, (*acc, 0.0))  # reserve
    text(c, title, 200, H - 70, 22, BODY, (*SUB, 0.9))

def red_arrow(c, x, y, ang, lt, size=150):
    a = ease_out_back(prog(lt, 0, 0.5))
    if a <= 0: return
    pulse = 1 + 0.06 * math.sin(lt * 7)
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(a * pulse, a * pulse)
    c.set_source_rgba(0.95, 0.15, 0.15, 0.95)
    c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-size, 0); c.line_to(size * 0.35, 0); c.stroke()
    c.move_to(size * 0.55, 0)
    c.line_to(size * 0.05, -46); c.line_to(size * 0.05, 46); c.close_path(); c.fill()
    c.restore()

# ---------------------------------------------------------------- kinetic title
def kinetic(c, s, cx, cy, size, lt, rgba=INK, font=DISP, maxw=1500, stagger=0.06, bold=True):
    lines = wrap(c, s, size, font, maxw, bold)
    total_h = len(lines) * size * 1.08
    y = cy - total_h / 2 + size * 0.82
    i = 0
    for ln in lines:
        words = ln.split()
        wsz = [tw(c, w, size, font, bold) for w in words]
        sp = tw(c, " ", size, font, bold)
        tot = sum(wsz) + sp * (len(words) - 1)
        x = cx - tot / 2
        for w, ww in zip(words, wsz):
            a = ease_out(prog(lt, i * stagger, i * stagger + 0.5))
            dy = (1 - a) * 40
            text(c, w, x, y + dy, size, font, (*rgba[:3], a), align="l", bold=bold)
            x += ww + sp; i += 1
        y += size * 1.08

# ---------------------------------------------------------------- number fmt
def fmt(v, kind="comma"):
    if kind == "sci":
        if v == 0: return "0"
        e = int(math.floor(math.log10(abs(v)))); m = v / 10 ** e
        return f"{m:.1f}×10^{e}"
    if kind == "year": return f"{int(round(v)):,}"
    if kind == "plus": return f"{int(round(v)):,}+"
    if kind == "comma": return f"{int(round(v)):,}"
    if kind == "dec1": return f"{v:.1f}"
    return str(v)

def counter(c, value, cx, cy, size, lt, dur, kind="comma", suffix="", rgba=INK, font=DISP):
    a = ease_out(prog(lt, 0.1, min(dur, 1.4)))
    cur = value * a
    s = fmt(cur if kind != "sci" else value, kind) + suffix
    if kind == "sci" and "^" in s:
        base, exp = s.split("^")
        text(c, base, cx, cy, size, font, rgba, align="c")
        bw = tw(c, base, size, font)
        text(c, exp, cx + bw / 2 + 12, cy - size * 0.42, size * 0.5, font, rgba, align="l")
    else:
        text(c, s, cx, cy, size, font, rgba, align="c")

# ---------------------------------------------------------------- illustrations
def earth(c, cx, cy, r, t, lights=False, dim=1.0):
    g = cairo.RadialGradient(cx - r * 0.3, cy - r * 0.3, r * 0.1, cx, cy, r)
    g.add_color_stop_rgb(0, 0.15 * dim, 0.34 * dim, 0.5 * dim)
    g.add_color_stop_rgb(1, 0.02 * dim, 0.07 * dim, 0.14 * dim)
    c.set_source(g); c.arc(cx, cy, r, 0, 2 * math.pi); c.fill()
    # continents (blobby)
    rng = np.random.default_rng(3)
    c.set_source_rgba(0.18 * dim, 0.42 * dim, 0.3 * dim, 0.9)
    for _ in range(7):
        a = rng.random() * 2 * math.pi; rr = rng.random() * r * 0.7
        x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        c.arc(x, y, r * (0.1 + rng.random() * 0.14), 0, 2 * math.pi); c.fill()
    if lights:
        rng = np.random.default_rng(9)
        for _ in range(90):
            a = rng.random() * 2 * math.pi; rr = rng.random() ** 0.5 * r * 0.95
            x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
            fl = 0.6 + 0.4 * math.sin(t * 3 + rr)
            c.set_source_rgba(1.0, 0.86, 0.5, 0.9 * fl)
            c.arc(x, y, 1.8, 0, 2 * math.pi); c.fill()
    # atmosphere rim
    c.set_line_width(5); c.set_source_rgba(0.5, 0.8, 1.0, 0.35)
    c.arc(cx, cy, r + 3, 0, 2 * math.pi); c.stroke()

def skyline(c, baseY, acc, t, decay=0.0, grow=0.0):
    rng = np.random.default_rng(7)
    x = W * 0.08
    while x < W * 0.92:
        bw = 70 + rng.random() * 90
        bh = 120 + rng.random() * 460 * (1 - 0.35 * decay)
        top = baseY - bh
        tilt = decay * (rng.random() - 0.5) * 24
        c.save(); c.translate(x + bw / 2, baseY); c.rotate(math.radians(tilt)); c.translate(-(x + bw / 2), -baseY)
        shade = 0.10 + 0.05 * rng.random()
        c.set_source_rgba(shade, shade + 0.02, shade + 0.05, 1)
        c.rectangle(x, top, bw, bh); c.fill()
        # windows
        for wy in np.arange(top + 14, baseY - 10, 26):
            for wx in np.arange(x + 10, x + bw - 10, 22):
                lit = rng.random() > (0.55 + 0.4 * decay)
                col = (acc[0], acc[1], acc[2], 0.8) if lit and decay < 0.5 else (0.2, 0.22, 0.26, 0.5)
                c.set_source_rgba(*col); c.rectangle(wx, wy, 9, 12); c.fill()
        c.restore()
        if grow > 0:  # vines climbing
            _vines(c, x, baseY, bh * grow, rng)
        x += bw + 16 + rng.random() * 20
    c.set_source_rgba(0, 0, 0, 1); c.rectangle(0, baseY, W, H - baseY); c.fill()

def _vines(c, x, baseY, h, rng):
    c.set_source_rgba(0.3, 0.7, 0.4, 0.85); c.set_line_width(4)
    for _ in range(3):
        px = x + rng.random() * 70
        c.move_to(px, baseY)
        for k in range(int(h / 24)):
            px += (rng.random() - 0.5) * 20
            c.line_to(px, baseY - k * 24)
        c.stroke()

def flood(c, baseY, level, t, acc):
    y = baseY - level
    g = cairo.LinearGradient(0, y, 0, H)
    g.add_color_stop_rgba(0, acc[0], acc[1], acc[2], 0.5)
    g.add_color_stop_rgba(1, acc[0] * 0.3, acc[1] * 0.3, acc[2] * 0.5, 0.85)
    c.set_source(g)
    c.move_to(0, y)
    for xx in range(0, W + 20, 20):
        c.line_to(xx, y + math.sin(xx * 0.01 + t * 2) * 7)
    c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()

def reactor(c, cx, baseY, t, melt=0.0):
    # hyperboloid cooling tower
    h, topw, botw, neck = 360, 230, 300, 150
    c.set_source_rgba(0.14, 0.15, 0.18, 1)
    c.move_to(cx - botw / 2, baseY)
    c.curve_to(cx - neck / 2, baseY - h * 0.5, cx - neck / 2, baseY - h * 0.5, cx - topw / 2, baseY - h)
    c.line_to(cx + topw / 2, baseY - h)
    c.curve_to(cx + neck / 2, baseY - h * 0.5, cx + neck / 2, baseY - h * 0.5, cx + botw / 2, baseY)
    c.close_path(); c.fill()
    # steam / or red glow if melting
    for i in range(10):
        yy = baseY - h - i * 28 - (t * 40 % 28)
        a = 0.3 * (1 - i / 10)
        if melt > 0.3:
            c.set_source_rgba(1.0, 0.35, 0.2, a * melt)
        else:
            c.set_source_rgba(0.8, 0.85, 0.9, a)
        c.arc(cx + math.sin(t + i) * 20, yy, 40 + i * 8, 0, 2 * math.pi); c.fill()
    if melt > 0.3:
        gl = cairo.RadialGradient(cx, baseY - h * 0.3, 10, cx, baseY - h * 0.3, 260)
        gl.add_color_stop_rgba(0, 1.0, 0.4, 0.2, 0.6 * melt)
        gl.add_color_stop_rgba(1, 1.0, 0.4, 0.2, 0.0)
        c.set_source(gl); c.paint()

def bridge(c, baseY, t, collapse=0.0):
    acc = (0.6, 0.63, 0.68)
    towerH = 320; span = W * 0.8; x0 = W * 0.1
    sag = 160 + collapse * 180
    c.set_line_width(7); c.set_source_rgba(*acc, 1)
    # main cable
    c.move_to(x0, baseY - towerH)
    c.curve_to(x0 + span * 0.3, baseY - towerH + sag, x0 + span * 0.7, baseY - towerH + sag, x0 + span, baseY - towerH)
    c.stroke()
    # towers
    for tx in (x0, x0 + span):
        c.set_source_rgba(*acc, 1); c.set_line_width(14)
        c.move_to(tx, baseY); c.line_to(tx, baseY - towerH); c.stroke()
    # deck (sagging/breaking on collapse)
    c.set_line_width(10)
    deckY = baseY - 70 + collapse * 60
    if collapse < 0.6:
        c.move_to(x0 - 40, deckY); c.line_to(x0 + span + 40, deckY); c.stroke()
    else:
        c.move_to(x0 - 40, deckY); c.line_to(x0 + span * 0.45, deckY + 120)
        c.move_to(x0 + span * 0.55, deckY + 120); c.line_to(x0 + span + 40, deckY); c.stroke()

def strata(c, t, highlight=0.0):
    cols = [(0.30, 0.24, 0.18), (0.38, 0.30, 0.22), (0.26, 0.21, 0.17),
            (0.42, 0.34, 0.25), (0.22, 0.18, 0.15), (0.36, 0.29, 0.21)]
    y = 230; hh = (H - 360) / len(cols)
    for i, col in enumerate(cols):
        c.set_source_rgba(*col, 1)
        c.rectangle(0, y + i * hh, W, hh + 1); c.fill()
    # the thin bright anthropocene line
    ly = y + 2 * hh
    glow = 0.5 + 0.5 * math.sin(t * 2)
    c.set_source_rgba(1.0, 0.85, 0.3, 0.9)
    c.rectangle(0, ly - 4, W, 8); c.fill()
    if highlight > 0:
        c.set_source_rgba(1.0, 0.85, 0.3, 0.3 * glow * highlight)
        c.rectangle(0, ly - 16, W, 32); c.fill()

def voyager(c, cx, cy, t):
    c.save(); c.translate(cx, cy); c.rotate(math.sin(t * 0.3) * 0.05)
    # dish
    c.set_source_rgba(0.85, 0.87, 0.9, 1)
    c.arc(0, -10, 120, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(0.1, 0.11, 0.14, 1); c.arc(0, -10, 100, 0, 2 * math.pi); c.fill()
    # golden record
    c.set_source_rgba(0.95, 0.78, 0.35, 1); c.arc(0, -10, 46, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(0.1, 0.1, 0.1, 1); c.arc(0, -10, 8, 0, 2 * math.pi); c.fill()
    # body + boom
    c.set_source_rgba(0.5, 0.52, 0.56, 1); c.set_line_width(10)
    c.move_to(0, 40); c.line_to(0, 150); c.stroke()
    c.move_to(-150, 120); c.line_to(150, 120); c.stroke()
    c.restore()
    # golden shimmer
    gl = cairo.RadialGradient(cx, cy, 10, cx, cy, 260)
    gl.add_color_stop_rgba(0, 1.0, 0.85, 0.4, 0.18 + 0.08 * math.sin(t * 2))
    gl.add_color_stop_rgba(1, 1.0, 0.85, 0.4, 0.0); c.set_source(gl); c.paint()

def radio_bubble(c, cx, cy, t, frac):
    earth(c, cx, cy, 44, t, lights=True)
    for i in range(5):
        r = 70 + (i * 90 + (t * 50) % 90) * frac
        a = 0.5 * (1 - (r - 70) / 540)
        if a <= 0: continue
        c.set_line_width(3); c.set_source_rgba(0.5, 0.9, 1.0, max(0, a))
        c.arc(cx, cy, r, 0, 2 * math.pi); c.stroke()

def fire_glow(c, t, strength=1.0):
    g = cairo.LinearGradient(0, H, 0, H * 0.4)
    fl = 0.6 + 0.4 * math.sin(t * 5)
    g.add_color_stop_rgba(0, 1.0, 0.45, 0.15, 0.55 * strength * fl)
    g.add_color_stop_rgba(1, 1.0, 0.45, 0.15, 0.0)
    c.set_source(g); c.paint()

def moon(c, t):
    """Lunar surface: black sky, grey ground, a flag and a crisp bootprint."""
    gY = H * 0.60
    # grey regolith ground
    g = cairo.LinearGradient(0, gY, 0, H)
    g.add_color_stop_rgb(0, 0.62, 0.63, 0.66); g.add_color_stop_rgb(1, 0.30, 0.31, 0.34)
    c.set_source(g)
    c.move_to(0, gY)
    for xx in range(0, W + 30, 30):
        c.line_to(xx, gY + math.sin(xx * 0.004) * 14)
    c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
    # craters + rocks
    rng = np.random.default_rng(5)
    for _ in range(14):
        x = rng.random() * W; y = gY + 40 + rng.random() * (H - gY - 60)
        r = 14 + rng.random() * 46
        c.set_source_rgba(0.24, 0.25, 0.28, 0.5); c.save()
        c.translate(x, y); c.scale(1, 0.4); c.arc(0, 0, r, 0, 2 * math.pi); c.fill(); c.restore()
    # earth hanging small in the black sky
    earth(c, W * 0.80, H * 0.24, 54, t, lights=True, dim=0.9)
    # flag (neutral silhouette, slight wave)
    fx, fy = W * 0.22, gY + 30
    c.set_source_rgba(0.85, 0.86, 0.9, 1); c.set_line_width(7)
    c.move_to(fx, fy); c.line_to(fx, fy - 230); c.stroke()
    c.set_source_rgba(0.80, 0.82, 0.88, 1)
    c.move_to(fx, fy - 230)
    for k in range(13):
        yy = fy - 230 + k * 7
        c.line_to(fx + 150 + math.sin(t * 2 + k * 0.5) * 10, yy)
    c.line_to(fx, fy - 140); c.close_path(); c.fill()
    # a crisp bootprint, framing the title on the right
    bx, by = W * 0.72, H * 0.70
    c.save(); c.translate(bx, by); c.rotate(0.2)
    c.set_source_rgba(0.18, 0.19, 0.22, 0.9)
    c.scale(1, 1.5); c.arc(0, 0, 46, 0, 2 * math.pi); c.fill()
    c.scale(1, 1 / 1.5); c.set_source_rgba(0.5, 0.52, 0.56, 0.7); c.set_line_width(5)
    for ty in range(-55, 56, 16):
        c.move_to(-36, ty); c.line_to(36, ty); c.stroke()
    c.restore()
