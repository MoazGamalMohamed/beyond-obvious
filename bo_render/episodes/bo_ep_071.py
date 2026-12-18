"""BO-071 (Wed Feb 3 2027): drop a hanging Slinky and its bottom end hangs in the air until the top arrives.

Claim: hold a Slinky by one end so it stretches under its own weight, then let go. You expect the whole
thing to fall at once. Instead the BOTTOM end stays put, hanging in the air, until the collapsing top reaches
it; only then does the whole bunched spring fall. The reason: releasing the top removes the tension that was
holding the top up, and that change (a release/compression wave) travels DOWN the spring at a finite speed,
v = sqrt(T/mu) (T = local tension, mu = mass per unit length). Until that signal arrives, every lower coil
still feels exactly the tension that balanced gravity a moment ago, so it does not accelerate. The centre of
mass, meanwhile, falls in ordinary free fall the entire time (the top accelerates faster than g by as much as
the bottom lags).
Sources: R. C. Cross & M. S. Wheatland, "Modeling a falling Slinky," Am. J. Phys. 80, 1051 (2012).
Cover style: NOODLE releasing a hanging Slinky, bottom coil frozen on a dashed line, red arrow at it (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-071", hook="DROP A SLINKY — THE\nBOTTOM *HANGS*", hook_out=2.0, hook_y=250, bpm=110, peak="slam",
            cta_mark="why", comment="Guess: does the bottom fall, rise, or wait? 👇", cap_y=1330, cta_y=1200,
            next_tease="Why does a helium balloon lean forward when the car speeds up?")

SCRIPT = [
    ("noodle", "I'll drop this hanging Slinky. The whole thing falls, obviously.", {"id": "claim"}),
    ("pip", "Watch the bottom end. It won't move at all, for a moment.", {"id": "fact"}),
    ("noodle", "It just hangs in the air? That breaks gravity!", {"id": "shock"}),
    ("pip", "It doesn't. The bottom simply hasn't gotten the message yet.", {"id": "test"}),
    ("pip", "Letting go removes the tension at the top. That release races down the coils as a wave.", {"id": "build", "caption": "The release travels down as a wave."}),
    ("noodle", "And until it arrives?", {"id": "ask"}),
    ("pip", "Every lower coil still feels the tension holding it up, so it stays frozen. The top crashes down to meet it.", {"id": "slam"}),
    ("noodle", "The bottom waits for the news to arrive?", {"id": "wow"}),
    ("pip", "Yes. The center of mass falls the whole time. The bottom just waits for the signal.", {"id": "why"}),
    ("noodle", "Wait. The bottom waits for permission to fall?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.45, 14)]
EQS = {"v": r"$v=\sqrt{\dfrac{T}{\mu}}$"}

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
    return [_wt(("fact", "bottom"), s("fact") + 0.6), _wt(("build", "wave"), s("build") + 2.2),
            _wt(("slam", "frozen"), s("slam") + 1.6), _wt(("slam", "crashes"), s("slam") + 3.0),
            _wt(("why", "signal"), s("why") + 2.6), _wt(("wow", "news"), s("wow") + 0.6)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 560),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 2.0, NX + 40, 1075),
            (s("build"), 1.24, 540, 560),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.20, 540, 560),
            (s("wow"), 2.0, NX + 40, 1075),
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
    pm, ppo = ("smug", "point_l") if s("fact") <= t < s("shock") or s("build") <= t < s("ask") or s("slam") <= t < s("loop") else ("deadpan", "hips")
    return {"n": dict(x=NX, s=NS, mood=nm, pose=npo), "p": dict(x=PX, s=PS, mood=pm, pose=ppo)}


def background(ctx, t, tl):
    D.vgrad(ctx, (0.12, 0.14, 0.22), (0.20, 0.22, 0.34), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.16, 0.18, 0.28); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.11, 0.12, 0.20); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 660, 880, -1.9, t, L=95)


# ---- the Slinky ------------------------------------------------------------------------------------
NC = 14                                                                        # coils
TOP0, SPREAD = -300, 40                                                        # hanging: top y, coil spacing


def _coil(ctx, y, rx=96, a=1.0):
    ctx.save(); ctx.translate(0, y); ctx.scale(1.0, 0.26)
    ctx.arc(0, 0, rx, 0, 2 * math.pi)
    ctx.set_source_rgba(0.40, 0.80, 0.95, a); ctx.set_line_width(34); ctx.stroke()
    ctx.restore()


def slinky_card(ctx, t, tl, a):
    """Hanging Slinky: on release the top collapses down while the bottom coil stays frozen until the front arrives."""
    if a < 0.03:
        return
    s = tl.s
    t_rel = s("slam") + 0.4
    t_meet = _wt(("slam", "crashes"), s("slam") + 2.9) + 0.3
    p = ease(clamp(prog(t, t_rel, t_meet), 0.0, 1.0))                          # collapse progress 0..1
    y_bottom = TOP0 + (NC - 1) * SPREAD
    f = p * (NC - 1)                                                           # the collapse front coil index
    yf = TOP0 + f * SPREAD                                                     # front y (still-hanging position there)
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40)
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()
    ctx.rectangle(-440, -360, 880, 720); ctx.set_source_rgb(0.08, 0.09, 0.16); ctx.fill()
    # the frozen-bottom marker (until the front reaches the bottom)
    if p < 0.98:
        ctx.move_to(-360, y_bottom); ctx.line_to(360, y_bottom)
        ctx.set_source_rgba(*CORAL, 0.9); ctx.set_line_width(5); ctx.set_dash([16, 12]); ctx.stroke(); ctx.set_dash([])
    for i in range(NC):                                                       # draw every coil
        if i <= f:                                                            # collapsed: bunched just above the front
            y = yf - (f - i) * 7
        else:                                                                 # not yet reached: still hanging in place
            y = TOP0 + i * SPREAD
        _coil(ctx, y)
    # center of mass falls in ordinary free fall the whole time
    if t >= t_rel:
        com0 = (TOP0 + y_bottom) / 2
        yc = com0 + (y_bottom - com0 + 20) * ease(clamp((t - t_rel) / (t_meet - t_rel), 0, 1)) ** 2
        B.emoji(ctx, "⊕", 230, min(yc, y_bottom + 10), 60, alpha=0.9)
        D.text(ctx, "center of mass", 232, min(yc, y_bottom + 10) + 58, 26, (0.75, 0.78, 0.9))
    ctx.restore()
    D.rrect(ctx, -440, -360, 880, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    kf = ease_out_back(prog(t, _wt(("slam", "frozen"), s("slam") + 1.4), _wt(("slam", "frozen"), s("slam") + 1.4) + 0.3))
    if kf > 0.03 and p < 0.9:
        D.label(ctx, "BOTTOM: FROZEN", 0, 330, size=44, fg=WHITE, bg=CORAL, alpha=min(1, kf))
    if p >= 0.9:
        D.label(ctx, "NOW IT FALLS", 0, 330, size=44, fg=INK, bg=YELLOW, alpha=min(1, prog(t, t_meet, t_meet + 0.3)))
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    slinky_card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    B.eq_card(ctx, t, s("build") + 0.2, s("ask") - 0.1, B.EQ["v"], cy=560, maxw=460, sub="the release races down the coils")
    slinky_card(ctx, t, tl, ease_out_back(prog(t, s("ask"), s("ask") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
