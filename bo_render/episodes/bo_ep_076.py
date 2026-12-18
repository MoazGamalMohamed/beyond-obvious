"""BO-076 (Mon Feb 8 2027): why a cut apple browns, and why lemon juice stops it (enzymatic browning).

Claim: slice an apple, leave it out, and the cut face browns within minutes; a squeeze of lemon keeps it pale
for hours. Cutting ruptures cells and frees the enzyme polyphenol oxidase (PPO), which, in the presence of
oxygen from the air, oxidizes the apple's natural phenols into quinones that polymerize into brown melanin
pigments -- "enzymatic browning." Lemon juice stops it two ways: its ascorbic acid (vitamin C) is an
antioxidant that reduces the quinones back before they can brown, and its low pH slows the enzyme itself.
Sources: enzymatic browning / polyphenol oxidase, standard food-chemistry result; USDA guidance on preventing
cut-fruit browning with acidic (vitamin C) dips.
Cover style: NOODLE holding two apple halves, the left one browning, the right pale with a lemon wedge (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-076", hook="WHY LEMON STOPS\nAN APPLE *BROWNING*", hook_out=2.0, hook_y=250, bpm=110, peak="slam",
            cta_mark="why", comment="What's your trick to keep fruit fresh? 👇", cap_y=1330, cta_y=1200,
            next_tease="A siren drops in pitch the instant it passes. But its note never changes. Why?")

SCRIPT = [
    ("noodle", "Slice an apple, leave it out, and in minutes it goes brown.", {"id": "claim"}),
    ("pip", "But squeeze lemon on it and it stays pale for hours.", {"id": "fact"}),
    ("noodle", "Lemon juice can freeze an apple in time?", {"id": "shock"}),
    ("pip", "Cutting the apple frees an enzyme. It meets oxygen from the air.", {"id": "test", "caption": "Enzyme meets oxygen."}),
    ("pip", "The enzyme and oxygen turn the apple's phenols into brown pigment.", {"id": "build"}),
    ("noodle", "So what does the lemon actually do?", {"id": "ask"}),
    ("pip", "Lemon is packed with vitamin C. It reverses the reaction and blocks the browning.", {"id": "slam", "caption": "Vitamin C blocks it."}),
    ("noodle", "The acid just undoes it?", {"id": "wow"}),
    ("pip", "Vitamin C is an antioxidant, and the acid slows the enzyme. That's enzymatic browning.", {"id": "why"}),
    ("noodle", "So a squeeze of lemon really keeps fruit fresh?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
CREAM = (0.97, 0.95, 0.80)
BROWN = (0.54, 0.34, 0.17)
SKIN = (0.82, 0.22, 0.24)
SEED = (0.26, 0.18, 0.10)
LEMON = (0.98, 0.84, 0.24)


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "oxygen"), s("test") + 1.6), _wt(("build", "brown"), s("build") + 2.2),
            _wt(("slam", "vitamin"), s("slam") + 0.8), _wt(("why", "antioxidant"), s("why") + 1.2)]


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


# ---- deterministic brown blotches ------------------------------------------------------------------
_RNG = __import__("random").Random(76)
_BLOTCH = [(_RNG.uniform(-1, 1) * 0.72, _RNG.uniform(-1, 1) * 0.72, _RNG.uniform(0.22, 0.42), _RNG.uniform(0, 1)) for _ in range(14)]


def _apple_face(ctx, cx, cy, r, brown_k, lemon_on):
    ctx.save()
    ctx.arc(cx, cy, r + 16, 0, 2 * math.pi); ctx.set_source_rgb(*SKIN); ctx.fill()          # skin ring
    ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgb(*CREAM); ctx.fill()               # pale flesh
    ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.clip()
    for bx, by, br, ph in _BLOTCH:                                                            # browning blotches
        k = clamp((brown_k - ph * 0.5) / 0.6, 0, 1)
        if k <= 0.01:
            continue
        ctx.arc(cx + bx * r, cy + by * r, br * r * k, 0, 2 * math.pi)
        ctx.set_source_rgba(*BROWN, 0.55 * k); ctx.fill()
    if brown_k > 0.5:                                                                         # overall tint when far gone
        ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgba(*BROWN, 0.30 * (brown_k - 0.5)); ctx.fill()
    ctx.restore()
    for a in range(5):                                                                        # core seeds (star)
        an = -math.pi / 2 + a * 2 * math.pi / 5
        ctx.save(); ctx.translate(cx + 0.34 * r * math.cos(an), cy + 0.34 * r * math.sin(an)); ctx.rotate(an + math.pi / 2)
        ctx.move_to(0, -11); ctx.curve_to(7, -4, 5, 9, 0, 12); ctx.curve_to(-5, 9, -7, -4, 0, -11); ctx.close_path()
        ctx.set_source_rgb(*SEED); ctx.fill(); ctx.restore()
    if lemon_on:                                                                              # faint protective sheen
        ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgba(*LEMON, 0.14); ctx.fill()


# ---- the two-apple card ----------------------------------------------------------------------------
def apple_card(ctx, t, tl, a):
    """Plain apple browns as the enzyme meets oxygen; the lemon apple stays pale (vitamin C)."""
    if a < 0.03:
        return
    s = tl.s
    kb = ease(clamp(prog(t, s("claim") + 0.4, s("slam")), 0, 1))                              # plain apple browns over time
    lemon_app = ease(clamp(prog(t, s("fact") + 0.3, s("fact") + 0.9), 0, 1))                  # lemon applied early
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -470, -360, 940, 720, 40)
    ctx.save(); D.rrect(ctx, -470, -360, 940, 720, 40); ctx.clip()
    ctx.rectangle(-470, -360, 940, 720); ctx.set_source_rgb(0.17, 0.27, 0.35); ctx.fill()
    _apple_face(ctx, -225, 10, 158, kb, False)                                                # PLAIN -> browns
    _apple_face(ctx, 225, 10, 158, 0.0, lemon_app > 0.5)                                      # LEMON -> pale
    # oxygen dots drifting onto the plain apple during the mechanism beat
    if s("test") < t < s("slam"):
        for i in range(5):
            ph = (t * 0.6 + i * 0.37) % 1.0
            ox, oy = -225 + math.sin(i * 2.1) * 120, -230 + ph * 220
            for dx in (-7, 7):
                ctx.arc(ox + dx, oy, 8, 0, 2 * math.pi)
            ctx.set_source_rgba(0.55, 0.80, 0.95, 0.8 * (1 - ph)); ctx.fill()
    # lemon wedge dripping onto the right apple
    if lemon_app > 0.02:
        ctx.save(); ctx.translate(225, -250 + 70 * (1 - min(1, lemon_app)))
        ctx.arc(0, 0, 34, math.radians(20), math.radians(160)); ctx.line_to(0, 0); ctx.close_path()
        ctx.set_source_rgb(*LEMON); ctx.fill_preserve(); ctx.set_source_rgb(0.85, 0.70, 0.12); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    D.label(ctx, "PLAIN", -225, -300, size=38, fg=INK, bg=CORAL, alpha=min(1, a))
    D.label(ctx, "LEMON", 225, -300, size=38, fg=INK, bg=TEAL, alpha=min(1, a))
    km = min(1, prog(t, s("build") + 1.0, s("build") + 1.4))
    if s("build") < t < s("ask") and km > 0.03:
        D.label(ctx, "ENZYME + OXYGEN", -225, 300, size=32, fg=INK, bg=CORAL, alpha=km)
    kv = min(1, prog(t, _wt(("slam", "vitamin"), s("slam") + 0.6), _wt(("slam", "vitamin"), s("slam") + 0.6) + 0.35))
    kv *= (1 - ease(clamp(prog(t, s("why"), s("why") + 0.3), 0, 1)))                          # clear before the summary
    if t > s("slam") and kv > 0.03:
        D.label(ctx, "VITAMIN C", 225, 300, size=34, fg=INK, bg=TEAL, alpha=kv)
    kw = ease_out_back(prog(t, _wt(("why", "antioxidant"), s("why") + 1.0), _wt(("why", "antioxidant"), s("why") + 1.0) + 0.3))
    if kw > 0.03 and t > s("why"):
        D.label(ctx, "ENZYMATIC BROWNING", 0, 300, size=40, fg=INK, bg=GOLD, alpha=min(1, kw))
    ctx.restore(); ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    apple_card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
