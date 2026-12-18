"""BO-092 (Wed Feb 24 2027): spilled coffee dries into a dark ring, not a blob (the coffee-ring effect).

Claim: a dried coffee spill leaves almost all of its colour on the rim; the middle is nearly clean.
Reason: the drop's edge (contact line) gets pinned to the table, and evaporation is fastest at the thin edge.
To replace the water lost there, liquid flows outward from the centre (capillary flow) and carries the
suspended coffee particles to the rim, where they are deposited.
Sources: Deegan et al., Nature 389, 827 (1997), "Capillary flow as the cause of ring stains from dried
liquid drops"; Yunker et al., Nature 476, 308 (2011) (particle shape can suppress it).
Cover style: unfinished sentence + highlighted word, red arrow at the ring stain (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-092", hook="WHY COFFEE DRIES\nIN A *RING*", hook_out=2.0, hook_y=250, bpm=110, peak="slam",
            cta_mark="why", comment="Ever noticed the dark rim on a coffee stain? 👇", cap_y=1330, cta_y=1200,
            next_tease="A falling cat flips with nothing to push on. How?")

SCRIPT = [
    ("noodle", "I spilled my coffee, and it dried into a dark ring, not a blob.", {"id": "claim"}),
    ("pip", "Almost all the coffee ends up on the edge. The middle is nearly clean.", {"id": "fact"}),
    ("noodle", "Why would it all run to the edge?", {"id": "shock"}),
    ("pip", "Check any dried coffee spill. The rim is always the darkest part.", {"id": "test"}),
    ("pip", "The edge of the drop gets stuck to the table, and the thin edge dries fastest.", {"id": "build"}),
    ("noodle", "So the edge keeps running out of water?", {"id": "ask"}),
    ("pip", "Water flows outward to refill it, and that flow drags the coffee grains to the rim.", {"id": "slam"}),
    ("noodle", "The spill paints its own outline!", {"id": "wow"}),
    ("pip", "It's called the coffee ring effect. Physicists only explained it in nineteen ninety seven.", {"id": "why", "caption": "It's called the coffee ring effect. Physicists only explained it in 1997."}),
    ("noodle", "Wait. So every stain on my desk drew its own circle?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
COF = (0.45, 0.27, 0.14); COF_L = (0.80, 0.62, 0.45); TABLE = (0.98, 0.96, 0.92)


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("fact", "edge"), s("fact") + 1.8), _wt(("build", "fastest"), s("build") + 3.4),
            _wt(("slam", "outward"), s("slam") + 1.0), _wt(("slam", "rim"), s("slam") + 4.0),
            _wt(("why", "ring"), s("why") + 1.2)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 560),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.24, 540, 560),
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
    D.vgrad(ctx, (0.96, 0.90, 0.84), (1.0, 0.97, 0.93), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.95, 0.88, 0.80); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.70, 0.50, 0.34); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 760, 620, -2.4, t, L=95)


# ---- drawings -----------------------------------------------------------------------------------------
import random
_rng = random.Random(92)
PARTS = [(_rng.uniform(0, 2 * math.pi), math.sqrt(_rng.uniform(0, 1)), _rng.uniform(0.6, 1.0)) for _ in range(150)]


def _card(ctx, a, bg=TABLE):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, bg, lw=8)


def top_card(ctx, t, tl, a, k, label=None):
    """Top view of the drop; k = 0 (grains spread) .. 1 (grains piled on the rim, liquid gone)."""
    if a < 0.03:
        return
    _card(ctx, a)
    R = 250
    wet = 1 - clamp((k - 0.6) / 0.4, 0, 1)
    if wet > 0.01:
        ctx.arc(0, 20, R, 0, 2 * math.pi); ctx.set_source_rgba(*COF_L, 0.55 * wet); ctx.fill()
    for (th, r0, sz) in PARTS:
        r = lerp(r0, 0.94 + 0.05 * sz, clamp(k * (1.2 - 0.4 * r0), 0, 1)) * R
        ctx.arc(r * math.cos(th), 20 + r * math.sin(th), 7 * sz, 0, 2 * math.pi); ctx.set_source_rgb(*COF); ctx.fill()
    ctx.arc(0, 20, R, 0, 2 * math.pi); ctx.set_source_rgba(*COF, 0.25 + 0.6 * k); ctx.set_line_width(6 + 18 * k); ctx.stroke()
    if 0.05 < k < 0.95:
        for j in range(8):                                                       # outward flow arrows
            th = j * math.pi / 4 + 0.3
            r1, r2 = 70, 190
            ctx.move_to(r1 * math.cos(th), 20 + r1 * math.sin(th)); ctx.line_to(r2 * math.cos(th), 20 + r2 * math.sin(th))
            ctx.set_source_rgba(0.20, 0.45, 0.90, 0.85); ctx.set_line_width(8); ctx.stroke()
            ax, ay = r2 * math.cos(th), 20 + r2 * math.sin(th)
            ctx.move_to(ax + 24 * math.cos(th), ay + 24 * math.sin(th))
            ctx.line_to(ax + 14 * math.cos(th + 2.2), ay + 14 * math.sin(th + 2.2))
            ctx.line_to(ax + 14 * math.cos(th - 2.2), ay + 14 * math.sin(th - 2.2)); ctx.close_path(); ctx.fill()
    if label:
        D.label(ctx, label, 0, -300, size=40, fg=INK, bg=YELLOW)
    ctx.restore()


def side_card(ctx, t, tl, a):
    """Cross-section: pinned edges, evaporation strongest at the thin edge, flow outward under the cap."""
    if a < 0.03:
        return
    s = tl.s
    _card(ctx, a, (0.93, 0.97, 1.0))
    yb = 120
    ctx.rectangle(-420, yb, 840, 40); ctx.set_source_rgb(0.75, 0.58, 0.42); ctx.fill()   # table
    hk = 1 - 0.35 * ease(prog(t, s("slam"), s("why")))
    ctx.move_to(-330, yb)
    for i in range(61):
        x = -330 + 660 * i / 60.0
        ctx.line_to(x, yb - 190 * hk * (1 - (x / 330.0) ** 2))
    ctx.close_path(); ctx.set_source_rgba(*COF_L, 0.9); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    tp = _wt(("build", "stuck"), s("build") + 1.6)
    ap = ease(prog(t, tp - 0.1, tp + 0.3))
    for x in (-330, 330):                                                         # pinned contact line
        ctx.arc(x, yb, 16, 0, 2 * math.pi); ctx.set_source_rgba(*RED, ap); ctx.fill()
    to = _wt(("slam", "outward"), s("slam") + 1.0)
    af = ease(prog(t, to - 0.2, to + 0.3))
    if ap * (1 - af) > 0.05:
        D.label(ctx, "STUCK EDGE", -250, yb + 110, size=34, fg=WHITE, bg=RED, alpha=ap * (1 - af))
    te = _wt(("build", "fastest"), s("build") + 3.4)
    ae = ease(prog(t, te - 0.3, te + 0.2))
    for x in (-300, -230, -140, 0, 140, 230, 300):                                # evaporation, longer at edges
        L = lerp(40, 150, abs(x) / 300.0)
        y0 = yb - 190 * hk * (1 - (x / 330.0) ** 2) - 14
        ph = (t * 1.3 + abs(x) * 0.01) % 1.0
        ctx.move_to(x, y0 - 10 * ph); ctx.line_to(x, y0 - L * ae - 10 * ph)
        ctx.set_source_rgba(0.35, 0.60, 0.95, 0.8 * ae); ctx.set_line_width(7); ctx.stroke()
    if ae > 0.05:
        D.label(ctx, "DRIES FASTEST AT THE EDGE", 0, -300, size=38, fg=INK, bg=WHITE, alpha=ae)
    to = _wt(("slam", "outward"), s("slam") + 1.0)
    af = ease(prog(t, to - 0.2, to + 0.3))
    if af > 0.02:
        for j in range(10):                                                       # grains carried outward
            side = -1 if j % 2 else 1
            u = ((t - to) * 0.45 + j * 0.1) % 1.0
            x = side * lerp(20, 315, u); y = yb - 28 - 10 * math.sin(j)
            ctx.arc(x, y, 10, 0, 2 * math.pi); ctx.set_source_rgba(*COF, af); ctx.fill()
        for side in (-1, 1):
            ctx.move_to(side * 60, yb - 70); ctx.line_to(side * 250, yb - 40)
            ctx.set_source_rgba(0.20, 0.45, 0.90, af); ctx.set_line_width(9); ctx.stroke()
        D.label(ctx, "FLOW TO THE RIM", 0, yb + 110, size=36, fg=WHITE, bg=(0.20, 0.45, 0.90), alpha=af)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    k1 = ease(prog(t, 0.4, s("fact") + 2.4))
    top_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))), k1)
    tw = s("wow") - 0.1
    side_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, tw, tw + 0.3))))
    k2 = ease(prog(t, s("wow"), s("wow") + 1.6))
    top_card(ctx, t, tl, ease_out_back(prog(t, tw, tw + 0.35)) * (1 - ease(prog(t, s("loop") - 0.1, s("loop") + 0.2))), k2,
             label="COFFEE RING EFFECT" if t >= s("why") else None)
    if t >= s("loop"):
        top_card(ctx, t, tl, ease_out_back(prog(t, s("loop"), s("loop") + 0.35)), 1.0)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
