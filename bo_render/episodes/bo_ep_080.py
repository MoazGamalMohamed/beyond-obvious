"""BO-080 (Fri Feb 12 2027): why leaves turn red and gold in autumn (chlorophyll drains, pigments revealed).

Claim: in autumn green leaves blaze into gold, orange and red. The yellows and oranges were in the leaf all
summer -- they come from carotenoid pigments -- but they were masked by the far more abundant green
chlorophyll the tree uses to capture sunlight. As days shorten and the tree prepares to drop its leaves it
stops making chlorophyll; the green breaks down and drains away, unmasking the carotenoids that were there all
along. The reds and purples are different: anthocyanins are made fresh in the autumn leaf. So the gold was
hiding under the green, while the red is brand new.
Sources: M. Archetti et al., "Unravelling the evolution of autumn colours," Trends Ecol. Evol. 24, 166 (2009);
plant physiology of chlorophyll breakdown and anthocyanin synthesis.
Cover style: NOODLE holding a leaf that is half green, half gold, as the green fades away (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-080", hook="AUTUMN GOLD WAS\n*HIDING* ALL SUMMER?", hook_out=2.0, hook_y=250, bpm=108, peak="slam",
            cta_mark="why", comment="Red, orange or gold — your favorite? 👇", cap_y=1330, cta_y=1200,
            next_tease="Heat a fridge magnet past a certain point and its pull just vanishes. Why?")

SCRIPT = [
    ("noodle", "In autumn, green leaves burst into red and gold.", {"id": "claim"}),
    ("pip", "The yellow and orange were there all summer. You just couldn't see them.", {"id": "fact"}),
    ("noodle", "Hidden colors? Right under the green?", {"id": "shock"}),
    ("pip", "A leaf is green because chlorophyll floods it to soak up sunlight.", {"id": "test", "caption": "Chlorophyll masks the rest."}),
    ("pip", "Underneath sit yellow and orange pigments, carotenoids, drowned out by the green.", {"id": "build"}),
    ("noodle", "So what changes in autumn?", {"id": "ask"}),
    ("pip", "The tree stops making chlorophyll. The green drains away and the gold shows through.", {"id": "slam", "caption": "Green drains → gold shows."}),
    ("noodle", "And the reds?", {"id": "wow"}),
    ("pip", "Those are made fresh in autumn. The gold was hiding; the red is brand new.", {"id": "why"}),
    ("noodle", "So the gold was there the whole time?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
GREEN = (0.22, 0.52, 0.22)
GOLDL = (0.93, 0.66, 0.14)
REDL = (0.78, 0.17, 0.15)


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "chlorophyll"), s("test") + 1.2), _wt(("build", "carotenoids"), s("build") + 2.0),
            _wt(("slam", "drains"), s("slam") + 1.2), _wt(("why", "fresh"), s("why") + 1.2)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 600),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.22, 540, 600),
            (s("build"), 1.26, 540, 600),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.20, 540, 600),
            (s("wow"), 2.0, NX + 40, 1075),
            (s("why"), 1.24, 540, 600),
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
    D.vgrad(ctx, (0.10, 0.18, 0.26), (0.14, 0.26, 0.34), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.12, 0.22, 0.30); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.09, 0.16, 0.22); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 710, 560, -2.3, t, L=95)


def _leaf(ctx, cx, cy, R):
    first = True
    for i in range(0, 361, 3):
        th = math.radians(i)
        lobe = abs(math.cos(2.5 * th)) ** 0.7
        r = R * (0.42 + 0.58 * lobe)
        x, y = cx + r * math.sin(th), cy - r * math.cos(th)
        ctx.line_to(x, y) if not first else ctx.move_to(x, y); first = False
    ctx.close_path()


def _veins(ctx, cx, cy, R):
    ctx.move_to(cx, cy + R * 0.95); ctx.line_to(cx, cy - R * 0.9)
    for a in (-1, 1):
        for fr in (0.25, 0.0, -0.25):
            ctx.move_to(cx, cy + R * fr); ctx.line_to(cx + a * R * 0.72, cy + R * fr - R * 0.5)
    ctx.set_source_rgba(0.25, 0.20, 0.10, 0.5); ctx.set_line_width(4); ctx.stroke()


# ---- the leaf card ---------------------------------------------------------------------------------
def leaf_card(ctx, t, tl, a):
    """The gold carotenoid layer is always there; the green chlorophyll on top drains to reveal it, then fresh red."""
    if a < 0.03:
        return
    s = tl.s
    chloro = 1.0 - ease(clamp(prog(t, s("test") + 0.3, s("slam") + 1.8), 0, 1))  # chlorophyll drains away
    anth = ease(clamp(prog(t, s("why") + 0.2, s("loop")), 0, 1))                 # red made fresh, late
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -470, -360, 940, 720, 40)
    ctx.save(); D.rrect(ctx, -470, -360, 940, 720, 40); ctx.clip()
    ctx.rectangle(-470, -360, 940, 720); ctx.set_source_rgb(0.15, 0.24, 0.33); ctx.fill()
    cx, cy, R = -110.0, -5.0, 232.0                                            # leaf (card-local)
    _leaf(ctx, cx, cy, R); ctx.set_source_rgb(*GOLDL); ctx.fill()
    _leaf(ctx, cx, cy, R); ctx.set_source_rgba(*GREEN, chloro); ctx.fill()
    if anth > 0.02:
        _leaf(ctx, cx, cy, R); ctx.set_source_rgba(*REDL, 0.55 * anth); ctx.fill()
    _veins(ctx, cx, cy, R)
    ctx.move_to(cx, cy + R * 0.9); ctx.line_to(cx, cy + R * 1.14); ctx.set_source_rgb(0.40, 0.28, 0.14); ctx.set_line_width(9); ctx.stroke()
    bx, by, bw, bh = 200.0, -150.0, 46.0, 300.0                                # pigment meter (three bars)
    bars = [("CHLOROPHYLL", GREEN, chloro), ("CAROTENOID", GOLDL, 0.82), ("ANTHOCYANIN", REDL, anth)]
    for i, (nm, col, lev) in enumerate(bars):
        x = bx + i * 86
        D.rrect(ctx, x, by, bw, bh, 10); ctx.set_source_rgba(1, 1, 1, 0.14); ctx.fill()
        if lev > 0.01:
            D.rrect(ctx, x, by + bh * (1 - lev), bw, bh * lev, 10); ctx.set_source_rgb(*col); ctx.fill()
    ctx.restore()
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    D.label(ctx, "SAME LEAF, SUMMER → FALL", 0, -300, size=32, fg=INK, bg=WHITE, alpha=min(1, a))
    kt = min(1, prog(t, _wt(("test", "chlorophyll"), s("test") + 1.0), _wt(("test", "chlorophyll"), s("test") + 1.0) + 0.35))
    if s("test") < t < s("ask") and kt > 0.03:
        D.label(ctx, "GREEN MASKS THE GOLD", -110, 300, size=30, fg=INK, bg=TEAL, alpha=kt)
    ks = min(1, prog(t, _wt(("slam", "drains"), s("slam") + 1.0), _wt(("slam", "drains"), s("slam") + 1.0) + 0.35))
    ks *= (1 - ease(clamp(prog(t, s("why"), s("why") + 0.3), 0, 1)))
    if t > s("slam") and ks > 0.03:
        D.label(ctx, "GREEN DRAINS → GOLD", -110, 300, size=30, fg=INK, bg=GOLD, alpha=ks)
    kw = ease_out_back(prog(t, _wt(("why", "fresh"), s("why") + 1.0), _wt(("why", "fresh"), s("why") + 1.0) + 0.3))
    if kw > 0.03 and t > s("why"):
        D.label(ctx, "RED IS MADE FRESH", -110, 300, size=32, fg=WHITE, bg=REDL, alpha=min(1, kw))
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    a = ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2)))
    if a > 0.03:
        leaf_card(ctx, t, tl, a)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
