"""BO-117 (Sun Mar 21 2027): why a boomerang comes back to your hand.

Claim: a returning boomerang, thrown almost upright with fast spin, flies a loop and comes back.
Reason: its arms are small wings. Spinning while flying forward, the top arm moves forward through the air faster
than the bottom arm, so it makes more lift: a torque that would tip the boomerang over. Because it is spinning, the
torque instead turns its spin axis (gyroscopic precession), so the flight path keeps curving into a circle.
Precession rate Omega = tau / L (torque over spin angular momentum). Note: it is thrown near-vertical, NOT flat.
Sources: Hess, F., "The aerodynamics of boomerangs", Sci. Am. 219(5), 124 (1968); Vassberg, Int. J. Aerosp. Eng.
(2012) "Boomerang flight dynamics"; Hunt, H., Am. J. Phys. 67 (1999).
Cover: unfinished sentence + highlighted word + red arrow at the boomerang.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-117", hook="IT FLIES AWAY,\nTHEN COMES *BACK*", hook_out=2.0, hook_y=250, bpm=118, peak="slam",
            cta_mark="why", comment="Ever actually caught a boomerang? 👇", cap_y=1330, cta_y=1200,
            next_tease="Does your fridge light really turn off when you close the door?")

SCRIPT = [
    ("noodle", "I threw a stick, and it flew right back to my hand. Boomerangs are magic!", {"id": "claim"}),
    ("pip", "Not magic. A boomerang is two little wings, spinning as it flies.", {"id": "fact"}),
    ("noodle", "Wings? Like a plane?", {"id": "shock"}),
    ("pip", "Throw it almost upright, tilted just a little, with a fast spin. Never flat.", {"id": "test"}),
    ("pip", "The top wing spins forward into the wind, so it moves faster and gets more lift than the bottom.", {"id": "build"}),
    ("noodle", "So it should tip over, right?", {"id": "ask"}),
    ("pip", "It's spinning, so it can't just tip. Like a spinning top, it turns instead. Again and again, into a circle.", {"id": "slam"}),
    ("noodle", "It steers itself home!", {"id": "wow"}),
    ("pip", "That's gyroscopic precession. The push that should tip it becomes a steady turn.", {"id": "why", "caption": "Gyroscopic precession."}),
    ("noodle", "Then why did mine land in a tree?", {"id": "loop"}),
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
    return [_wt(("fact", "wings"), s("fact") + 2.0), _wt(("test", "upright"), s("test") + 1.0),
            _wt(("build", "lift"), s("build") + 3.8), _wt(("slam", "circle"), s("slam") + 5.0),
            _wt(("why", "precession"), s("why") + 1.0)]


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
        nm, npo = "neutral", "point_r"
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
    D.vgrad(ctx, (0.99, 0.95, 0.86), (1.00, 0.99, 0.95), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.86, 0.74, 0.52); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 620, 430, -2.4, t, L=95)


EQS = {"p": r"$\Omega = \dfrac{\tau}{L}$"}
WOOD = (0.85, 0.55, 0.28)


def _boom(ctx, x, y, s=1.0, rot=0.0, alpha=1.0):
    """Classic two-armed boomerang: two thick rounded arms meeting at an elbow (~110 deg)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.set_line_cap(1); ctx.set_line_join(1)
    for w, col in ((46, INK), (34, WOOD)):
        ctx.move_to(-105, 45); ctx.curve_to(-70, 0, -30, -25, 0, -30); ctx.curve_to(30, -25, 70, 0, 105, 45)
        ctx.set_source_rgba(*col, alpha); ctx.set_line_width(w); ctx.stroke()
    ctx.restore()


def path_card(ctx, t, tl, a, t0):
    """Top view: the boomerang flies a loop and returns to the thrower."""
    if a < 0.03:
        return
    u = clamp((t - t0) / 3.2, 0, 1)
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    cx, cy, R = 0, -40, 230
    ctx.arc(cx, cy, R, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(5); ctx.set_dash([16, 12]); ctx.stroke(); ctx.set_dash([])
    ang = math.pi / 2 - 2 * math.pi * u
    bx, by = cx + R * math.cos(ang), cy + R * math.sin(ang)
    _boom(ctx, bx, by, 0.7, rot=t * 14)
    B.emoji(ctx, "\U0001F9CD", cx, cy + R + 40, 110)
    D.label(ctx, "COMES BACK", 0, -330, size=44, fg=WHITE, bg=CORAL)
    ctx.restore()


def lift_card(ctx, t, tl, a):
    """Side view: upright spinning boomerang; top wing moves faster -> more lift."""
    if a < 0.03:
        return
    s = tl.s
    kl = ease(prog(t, _wt(("build", "lift"), s("build") + 3.8) - 0.3, _wt(("build", "lift"), s("build") + 3.8) + 0.3))
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    ctx.move_to(-380, 0); ctx.line_to(-200, 0); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    D.text(ctx, "flight", -300, -20, 32, INK)
    _boom(ctx, 0, 0, 1.4, rot=t * 9)
    ctx.arc(0, 0, 200, -2.6, -0.5); ctx.set_source_rgba(*TEAL, 0.8); ctx.set_line_width(6); ctx.stroke()
    D.text(ctx, "spin", 0, -220, 34, TEAL)
    def harrow(y, L, col):
        ctx.move_to(250, y); ctx.line_to(250 + L, y); ctx.set_source_rgb(*col); ctx.set_line_width(9); ctx.stroke()
        ctx.move_to(250 + L + 20, y); ctx.line_to(250 + L - 4, y - 16); ctx.line_to(250 + L - 4, y + 16); ctx.close_path(); ctx.fill()
    harrow(-130, 140 * max(kl, 0.3), CORAL)
    harrow(130, 50 * max(kl, 0.3), CORAL)
    D.text(ctx, "top wing: faster", 300, -175, 30, INK, alpha=max(kl, 0.3))
    D.text(ctx, "bottom: slower", 300, 185, 30, INK, alpha=max(kl, 0.3))
    if kl > 0.05:
        D.label(ctx, "MORE LIFT ON TOP", 0, 300, size=42, fg=WHITE, bg=CORAL, alpha=kl)
    ctx.restore()


def top_card(ctx, t, tl, a):
    """A spinning top doesn't fall, it turns: precession."""
    if a < 0.03:
        return
    s = tl.s
    kp = ease(prog(t, s("slam") + 1.6, s("slam") + 2.2))
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    ph = t * 1.6
    ctx.save(); ctx.translate(-170, 160); ctx.rotate(0.35 * math.sin(ph))
    ctx.move_to(0, 0); ctx.line_to(-90, -150); ctx.curve_to(-60, -210, 60, -210, 90, -150); ctx.close_path()
    ctx.set_source_rgb(*GOLD); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(0, -200); ctx.line_to(0, -250); ctx.stroke()
    ctx.restore()
    ctx.save(); ctx.translate(-170, 170); ctx.scale(1, 0.3); ctx.arc(0, 0, 110, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*TEAL, 0.7); ctx.set_line_width(5); ctx.set_dash([12, 10]); ctx.stroke(); ctx.set_dash([])
    D.text(ctx, "tips? no: turns", -170, 270, 34, INK)
    if kp > 0.05:
        ctx.arc(220, -20, 150, 0, 2 * math.pi * kp); ctx.set_source_rgb(*CORAL); ctx.set_line_width(7); ctx.stroke()
        _boom(ctx, 220 + 150 * math.cos(2 * math.pi * kp), -20 + 150 * math.sin(2 * math.pi * kp), 0.45, rot=t * 14)
        D.label(ctx, "TURN AFTER TURN", 220, 220, size=38, fg=WHITE, bg=CORAL, alpha=kp)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    path_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))), 0.3)
    lift_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("slam") - 0.1, s("slam") + 0.2))))
    top_card(ctx, t, tl, ease_out_back(prog(t, s("slam"), s("slam") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    B.eq_card(ctx, t, s("why") + 0.2, s("loop") - 0.1, B.EQ["p"], cy=560, maxw=520, sub="gyroscopic precession")
    path_card(ctx, t, tl, ease_out_back(prog(t, s("loop"), s("loop") + 0.35)) * (1 - ease(prog(t, s("loop") + 2.4, s("loop") + 2.7))), s("loop"))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
