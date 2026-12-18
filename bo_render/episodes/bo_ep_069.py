"""BO-069 (Mon Feb 1 2027): why the night sky is dark though stars fill every direction (Olbers' paradox).

Claim: if the universe were infinite, static and eternal, every line of sight would eventually land on the
surface of a star, so the whole sky would blaze as bright as the Sun, day and night. It doesn't: the night
sky is dark. This is Olbers' paradox. The resolution is NOT dust (dust would heat up and re-radiate). The sky
is dark mainly because the universe has a FINITE AGE (~13.8 billion years): light from stars beyond the
distance light has had time to travel since the beginning has simply not reached us yet, so most sightlines
end in the dark instead of on a star. The expansion of the universe adds to the darkness by redshifting the
light of the most distant, oldest sources toward the invisible. So the darkness of night is evidence that the
universe had a beginning and is expanding.
Sources: E. Harrison, "Darkness at Night: A Riddle of the Universe" (Harvard Univ. Press, 1987); P. S. Wesson,
Astrophys. J. 367, 399 (1991), "Olbers' paradox and the spectral intensity of the extragalactic background
light."
Cover style: NOODLE craning up at a dark starry sky, red arrow at the dark gaps between stars (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-069", hook="WHY IS THE NIGHT SKY\n*DARK*?", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="If space is full of stars, why is night black? 👇", cap_y=1330, cta_y=1200,
            next_tease="Why do stirred tea leaves gather in the middle?")

SCRIPT = [
    ("noodle", "Space is full of stars, in every direction, forever.", {"id": "claim"}),
    ("pip", "So pick any direction. Your line of sight must end on a star.", {"id": "fact"}),
    ("noodle", "Then the whole night sky should be on fire!", {"id": "shock"}),
    ("pip", "It should blaze pure white. That is Olbers' paradox.", {"id": "test", "caption": "It should blaze white. Olbers' paradox."}),
    ("pip", "In an endless, ageless universe, every sightline ends on a star. No gaps.", {"id": "build"}),
    ("noodle", "But the night is black. So where did all that light go?", {"id": "ask"}),
    ("pip", "The universe is young. Light from the farthest stars has not reached us yet.", {"id": "slam"}),
    ("noodle", "So the dark is just the edge of what we can see?", {"id": "wow"}),
    ("pip", "And expansion stretches the oldest light away. Night is dark because space is young and still growing.", {"id": "why"}),
    ("noodle", "Wait. The dark proves the universe had a beginning?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "pop"), ("ask", "whoosh"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.35, 12)]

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
    return [_wt(("fact", "direction"), s("fact") + 0.6), _wt(("fact", "star"), s("fact") + 1.8),
            _wt(("test", "blaze"), s("test") + 0.4), _wt(("test", "paradox"), s("test") + 1.6),
            _wt(("build", "sightline"), s("build") + 1.2), _wt(("ask", "black"), s("ask") + 0.9),
            _wt(("slam", "young"), s("slam") + 0.5), _wt(("slam", "reached"), s("slam") + 2.2),
            _wt(("why", "expansion"), s("why") + 0.5), _wt(("why", "growing"), s("why") + 3.0)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 560),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.22, 540, 560),
            (s("build"), 1.30, 540, 560),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.22, 540, 560),
            (s("wow"), 2.0, NX + 40, 1075),
            (s("why"), 1.26, 540, 560),
            (s("loop"), 1.45, 540, 1040),
            (tl.duration + 1, 1.5, 540, 1040)], tl, events(tl))


# ---- deterministic starfield for the background ---------------------------------------------------
_RNG = __import__("random").Random(69)
STARS = [(_RNG.uniform(-200, 1280), _RNG.uniform(-120, B.FEET - 120),
          _RNG.uniform(1.6, 4.2), _RNG.uniform(0.35, 1.0), _RNG.uniform(0, 6.28)) for _ in range(90)]


def _star(ctx, x, y, r, a=1.0, col=(1, 1, 1)):
    ctx.arc(x, y, r * 2.6, 0, 2 * math.pi); ctx.set_source_rgba(col[0], col[1], col[2], 0.16 * a); ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(col[0], col[1], col[2], a); ctx.fill()


def cast(t, tl):
    s = tl.s
    if t < s("fact"):
        nm, npo = "happy", "up"
    elif t < s("shock"):
        nm, npo = "neutral", "chin"
    elif t < s("test"):
        nm, npo = "shocked", "shrug"
    elif t < s("ask"):
        nm, npo = "neutral", "chin"
    elif t < s("slam"):
        nm, npo = "worried", "chin"
    elif t < s("why"):
        nm, npo = ("shocked", "up") if t < s("wow") else ("happy", "shrug")
    elif t < s("loop"):
        nm, npo = "neutral", "chin"
    else:
        nm, npo = "shocked", "point_r"
    pm, ppo = ("smug", "point_l") if s("fact") <= t < s("shock") or s("test") <= t < s("ask") or s("slam") <= t < s("loop") else ("deadpan", "hips")
    return {"n": dict(x=NX, s=NS, mood=nm, pose=npo, look=(0.3, -0.75)), "p": dict(x=PX, s=PS, mood=pm, pose=ppo)}


def background(ctx, t, tl):
    D.vgrad(ctx, (0.04, 0.05, 0.13), (0.10, 0.08, 0.22), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.05, 0.06, 0.14); ctx.fill()
    for (x, y, r, a, ph) in STARS:                                              # a quiet twinkling starfield
        tw = a * (0.65 + 0.35 * math.sin(t * 1.6 + ph))
        _star(ctx, x, y, r, tw)
    ctx.rectangle(-400, B.FEET - 14, 1900, 900); ctx.set_source_rgb(0.03, 0.03, 0.08); ctx.fill()


def front(ctx, t, tl):
    """Frame-0 cover arrow pointing at the dark gaps between the stars."""
    if t < 2.0:
        B.red_arrow(ctx, 760, 470, -2.4, t, L=95)


# ---- cards -----------------------------------------------------------------------------------------
def sky_card(ctx, t, tl, a):
    """Every sightline from the eye lands on a star, so the sky should blaze white; yet it stays black."""
    if a < 0.03:
        return
    s = tl.s
    kr = prog(t, s("fact") + 0.2, s("build") + 0.6)                             # rays fan out and reach stars
    kw = ease(prog(t, _wt(("test", "blaze"), s("test") + 0.3), _wt(("test", "blaze"), s("test") + 0.3) + 0.55))
    kb = ease(prog(t, _wt(("ask", "black"), s("ask") + 0.6), _wt(("ask", "black"), s("ask") + 0.6) + 0.5))
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40)
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()
    ctx.rectangle(-440, -360, 880, 720); ctx.set_source_rgb(0.05, 0.05, 0.14); ctx.fill()
    ex, ey = 0, 300                                                             # the observer's eye, card-local
    N = 9
    nv = int(round(N * min(1.0, kr)))
    for i in range(N):                                                          # fanning sightlines, each ending on a star
        if i >= nv:
            continue
        ang = -math.pi / 2 + lerp(-1.15, 1.15, i / (N - 1))
        L = 560
        tx, ty = ex + L * math.cos(ang), ey + L * math.sin(ang)
        ctx.move_to(ex, ey); ctx.line_to(tx, ty)
        ctx.set_source_rgba(1, 1, 1, 0.22 * (1 - kw)); ctx.set_line_width(3); ctx.stroke()
        _star(ctx, tx, ty, 6.5, (1 - kw))
    if kw > 0.02:                                                              # the predicted blaze: the card whites out
        ctx.rectangle(-440, -360, 880, 720); ctx.set_source_rgba(1, 1, 1, 0.92 * kw * (1 - kb)); ctx.fill()
    if kb > 0.02:                                                              # reality snaps back to black
        ctx.rectangle(-440, -360, 880, 720); ctx.set_source_rgba(0.04, 0.04, 0.11, kb); ctx.fill()
        for (x, y, r, al, ph) in STARS[:22]:
            _star(ctx, (x - 540) * 0.6, (y - 650) * 0.5 - 40, r, 0.8 * kb)
    ctx.restore()
    D.rrect(ctx, -440, -360, 880, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    if kw < 0.6 and kb < 0.6:                                                  # the observer's eye
        B.emoji(ctx, "👁️", ex, ey + 20, 110, alpha=min(1, a))
    kp = ease_out_back(prog(t, _wt(("test", "paradox"), s("test") + 1.4), _wt(("test", "paradox"), s("test") + 1.4) + 0.3))
    if kp > 0.03 and kb < 0.5:
        D.label(ctx, "OLBERS' PARADOX", 0, -290, size=46, fg=INK, bg=YELLOW, alpha=min(1, kp) * (1 - kb))
    if kb > 0.3:
        D.label(ctx, "BUT IT'S BLACK", 0, -290, size=50, fg=WHITE, bg=CORAL, alpha=min(1, kb))
    ctx.restore()


def resolve_card(ctx, t, tl, a):
    """A horizon grows out from us; stars inside have had time to reach us, stars beyond have not."""
    if a < 0.03:
        return
    s = tl.s
    kh = ease(prog(t, _wt(("slam", "young"), s("slam") + 0.3), _wt(("slam", "reached"), s("slam") + 2.0)))
    ke = ease_out_back(prog(t, _wt(("wow", "edge"), s("wow") + 0.2), _wt(("wow", "edge"), s("wow") + 0.2) + 0.3))
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40)
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()
    ctx.rectangle(-440, -360, 880, 720); ctx.set_source_rgb(0.05, 0.05, 0.14); ctx.fill()
    Rmax = 430
    R = Rmax * kh
    far = [(-330, -250), (300, -280), (360, 150), (-360, 180), (-120, -320), (150, 300), (-300, -40), (330, -30),
           (0, -330), (210, 260), (-230, 280), (90, -300)]
    near = [(-150, -120), (170, -90), (-60, 150), (120, 120), (-200, 40), (60, -180), (190, 60), (-90, -30)]
    for (x, y) in far:                                                          # beyond the horizon: light not here yet
        inside = (x * x + y * y) ** 0.5 < R
        _star(ctx, x, y, 7, 1.0 if inside else 0.22, (1, 1, 1) if inside else (0.5, 0.5, 0.6))
    for (x, y) in near:
        _star(ctx, x, y, 7, min(1.0, 0.3 + kh))
    ctx.arc(0, 0, max(1, R), 0, 2 * math.pi)                                    # the horizon of what has reached us
    ctx.set_source_rgba(*TEAL, 0.9); ctx.set_line_width(7); ctx.set_dash([16, 12]); ctx.stroke(); ctx.set_dash([])
    B.emoji(ctx, "🌍", 0, 0, 72)
    ctx.restore()
    D.rrect(ctx, -440, -360, 880, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    if kh > 0.1:
        D.label(ctx, "~13.8 BILLION YEARS OLD", 0, -300, size=40, fg=INK, bg=TEAL, alpha=min(1, kh * 1.4))
    if ke > 0.03:
        D.label(ctx, "LIGHT NOT HERE YET", 0, 310, size=42, fg=WHITE, bg=CORAL, alpha=min(1, ke))
    ctx.restore()


def redshift_card(ctx, t, tl, a):
    """Expansion stretches the oldest light: a wave reddens and fades on its way to us."""
    if a < 0.03:
        return
    s = tl.s
    kx = ease(prog(t, _wt(("why", "expansion"), s("why") + 0.3), _wt(("why", "expansion"), s("why") + 0.3) + 1.1))
    kg = ease_out_back(prog(t, _wt(("why", "growing"), s("why") + 2.6), _wt(("why", "growing"), s("why") + 2.6) + 0.3))
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -440, -300, 880, 600, 40)
    ctx.save(); D.rrect(ctx, -440, -300, 880, 600, 40); ctx.clip()
    ctx.rectangle(-440, -300, 880, 600); ctx.set_source_rgb(0.05, 0.05, 0.14); ctx.fill()
    _star(ctx, -360, -140, 10, 0.9 * (1 - 0.5 * kx), (1.0, 0.55, 0.5))          # a distant star, reddening
    B.emoji(ctx, "🌍", 360, -140, 70)
    X0, X1, Y = -300, 300, -140                                                 # the wave, stretched as it crosses
    ctx.move_to(X0, Y)
    for j in range(121):
        x = X0 + j * (X1 - X0) / 120
        f = j / 120.0
        wav = lerp(26, 90, f * kx)                                             # wavelength grows left->right
        amp = lerp(34, 20, f)
        ctx.line_to(x, Y + amp * math.sin((x - X0) / wav * 2 * math.pi))
    ctx.set_source_rgb(1.0, 0.45 + 0.1 * (1 - kx), 0.42); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()
    D.rrect(ctx, -440, -300, 880, 600, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    if kx > 0.1:
        D.label(ctx, "REDSHIFT", 0, -250, size=44, fg=INK, bg=GOLD, alpha=min(1, kx * 1.3))
    if kg > 0.03:
        D.label(ctx, "SPACE IS YOUNG & GROWING", 0, 240, size=44, fg=INK, bg=YELLOW, alpha=min(1, kg))
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    sky_card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("slam") - 0.1, s("slam") + 0.2))))
    resolve_card(ctx, t, tl, ease_out_back(prog(t, s("slam"), s("slam") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    redshift_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
