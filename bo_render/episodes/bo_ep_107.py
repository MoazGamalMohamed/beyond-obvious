"""BO-107 (Thu Mar 11 2027): a candle flame is a teardrop only because of gravity; in orbit it burns as a dim
blue sphere (buoyant convection vs diffusion flame).

Claim: on Earth every candle flame points up like a teardrop.
Reason: the flame heats the air around it; hot gas is less dense, so gravity-driven buoyancy makes it rise
(buoyant convection). The rising plume stretches the flame upward and sucks fresh oxygen in at the base, and
glowing soot carried upward gives the yellow tip. In microgravity nothing is "lighter", so there is no
convection: oxygen reaches the flame only by slow diffusion from all directions, and combustion products leave
the same way, so the flame is spherical. It burns cooler and with less soot, so it looks dim and blue.
Sources: NASA Glenn, Flame Extinguishment Experiment (FLEX) on the ISS; P. D. Ronney, "Understanding combustion
processes through microgravity research", Proc. Combust. Inst. 27, 2485 (1998).
Cover style: unfinished sentence + highlighted word + red arrow at the flame (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-107", hook="WHAT SHAPE IS\nFIRE IN *SPACE*?", hook_out=2.0, hook_y=250, bpm=104, peak="slam",
            cta_mark="why", comment="What shape is a flame with no gravity? 👇", cap_y=1330, cta_y=1200,
            next_tease="Can you circle your foot and draw a 6 at the same time?")

SCRIPT = [
    ("noodle", "A candle flame always points up, like a little teardrop.", {"id": "claim"}),
    ("pip", "Only on Earth. In space, a candle burns as a tiny blue ball.", {"id": "fact"}),
    ("noodle", "A ball of fire? Why?", {"id": "shock"}),
    ("pip", "Here, the flame heats the air, and hot air is lighter, so it rises.", {"id": "test"}),
    ("pip", "That rising air stretches the flame into a teardrop, and pulls fresh air in at the bottom.", {"id": "build"}),
    ("noodle", "And in space, nothing rises?", {"id": "ask"}),
    ("pip", "Right. No weight, no up. Oxygen just drifts in from every side, so the flame goes round.", {"id": "slam"}),
    ("noodle", "A floating blue fireball!", {"id": "wow"}),
    ("pip", "The teardrop is made by buoyant convection. Without it, oxygen arrives slowly, so the flame burns cooler and blue.", {"id": "why", "caption": "No gravity, no convection: a round blue flame."}),
    ("noodle", "Wait. So gravity is shaping my birthday candles?", {"id": "loop"}),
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
    return [_wt(("fact", "ball"), s("fact") + 3.0), _wt(("test", "rises"), s("test") + 3.4),
            _wt(("build", "teardrop"), s("build") + 2.8), _wt(("slam", "side"), s("slam") + 4.0),
            _wt(("why", "blue"), s("why") + 4.4)]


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
    D.vgrad(ctx, (0.12, 0.14, 0.26), (0.22, 0.24, 0.40), 0, H)


def back(ctx, t, tl):
    rng = __import__("random").Random(107)
    for _ in range(60):
        ctx.arc(rng.uniform(-300, 1400), rng.uniform(0, 1150), rng.uniform(1.5, 3.5), 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.30, 0.30, 0.42); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 690, 610, -2.4, t, L=95)


def _candle(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -40, 0, 80, 200, 10); D.fill_stroke(ctx, (0.98, 0.95, 0.88), lw=6)
    ctx.move_to(0, 0); ctx.line_to(0, -26); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def _teardrop(ctx, x, y, s, t):
    fl = 1 + 0.06 * math.sin(t * 13) + 0.04 * math.sin(t * 7.3)
    for k, col in ((1.0, (1.0, 0.62, 0.15, 0.9)), (0.72, (1.0, 0.86, 0.35, 0.95)), (0.38, (0.45, 0.60, 1.0, 0.9))):
        ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k * fl)
        ctx.move_to(0, -150); ctx.curve_to(40, -80, 55, -10, 0, 20); ctx.curve_to(-55, -10, -40, -80, 0, -150)
        ctx.set_source_rgba(*col); ctx.fill(); ctx.restore()


def _sphere(ctx, x, y, r, t, k=1.0):
    for rr, al in ((1.25, 0.18), (1.0, 0.55), (0.7, 0.85)):
        ctx.arc(x, y, r * rr * (1 + 0.02 * math.sin(t * 5)), 0, 2 * math.pi)
        ctx.set_source_rgba(0.35, 0.55, 1.0, al * k); ctx.fill()


def compare_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    ks = ease(prog(t, _wt(("fact", "ball"), s("fact") + 3.0) - 0.4, _wt(("fact", "ball"), s("fact") + 3.0) + 0.2))
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (0.10, 0.11, 0.20), ink=WHITE, lw=8)
    ctx.move_to(0, -330); ctx.line_to(0, 330); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(4); ctx.stroke()
    _candle(ctx, -220, 60); _teardrop(ctx, -220, 30, 1.2, t)
    D.label(ctx, "EARTH", -220, -300, size=40, fg=INK, bg=YELLOW)
    if ks > 0.02:
        _candle(ctx, 220, 60); _sphere(ctx, 220, -10, 60, t, ks)
        D.label(ctx, "SPACE", 220, -300, size=40, fg=WHITE, bg=(0.30, 0.45, 0.95), alpha=ks)
    ctx.restore()


def convect_card(ctx, t, tl, a):
    """Earth: hot air rises (plume), cool air flows in at the bottom -> teardrop."""
    if a < 0.03:
        return
    s = tl.s
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (0.10, 0.11, 0.20), ink=WHITE, lw=8)
    _candle(ctx, 0, 120, 1.2); _teardrop(ctx, 0, 90, 1.5, t)
    for j in range(5):                                                         # rising hot air
        ph = (t * 0.7 + j / 5) % 1.0
        x = -40 + 20 * j; y = lerp(-140, -330, ph)
        ctx.move_to(x, y + 40); ctx.curve_to(x + 12, y + 20, x - 12, y + 10, x, y)
        ctx.set_source_rgba(1.0, 0.55, 0.35, 0.8 * (1 - ph)); ctx.set_line_width(7); ctx.stroke()
    kin = ease(prog(t, s("build") + 2.0, s("build") + 2.6))
    for side in (-1, 1):                                                       # cool air drawn in at the base
        for j in range(3):
            ph = (t * 0.8 + j / 3) % 1.0
            x = side * lerp(330, 70, ph); y = 140 - 30 * j
            ctx.move_to(x + side * 40, y); ctx.line_to(x, y); ctx.set_source_rgba(0.55, 0.80, 1.0, 0.9 * kin); ctx.set_line_width(7); ctx.stroke()
    D.label(ctx, "HOT AIR RISES", 0, -300, size=40, fg=INK, bg=YELLOW)
    D.label(ctx, "FRESH AIR IN", 0, 300, size=36, fg=WHITE, bg=TEAL, alpha=kin)
    ctx.restore()


def space_card(ctx, t, tl, a):
    """Orbit: no up; oxygen diffuses in from all sides -> sphere, dim and blue."""
    if a < 0.03:
        return
    s = tl.s
    ko = ease(prog(t, s("slam") + 1.2, _wt(("slam", "side"), s("slam") + 4.0)))
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (0.05, 0.06, 0.12), ink=WHITE, lw=8)
    _candle(ctx, 0, 120, 1.2); _sphere(ctx, 0, 20, 95, t)
    for j in range(12):                                                        # oxygen drifting in from all around
        ang = j * math.pi / 6 + 0.2
        ph = (t * 0.35 + (j % 3) / 3) % 1.0
        r = lerp(320, 150, ph)
        ctx.arc(r * math.cos(ang), 20 + r * math.sin(ang), 11, 0, 2 * math.pi)
        ctx.set_source_rgba(0.60, 0.95, 0.75, 0.9 * ko * (0.3 + 0.7 * ph)); ctx.fill()
    D.label(ctx, "NO UP, NO RISING AIR", 0, -300, size=38, fg=INK, bg=YELLOW)
    D.label(ctx, "OXYGEN FROM EVERY SIDE", 0, 300, size=36, fg=INK, bg=(0.60, 0.95, 0.75), alpha=ko)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    compare_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("test") - 0.1, s("test") + 0.2))))
    convect_card(ctx, t, tl, ease_out_back(prog(t, s("test"), s("test") + 0.35)) * (1 - ease(prog(t, s("slam") - 0.1, s("slam") + 0.2))))
    space_card(ctx, t, tl, ease_out_back(prog(t, s("slam"), s("slam") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    compare_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.5, s("loop") + 0.8))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
