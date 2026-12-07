"""What If Lab — reusable animated scenes for POP-style episodes.

Every scene is a function  scene(ctx, t, L)  where L is a LineCtx (line timing,
params, timeline). Scenes draw in *scene space*; the engine (wl_pop) adds the
camera cuts, transitions, stamps HUD, captions and progress bar on top.
"""
import math
import cairo
import wl_pop as P
import wl_kit as K
import wl_props as R
from core import W, H, prog, ease, ease_out, ease_out_back, clamp, lerp

PINK = (0.95, 0.20, 0.45)
BLUE = (0.10, 0.45, 1.00)
STYLES = [(P.YEL, P.INK), (P.WHITE, PINK), (P.YEL, None), (P.WHITE, BLUE)]
BAR_COLS = [(1.0, 0.80, 0.10), (0.98, 0.30, 0.55), (0.25, 0.85, 0.95), (0.55, 0.95, 0.30)]


class LineCtx:
    def __init__(self, i, key, p, tl):
        self.i, self.key, self.p, self.tl = i, key, p, tl

    @property
    def t0(self):
        return self.tl.s(self.key)

    @property
    def t1(self):
        return self.tl.s(self.key + "_end")

    def at(self, word, default=None):
        if not word:
            return self.t0 + (0.15 if default is None else default)
        return self.tl.word_t(self.key, word)


# ------------------------------------------------------------------ helpers
def fit(ctx, s, size, maxw):
    while size > 30 and P.tw(ctx, s, size) + size * 0.7 > maxw:
        size -= 4
    return size


def label(ctx, s, t, t0, x, y, size=70, maxw=460, style=0, rot=0.0):
    f, b = STYLES[style % len(STYLES)]
    P.stamp(ctx, s, t, t0, x, y, fit(ctx, s, size, maxw), f, box=b, rot=rot, scene=True)


def emo(ctx, e, x, y, size, t, t0=None, rot=0.0, alpha=1.0, sx=1.0, sy=1.0):
    if alpha <= 0.01:
        return
    if alpha < 0.99 or sx != 1.0 or sy != 1.0:
        ctx.push_group()
        ctx.save(); ctx.translate(x, y); ctx.scale(sx, sy)
        P.emoji(ctx, e, 0, 0, size, t, t0=t0, rot=rot)
        ctx.restore()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    else:
        P.emoji(ctx, e, x, y, size, t, t0=t0, rot=rot)


def glow(ctx, x, y, r, col=(1, 0.95, 0.5), a=0.6):
    g = cairo.RadialGradient(x, y, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()


def bounce(k):
    if k >= 1:
        return 1.0
    if k < 0.6:
        return (k / 0.6) ** 2
    u = (k - 0.6) / 0.4
    return 1 - 0.18 * math.sin(u * math.pi)


def fmt_num(v, dec=0):
    if dec:
        return f"{v:,.{dec}f}"
    return f"{int(round(v)):,}"


def dashed(ctx, pts, w=8, col=P.WHITE, dash=(26, 18), a=0.9):
    if len(pts) < 2:
        return
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_dash(list(dash)); ctx.set_line_cap(1)
    ctx.set_source_rgba(*P.INK, 0.5 * a); ctx.set_line_width(w + 6); ctx.stroke_preserve()
    ctx.set_source_rgba(*col, a); ctx.set_line_width(w); ctx.stroke(); ctx.set_dash([])


def panel(ctx, x, y, w, h, col, a=0.9, r=40):
    P.rrect(ctx, x + 10, y + 14, w, h, r); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    P.rrect(ctx, x, y, w, h, r); ctx.set_source_rgba(*col, a); ctx.fill_preserve()
    ctx.set_source_rgb(*P.INK); ctx.set_line_width(8); ctx.stroke()


# ------------------------------------------------------------------ Watt overlay
def watt_overlay(ctx, t, L):
    mood = L.p.get("w")
    if not mood:
        return
    right = L.i % 2 == 0
    x = L.p.get("wx", 850 if right else 230)
    y = 1430
    k = ease_out_back(prog(t, L.t0, L.t0 + 0.4), 1.6)
    x = lerp(x + (420 if right else -420), x, k)
    hop = -abs(math.sin((t - L.t0) * 5.4)) * 26
    pose = L.p.get("wp") or ("point_l" if right else "point_r")
    look = (-0.6, -0.3) if right else (0.6, -0.3)
    K.watt(ctx, x, y + hop, 0.68, t, mouth=L.tl.mouth(t), mood=mood, look=look, pose=pose, lit=1.0)


# ------------------------------------------------------------------ scenes
def big(ctx, t, L):
    p = L.p
    es = p["e"].split()
    n = len(es)
    act = p.get("act", "pop")
    cy = 900
    size = {1: 540, 2: 380, 3: 290}.get(n, max(150, 900 // n))
    if n == 1:
        xs = [540]
    else:
        xs = [lerp(200 if n > 2 else 300, 880 if n > 2 else 780, k / (n - 1)) for k in range(n)]
    u = t - L.t0
    if act == "glow":
        glow(ctx, 540, cy, 520 + 40 * math.sin(u * 6), (0.6, 1.0, 0.4), 0.7)
    if act == "sink":
        pass
    for k, e in enumerate(es):
        t0 = L.t0 + 0.1 + 0.13 * k
        x, y, rot, sz, a, sx, sy = xs[k], cy, 0.0, size, 1.0, 1.0, 1.0
        if act == "spin":
            rot = u * 2.6 * (1 if k % 2 == 0 else -1)
        elif act == "shake":
            rot = 0.13 * math.sin(u * 27 + k); x += 12 * math.sin(u * 43 + k)
        elif act == "pulse":
            sz *= 1 + 0.09 * math.sin(u * 9 + k)
        elif act == "fly":
            kk = ease_out(prog(t, t0, t0 + 0.7))
            x = lerp(-350, x, kk); y += 60 * math.sin(u * 3.0); rot = -0.25 * (1 - kk) + 0.06 * math.sin(u * 4)
        elif act == "drop":
            y = lerp(-350, cy, bounce(prog(t, t0, t0 + 0.75)))
        elif act == "grow":
            sz *= lerp(0.45, 1.25, ease(prog(t, L.t0, L.t1)))
        elif act == "bob":
            y += 34 * math.sin(u * 3.2 + k * 1.3); rot = 0.07 * math.sin(u * 2.1 + k)
        elif act == "fade":
            a = 1 - 0.85 * ease(prog(t, L.t0 + 0.6, L.t1))
        elif act == "lean":
            rot = 0.16 * ease_out_back(prog(t, L.t0 + 0.3, L.t0 + 1.0), 2.0)
        elif act == "sink":
            y = lerp(cy - 60, cy + 380, ease(prog(t, L.t0 + 0.5, L.t1)))
        elif act == "float":
            y = cy - 90 * math.sin(u * 1.6) - 30 * u; rot = 0.12 * math.sin(u * 2.2)
        elif act == "jump":
            y = cy + 120 - abs(math.sin(u * 3.0)) * 380; sy = 1 + 0.12 * math.cos(u * 6)
        elif act == "stretch":
            kk = ease(prog(t, L.t0 + 0.25, L.t1))
            sx, sy = 1 - 0.45 * kk, 1 + 1.1 * kk
        elif act == "wobble":
            rot = 0.4 * math.sin(u * 5.5) * ease(prog(t, L.t0 + 0.2, L.t0 + 1.2))
        elif act == "pop":
            y += 12 * math.sin(u * 3.4 + k)
        emo(ctx, e, x, y, sz, t, t0=t0, rot=rot, alpha=a, sx=sx, sy=sy)
    if act == "sink":                                    # water surface over the lower half
        wy = 1040 + 14 * math.sin(u * 3)
        ctx.move_to(0, wy)
        for xx in range(0, W + 41, 40):
            ctx.line_to(xx, wy + 14 * math.sin(xx / 70 + u * 4))
        ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
        ctx.set_source_rgba(0.05, 0.45, 0.85, 0.72); ctx.fill()


def _rune(ctx, kind, x, y, s, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_line_cap(1); ctx.set_line_join(1)
    if kind == "H":                                     # long-branch hagall: | with an X through it
        ctx.move_to(0, -120); ctx.line_to(0, 120)
        ctx.move_to(-70, -60); ctx.line_to(70, 60); ctx.move_to(70, -60); ctx.line_to(-70, 60)
    else:                                               # bjarkan: B made of two triangles
        ctx.move_to(-40, -120); ctx.line_to(-40, 120)
        ctx.move_to(-40, -120); ctx.line_to(50, -60); ctx.line_to(-40, 0); ctx.line_to(50, 60); ctx.line_to(-40, 120)
    ctx.set_source_rgb(*P.INK); ctx.set_line_width(40); ctx.stroke_preserve()
    ctx.set_source_rgb(*col); ctx.set_line_width(24); ctx.stroke()
    ctx.restore()


def pair(ctx, t, L):
    p = L.p
    ta, tb = L.t0 + 0.1, L.at(p.get("at2"), 0.7)
    u = t - L.t0
    for (e, l, x, t0, st) in ((p["e1"], p["l1"], 300, ta, 0), (p["e2"], p["l2"], 780, tb, 1)):
        if t < t0:
            continue
        y = 820 + 16 * math.sin(u * 3 + x)
        if p.get("runes"):
            k = ease_out_back(prog(t, t0, t0 + 0.3), 2.0)
            if k > 0.03:
                _rune(ctx, "H" if x < 540 else "B", x, y, 1.6 * k, (0.25, 0.55, 1.0))
        else:
            es = e.split()
            for j, ee in enumerate(es):
                emo(ctx, ee, x + (j - (len(es) - 1) / 2) * 150, y, 300 if len(es) == 1 else 190, t, t0=t0 + 0.08 * j)
        label(ctx, l, t, t0 + 0.12, x, 1110, 72, 470, st)
    mid = p.get("mid", "VS")
    tm = min(tb, ta + 0.45)
    if t >= tm:
        k = ease_out_back(prog(t, tm, tm + 0.3), 2.5)
        if k > 0.03:
            ctx.save(); ctx.translate(540, 830); ctx.scale(k, k); ctx.rotate(-0.08)
            ctx.arc(0, 0, 95, 0, 2 * math.pi); ctx.set_source_rgb(*P.YEL); ctx.fill_preserve()
            ctx.set_source_rgb(*P.INK); ctx.set_line_width(10); ctx.stroke()
            P.txt(ctx, mid, 0, 4, fit(ctx, mid, 110, 170), P.INK, stroke=P.WHITE, sw=3, shadow=False)
            ctx.restore()


def count(ctx, t, L):
    p = L.p
    a, b, dec = p.get("a", 0), p["b"], p.get("dec", 0)
    t0 = L.t0 + 0.15
    d = min(1.9, max(0.8, (L.t1 - L.t0) * 0.65))
    if p.get("land"):                             # v5: land the number on the spoken reveal word
        d = max(0.5, L.at(p["land"]) + 0.12 - t0)
    k = ease_out(prog(t, t0, t0 + d))
    v = lerp(a, b, k)
    if "e" in p:
        emo(ctx, p["e"], 540, 600 + 18 * math.sin((t - L.t0) * 3.2), 280, t, t0=L.t0 + 0.05)
    s = p.get("pre", "") + fmt_num(v, dec) + p.get("suf", "")
    final = p.get("pre", "") + fmt_num(b, dec) + p.get("suf", "")
    size = fit(ctx, final, 190, 800)
    pop = 1 + 0.12 * (1 - ease_out(prog(t, t0 + d, t0 + d + 0.35))) if t > t0 + d else 1.0
    ctx.save(); ctx.translate(540, 960); ctx.scale(pop, pop)
    P.txt(ctx, s, 0, 0, size, P.YEL if k >= 1 else P.WHITE)
    ctx.restore()
    if t > t0 + d:
        P.burst_fx(ctx, 540, 960, t, t0 + d, dur=0.6, n=18, s=1.0)


def bars(ctx, t, L):
    p = L.p
    items = p["items"]
    n = len(items)
    mx = max(v for _, v, _ in items)
    ats = p.get("ats") or [None] * n
    ts = [L.at(ats[k], 0.2 + 0.6 * k) for k in range(n)]
    ts[0] = min(ts[0], L.t0 + 0.35)            # never open a shot on an empty frame
    unit = p.get("unit", "")
    if p.get("flip"):
        return _trench(ctx, t, L, items, ts, unit)
    if p.get("vert"):
        xs = [330, 750] if n == 2 else [lerp(220, 860, k / max(1, n - 1)) for k in range(n)]
        base, hmax, bw = 1380, 600, 250
        for k, (lab, v, e) in enumerate(items):
            kk = ease_out(prog(t, ts[k], ts[k] + 0.9))
            if kk <= 0:
                continue
            h = hmax * v / mx * kk
            x = xs[k]
            P.rrect(ctx, x - bw / 2 + 10, base - h + 14, bw, h, 22); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
            P.rrect(ctx, x - bw / 2, base - h, bw, h, 22); ctx.set_source_rgb(*BAR_COLS[k % 4]); ctx.fill_preserve()
            ctx.set_source_rgb(*P.INK); ctx.set_line_width(8); ctx.stroke()
            emo(ctx, e, x, base - h - 85, 150, t, t0=ts[k])
            P.txt(ctx, fmt_num(v * kk) + unit, x, base - h - 200, fit(ctx, fmt_num(v) + unit, 74, 330), P.WHITE)
            label(ctx, lab, t, ts[k] + 0.1, x, base - 60, 54, 300, k)
        return
    y0 = 960 - (n - 1) * 150
    for k, (lab, v, e) in enumerate(items):
        kk = ease_out(prog(t, ts[k], ts[k] + 0.9))
        if kk <= 0:
            continue
        y = y0 + k * 300
        w = 700 * v / mx * kk
        P.rrect(ctx, 190 + 10, y - 55 + 14, max(30, w), 110, 26); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
        P.rrect(ctx, 190, y - 55, max(30, w), 110, 26); ctx.set_source_rgb(*BAR_COLS[k % 4]); ctx.fill_preserve()
        ctx.set_source_rgb(*P.INK); ctx.set_line_width(8); ctx.stroke()
        emo(ctx, e, 110, y, 150, t, t0=ts[k])
        label(ctx, lab, t, ts[k], 190 + 230, y - 115, 56, 440, k)
        vs = fmt_num(v * kk) + unit
        P.txt(ctx, vs, min(190 + max(30, w) + 20 + P.tw(ctx, vs, 70) / 2, 1000 - P.tw(ctx, vs, 70) / 2), y + 2, 70, P.WHITE)


def _trench(ctx, t, L, items, ts, unit):
    (l1, d, e1), (l2, h, e2) = items[0], items[1]
    top, depth = 470, 900
    u = t - L.t0
    ctx.rectangle(0, top, W, H - top); ctx.set_source_rgba(0.02, 0.25, 0.6, 0.85); ctx.fill()
    ctx.move_to(0, top)
    for xx in range(0, W + 41, 40):
        ctx.line_to(xx, top + 10 * math.sin(xx / 60 + u * 4))
    ctx.set_source_rgb(*P.WHITE); ctx.set_line_width(8); ctx.stroke()
    kk = ease_out(prog(t, ts[0], ts[0] + 0.9))
    floor = top + depth * kk
    ctx.move_to(380, top); ctx.line_to(380, floor); ctx.line_to(700, floor); ctx.line_to(700, top)
    ctx.set_source_rgba(0.0, 0.08, 0.25, 0.9); ctx.fill_preserve()
    ctx.set_source_rgb(*P.INK); ctx.set_line_width(8); ctx.stroke()
    label(ctx, f"{fmt_num(d)}{unit}", t, ts[0] + 0.3, 200, top + depth / 2, 60, 340, 1)
    k2 = ease_out(prog(t, ts[1], ts[1] + 1.0))
    if k2 > 0:
        peak = top + depth - depth * h / d * k2
        ctx.move_to(400, top + depth); ctx.line_to(540, peak); ctx.line_to(680, top + depth); ctx.close_path()
        ctx.set_source_rgb(0.55, 0.45, 0.35); ctx.fill_preserve(); ctx.set_source_rgb(*P.INK); ctx.set_line_width(8); ctx.stroke()
        ctx.move_to(540, peak); ctx.line_to(510, peak + 70); ctx.line_to(570, peak + 70); ctx.close_path()
        ctx.set_source_rgb(1, 1, 1); ctx.fill()
        emo(ctx, e2, 820, peak + 40, 150, t, t0=ts[1])
        if k2 >= 1:
            ctx.move_to(780, top + 8); ctx.line_to(780, peak - 8)
            ctx.set_source_rgb(*P.YEL); ctx.set_line_width(10); ctx.set_dash([18, 12]); ctx.stroke(); ctx.set_dash([])
            label(ctx, "~2 KM!", t, ts[1] + 1.0, 900, (top + peak) / 2, 66, 300, 0)
    emo(ctx, e1, 540, top - 90, 160, t, t0=L.t0 + 0.05)


def timeline(ctx, t, L):
    p = L.p
    pts = p["pts"]
    n = len(pts)
    xs = [540] if n == 1 else [lerp(190, 890, k / (n - 1)) for k in range(n)]
    ly = 1000
    kl = ease_out(prog(t, L.t0, L.t0 + 0.5))
    ctx.move_to(70, ly); ctx.line_to(70 + 940 * kl, ly)
    ctx.set_source_rgb(*P.INK); ctx.set_line_width(26); ctx.set_line_cap(1); ctx.stroke_preserve()
    ctx.set_source_rgb(*P.WHITE); ctx.set_line_width(14); ctx.stroke()
    last = None
    fresh = all(w for _, _, w in pts)          # nothing carried over from the previous line
    for k, (lab, e, w) in enumerate(pts):
        t0 = L.at(w, 0.15) if w else L.t0 - 5
        if fresh and k == 0:
            t0 = min(t0, L.t0 + 0.35)
        if t < t0:
            continue
        last = k
        x = xs[k]
        kk = ease_out_back(prog(t, t0, t0 + 0.3), 2.5)
        ctx.arc(x, ly, 30 * kk, 0, 2 * math.pi); ctx.set_source_rgb(*P.YEL); ctx.fill_preserve()
        ctx.set_source_rgb(*P.INK); ctx.set_line_width(7); ctx.stroke()
        emo(ctx, e, x, 790 + 12 * math.sin((t - L.t0) * 3 + k), 210 if n < 3 else 180, t, t0=t0)
        label(ctx, lab, t, t0 + 0.05, x, 1110, 66, 330 if n > 1 else 600, k)
    if last is not None:
        glow(ctx, xs[last], ly, 90 + 10 * math.sin(t * 8), (1, 1, 0.6), 0.7)
    sp = p.get("span")
    if sp:
        i, j, lab, w = sp
        ts = L.at(w, 0.8)
        kk = ease_out(prog(t, ts, ts + 0.5))
        if kk > 0:
            x0, x1 = xs[i], lerp(xs[i], xs[j], kk)
            by = 600
            ctx.move_to(x0, by + 40); ctx.line_to(x0, by); ctx.line_to(x1, by); ctx.line_to(x1, by + 40)
            ctx.set_source_rgb(*P.INK); ctx.set_line_width(16); ctx.stroke_preserve()
            ctx.set_source_rgb(*P.YEL); ctx.set_line_width(8); ctx.stroke()
            label(ctx, lab, t, ts + 0.25, (xs[i] + xs[j]) / 2, by - 70, 70, 520, 1)


def lst(ctx, t, L):
    items = L.p["items"]
    n = len(items)
    y0 = 960 - (n - 1) * 125
    fresh = all(len(it) > 2 and it[2] for it in items)
    for k, it in enumerate(items):
        e, lab, w = it[0], it[1], (it[2] if len(it) > 2 else None)
        t0 = L.at(w, 0.15 + 0.4 * k) if w else L.t0 - 5
        if fresh and k == 0:
            t0 = min(t0, L.t0 + 0.35)
        if t < t0:
            continue
        y = y0 + k * 250
        kk = ease_out(prog(t, t0, t0 + 0.35))
        x = lerp(-300, 0, kk)
        panel(ctx, 90 + x, y - 95, 900, 190, (1, 1, 1), 0.92, 50)
        if e.isascii():
            P.txt(ctx, e, 210 + x, y, 120, P.INK, stroke=P.WHITE, shadow=False)
        else:
            emo(ctx, e, 210 + x, y, 150, t, t0=t0)
        P.txt(ctx, lab, 610 + x, y + 4, fit(ctx, lab, 78, 600), P.INK, stroke=P.WHITE, sw=2, shadow=False)


def _building(ctx, x, top, base, w=220):
    if base - top < 6:
        return
    ctx.rectangle(x - w / 2 + 12, top + 14, w, base - top); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    ctx.rectangle(x - w / 2, top, w, base - top); ctx.set_source_rgb(0.30, 0.36, 0.70); ctx.fill_preserve()
    ctx.set_source_rgb(*P.INK); ctx.set_line_width(7); ctx.stroke()
    y = top + 24
    while y < base - 30:
        for wx in (x - w / 2 + 30, x - 15, x + w / 2 - 60):
            ctx.rectangle(wx, y, 30, 34); ctx.set_source_rgba(1, 0.9, 0.45, 0.9); ctx.fill()
        y += 64


def _mountain(ctx, x, top, base, half=430):
    if base - top < 6:
        return
    ctx.move_to(x - half, base); ctx.line_to(x, top); ctx.line_to(x + half, base); ctx.close_path()
    ctx.set_source_rgb(0.45, 0.42, 0.55); ctx.fill_preserve(); ctx.set_source_rgb(*P.INK); ctx.set_line_width(8); ctx.stroke()
    sh = min(170, (base - top) * 0.3)
    ctx.move_to(x, top); ctx.line_to(x - half * sh / (base - top), top + sh)
    ctx.line_to(x - 20, top + sh * 0.8); ctx.line_to(x + 30, top + sh); ctx.line_to(x + half * sh / (base - top), top + sh)
    ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill()


def tower(ctx, t, L):
    p = L.p
    base = p.get("base", "city")
    shape = p.get("shape") or {"city": "building", "ground": "mountain", "earth": "line"}[base]
    by = 1360 if base != "earth" else 1500
    if base == "city":
        R.skyline(ctx, by, t)
    elif base == "earth":
        R.earth_edge(ctx, cy=2600, r=1250)
    else:
        ctx.rectangle(0, by, W, H - by); ctx.set_source_rgb(0.25, 0.62, 0.30); ctx.fill()
    k = ease_out(prog(t, L.t0 + 0.1, L.t0 + 1.4))
    top = lerp(by, by - p.get("h", 0.8) * 1050, k)
    if shape == "building":
        _building(ctx, 540, top, by)
    elif shape == "mountain":
        _mountain(ctx, 540, top, by)
    else:
        dashed(ctx, [(540, by), (540, top)], 10, P.YEL)
        for yy in range(int(by), int(top), -90):
            ctx.move_to(510, yy); ctx.line_to(570, yy)
        ctx.set_source_rgb(*P.WHITE); ctx.set_line_width(6); ctx.stroke()
    emo(ctx, p.get("e_top", "⭐"), 540, top - 85 + 10 * math.sin(t * 4), 180, t, t0=L.t0 + 0.05)


def rain(ctx, t, L):
    p = L.p
    n = p.get("n", 30)
    u = t - L.t0
    e = p["e"]
    sp = 2.6 if p.get("fast") else 1.0
    if p.get("e2"):
        emo(ctx, p["e2"], 540, 920 + 20 * math.sin(u * 3), 360, t, t0=L.t0 + 0.1)
    for i in range(n):
        r1 = (i * 0.618034) % 1.0
        r2 = (i * 0.414214 + 0.3) % 1.0
        sz = 90 + 70 * r2
        v = (260 + 300 * r1) * sp
        if p.get("fly"):
            x = (r1 * W + v * 2.2 * u + i * 37) % (W + 300) - 150
            y = 300 + r2 * 1100
            rot = 0.0
        else:
            x = 60 + r1 * (W - 120) + 30 * math.sin(u * 2 + i)
            y = (r2 * (H + 300) + v * u) % (H + 300) - 150
            rot = math.sin(u * 2 + i) * 0.6
        if p.get("fast"):
            ctx.move_to(x, y - 30); ctx.line_to(x, y - 170)
            ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(6); ctx.stroke()
        emo(ctx, e, x, y, sz, t, t0=L.t0 + 0.02 * (i % 12), rot=rot)


def zoom(ctx, t, L):
    p = L.p
    u = t - L.t0
    emo(ctx, p["e"], 470, 900 + 14 * math.sin(u * 3), 520, t, t0=L.t0 + 0.05)
    ta = L.at(p.get("at2"), 0.7)
    k = ease_out_back(prog(t, ta, ta + 0.45), 1.8)
    if k <= 0.02:
        return
    cx, cy, r = lerp(1000, 700, k), lerp(1300, 760, k), 210
    ctx.move_to(cx + r * 0.7, cy + r * 0.7); ctx.line_to(cx + r * 1.45, cy + r * 1.45)
    ctx.set_source_rgb(*P.INK); ctx.set_line_width(56); ctx.set_line_cap(1); ctx.stroke_preserve()
    ctx.set_source_rgb(0.55, 0.30, 0.15); ctx.set_line_width(36); ctx.stroke()
    ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgb(0.92, 0.98, 1.0); ctx.fill()
    ctx.save(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.clip()
    emo(ctx, p["e2"], cx, cy, 280, t, t0=ta + 0.1, rot=0.1 * math.sin(u * 4))
    ctx.restore()
    ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgb(*P.INK); ctx.set_line_width(22); ctx.stroke()
    ctx.arc(cx, cy, r - 6, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.85, 0.9); ctx.set_line_width(8); ctx.stroke()
    ctx.arc(cx - 70, cy - 80, 40, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()


def meter(ctx, t, L):
    p = L.p
    v = p.get("v", 0.5)
    u = t - L.t0
    k = ease_out(prog(t, L.t0 + 0.2, L.t0 + 1.4)) * v
    if p.get("water"):
        x0, y0, w, h = 240, 520, 600, 860
        panel(ctx, x0, y0, w, h, (0.92, 0.97, 1.0), 0.55, 30)
        wy = y0 + h - h * k
        ctx.save(); P.rrect(ctx, x0, y0, w, h, 30); ctx.clip()
        ctx.move_to(x0, wy)
        for xx in range(int(x0), int(x0 + w) + 21, 20):
            ctx.line_to(xx, wy + 12 * math.sin(xx / 40 + u * 5))
        ctx.line_to(x0 + w, y0 + h); ctx.line_to(x0, y0 + h); ctx.close_path()
        ctx.set_source_rgba(0.1, 0.5, 0.95, 0.85); ctx.fill(); ctx.restore()
        P.rrect(ctx, x0, y0, w, h, 30); ctx.set_source_rgb(*P.INK); ctx.set_line_width(10); ctx.stroke()
        if p.get("e"):
            emo(ctx, p["e"], 540, wy - 80, 150, t, t0=L.t0 + 0.05)
        label(ctx, p.get("lbl", ""), t, L.t0 + 1.0, 540, 400, 96, 900, L.i)
        return
    x, top, bot = 640, 520, 1240
    hot = (lerp(0.15, 1.0, v), lerp(0.55, 0.25, v), lerp(1.0, 0.15, v))
    P.rrect(ctx, x - 70, top - 20, 140, bot - top + 60, 70); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
    ctx.set_source_rgb(*P.INK); ctx.set_line_width(10); ctx.stroke()
    ctx.arc(x, bot + 70, 115, 0, 2 * math.pi); ctx.set_source_rgb(*hot); ctx.fill_preserve()
    ctx.set_source_rgb(*P.INK); ctx.set_line_width(10); ctx.stroke()
    lvl = bot - (bot - top) * k
    P.rrect(ctx, x - 42, lvl, 84, bot - lvl + 80, 42); ctx.set_source_rgb(*hot); ctx.fill()
    for j in range(9):
        yy = top + j * (bot - top) / 8
        ctx.move_to(x + 70, yy); ctx.line_to(x + 110, yy)
    ctx.set_source_rgb(*P.INK); ctx.set_line_width(6); ctx.stroke()
    if p.get("e"):
        emo(ctx, p["e"], 300, 880 + 20 * math.sin(u * 3), 280, t, t0=L.t0 + 0.05, rot=0.08 * math.sin(u * 2))
    label(ctx, p.get("lbl", ""), t, L.t0 + 1.0, 540, 400, 96, 900, L.i)


def clock(ctx, t, L):
    p = L.p
    u = t - L.t0
    cx, cy, r = 540, 830, 290
    glow(ctx, cx, cy, r * 1.5, (1, 1, 0.8), 0.35)
    ctx.arc(cx + 12, cy + 16, r, 0, 2 * math.pi); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.98, 0.92); ctx.fill_preserve()
    ctx.set_source_rgb(*P.INK); ctx.set_line_width(16); ctx.stroke()
    for i in range(12):
        a = i * math.pi / 6
        ctx.move_to(cx + (r - 26) * math.sin(a), cy - (r - 26) * math.cos(a))
        ctx.line_to(cx + (r - 62) * math.sin(a), cy - (r - 62) * math.cos(a))
    ctx.set_source_rgb(*P.INK); ctx.set_line_width(12); ctx.stroke()
    if "hm" in p:
        h0, m0 = p["hm"]
        mins = h0 * 60 + m0
        if "hm2" in p:
            h1, m1 = p["hm2"]
            ta = L.at(p.get("at2"), 0.8)
            mins = lerp(mins, h1 * 60 + m1, ease(prog(t, ta - 0.6, ta + 0.2)))
    else:
        mins = 600 + 60 * p.get("spd", 1.0) * u * 6
    am = (mins % 60) / 60 * 2 * math.pi
    ah = (mins % 720) / 720 * 2 * math.pi
    for (a, ln, lw, col) in ((ah, r * 0.5, 22, P.INK), (am, r * 0.78, 14, PINK)):
        ctx.move_to(cx, cy); ctx.line_to(cx + ln * math.sin(a), cy - ln * math.cos(a))
        ctx.set_source_rgb(*col); ctx.set_line_width(lw); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(cx, cy, 20, 0, 2 * math.pi); ctx.set_source_rgb(*P.INK); ctx.fill()
    if p.get("e"):
        emo(ctx, p["e"], 860, 560 + 14 * math.sin(u * 3), 190, t, t0=L.t0 + 0.1)
    if p.get("lbl"):
        label(ctx, p["lbl"], t, L.t0 + 0.4, 540, 1185, 88, 900, L.i)   # clear of the caption band in close-ups


def split(ctx, t, L):
    p = L.p
    u = t - L.t0
    ta = L.at(p.get("at2"), 0.8)
    ctx.rectangle(0, 0, W / 2, H); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.fill()
    emo(ctx, p["e1"], 270, 860 + 16 * math.sin(u * 3), 300, t, t0=L.t0 + 0.05)
    label(ctx, p["l1"], t, L.t0 + 0.15, 270, 1130, 76, 460, 0)
    k = ease_out(prog(t, ta - 0.15, ta + 0.3))
    if k > 0:
        x = lerp(W + 200, W / 2, k)
        ctx.move_to(x + 60, 0); ctx.line_to(W, 0); ctx.line_to(W, H); ctx.line_to(x - 60, H); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.22); ctx.fill()
        ctx.move_to(x + 60, 0); ctx.line_to(x - 60, H)
        ctx.set_source_rgb(*P.INK); ctx.set_line_width(26); ctx.stroke_preserve()
        ctx.set_source_rgb(*P.YEL); ctx.set_line_width(12); ctx.stroke()
        emo(ctx, p["e2"], 810, 860 + 16 * math.sin(u * 3 + 1), 300, t, t0=ta)
        label(ctx, p["l2"], t, ta + 0.1, 810, 1130, 76, 460, 1)


def _qbez(a, c, b, s):
    return ((1 - s) ** 2 * a[0] + 2 * (1 - s) * s * c[0] + s * s * b[0],
            (1 - s) ** 2 * a[1] + 2 * (1 - s) * s * c[1] + s * s * b[1])


def path(ctx, t, L):
    p = L.p
    u = t - L.t0
    t0, t1 = L.t0 + 0.25, max(L.t0 + 1.2, L.t1 - 0.25)
    s = ease(prog(t, t0, t1))
    if p.get("drop"):
        K.globe(ctx, 540, 980, 400, t)
        ctx.move_to(540, 560); ctx.line_to(540, 1400)
        ctx.set_source_rgba(0.1, 0.05, 0.05, 0.85); ctx.set_line_width(70); ctx.stroke()
        glow(ctx, 540, 980, 160 + 15 * math.sin(u * 7), (1, 0.5, 0.1), 0.8)
        emo(ctx, p.get("eb", "🔥"), 540, 980, 130, t, t0=L.t0 + 0.1)
        y = lerp(470, 980, prog(t, t0, t1) ** 2)
        emo(ctx, p["e"], 540, y, 150, t, t0=L.t0 + 0.05, rot=u * 3)
        if p.get("lbl"):
            label(ctx, p["lbl"], t, L.t0 + 0.5, 830, 520, 80, 400, 1)
        return
    a, b = (230, 1240), (850, 470)
    c = (180, 520) if L.i % 2 else (900, 1200)
    emo(ctx, p["ea"], a[0], a[1], 240, t, t0=L.t0 + 0.02)
    emo(ctx, p["eb"], b[0], b[1], 270, t, t0=L.t0 + 0.12)
    pts = [_qbez(a, c, b, s * j / 30) for j in range(31)]
    dashed(ctx, pts, 9, P.YEL)
    x, y = pts[-1]
    x2, y2 = _qbez(a, c, b, min(1, s + 0.02))
    rot = math.atan2(y2 - y, x2 - x) + (math.pi / 4 if p["e"] in ("🚀",) else 0) if s < 0.999 else 0.0
    emo(ctx, p["e"], x, y, 170, t, t0=L.t0 + 0.2, rot=0 if p["e"] not in ("🚀", "✈️") else rot)
    if s >= 0.999:
        P.burst_fx(ctx, b[0], b[1], t, t1, dur=0.6, n=16, s=0.9)
    if p.get("lbl"):
        mx, my = _qbez(a, c, b, 0.5)
        label(ctx, p["lbl"], t, L.t0 + 0.45, clamp(mx, 270, 810), my - 140, 84, 520, L.i)


def orbit(ctx, t, L):
    p = L.p
    u = t - L.t0
    cx, cy, rx, ry = 540, 900, 360, 230
    n = p.get("n", 1)
    t0, t1 = L.t0 + 0.15, max(L.t0 + 1.0, L.t1 - 0.1)
    s = prog(t, t0, t1) * n
    ang = -math.pi / 2 + 2 * math.pi * s
    pts = [(cx + rx * math.cos(a / 40 * 2 * math.pi), cy + ry * math.sin(a / 40 * 2 * math.pi)) for a in range(41)]
    dashed(ctx, pts, 6, P.WHITE, (18, 16), 0.7)
    behind = math.sin(ang) < 0
    ox, oy = cx + rx * math.cos(ang), cy + ry * math.sin(ang)
    if behind:
        emo(ctx, p["e2"], ox, oy, 130, t, t0=L.t0 + 0.1)
    emo(ctx, p["e"], cx, cy, 330, t, t0=L.t0 + 0.02, rot=0.3 * u if p["e"] == "🌍" and p.get("spin") else 0)
    if not behind:
        emo(ctx, p["e2"], ox, oy, 150, t, t0=L.t0 + 0.1)
    if n >= 2:
        P.txt(ctx, f"×{min(int(s) + 1, int(math.ceil(n)))}", 870, 560, 110, P.YEL)


def scale(ctx, t, L):
    p = L.p
    u = t - L.t0
    ta = L.at(p.get("at2"), 0.8)
    th = p.get("tilt", 0) * 0.27 * ease_out_back(prog(t, ta, ta + 0.6), 2.2)
    th += 0.03 * math.sin(u * 3) * (1 if p.get("tilt", 0) == 0 else 0.3)
    px, py, hl = 540, 780, 390
    ctx.move_to(px, py); ctx.line_to(px - 120, 1300); ctx.line_to(px + 120, 1300); ctx.close_path()
    ctx.set_source_rgb(0.55, 0.35, 0.20); ctx.fill_preserve(); ctx.set_source_rgb(*P.INK); ctx.set_line_width(8); ctx.stroke()
    ends = []
    for sgn in (-1, 1):
        ex, ey = px + sgn * hl * math.cos(th), py + sgn * hl * math.sin(th)
        ends.append((ex, ey))
    ctx.move_to(*ends[0]); ctx.line_to(*ends[1])
    ctx.set_source_rgb(*P.INK); ctx.set_line_width(34); ctx.set_line_cap(1); ctx.stroke_preserve()
    ctx.set_source_rgb(1.0, 0.80, 0.25); ctx.set_line_width(20); ctx.stroke()
    ctx.arc(px, py, 26, 0, 2 * math.pi); ctx.set_source_rgb(*P.INK); ctx.fill()
    for j, (ex, ey) in enumerate(ends):
        e, lab = (p["e1"], p["l1"]) if j == 0 else (p["e2"], p["l2"])
        pyy = ey + 230
        ctx.move_to(ex, ey); ctx.line_to(ex - 120, pyy); ctx.move_to(ex, ey); ctx.line_to(ex + 120, pyy)
        ctx.set_source_rgb(*P.INK); ctx.set_line_width(6); ctx.stroke()
        ctx.save(); ctx.translate(ex, pyy); ctx.scale(1, 0.35); ctx.arc(0, 0, 160, 0, math.pi); ctx.restore()
        ctx.set_source_rgb(0.85, 0.85, 0.92); ctx.fill_preserve(); ctx.set_source_rgb(*P.INK); ctx.set_line_width(7); ctx.stroke()
        es = e.split()
        t0 = L.t0 + 0.1 if j == 0 else min(ta, L.t0 + 0.4)
        for q, ee in enumerate(es):
            emo(ctx, ee, ex + (q - (len(es) - 1) / 2) * 120, pyy - 85, 170 if len(es) == 1 else 130, t, t0=t0 + 0.08 * q)
        label(ctx, lab, t, t0 + 0.1, clamp(ex, 260, 820), pyy + 120, 54, 420, j)


def cta(ctx, t, L):
    p = L.p
    u = t - L.t0
    q = p.get("q", "COMMENT!")
    P.stamp(ctx, q, t, L.t0 + 0.05, W / 2, 340, fit(ctx, q, 140, 980), P.YEL, box=P.INK, rot=-0.03)
    emo(ctx, p.get("e", "🤔"), 820, 720 + 14 * math.sin(u * 3), 240, t, t0=L.t0 + 0.3)
    hop = -abs(math.sin(u * 4.6)) * 40
    K.watt(ctx, 400, 1330 + hop, 1.0, t, mouth=L.tl.mouth(t), mood="happy", look=(0.4, 0.2), pose="point_r", lit=1.0)
    ta = L.at(p.get("at2"), 0.9)
    emo(ctx, "👇", 760, 1250 + 26 * abs(math.sin(u * 6)), 150, t, t0=ta)


def watt_scene(ctx, t, L):
    p = L.p
    u = t - L.t0
    K.watt(ctx, 540, 1400 - abs(math.sin(u * 4)) * 30, 1.15, t, mouth=L.tl.mouth(t), mood=p.get("mood", "shocked"),
           look=(0.4, -0.4), pose=p.get("pose", "up"), lit=1.0)
    if p.get("e"):
        k = ease_out_back(prog(t, L.t0 + 0.2, L.t0 + 0.5), 2.0)
        if k > 0.03:
            for j, (dx, dy, r) in enumerate(((560, 980, 22), (610, 900, 34))):
                ctx.arc(dx, dy, r * k, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
            ctx.save(); ctx.translate(780, 660); ctx.scale(k, k)
            ctx.save(); ctx.scale(1.3, 1); ctx.arc(0, 0, 200, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*P.INK); ctx.set_line_width(8); ctx.stroke()
            ctx.restore()
            emo(ctx, p["e"], 780, 660, 240, t, t0=L.t0 + 0.3)


SCENES = dict(big=big, pair=pair, count=count, bars=bars, timeline=timeline, list=lst, tower=tower,
              rain=rain, zoom=zoom, meter=meter, clock=clock, split=split, path=path, orbit=orbit,
              scale=scale, cta=cta, watt=watt_scene)

# where the camera's close-up should land, and how close (wide layouts get gentler close-ups)
FOCUS = dict(big=((540, 900), 1.32), pair=((540, 900), 1.16), count=((540, 820), 1.12), bars=((540, 900), 1.14),
             timeline=((540, 900), 1.14), list=((540, 940), 1.12), tower=((540, 760), 1.25), rain=((540, 900), 1.3),
             zoom=((640, 820), 1.28), meter=((560, 880), 1.22), clock=((540, 840), 1.18), split=((540, 900), 1.12),
             path=((540, 860), 1.18), orbit=((540, 900), 1.25), scale=((540, 1000), 1.14), cta=((520, 1100), 1.25),
             watt=((560, 1000), 1.3))
