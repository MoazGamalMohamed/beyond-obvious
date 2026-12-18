"""BO-124 (Sun Mar 28 2027): your reflection is upside down in the bowl of a spoon, upright on the back.

Claim: look into the inside of a spoon and you're upside down; turn it over and you're the right way up.
Reason: the inside of the bowl is a concave mirror. Rays from the top of your face hit the curve and are bent
down through a focus very close to the spoon (a few cm); you are much farther away than that focus, so the rays
cross and the image is inverted (and small). The back is a convex mirror: rays spread out, never cross, and the
image stays upright (and small). Hold your eye closer than the focal length and the concave side flips upright.
Sources: Hecht, Optics (spherical mirrors); OpenStax University Physics Vol. 3, sec. 2.3 (spherical mirrors).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-124", hook="WHY A SPOON TURNS YOU\n*UPSIDE DOWN*", hook_out=2.0, hook_y=250, bpm=110, peak="slam",
            cta_mark="why", comment="Which side flips you, in or out? 👇", cap_y=1330, cta_y=1200,
            next_tease="Can you see through your own finger?")

SCRIPT = [
    ("noodle", "Look into a spoon. I'm upside down!", {"id": "claim"}),
    ("pip", "Now flip the spoon over. On the back, you're the right way up again.", {"id": "fact"}),
    ("noodle", "Same spoon, same face! How?", {"id": "shock"}),
    ("pip", "It's the curve. The inside bends in, the back bulges out.", {"id": "test"}),
    ("pip", "Light from the top of your head hits the inside curve and bounces downward.", {"id": "build"}),
    ("noodle", "And light from my chin bounces up?", {"id": "ask"}),
    ("pip", "Exactly. The rays cross over just in front of the spoon, so top and bottom swap.", {"id": "slam"}),
    ("noodle", "The spoon flips me with a light crossover!", {"id": "wow"}),
    ("pip", "The inside is a concave mirror, the back is a convex one. Convex rays never cross.", {"id": "why", "caption": "Concave flips, convex doesn't."}),
    ("noodle", "Wait. So what happens if I get really close?", {"id": "loop"}),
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
    return [_wt(("fact", "back"), s("fact") + 2.0), _wt(("test", "curve"), s("test") + 1.0),
            _wt(("build", "downward"), s("build") + 3.8), _wt(("slam", "swap"), s("slam") + 3.8),
            _wt(("why", "convex"), s("why") + 3.2)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.22, 540, 560),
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
    D.vgrad(ctx, (0.78, 0.84, 0.95), (0.94, 0.96, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.90, 0.92, 0.97); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.62, 0.55, 0.50); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 640, 560, -2.4, t, L=95)


def _panel(ctx, a, fill=(1, 1, 1)):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, fill, lw=8)


def _clip(ctx):
    ctx.save(); D.rrect(ctx, -440, -360, 880, 720, 40); ctx.clip()


STEEL = (0.78, 0.81, 0.86)


def _face(ctx, x, y, r, flip):
    """Little Noodle-yellow face; flip=True draws it upside down."""
    ctx.save(); ctx.translate(x, y)
    if flip:
        ctx.rotate(math.pi)
    ctx.arc(0, 0, r, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.80, 0.20), lw=max(2, r * 0.08))
    for sx in (-0.35, 0.35):
        ctx.arc(sx * r, -0.2 * r, 0.16 * r, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.arc(sx * r, -0.2 * r, 0.08 * r, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(0, 0.25 * r, 0.3 * r, 0.2, math.pi - 0.2); ctx.set_source_rgb(*INK); ctx.set_line_width(max(2, r * 0.07)); ctx.stroke()
    ctx.move_to(-0.25 * r, -0.95 * r); ctx.line_to(0, -1.35 * r); ctx.line_to(0.25 * r, -0.95 * r)   # hair tuft = "top"
    ctx.set_source_rgb(*INK); ctx.set_line_width(max(2, r * 0.07)); ctx.stroke()
    ctx.restore()


def _spoon(ctx, x, y, inside):
    ctx.save(); ctx.translate(x, y)
    ctx.save(); ctx.scale(1, 1.35); ctx.arc(0, 0, 120, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, STEEL, lw=7)
    D.rrect(ctx, -18, 155, 36, 250, 16); D.fill_stroke(ctx, STEEL, lw=6)
    # shading: inside darker rim, back bright highlight
    ctx.save(); ctx.scale(1, 1.35); ctx.arc(0, 0, 95, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*((0.55, 0.58, 0.66) if inside else (0.93, 0.95, 0.98)), 0.7); ctx.fill()
    _face(ctx, 0, 0, 55, flip=inside)
    ctx.restore()


def spoon_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    tb = _wt(("fact", "back"), s("fact") + 2.0)
    tc = _wt(("test", "curve"), s("test") + 1.0)
    _panel(ctx, a, (0.95, 0.97, 1.0))
    if t < s("test"):
        inside = t < tb
        _spoon(ctx, 0, -40, inside)
        D.label(ctx, "INSIDE: UPSIDE DOWN" if inside else "BACK: RIGHT WAY UP", 0, -300, size=40,
                fg=WHITE, bg=CORAL if inside else TEAL)
    else:
        # side profiles of the two surfaces
        for j, (lab, sgn) in enumerate([("INSIDE: CURVES IN", 1), ("BACK: BULGES OUT", -1)]):
            x = -210 + 420 * j
            ctx.save(); ctx.translate(x, 0)
            ctx.move_to(-20 * sgn, -200); ctx.curve_to(60 * sgn, -80, 60 * sgn, 80, -20 * sgn, 200)
            ctx.set_source_rgb(*STEEL); ctx.set_line_width(22); ctx.stroke()
            ctx.move_to(-20 * sgn, -200); ctx.curve_to(60 * sgn, -80, 60 * sgn, 80, -20 * sgn, 200)
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            ctx.restore()
            if t > tc:
                D.label(ctx, lab, x, 280, size=32, fg=INK, bg=YELLOW)
        D.label(ctx, "IT'S THE CURVE", 0, -300, size=40, fg=WHITE, bg=INK)
    ctx.restore()


def ray_card(ctx, t, tl, a, convex=False):
    """Concave mirror on the right, face on the left: top ray goes down, bottom ray goes up, they cross."""
    if a < 0.03:
        return
    s = tl.s
    td = _wt(("build", "downward"), s("build") + 3.8)
    tw = _wt(("slam", "swap"), s("slam") + 3.8)
    _panel(ctx, a, (0.95, 0.97, 1.0))
    mx = 300
    ctx.move_to(mx - 40, -230); ctx.curve_to(mx + 60, -100, mx + 60, 100, mx - 40, 230)
    ctx.set_source_rgb(*STEEL); ctx.set_line_width(26); ctx.stroke()
    _face(ctx, -300, 0, 60, flip=False)
    top, bot = (-245, -60), (-245, 60)
    k1 = ease(prog(t, s("build") + 0.6, td))
    k2 = ease(prog(t, s("ask"), s("ask") + 0.8))
    def ray(p0, hit, end, k, col):
        x0, y0 = p0
        x1, y1 = hit
        x2, y2 = end
        u = min(1, 2 * k); v = max(0, 2 * k - 1)
        ctx.move_to(x0, y0); ctx.line_to(lerp(x0, x1, u), lerp(y0, y1, u))
        if v > 0:
            ctx.line_to(lerp(x1, x2, v), lerp(y1, y2, v))
        ctx.set_source_rgb(*col); ctx.set_line_width(7); ctx.stroke()
    ray(top, (mx + 5, -150), (-120, 170), k1, (0.95, 0.30, 0.30))
    ray(bot, (mx + 5, 150), (-120, -170), k2, (0.20, 0.45, 0.95))
    if t > td:
        D.label(ctx, "TOP → BOUNCES DOWN", -120, -300, size=32, fg=WHITE, bg=(0.95, 0.30, 0.30))
    if t > s("ask") + 0.8:
        D.label(ctx, "CHIN → BOUNCES UP", -120, 300, size=32, fg=WHITE, bg=(0.20, 0.45, 0.95))
    if t > tw:
        cx, cy = 106, 0
        ctx.arc(cx, cy, 26, 0, 2 * math.pi); ctx.set_source_rgb(*YELLOW); ctx.fill()
        D.label(ctx, "CROSSOVER = FLIP", 170, -90, size=32, fg=INK, bg=YELLOW)
    ctx.restore()


def name_card(ctx, t, tl, a):
    if a < 0.03:
        return
    _panel(ctx, a, (0.95, 0.97, 1.0))
    ctx.save(); ctx.scale(0.7, 0.7)
    _spoon(ctx, -300, 40, True); _spoon(ctx, 300, 40, False)
    ctx.restore()
    D.label(ctx, "CONCAVE", -210, -300, size=42, fg=WHITE, bg=CORAL)
    D.label(ctx, "CONVEX", 210, -300, size=42, fg=WHITE, bg=TEAL)
    D.label(ctx, "RAYS CROSS: FLIPS", -210, 300, size=28, fg=INK, bg=WHITE)
    D.label(ctx, "NEVER CROSS: UPRIGHT", 210, 300, size=28, fg=INK, bg=WHITE)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    spoon_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    ray_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    name_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.3, s("loop") + 0.6))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
