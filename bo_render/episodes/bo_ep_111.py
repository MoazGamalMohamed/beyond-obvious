"""BO-111 (Mon Mar 15 2027): self-experiment. Cross two fingers, touch your nose (or a pea) with both tips and
you feel two (Aristotle's illusion).

Claim: with the middle finger crossed over the index finger, one small object between the tips feels like two.
Reason: crossing puts the two OUTER skin surfaces of the fingers next to each other. In the normal posture those
surfaces face away from each other, so they can only be touched at the same time by two separate objects. The
brain's touch map keeps assuming the usual finger positions, so it reports two objects. Described by Aristotle
(Metaphysics / On Dreams), 4th century BC.
Sources: Benedetti, Perception 14, 63 (1985) (tactile diplopia with crossed fingers); Aristotle, De Insomniis 460b.
Cover style: unfinished sentence + highlighted word + red arrow at the crossed fingers (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-111", hook="CROSS YOUR FINGERS,\nFEEL *TWO* NOSES", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="How many noses did you feel? 👇", cap_y=1330, cta_y=1200,
            next_tease="How does a swing climb higher when nobody pushes it?")

SCRIPT = [
    ("noodle", "Cross two fingers, and touch the tip of your nose with both.", {"id": "claim"}),
    ("pip", "Most people feel two noses. Your brain reports a second nose that isn't there.", {"id": "fact"}),
    ("noodle", "Two noses? I've only got one!", {"id": "shock"}),
    ("pip", "Close your eyes and roll a pea between the crossed fingertips. Same trick.", {"id": "test"}),
    ("pip", "Normally, the outer sides of those two fingers face away from each other.", {"id": "build"}),
    ("noodle", "So they never touch the same thing?", {"id": "ask"}),
    ("pip", "Right. One thing can't touch both outer sides at once. So your brain decides it must be two.", {"id": "slam"}),
    ("noodle", "My brain is using an old map of my hand!", {"id": "wow"}),
    ("pip", "It's the Aristotle illusion, over two thousand years old. Your brain trusts where your fingers usually are.", {"id": "why", "caption": "The Aristotle illusion."}),
    ("noodle", "Wait. So which nose is the real one?", {"id": "loop"}),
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
    return [_wt(("fact", "two"), s("fact") + 1.4), _wt(("test", "roll"), s("test") + 1.8),
            _wt(("build", "outer"), s("build") + 1.4), _wt(("slam", "two"), s("slam") + 4.2),
            _wt(("why", "aristotle"), s("why") + 0.8)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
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
    D.vgrad(ctx, (0.90, 0.95, 0.86), (0.97, 0.99, 0.94), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.72, 0.82, 0.62); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 690, 610, -2.4, t, L=95)


SKIN = (1.0, 0.82, 0.68)
HL = (0.95, 0.25, 0.35)


def _finger(ctx, x0, y0, x1, y1, w=58, outer_side=0, hl=0.0):
    """A finger from base (x0,y0) to tip (x1,y1); outer_side=+1/-1 marks which long side is the OUTER one
    (drawn as a red stripe with strength hl)."""
    ang = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0)
    ctx.save(); ctx.translate(x0, y0); ctx.rotate(ang)
    D.rrect(ctx, 0, -w / 2, L, w, w / 2); D.fill_stroke(ctx, SKIN, lw=6)
    ctx.save(); ctx.translate(L - 34, 0); ctx.scale(1, 0.75); ctx.arc(0, 0, 18, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(1, 0.93, 0.88, 1); ctx.fill()                         # nail
    if outer_side and hl > 0.02:
        yy = outer_side * (w / 2 - 6)
        ctx.move_to(L * 0.45, yy); ctx.line_to(L - 10, yy); ctx.set_source_rgba(*HL, hl); ctx.set_line_width(12); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def _hand(ctx, crossed, hl=0.0):
    """A hand from below: palm + index and middle fingers, either side by side or crossed (middle over index)."""
    D.rrect(ctx, -120, 120, 240, 200, 70); D.fill_stroke(ctx, SKIN, lw=6)     # palm
    if not crossed:
        _finger(ctx, -45, 150, -60, -140, outer_side=-1, hl=hl)               # index: outer = left
        _finger(ctx, 45, 150, 60, -150, outer_side=1, hl=hl)                  # middle: outer = right
    else:
        _finger(ctx, -45, 150, 30, -140, outer_side=-1, hl=hl)                # index leans right
        _finger(ctx, 45, 150, -30, -150, outer_side=1, hl=hl)                 # middle crosses over to the left


def nose_card(ctx, t, tl, a):
    """Crossed fingertips on a nose; a ghost second nose appears."""
    if a < 0.03:
        return
    s = tl.s
    kg = ease(prog(t, _wt(("fact", "two"), s("fact") + 1.4) - 0.2, _wt(("fact", "two"), s("fact") + 1.4) + 0.4))
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, WHITE, lw=8)
    ctx.save(); ctx.translate(0, -360)                                        # lower half of a face, nose at the fingertips
    ctx.arc(0, 0, 330, 0.05 * math.pi, 0.95 * math.pi); ctx.close_path(); D.fill_stroke(ctx, SKIN, lw=7)
    for gx, al in ((0, 1.0), (95 * kg, 0.5 * kg)):
        if al < 0.02:
            continue
        ctx.move_to(gx - 22, 120); ctx.curve_to(gx - 30, 200, gx - 70, 250, gx - 60, 275)
        ctx.curve_to(gx - 40, 300, gx + 40, 300, gx + 60, 275); ctx.curve_to(gx + 70, 250, gx + 30, 200, gx + 22, 120)
        ctx.set_source_rgba(1.0, 0.76, 0.62, al); ctx.fill_preserve(); ctx.set_source_rgba(*INK, al); ctx.set_line_width(6); ctx.stroke()
        for nx in (-24, 24):
            ctx.save(); ctx.translate(gx + nx, 282); ctx.scale(1.4, 0.7); ctx.arc(0, 0, 9, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgba(0.45, 0.25, 0.20, al); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(0, 45); ctx.scale(0.7, 0.7); _hand(ctx, True); ctx.restore()
    if kg > 0.05:
        D.label(ctx, "FEELS LIKE TWO", 220, -300, size=40, fg=WHITE, bg=CORAL, alpha=kg)
    ctx.restore()


def outer_card(ctx, t, tl, a):
    """Uncrossed: the outer sides (red) face away; only two separate objects can touch both."""
    if a < 0.03:
        return
    s = tl.s
    kh = ease(prog(t, _wt(("build", "outer"), s("build") + 1.4) - 0.2, _wt(("build", "outer"), s("build") + 1.4) + 0.3))
    ctx.save(); ctx.translate(540, 680); ctx.scale(a, a)
    D.rrect(ctx, -440, -400, 880, 720, 40); D.fill_stroke(ctx, WHITE, lw=8)
    ctx.save(); ctx.translate(0, 0); ctx.scale(0.95, 0.95); _hand(ctx, False, kh); ctx.restore()
    k2 = ease(prog(t, s("ask"), s("ask") + 0.4))
    for x in (-150, 150):
        ctx.arc(x, -120, 26, 0, 2 * math.pi); ctx.set_source_rgba(0.35, 0.70, 0.40, k2); ctx.fill()
    D.label(ctx, "OUTER SIDES FACE AWAY", 0, -350, size=38, fg=WHITE, bg=HL, alpha=kh)
    if k2 > 0.05:
        D.label(ctx, "= TWO SEPARATE THINGS", 0, 270, size=36, fg=INK, bg=YELLOW, alpha=k2)
    ctx.restore()


def crossed_card(ctx, t, tl, a):
    """Crossed: ONE pea touches both outer sides -> the brain counts two."""
    if a < 0.03:
        return
    s = tl.s
    k2 = ease(prog(t, _wt(("slam", "two"), s("slam") + 4.2) - 0.3, _wt(("slam", "two"), s("slam") + 4.2) + 0.3))
    ctx.save(); ctx.translate(540, 680); ctx.scale(a, a)
    D.rrect(ctx, -440, -400, 880, 720, 40); D.fill_stroke(ctx, WHITE, lw=8)
    ctx.save(); ctx.translate(-120, 30); ctx.scale(0.8, 0.8); _hand(ctx, True, 1.0)
    ctx.arc(0, -150, 24, 0, 2 * math.pi); ctx.set_source_rgb(0.35, 0.70, 0.40); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    D.text(ctx, "one pea", -120, 300, 34, INK)
    # thought bubble: the brain's verdict
    for (bx, by, r) in ((80, -150, 14), (120, -190, 20)):
        ctx.arc(bx, by, r, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=4)
    ctx.save(); ctx.translate(270, -230); ctx.scale(1.4, 1.0); ctx.arc(0, 0, 100, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, WHITE, lw=5)
    for x in (230, 310):
        ctx.arc(x, -230, 26, 0, 2 * math.pi); ctx.set_source_rgba(0.35, 0.70, 0.40, k2); ctx.fill()
    D.text(ctx, "brain:", 270, -290, 30, INK)
    D.label(ctx, "BRAIN COUNTS TWO", 200, 230, size=38, fg=WHITE, bg=CORAL, alpha=k2)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    nose_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    outer_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("slam") - 0.1, s("slam") + 0.2))))
    crossed_card(ctx, t, tl, ease_out_back(prog(t, s("slam"), s("slam") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    nose_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.5, s("loop") + 0.8))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
