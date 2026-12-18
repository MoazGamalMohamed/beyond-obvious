"""Cairo drawing helpers + the two recurring original characters: NOODLE and PIP."""
import math
import cairo
from core import W, H, clamp, ease, ease_out_back, prog

FONT = "Fredoka Light"   # Fredoka (OFL-1.1); BOLD selects the 700 weight file

# Brand palette
INK = (0.106, 0.122, 0.231)        # #1B1F3B
CREAM = (1.0, 0.957, 0.878)        # #FFF4E0
GOLD = (1.0, 0.714, 0.153)         # #FFB627
TEAL = (0.180, 0.769, 0.714)       # #2EC4B6
CORAL = (1.0, 0.420, 0.420)        # #FF6B6B
SKY = (0.62, 0.84, 0.96)
WHITE = (1, 1, 1)
YELLOW = (1.0, 0.824, 0.247)       # #FFD23F


def hexc(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def new_surface():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    return s, cairo.Context(s)


def vgrad(ctx, c0, c1, y0=0, y1=H, x0=0, x1=W):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1)
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source(g); ctx.fill()


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def fill_stroke(ctx, fill, ink=INK, lw=7, alpha=1.0):
    ctx.set_source_rgba(*fill, alpha); ctx.fill_preserve()
    ctx.set_source_rgba(*ink, alpha); ctx.set_line_width(lw); ctx.stroke()


def font(ctx, size, bold=True):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)


def text_w(ctx, s):
    return ctx.text_extents(s).x_advance


def text(ctx, s, x, y, size, color=WHITE, stroke=INK, sw=0, align="center", bold=True, alpha=1.0):
    """Draw text with optional outline; y is the baseline-ish centre line."""
    font(ctx, size, bold)
    ext = ctx.text_extents(s)
    if align == "center":
        x0 = x - ext.x_advance / 2
    elif align == "right":
        x0 = x - ext.x_advance
    else:
        x0 = x
    y0 = y + size * 0.35
    ctx.move_to(x0, y0); ctx.text_path(s)
    if sw:
        ctx.set_source_rgba(*stroke, alpha); ctx.set_line_width(sw)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgba(*color, alpha); ctx.fill()
    return ext.x_advance


def label(ctx, s, x, y, size=44, fg=INK, bg=WHITE, pad=18, alpha=1.0, r=None):
    """Pill label (used for diagram call-outs)."""
    font(ctx, size)
    w = text_w(ctx, s) + 2 * pad
    h = size * 1.35
    rrect(ctx, x - w / 2, y - h / 2, w, h, r if r is not None else h / 2)
    ctx.set_source_rgba(*bg, alpha); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(4); ctx.stroke()
    text(ctx, s, x, y, size, fg, alpha=alpha)
    return w


# ---------------- captions & hook ----------------
CAP_Y = 1135

def captions(ctx, tl, t, y=CAP_Y, size=80):
    c = tl.caption_at(t)
    if not c:
        return
    who, words, act = c
    font(ctx, size)
    space = size * 0.3
    widths = [text_w(ctx, w) for w in words]
    total = sum(widths) + space * (len(words) - 1)
    s = size
    if total > 940:
        s = size * 940 / total
        font(ctx, s); space = s * 0.3
        widths = [text_w(ctx, w) for w in words]; total = sum(widths) + space * (len(words) - 1)
    x = W / 2 - total / 2
    hl = {"noodle": YELLOW, "watt": YELLOW, "bop": (1.0, 0.72, 0.55), "lo": (0.72, 0.76, 1.0),
          "kiki": (0.5, 0.95, 0.75), "bruno": (1.0, 0.82, 0.5)}.get(who, (0.55, 0.96, 0.9))
    for i, (w, wd) in enumerate(zip(words, widths)):
        cx = x + wd / 2
        if i == act:
            ctx.save(); ctx.translate(cx, y); ctx.scale(1.08, 1.08)
            text(ctx, w, 0, 0, s, hl, INK, sw=s * 0.2)
            ctx.restore()
        else:
            text(ctx, w, cx, y, s, WHITE, INK, sw=s * 0.2)
        x += wd + space


def hook_banner(ctx, s, t, t0=0.0, t1=2.8, y=300):
    """Big text hook at the top for the first seconds."""
    if t > t1 + 0.3:
        return
    a = ease_out_back(prog(t, t0, t0 + 0.35))
    fade = 1 - prog(t, t1, t1 + 0.3)
    if fade <= 0 or a < 0.03:                    # scale(0) guard
        return
    lines = s.split("\n")
    size = 84
    font(ctx, size)
    w = max(text_w(ctx, l) for l in lines) + 70
    h = size * 1.25 * len(lines) + 40
    ctx.save(); ctx.translate(W / 2, y); ctx.scale(a, a); ctx.rotate(-0.025)
    rrect(ctx, -w / 2, -h / 2, w, h, 36)
    ctx.set_source_rgba(*INK, fade); ctx.fill()
    for i, l in enumerate(lines):
        yy = -h / 2 + 20 + size * 1.25 * (i + 0.5)
        text(ctx, l, 0, yy, size, YELLOW if i == len(lines) - 1 else WHITE, alpha=fade)
    ctx.restore()


# ---------------- character rig ----------------
def _blink(t, seed):
    ph = ((t + seed) % 3.7) / 3.7
    return 0.1 if ph < 0.035 else 1.0


def _arm(ctx, x0, y0, x1, y1, color, s, hand=True):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y0); ctx.line_to(x1, y1)
    ctx.set_source_rgb(*INK); ctx.set_line_width(26 * s); ctx.stroke()
    ctx.move_to(x0, y0); ctx.line_to(x1, y1)
    ctx.set_source_rgb(*color); ctx.set_line_width(13 * s); ctx.stroke()


def _eyes(ctx, ex, ey, rx, ry, look, blink, mood, s, pupil=None):
    for side in (-1, 1):
        cx = ex * side
        r_y = ry * blink * (1.15 if mood == "shocked" else 1.0)
        r_x = rx * (1.1 if mood == "shocked" else 1.0)
        ctx.save(); ctx.translate(cx, ey); ctx.scale(r_x, max(0.5, r_y))
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        fill_stroke(ctx, WHITE, lw=5 * s)
        if blink > 0.5:
            pr = (pupil or rx * 0.45) * (0.6 if mood == "shocked" else 1.0)
            px = cx + look[0] * rx * 0.45
            py = ey + look[1] * ry * 0.35
            ctx.arc(px, py, pr, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
            ctx.arc(px - pr * 0.35, py - pr * 0.35, pr * 0.3, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()


def _brows(ctx, ex, ey, rx, ry, mood, s, lift=0.0):
    if mood in ("neutral", "happy", "talk"):
        return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9 * s); ctx.set_source_rgb(*INK)
    for side in (-1, 1):
        cx = ex * side
        y = ey - ry - 16 * s - lift
        if mood == "smug":      # inner up, outer down? smug = one raised
            a = 0.25 if side < 0 else -0.05
            y -= (10 * s if side > 0 else 0)
        elif mood == "shocked":
            a = 0.0; y -= 14 * s
        elif mood in ("sad", "worried"):
            a = -0.35 * side
        elif mood == "angry":
            a = 0.35 * side
        elif mood == "deadpan":
            a = 0.0; y += 6 * s
        else:
            a = 0
        dx = rx * 0.8
        ctx.move_to(cx - dx, y - math.tan(a) * dx * -side)
        ctx.line_to(cx + dx, y + math.tan(a) * dx * -side)
        ctx.stroke()


def _mouth(ctx, mx, my, m, mood, s, w=34):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if m > 0.08:
        h = (8 + 40 * m) * s
        ww = w * s * (0.9 + 0.3 * m)
        ctx.save()
        ctx.move_to(mx - ww, my)
        ctx.curve_to(mx - ww, my + h * 1.3, mx + ww, my + h * 1.3, mx + ww, my)
        ctx.curve_to(mx + ww * 0.5, my - 4 * s, mx - ww * 0.5, my - 4 * s, mx - ww, my)
        ctx.close_path()
        ctx.set_source_rgb(0.42, 0.10, 0.14); ctx.fill_preserve()
        ctx.clip_preserve()
        ctx.new_path(); ctx.arc(mx, my + h * 1.15, ww * 0.55, 0, 2 * math.pi)
        ctx.set_source_rgb(1.0, 0.45, 0.5); ctx.fill()
        ctx.restore()
        ctx.move_to(mx - ww, my)
        ctx.curve_to(mx - ww, my + h * 1.3, mx + ww, my + h * 1.3, mx + ww, my)
        ctx.curve_to(mx + ww * 0.5, my - 4 * s, mx - ww * 0.5, my - 4 * s, mx - ww, my)
        ctx.close_path(); ctx.set_source_rgb(*INK); ctx.set_line_width(5 * s); ctx.stroke()
        return
    ctx.set_source_rgb(*INK); ctx.set_line_width(7 * s)
    ww = w * s
    if mood in ("happy", "neutral", "talk"):
        ctx.move_to(mx - ww, my); ctx.curve_to(mx - ww * 0.4, my + 18 * s, mx + ww * 0.4, my + 18 * s, mx + ww, my)
    elif mood == "smug":
        ctx.move_to(mx - ww, my + 4 * s); ctx.curve_to(mx, my + 10 * s, mx + ww * 0.6, my + 2 * s, mx + ww * 1.1, my - 10 * s)
    elif mood in ("sad", "worried"):
        ctx.move_to(mx - ww * 0.8, my + 10 * s); ctx.curve_to(mx - 0.3 * ww, my - 6 * s, mx + 0.3 * ww, my - 6 * s, mx + ww * 0.8, my + 10 * s)
    elif mood == "shocked":
        ctx.arc(mx, my + 8 * s, 13 * s, 0, 2 * math.pi)
    elif mood == "deadpan":
        ctx.move_to(mx - ww * 0.7, my + 4 * s); ctx.line_to(mx + ww * 0.7, my + 4 * s)
    elif mood == "crispy":
        for i in range(5):
            xx = mx - ww + i * ww / 2
            ctx.line_to(xx, my + (6 if i % 2 else -6) * s)
    else:
        ctx.move_to(mx - ww, my); ctx.line_to(mx + ww, my)
    ctx.stroke()


ARM_POSES = {  # (dx, dy) of hand relative to shoulder, in body units, for (left, right)
    "rest": ((-40, 60), (40, 60)),
    "up": ((-70, -90), (70, -90)),
    "point_r": ((-40, 60), (110, -20)),
    "point_l": ((-110, -20), (40, 60)),
    "shrug": ((-80, -30), (80, -30)),
    "hips": ((-55, 25), (55, 25)),
    "present": ((-40, 60), (100, 10)),
    "chin": ((-40, 60), (10, -45)),
    "wave": ((-55, 25), (80, -95)),
}


def noodle(ctx, x, y, s=1.0, t=0.0, mouth=0.0, mood="neutral", look=(0, 0), pose="rest",
           flip=False, squash=0.0, color=GOLD, rot=0.0):
    """NOODLE: an overconfident gumdrop. (x,y) = point between the feet."""
    crispy = mood == "crispy"
    body = (0.25, 0.23, 0.24) if crispy else color
    breathe = 0.015 * math.sin(t * 2 * math.pi * 0.7)
    sy = 1 + breathe + squash
    sx = 1 - 0.6 * (breathe + squash)
    ctx.save(); ctx.translate(x, y - 6 * mouth * s); ctx.rotate(rot); ctx.scale(s * sx * (-1 if flip else 1), s * sy)
    # feet
    for fx in (-55, 55):
        ctx.save(); ctx.translate(fx, -6); ctx.scale(38, 16); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        fill_stroke(ctx, INK, lw=2)
    la, ra = ARM_POSES.get(pose, ARM_POSES["rest"])
    shoulders = ((-118, -120), (118, -120))
    for (sx0, sy0), (dx, dy) in zip(shoulders, (la, ra)):
        wig = 6 * math.sin(t * 6 + sx0) if pose in ("up", "shrug") else 0
        _arm(ctx, sx0, sy0, sx0 + dx, sy0 + dy + wig, body, 1.0)
    # body
    ctx.move_to(-135, -12)
    ctx.curve_to(-155, -200, -100, -305, 0, -305)
    ctx.curve_to(100, -305, 155, -200, 135, -12)
    ctx.curve_to(110, 4, -110, 4, -135, -12)
    ctx.close_path()
    g = cairo.LinearGradient(0, -305, 0, 0)
    top = tuple(min(1, c * 1.08 + 0.05) for c in body)
    bot = tuple(c * 0.86 for c in body)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    if not crispy:
        ctx.save(); ctx.translate(-62, -245); ctx.rotate(-0.6); ctx.scale(28, 14)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    else:  # frizzy singed hair
        ctx.set_source_rgb(*INK); ctx.set_line_width(6)
        for i in range(9):
            a = -math.pi / 2 + (i - 4) * 0.22
            x0, y0 = 70 * math.cos(a), -235 + 70 * math.sin(a)
            ctx.move_to(x0, y0)
            for k in range(1, 4):
                r = 70 + k * 14
                ctx.line_to(r * math.cos(a + (0.08 if k % 2 else -0.08)), -235 + r * math.sin(a + (0.08 if k % 2 else -0.08)))
            ctx.stroke()
    lk = (-look[0], look[1]) if flip else look
    em = "shocked" if crispy else mood
    _eyes(ctx, 46, -190, 38, 46, lk, _blink(t, 0.3) if not crispy else (0.2 if (t * 3) % 1 < 0.15 else 1), em, 1.0)
    _brows(ctx, 46, -190, 38, 46, mood if not crispy else "sad", 1.0)
    _mouth(ctx, 0, -112, mouth, mood, 1.0, w=36)
    ctx.restore()


def pip(ctx, x, y, s=1.0, t=0.0, mouth=0.0, mood="deadpan", look=(0, 0), pose="rest",
        flip=False, squash=0.0, color=TEAL, rot=0.0):
    """PIP: a tiny, unimpressed know-it-all with round glasses."""
    breathe = 0.02 * math.sin(t * 2 * math.pi * 0.9 + 1)
    sy = 1 + breathe + squash
    sx = 1 - 0.6 * (breathe + squash)
    ctx.save(); ctx.translate(x, y - 5 * mouth * s); ctx.rotate(rot); ctx.scale(s * sx * (-1 if flip else 1), s * sy)
    for fx in (-35, 35):
        ctx.save(); ctx.translate(fx, -5); ctx.scale(26, 12); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        fill_stroke(ctx, INK, lw=2)
    la, ra = ARM_POSES.get(pose, ARM_POSES["rest"])
    shoulders = ((-88, -95), (88, -95))
    for (sx0, sy0), (dx, dy) in zip(shoulders, (la, ra)):
        _arm(ctx, sx0, sy0, sx0 + dx * 0.75, sy0 + dy * 0.75, color, 0.85)
    # tuft
    ctx.move_to(0, -192); ctx.curve_to(-10, -235, 25, -250, 30, -232)
    ctx.curve_to(18, -228, 10, -215, 6, -192); ctx.close_path()
    fill_stroke(ctx, color, lw=6)
    ctx.arc(0, -98, 98, 0, 2 * math.pi)
    g = cairo.LinearGradient(0, -196, 0, 0)
    g.add_color_stop_rgb(0, *[min(1, c * 1.1 + 0.05) for c in color]); g.add_color_stop_rgb(1, *[c * 0.82 for c in color])
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    ctx.save(); ctx.translate(-45, -160); ctx.rotate(-0.6); ctx.scale(20, 10); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.45); ctx.fill()
    blink = _blink(t, 1.9)
    ex, ey, r = 34, -112, 25
    for side in (-1, 1):
        cx = ex * side
        ctx.arc(cx, ey, r, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        if blink > 0.5:
            pr = 10 * (0.6 if mood == "shocked" else 1)
            lk = (-look[0], look[1]) if flip else look
            ctx.arc(cx + lk[0] * 8, ey + 4 + lk[1] * 6, pr, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        # eyelid (deadpan = half closed)
        lid = {"deadpan": 0.55, "smug": 0.45, "neutral": 0.2, "happy": 0.15, "shocked": 0.0,
               "worried": 0.25, "sad": 0.4, "talk": 0.3}.get(mood, 0.3)
        lid = 1.0 if blink < 0.5 else lid
        if lid > 0:
            ctx.save(); ctx.arc(cx, ey, r, 0, 2 * math.pi); ctx.clip()
            ctx.rectangle(cx - r, ey - r, 2 * r, 2 * r * lid); ctx.set_source_rgb(*color); ctx.fill()
            ctx.move_to(cx - r, ey - r + 2 * r * lid); ctx.line_to(cx + r, ey - r + 2 * r * lid)
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            ctx.restore()
        # glasses
        ctx.arc(cx, ey, r + 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(-ex + r + 6, ey); ctx.curve_to(-8, ey - 8, 8, ey - 8, ex - r - 6, ey)
    ctx.set_line_width(6); ctx.stroke()
    if mood == "shocked":
        _brows(ctx, 34, -112, 25, 25, "shocked", 0.8, lift=6)
    _mouth(ctx, 0, -50, mouth, mood, 0.8, w=26)
    ctx.restore()


# ---------------- small FX ----------------
def smoke(ctx, x, y, t, t0, n=6, s=1.0):
    if t < t0:
        return
    for i in range(n):
        ph = (t - t0) * 0.6 + i / n
        k = ph % 1
        a = (1 - k) * 0.55
        r = (18 + 40 * k) * s
        xx = x + math.sin(i * 2.3 + ph * 3) * 30 * s
        yy = y - k * 260 * s
        ctx.arc(xx, yy, r, 0, 2 * math.pi); ctx.set_source_rgba(0.55, 0.55, 0.58, a); ctx.fill()


def sparks(ctx, x, y, t, t0, dur=0.6, n=14, s=1.0):
    k = prog(t, t0, t0 + dur)
    if k <= 0 or k >= 1:
        return
    for i in range(n):
        a = i / n * 2 * math.pi + 0.3
        r0, r1 = 30 * k * s, (40 + 200 * k) * s
        ctx.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a))
        ctx.line_to(x + r1 * math.cos(a), y + r1 * math.sin(a))
        ctx.set_source_rgba(1, 0.9, 0.3, 1 - k); ctx.set_line_width(8 * s); ctx.stroke()


def lightning(ctx, x0, y0, x1, y1, t, seed=0, width=10, color=(0.6, 0.9, 1.0)):
    import random
    rnd = random.Random(int(t * 30) * 13 + seed)
    pts = [(x0, y0)]
    n = 9
    for i in range(1, n):
        f = i / n
        px = x0 + (x1 - x0) * f + rnd.uniform(-28, 28)
        py = y0 + (y1 - y0) * f + rnd.uniform(-28, 28)
        pts.append((px, py))
    pts.append((x1, y1))
    for lw, c, a in ((width * 2.6, color, 0.35), (width, (1, 1, 1), 1.0)):
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.set_source_rgba(*c, a); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()


def shake(t, t0, dur=0.4, amp=18):
    k = prog(t, t0, t0 + dur)
    if k <= 0 or k >= 1:
        return 0.0, 0.0
    d = (1 - k) * amp
    return d * math.sin(t * 90), d * math.cos(t * 77)


def grain(ctx, t, alpha=0.035):
    """Subtle paper texture: diagonal hatching that drifts (cheap, deterministic)."""
    pass


def card(ctx, t, t_in, t_out, painter, y=640, h=700, w=880, tilt=0.012):
    """Pop-in explainer card; painter(ctx, t, w, h) draws in local coords centred at (0,0)."""
    a = ease_out_back(prog(t, t_in, t_in + 0.4))
    o = ease(prog(t, t_out, t_out + 0.35)) if t_out is not None else 0
    if a < 0.03 or o >= 1:                       # scale(0) guard
        return
    ctx.save()
    ctx.translate(W / 2, y - 900 * o); ctx.scale(a, a); ctx.rotate(tilt)
    rrect(ctx, -w / 2 + 10, -h / 2 + 14, w, h, 44); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 44); fill_stroke(ctx, CREAM, lw=8)
    ctx.save(); rrect(ctx, -w / 2, -h / 2, w, h, 44); ctx.clip()
    painter(ctx, t, w, h)
    ctx.restore(); ctx.restore()


def pop(ctx, txt, t, t0, t1, y, fg=INK, bg=YELLOW, size=52, x=None, rot=-0.03):
    if t0 <= t < t1:
        a = ease_out_back(prog(t, t0, t0 + 0.3)); o = 1 - prog(t, t1 - 0.2, t1)
        if a < 0.03:                             # scale(0) guard
            return
        ctx.save(); ctx.translate(x if x is not None else W / 2, y); ctx.scale(a, a); ctx.rotate(rot)
        label(ctx, txt, 0, 0, size, fg, bg, alpha=o); ctx.restore()


def water(ctx, x0, y0, x1, y1, t, color=(0.35, 0.65, 0.95), alpha=0.85, amp=8, ink=True):
    """Water body with a wavy surface at y0."""
    ctx.move_to(x0, y0)
    for i in range(0, int(x1 - x0) + 20, 20):
        x = x0 + i
        ctx.line_to(x, y0 + amp * math.sin(x / 60 + t * 2.5))
    ctx.line_to(x1, y1); ctx.line_to(x0, y1); ctx.close_path()
    ctx.set_source_rgba(*color, alpha); ctx.fill_preserve()
    if ink:
        ctx.set_source_rgba(*INK, 0.0); ctx.new_path()
    else:
        ctx.new_path()
