"""BO-127 (Wed Mar 31 2027): one drop of water works as a magnifying glass.

Claim (try it): put a single drop of water on your phone screen and look through it: the screen's tiny red,
green and blue sub-pixels suddenly show up.
Reason: surface tension pulls a small drop into a dome, a curved surface like a convex lens. Light from the
screen refracts (bends) as it leaves the water into air and spreads out as if it came from a bigger, nearer
object, so you see a magnified virtual image. A smaller, more curved drop bends more strongly and magnifies
more; that is how simple ball-lens microscopes work.
Sources: Hecht, Optics (refraction, thin lenses); OpenStax University Physics Vol. 3, ch. 2 (magnifiers).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-127", hook="ONE DROP OF WATER\nIS A *MAGNIFIER*", hook_out=2.0, hook_y=250, bpm=110, peak="slam",
            cta_mark="why", comment="Try it: drop water on tiny print 👇", cap_y=1330, cta_y=1200,
            next_tease="Why does a cold can sweat on a hot day?")

SCRIPT = [
    ("noodle", "I spilled one drop of water on my phone, and the screen turned into tiny colored dots!", {"id": "claim"}),
    ("pip", "That drop is a magnifying glass. Those dots are your screen's real pixels.", {"id": "fact"}),
    ("noodle", "My screen is made of dots? It looks smooth!", {"id": "shock"}),
    ("pip", "Red, green and blue ones. Look through the drop and you can see each one.", {"id": "test"}),
    ("pip", "Water pulls itself into a little dome. That curved surface is shaped like a lens.", {"id": "build"}),
    ("noodle", "And a lens bends light?", {"id": "ask"}),
    ("pip", "Yes. Light leaving the drop bends outward, so the pixels look bigger than they are.", {"id": "slam"}),
    ("noodle", "So a raindrop is a free microscope!", {"id": "wow"}),
    ("pip", "Basically. It's refraction. Smaller, rounder drops bend light more and magnify more.", {"id": "why", "caption": "Refraction: a curved drop acts as a lens."}),
    ("noodle", "Wait. So could I build a microscope out of water?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("fact", "pixels"), s("fact") + 3.4), _wt(("test", "blue"), s("test") + 1.4),
            _wt(("build", "lens"), s("build") + 4.2), _wt(("slam", "bigger"), s("slam") + 3.6),
            _wt(("why", "refraction"), s("why") + 1.0)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.22, 540, 560),
            (s("fact"), 1.22, 540, 560),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.26, 540, 560),
            (s("build"), 1.24, 540, 560),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.22, 540, 560),
            (s("wow"), 1.3, 540, 600),
            (s("why"), 1.24, 540, 560),
            (s("loop"), 1.45, 540, 1040),
            (tl.duration + 1, 1.5, 540, 1040)], tl, events(tl))


def cast(t, tl):
    s = tl.s
    if t < s("fact"):
        nm, npo = "happy", "point_r"
    elif t < s("shock"):
        nm, npo = "neutral", "chin"
    elif t < s("ask"):
        nm, npo = "shocked", "shrug"
    elif t < s("slam"):
        nm, npo = "neutral", "chin"
    elif t < s("why"):
        nm, npo = ("shocked", "up") if t < s("wow") else ("happy", "shrug")
    elif t < s("loop"):
        nm, npo = "neutral", "chin"
    else:
        nm, npo = "shocked", "point_r"
    pm, ppo = ("smug", "point_l") if s("fact") <= t < s("shock") or s("test") <= t < s("ask") or s("slam") <= t < s("loop") else ("deadpan", "hips")
    return {"n": dict(x=NX, s=NS, mood=nm, pose=npo), "p": dict(x=PX, s=PS, mood=pm, pose=ppo)}


def background(ctx, t, tl):
    D.vgrad(ctx, (0.75, 0.88, 0.96), (0.93, 0.97, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.86, 0.93, 0.98); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.55, 0.60, 0.68); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 640, 560, -2.4, t, L=95)


def _panel(ctx, a, fill=(1, 1, 1)):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, fill, lw=8)


def _clip(ctx):
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()


SUB = [(0.95, 0.15, 0.15), (0.15, 0.85, 0.25), (0.20, 0.35, 0.98)]


def _screen(ctx, t):
    D.rrect(ctx, -330, -320, 660, 640, 50); D.fill_stroke(ctx, (0.12, 0.12, 0.16), lw=8)
    D.rrect(ctx, -300, -290, 600, 580, 30); ctx.set_source_rgb(0.98, 0.98, 1.0); ctx.fill()
    for j, w in enumerate([420, 360, 460, 300, 400, 440, 260]):
        D.rrect(ctx, -250, -230 + 70 * j, w, 26, 12); ctx.set_source_rgb(0.55, 0.58, 0.66); ctx.fill()


def _lens_view(ctx, cx, cy, r, k):
    """Inside the drop: magnified sub-pixel grid (k = reveal)."""
    ctx.save(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.clip()
    ctx.rectangle(cx - r, cy - r, 2 * r, 2 * r); ctx.set_source_rgb(0.08, 0.08, 0.10); ctx.fill()
    p = 42
    for i in range(-6, 7):
        for j in range(-6, 7):
            x0 = cx + i * p - p / 2; y0 = cy + j * p - p / 2
            for c in range(3):
                ctx.rectangle(x0 + 4 + c * 12, y0 + 4, 9, p - 8)
                ctx.set_source_rgba(*SUB[c], k); ctx.fill()
    ctx.restore()
    ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgba(0.75, 0.88, 1.0, 0.25); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.arc(cx - 0.4 * r, cy - 0.4 * r, 0.18 * r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill()


def phone_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    tp = _wt(("fact", "pixels"), s("fact") + 3.4)
    tb = _wt(("test", "blue"), s("test") + 1.4)
    _panel(ctx, a, (0.95, 0.96, 1.0))
    ctx.save(); ctx.scale(0.95, 0.95); _screen(ctx, t)
    k = ease(prog(t, 0.6, 1.4))
    _lens_view(ctx, 40, 30, 70 + 80 * k, k)
    ctx.restore()
    if t > tp:
        D.label(ctx, "REAL PIXELS", 0, -330, size=40, fg=WHITE, bg=INK)
    if t > tb:
        D.label(ctx, "RED · GREEN · BLUE", 0, 320, size=36, fg=INK, bg=YELLOW)
    ctx.restore()


def ray_card(ctx, t, tl, a):
    """Side view: dome-shaped drop on the screen, rays from a pixel bend outward at the surface;
    dashed back-traced rays show the bigger virtual pixel."""
    if a < 0.03:
        return
    s = tl.s
    tl_ = _wt(("build", "lens"), s("build") + 4.2)
    tb = _wt(("slam", "bigger"), s("slam") + 3.6)
    _panel(ctx, a, (0.95, 0.96, 1.0))
    ctx.rectangle(-420, 150, 840, 40); ctx.set_source_rgb(0.12, 0.12, 0.16); ctx.fill()
    D.label(ctx, "PHONE SCREEN", 0, 240, size=30, fg=INK, bg=WHITE)
    k = ease(prog(t, s("build") + 0.3, s("build") + 1.5))
    k = max(k, 0.02)
    ctx.save(); ctx.translate(0, 150); ctx.scale(1, k)
    ctx.arc(0, 0, 230, math.pi, 2 * math.pi); ctx.close_path()
    ctx.set_source_rgba(0.55, 0.78, 1.0, 0.75); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()
    ctx.rectangle(-14, 132, 28, 18); ctx.set_source_rgb(*SUB[1]); ctx.fill()
    if t > tl_:
        D.label(ctx, "DOME = LENS", 0, -300, size=40, fg=WHITE, bg=TEAL)
    if t > s("slam"):
        kr = ease(prog(t, s("slam") + 0.2, s("slam") + 1.4))
        for sx in (-1, 1):
            # ray from pixel to surface, then bends outward
            hx, hy = sx * 120, 150 - 230 * math.sin(math.acos(120 / 230))
            ex, ey = sx * 330, -300
            ctx.move_to(0, 141); ctx.line_to(lerp(0, hx, min(1, 2 * kr)), lerp(141, hy, min(1, 2 * kr)))
            if kr > 0.5:
                v = 2 * kr - 1
                ctx.line_to(lerp(hx, ex, v), lerp(hy, ey, v))
            ctx.set_source_rgb(*SUB[1]); ctx.set_line_width(7); ctx.stroke()
        if t > tb:
            for sx in (-1, 1):
                hx, hy = sx * 120, 150 - 230 * math.sin(math.acos(120 / 230))
                ctx.move_to(hx, hy); ctx.line_to(sx * 70, 141)
                ctx.set_dash([12, 10]); ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(4); ctx.stroke(); ctx.set_dash([])
            ctx.rectangle(-70, 126, 140, 30); ctx.set_source_rgba(*SUB[1], 0.55); ctx.fill()
            D.label(ctx, "LOOKS BIGGER", 0, 310, size=38, fg=INK, bg=YELLOW)
    ctx.restore()


def name_card(ctx, t, tl, a):
    if a < 0.03:
        return
    _panel(ctx, a, (0.95, 0.96, 1.0))
    _lens_view(ctx, 0, 60, 190, 1.0)
    D.label(ctx, "REFRACTION", 0, -270, size=58, fg=WHITE, bg=INK)
    D.label(ctx, "CURVED WATER BENDS LIGHT", 0, -190, size=34, fg=INK, bg=WHITE)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    phone_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    ray_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    name_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.3, s("loop") + 0.6))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
