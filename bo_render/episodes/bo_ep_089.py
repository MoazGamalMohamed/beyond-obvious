"""BO-089 (Sun Feb 21 2027): the Aristotle illusion — cross two fingers, touch your nose, feel two noses.

Crossing the index and middle fingers puts their normally outer-facing edges side by side. In everyday life those
two skin surfaces can only be touched at the same time by two separate objects, so the brain, reading touch
through its usual (uncrossed) map of finger positions, infers two objects: one nose feels like two.
Sources: Aristotle, Metaphysics / De Insomniis (4th c. BC); Benedetti, Perception 14, 315 (1985), "Processing of
tactile spatial information with crossed fingers".
Topic note: replaces the slate's "feel a bump that isn't there" (fingertip-vibration study) with the cleaner,
well-documented self-test.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-089", hook="ONE NOSE.\nWHY DO I FEEL *TWO*?", hook_out=2.0, hook_y=250, bpm=114,
            peak="slam", cta_mark="why", comment="How many noses did you feel? 👇", cap_y=1330, cta_y=1200,
            next_tease="Glass is basically melted sand. So why can you see through one and not the other?")

SCRIPT = [
    ("noodle", "Cross two fingers, touch your nose, and you feel two noses!", {"id": "claim"}),
    ("pip", "Everyone does. It's the Aristotle illusion. He noticed it over two thousand years ago.", {"id": "fact"}),
    ("noodle", "Two noses? I only have one!", {"id": "shock"}),
    ("pip", "Cross your fingers, and the outside edges of two fingers end up side by side.", {"id": "test", "caption": "Two outside edges, side by side."}),
    ("pip", "Normally those edges face away. Only two separate things could touch both at once.", {"id": "build"}),
    ("noodle", "So my brain assumes there must be two objects?", {"id": "ask"}),
    ("pip", "Exactly. It reads your fingers as uncrossed, so one nose turns into two.", {"id": "slam", "caption": "One nose becomes two."}),
    ("noodle", "My brain is guessing, even about my own nose?", {"id": "wow"}),
    ("pip", "Always. Touch is a best guess, built from where your fingers usually are.", {"id": "why", "caption": "Touch is a best guess."}),
    ("noodle", "So how many noses do you feel right now?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
SKIN = (0.96, 0.80, 0.64)
SKIN_D = (0.80, 0.60, 0.46)
MARK = (0.35, 0.75, 1.0)


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "mouse"), s("test") + 1.2), _wt(("test", "bear"), s("test") + 3.0), _wt(("build", "flies"), s("build") + 1.0),
            _wt(("slam", "squared"), s("slam") + 1.4), _wt(("why", "skin"), s("why") + 0.8)]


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
        B.red_arrow(ctx, 712, 560, -2.3, t, L=95)


def _finger(ctx, bx, by, ang, L, mark, glow, a):
    """Finger from base (bx,by) at angle ang (0 = straight up). mark=-1/+1 puts a dot on its left/right edge."""
    ctx.save(); ctx.translate(bx, by); ctx.rotate(ang)
    D.rrect(ctx, -46, -L, 92, L + 40, 46); ctx.set_source_rgba(*SKIN, a); ctx.fill_preserve()
    ctx.set_source_rgba(*SKIN_D, a); ctx.set_line_width(6); ctx.stroke()
    D.rrect(ctx, -28, -L + 14, 56, 60, 24); ctx.set_source_rgba(1, 0.92, 0.88, a); ctx.fill()
    for yy in (-L * 0.55, -L * 0.25):
        ctx.move_to(-22, yy); ctx.line_to(22, yy); ctx.set_source_rgba(*SKIN_D, 0.7 * a); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def _mark_pos(bx, by, ang, L, mark):
    lx, ly = mark * 46, -L + 70
    return bx + lx * math.cos(ang) - ly * math.sin(ang), by + lx * math.sin(ang) + ly * math.cos(ang)


def card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(0.10, 0.18, 0.28); ctx.fill()
    cross = ease(clamp(prog(t, s("test") + 0.3, s("test") + 1.5), 0, 1))
    touch = ease(clamp(prog(t, _wt(("build", "both"), s("build") + 3.0) - 0.6, _wt(("build", "both"), s("build") + 3.0) + 0.2), 0, 1))
    two = ease(clamp(prog(t, _wt(("slam", "two"), s("slam") + 3.0) - 0.4, _wt(("slam", "two"), s("slam") + 3.0) + 0.3), 0, 1))
    ox = -150
    ctx.save(); D.rrect(ctx, -470, -360, 940, 720, 40); ctx.clip()
    D.rrect(ctx, ox - 140, 200, 280, 220, 60); ctx.set_source_rgba(*SKIN, 1); ctx.fill()
    L = 300
    ia = lerp(-0.10, 0.30, cross); ma = lerp(0.10, -0.34, cross)
    _finger(ctx, ox - 52, 220, ia, L, -1, touch, 1.0)          # index: mark on its outer (left) edge
    _finger(ctx, ox + 52, 220, ma, L, +1, touch, 1.0)          # middle (on top when crossed): mark on outer (right) edge
    ctx.restore()
    m1 = _mark_pos(ox - 52, 220, ia, L, -1); m2 = _mark_pos(ox + 52, 220, ma, L, +1)
    for (mx, my) in (m1, m2):
        ctx.arc(mx, my, 15 + 8 * touch, 0, 2 * math.pi); ctx.set_source_rgba(*MARK, 1); ctx.fill()
        ctx.arc(mx, my, 15 + 8 * touch, 0, 2 * math.pi); ctx.set_source_rgba(*WHITE, 1); ctx.set_line_width(4); ctx.stroke()
    kl = min(1, prog(t, s("fact") + 0.5, s("fact") + 0.9)) * (1 - cross)
    if kl > 0.03:
        D.label(ctx, "outer edges", ox, -270, size=32, fg=INK, bg=MARK, alpha=kl)
    ks = min(1, prog(t, _wt(("test", "side"), s("test") + 2.6), _wt(("test", "side"), s("test") + 2.6) + 0.3)) * (1 - two)
    if cross > 0.5 and ks > 0.03:
        D.label(ctx, "outer edges now side by side", 0, -330, size=32, fg=INK, bg=MARK, alpha=ks)
    if touch > 0.03:
        nx_ = (m1[0] + m2[0]) / 2; ny_ = min(m1[1], m2[1]) - 52
        B.emoji(ctx, "👃", nx_, lerp(ny_ - 200, ny_, touch), 100, alpha=touch)
    # brain's guess
    if two > 0.03:
        bx, by = 260, -80
        ctx.arc(bx, by, 150 * two, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
        for (cx, cy, rr) in ((100, 60, 22), (70, 110, 14)):
            ctx.arc(cx, cy, rr * two, 0, 2 * math.pi); ctx.fill()
        B.emoji(ctx, "👃", bx - 55, by, 95, k=two)
        B.emoji(ctx, "👃", bx + 55, by, 95, k=two)
        D.label(ctx, "brain: TWO noses", bx, by + 200, size=34, fg=WHITE, bg=RED, alpha=two)
    kg = min(1, prog(t, _wt(("why", "guess"), s("why") + 1.4), _wt(("why", "guess"), s("why") + 1.4) + 0.3))
    if t > s("why") and kg > 0.03:
        D.label(ctx, "ARISTOTLE ILLUSION", 0, -330, size=36, fg=WHITE, bg=RED, alpha=kg)
    elif t > s("fact") + 0.3 and t < s("test"):
        D.label(ctx, "ARISTOTLE ILLUSION", 0, -330, size=34, fg=WHITE, bg=RED, alpha=min(1, prog(t, s("fact") + 1.0, s("fact") + 1.3)))
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
