"""BO-082 (Sun Feb 14 2027): why soap cleans grease that water alone can't (surfactants and micelles).

Claim: plain water runs right off greasy hands, but soap lifts the grease away instantly. Water is polar and
grease is non-polar, so they refuse to mix. A soap molecule is a surfactant: it has a water-loving
(hydrophilic) head and an oil-loving (hydrophobic) tail. When you wash, the tails bury themselves into a
grease droplet while the heads stay out in the water, wrapping each blob of grease in a tiny ball called a
micelle. The micelle's outside is water-friendly, so the whole package -- grease trapped inside -- rinses
away with the water. Without soap the water just slides past the grease.
Sources: surfactants and micelle formation, standard colloid/surface chemistry (Royal Society of Chemistry).
Cover style: NOODLE scrubbing a greasy hand; soap molecules wrapping a grease blob into a micelle (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-082", hook="WHY SOAP BEATS\nGREASE, WATER *CAN'T*", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Why doesn't water alone wash off oil? 👇", cap_y=1330, cta_y=1200,
            next_tease="Press your arm against a doorframe, step out, and it floats up on its own. Why?")

SCRIPT = [
    ("noodle", "Grease on your hands laughs at plain water. Add soap and it's gone.", {"id": "claim"}),
    ("pip", "Water and grease refuse to mix. Soap is the middleman that joins them.", {"id": "fact"}),
    ("noodle", "A middleman molecule? For my greasy hands?", {"id": "shock"}),
    ("pip", "Each soap molecule has two ends: one loves water, one loves oil.", {"id": "test", "caption": "Water-end + oil-end."}),
    ("pip", "The oil-loving tails dive into the grease; the water-loving heads face out.", {"id": "build"}),
    ("noodle", "So the soap wraps around the grease?", {"id": "ask"}),
    ("pip", "Exactly. They surround each grease blob in a tiny ball, a micelle, and float it off.", {"id": "slam", "caption": "Grease trapped in a micelle."}),
    ("noodle", "The grease gets packaged and rinsed away?", {"id": "wow"}),
    ("pip", "Right. Soap is a surfactant. It smuggles oil into water. That's how it cleans.", {"id": "why"}),
    ("noodle", "So without soap, the water just slides past the grease?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
HEAD = (0.35, 0.72, 0.92)                        # water-loving head
TAIL = (0.95, 0.80, 0.30)                        # oil-loving tail
GREASEC = (0.86, 0.66, 0.20)
_RNG = __import__("random").Random(82)
_SCAT = [(_RNG.uniform(-420, 420), _RNG.uniform(-300, 300), _RNG.uniform(0, 6.28)) for _ in range(16)]


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "ends"), s("test") + 1.2), _wt(("build", "tails"), s("build") + 1.2),
            _wt(("slam", "micelle"), s("slam") + 1.4), _wt(("why", "surfactant"), s("why") + 1.0)]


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


def _soap(ctx, hx, hy, ang, ln=46):
    """A surfactant: a water-loving head (circle) and an oil-loving tail pointing along ang."""
    tx, ty = hx + math.sin(ang) * 10, hy - math.cos(ang) * 10
    ex, ey = hx + math.sin(ang) * ln, hy - math.cos(ang) * ln
    mx, my = (tx + ex) / 2 + math.sin(ang + 1.57) * 7, (ty + ey) / 2 - math.cos(ang + 1.57) * 7
    ctx.move_to(tx, ty); ctx.curve_to(mx, my, mx, my, ex, ey)
    ctx.set_source_rgb(*TAIL); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(hx, hy, 12, 0, 2 * math.pi); ctx.set_source_rgb(*HEAD); ctx.fill_preserve()
    ctx.set_source_rgb(0.18, 0.42, 0.60); ctx.set_line_width(3); ctx.stroke()


# ---- the micelle card ------------------------------------------------------------------------------
def soap_card(ctx, t, tl, a):
    """Soap molecules migrate to surround a grease blob, tails in / heads out, forming a micelle that floats off."""
    if a < 0.03:
        return
    s = tl.s
    assemble = ease(clamp(prog(t, s("build") + 0.5, s("slam") + 1.4), 0, 1))    # scattered -> micelle
    floatup = ease(clamp(prog(t, s("why") + 0.4, s("loop")), 0, 1))             # micelle drifts away
    cx, cy = 0.0, 40.0 - floatup * 300.0
    rg = 92.0
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -470, -360, 940, 720, 40)
    ctx.save(); D.rrect(ctx, -470, -360, 940, 720, 40); ctx.clip()
    D.vgrad(ctx, (0.14, 0.30, 0.46), (0.10, 0.22, 0.36), -360, 360)            # water
    # grease blob
    ctx.save()
    first = True
    for i in range(0, 361, 10):
        th = math.radians(i)
        r = rg * (1 + 0.06 * math.sin(3 * th + t * 2))
        x, y = cx + r * math.cos(th), cy + r * math.sin(th)
        ctx.line_to(x, y) if not first else ctx.move_to(x, y); first = False
    ctx.close_path(); ctx.set_source_rgb(*GREASEC); ctx.fill()
    ctx.restore()
    # soap molecules: scattered -> radial shell around the grease
    N = 16
    for i in range(N):
        th = 2 * math.pi * i / N - math.pi / 2
        hx_t = cx + (rg + 44) * math.cos(th); hy_t = cy + (rg + 44) * math.sin(th)
        ang_t = th + math.pi                                                   # tail points inward (into grease)
        sx, sy, sa = _SCAT[i]
        hx = lerp(sx, hx_t, assemble); hy = lerp(sy + 40, hy_t, assemble)
        ang = lerp(sa, ang_t, assemble)
        _soap(ctx, hx, hy, ang)
    ctx.restore()
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    # legend for the molecule ends
    kt = min(1, prog(t, _wt(("test", "ends"), s("test") + 1.0), _wt(("test", "ends"), s("test") + 1.0) + 0.35))
    if s("test") < t < s("slam") and kt > 0.03:
        D.label(ctx, "HEAD loves water", -248, -300, size=28, fg=INK, bg=HEAD, alpha=kt)
        D.label(ctx, "TAIL loves oil", 252, -300, size=28, fg=INK, bg=TAIL, alpha=kt)
    ks = min(1, prog(t, _wt(("slam", "micelle"), s("slam") + 1.2), _wt(("slam", "micelle"), s("slam") + 1.2) + 0.35))
    ks *= (1 - ease(clamp(prog(t, s("why"), s("why") + 0.3), 0, 1)))
    if t > s("slam") and ks > 0.03:
        D.label(ctx, "MICELLE", 0, -300, size=40, fg=INK, bg=TEAL, alpha=ks)
    kw = ease_out_back(prog(t, _wt(("why", "surfactant"), s("why") + 0.8), _wt(("why", "surfactant"), s("why") + 0.8) + 0.3))
    if kw > 0.03 and t > s("why"):
        D.label(ctx, "SURFACTANT", 0, -300, size=40, fg=INK, bg=GOLD, alpha=min(1, kw))
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    soap_card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
