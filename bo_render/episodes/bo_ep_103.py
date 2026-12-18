"""BO-103 (Sun Mar 7 2027): the faint squiggles you see drifting against a bright sky are inside your own eye
(vitreous floaters, muscae volitantes). Self-experiment.

Claim: look at a bright, blank sky or wall and see-through threads and dots drift across your view.
Reason: the eye is filled with a clear gel, the vitreous humour. Tiny clumps of its collagen fibres (and
cells) float in it. In bright, even light each clump casts a shadow on the retina, and that shadow is what you
see. They drift because the gel sloshes when the eye moves, and they slide away when you try to look at one
because they move with the eye. Almost everyone has some; a sudden shower of new floaters with flashes of light
needs an eye doctor straight away (possible retinal tear).
Sources: American Academy of Ophthalmology, "What are floaters and flashes?"; NHS "Floaters and flashes in the eyes".
Cover style: unfinished sentence + highlighted word + red arrow at a floater in the sky (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-103", hook="THOSE SKY SQUIGGLES\nARE *IN YOUR EYE*", hook_out=2.0, hook_y=250, bpm=104, peak="slam",
            cta_mark="why", comment="Can you see your own floaters now? 👇", cap_y=1330, cta_y=1200,
            next_tease="That stomach growl isn't hunger. So what is it?")

SCRIPT = [
    ("noodle", "Look at a bright blue sky. See those little see-through squiggles drifting by?", {"id": "claim"}),
    ("pip", "Those aren't in the sky. They're floating inside your eyeball.", {"id": "fact"}),
    ("noodle", "There's stuff swimming in my eye?", {"id": "shock"}),
    ("pip", "Try it now. Look at a bright blank wall, then flick your eyes and watch them drift.", {"id": "test"}),
    ("pip", "Your eye is filled with a clear jelly. Tiny clumps of fiber float around in it.", {"id": "build"}),
    ("noodle", "But how can I see them?", {"id": "ask"}),
    ("pip", "Bright light makes each clump cast a shadow on the back of your eye. You see the shadow.", {"id": "slam"}),
    ("noodle", "I'm watching shadows inside my own eye!", {"id": "wow"}),
    ("pip", "They're called floaters. Try to look right at one, and it slides away, because it moves with your eye.", {"id": "why", "caption": "Floaters: shadows of clumps in the eye's jelly."}),
    ("noodle", "Wait. So the sky was clean the whole time?", {"id": "loop"}),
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
    return [_wt(("fact", "eyeball"), s("fact") + 2.2), _wt(("test", "flick"), s("test") + 3.0),
            _wt(("build", "clumps"), s("build") + 3.0), _wt(("slam", "shadow"), s("slam") + 2.4),
            _wt(("why", "slides"), s("why") + 3.0)]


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
    D.vgrad(ctx, (0.45, 0.72, 0.96), (0.80, 0.92, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.56, 0.78, 0.52); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 690, 610, -2.4, t, L=95)


def _squiggle(ctx, x, y, s, seed, alpha, ang=0.0):
    """A see-through floater: a thin wavy thread with a few beads, drawn twice (soft rim + pale core)."""
    rng = __import__("random").Random(seed)
    pts = []; xx, yy, a = 0.0, 0.0, rng.uniform(0, 6.28)
    for j in range(9):
        a += rng.uniform(-0.9, 0.9); xx += 22 * math.cos(a); yy += 22 * math.sin(a); pts.append((xx, yy))
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    for lw, col in ((13, (0.35, 0.45, 0.60, 0.30 * alpha)), (6, (0.95, 0.98, 1.0, 0.55 * alpha))):
        ctx.move_to(0, 0)
        for p in pts:
            ctx.line_to(*p)
        ctx.set_source_rgba(*col); ctx.set_line_width(lw); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke()
    for j in (2, 5, 8):
        ctx.arc(pts[j][0], pts[j][1], 9, 0, 2 * math.pi); ctx.set_source_rgba(0.35, 0.45, 0.60, 0.35 * alpha); ctx.fill()
    ctx.restore()


def sky_card(ctx, t, tl, a, chase=False):
    """Bright sky with floaters drifting (and, on 'why', one sliding away from a gaze ring that chases it)."""
    if a < 0.03:
        return
    s = tl.s
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40)
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()
    D.vgrad(ctx, (0.40, 0.68, 0.96), (0.72, 0.88, 1.00), -360, 360, -440, 440)
    for j, (x0, y0, sc) in enumerate([(-250, -150, 1.6), (120, -60, 1.2), (-60, 170, 1.0), (260, 210, 1.4), (-300, 120, 0.8)]):
        x = x0 + 40 * math.sin(0.5 * t + j) ; y = y0 + 55 * math.sin(0.33 * t + 2 * j) + 12 * t % 1
        if chase and j == 1:
            continue
        _squiggle(ctx, x, y, sc, 10 + j, 1.0, 0.2 * math.sin(0.4 * t + j))
    if chase:
        u = prog(t, s("why") + 1.0, s("loop"))
        gx, gy = lerp(-300, 180, ease(u)), lerp(-200, 80, ease(u))
        fx, fy = gx + 150 + 30 * math.sin(4 * t), gy - 40
        _squiggle(ctx, fx, fy, 1.4, 11, 1.0)
        ctx.arc(gx, gy, 70, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(7); ctx.stroke()
        ctx.move_to(gx - 20, gy); ctx.line_to(gx + 20, gy); ctx.move_to(gx, gy - 20); ctx.line_to(gx, gy + 20); ctx.stroke()
    ctx.restore()
    D.rrect(ctx, -440, -360, 880, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    if chase:
        D.label(ctx, "LOOK AT IT... IT SLIDES AWAY", 0, -300, size=38, fg=INK, bg=YELLOW)
    elif t >= s("fact"):
        D.label(ctx, "INSIDE YOUR EYE", 0, -300, size=42, fg=WHITE, bg=CORAL, alpha=ease(prog(t, s("fact") + 1.0, s("fact") + 1.4)))
    ctx.restore()


def eye_card(ctx, t, tl, a):
    """Cross-section of the eye: light in through the lens, clumps in the jelly, shadows on the retina."""
    if a < 0.03:
        return
    s = tl.s
    kc = ease(prog(t, _wt(("build", "clumps"), s("build") + 3.0) - 0.3, _wt(("build", "clumps"), s("build") + 3.0) + 0.3))
    ks = ease(prog(t, _wt(("slam", "shadow"), s("slam") + 2.4) - 0.3, _wt(("slam", "shadow"), s("slam") + 2.4) + 0.4))
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (0.98, 0.99, 1.0), lw=8)
    cx, R = 60, 250
    ctx.arc(cx, 0, R + 22, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=8)                # sclera
    ctx.arc(cx, 0, R, 0, 2 * math.pi); ctx.set_source_rgba(0.80, 0.92, 1.0, 1); ctx.fill()  # the jelly
    ctx.arc(cx, 0, R + 4, -1.0, 1.0); ctx.set_source_rgb(0.92, 0.45, 0.45); ctx.set_line_width(16); ctx.stroke()  # retina
    ctx.save(); ctx.translate(cx - R + 40, 0); ctx.scale(0.45, 1)
    ctx.arc(0, 0, 90, 0, 2 * math.pi); D.fill_stroke(ctx, (0.92, 0.96, 1.0), lw=6); ctx.restore()  # lens
    for yy in (-120, -60, 0, 60, 120):                                         # light rays across the eye
        ctx.move_to(-420, yy); ctx.line_to(cx + R - 8, yy * 0.6)
        ctx.set_source_rgba(1.0, 0.85, 0.30, 0.55); ctx.set_line_width(5); ctx.stroke()
    if kc > 0.02:
        for j, (x, y) in enumerate([(70, -50), (160, 40), (110, 110)]):
            _squiggle(ctx, x + 10 * math.sin(t + j), y, 0.7, 20 + j, kc)
            if ks > 0.02:                                                     # its shadow on the retina
                ang = math.atan2(y * 0.8, R)
                ctx.arc(cx, 0, R - 4, ang - 0.10, ang + 0.10)
                ctx.set_source_rgba(0.15, 0.15, 0.25, 0.85 * ks); ctx.set_line_width(24); ctx.stroke()
    D.text(ctx, "lens", cx - R + 40, -150, 32, INK)
    D.text(ctx, "jelly", cx - 20, -170, 32, INK)
    D.text(ctx, "retina", cx + R + 20, -200, 32, (0.80, 0.25, 0.25))
    if kc > 0.05:
        D.label(ctx, "FIBER CLUMPS", -220, -300, size=38, fg=INK, bg=YELLOW, alpha=kc)
    if ks > 0.05:
        D.label(ctx, "YOU SEE THEIR SHADOWS", 0, 300, size=40, fg=WHITE, bg=TEAL, alpha=ks)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    sky_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    eye_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    sky_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.6, s("loop") + 0.9))), chase=True)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
