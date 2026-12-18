"""BO-113 (Wed Mar 17 2027): why the sea is blue when a glass of water is clear.

Claim: water itself is faintly blue. A glass is too thin for the color to show; metres of it are not.
Reason: water molecules absorb a little red light (overtones of the O-H stretching vibration). Over a few
centimetres almost nothing is lost; over several metres most of the red is gone, so the light scattered back up
out of the sea is blue. Sky reflection adds some blue at the surface but is not the main cause.
Sources: Braun & Smirnov, J. Chem. Educ. 70, 612 (1993) "Why is water blue?"; Pope & Fry, Appl. Opt. 36, 8710 (1997)
(absorption ~0.35 /m at 650 nm vs ~0.01 /m at 450 nm).
Cover: unfinished sentence + highlighted word + red arrow at the sea column.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-113", hook="A GLASS IS CLEAR,\nTHE SEA IS *BLUE*", hook_out=2.0, hook_y=250, bpm=108, peak="slam",
            cta_mark="why", comment="Is water really blue, or just the sky? 👇", cap_y=1330, cta_y=1200,
            next_tease="Why does a word stop sounding like a word when you repeat it?")

SCRIPT = [
    ("noodle", "A glass of water is perfectly clear. So why is the whole sea blue?", {"id": "claim"}),
    ("pip", "Because water itself is blue. Just very faintly, so you need a lot of it.", {"id": "fact"}),
    ("noodle", "Wait. Water has a color?", {"id": "shock"}),
    ("pip", "Look down into a deep white pool. Even there, the water turns blue.", {"id": "test"}),
    ("pip", "Water molecules soak up a little red light. In one glass, almost none is lost.", {"id": "build"}),
    ("noodle", "And in the deep sea?", {"id": "ask"}),
    ("pip", "After a few meters, most of the red is gone. Only the blue light survives and bounces back to you.", {"id": "slam"}),
    ("noodle", "So the sea isn't just copying the sky!", {"id": "wow"}),
    ("pip", "Mostly not. The water absorbs red, so what's left looks blue. The sky only adds a little.", {"id": "why", "caption": "Water absorbs red light."}),
    ("noodle", "Wait. So is my glass of water secretly blue?", {"id": "loop"}),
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
    return [_wt(("fact", "blue"), s("fact") + 1.6), _wt(("test", "blue"), s("test") + 3.0),
            _wt(("build", "red"), s("build") + 1.8), _wt(("slam", "blue"), s("slam") + 4.0),
            _wt(("why", "red"), s("why") + 2.4)]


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
    D.vgrad(ctx, (0.86, 0.94, 0.99), (0.97, 0.99, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.93, 0.86, 0.66); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 790, 560, -2.4, t, L=95)


SPEC = [(0.55, 0.25, 0.85), (0.20, 0.40, 0.95), (0.15, 0.70, 0.90), (0.25, 0.75, 0.35), (0.98, 0.85, 0.20), (0.98, 0.55, 0.15), (0.92, 0.18, 0.18)]
# fraction of each band left after depth z (m): exp(-k z), k from Pope & Fry (approx, 1/m) violet..red
KAB = [0.008, 0.009, 0.02, 0.06, 0.10, 0.28, 0.40]


def _glass(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-70, -120); ctx.line_to(-55, 120); ctx.line_to(55, 120); ctx.line_to(70, -120)
    ctx.set_source_rgba(0.85, 0.95, 1.0, 0.6); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(-66, -80); ctx.line_to(66, -80); ctx.set_source_rgba(0.55, 0.8, 0.95, 0.6); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def compare_card(ctx, t, tl, a):
    """A clear glass next to a deep blue sea column."""
    if a < 0.03:
        return
    s = tl.s
    kb = ease(prog(t, _wt(("fact", "blue"), s("fact") + 1.6) - 0.2, _wt(("fact", "blue"), s("fact") + 1.6) + 0.4))
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    _glass(ctx, -220, 60)
    D.label(ctx, "10 cm: CLEAR", -220, 280, size=36, fg=INK, bg=WHITE)
    D.vgrad(ctx, (0.30, 0.70, 0.95), (0.03, 0.16, 0.45), -300, 240, 60, 380)
    D.rrect(ctx, 60, -300, 320, 540, 24); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    D.label(ctx, "MANY METERS: BLUE", 220, 300, size=34, fg=WHITE, bg=(0.10, 0.35, 0.75))
    if kb > 0.05:
        D.label(ctx, "WATER ITSELF IS BLUE", -200, -230, size=40, fg=WHITE, bg=CORAL, alpha=kb)
    ctx.restore()


def depth_card(ctx, t, tl, a):
    """White sunlight going down; its rainbow bands fade with depth, red first."""
    if a < 0.03:
        return
    s = tl.s
    kd = ease(prog(t, s("build"), s("slam") + 3.5))
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    D.vgrad(ctx, (0.55, 0.82, 0.97), (0.05, 0.20, 0.50), -300, 320, -400, 400)
    D.text(ctx, "sunlight", -250, -320, 34, INK)
    zmax = 20.0
    for i, (c, k) in enumerate(zip(SPEC, KAB)):
        x0 = -300 + i * 70
        for j in range(40):
            z = zmax * j / 40.0
            if z / zmax > kd:
                break
            al = math.exp(-k * z)
            ctx.rectangle(x0, -290 + j * 13.5, 56, 13.5); ctx.set_source_rgba(*c, al); ctx.fill()
    for z in (0, 5, 10, 20):
        y = -290 + 540 * z / zmax
        ctx.move_to(-330, y); ctx.line_to(200, y); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(3); ctx.set_dash([10, 8]); ctx.stroke(); ctx.set_dash([])
        D.text(ctx, "%d m" % z, 280, y + 12, 34, WHITE, stroke=INK, sw=5)
    kr = ease(prog(t, _wt(("build", "red"), s("build") + 1.8) - 0.2, _wt(("build", "red"), s("build") + 1.8) + 0.3))
    if kr > 0.05:
        D.label(ctx, "RED SOAKED UP FIRST", -50, 315, size=36, fg=WHITE, bg=RED, alpha=kr)
    ctx.restore()


def spectrum_card(ctx, t, tl, a):
    """Spectrum at the surface vs after 10 m: only blue-green is left."""
    if a < 0.03:
        return
    s = tl.s
    kz = ease(prog(t, s("wow") - 0.4, s("why") + 1.0))
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    for row, (lab, z) in enumerate((("at the surface", 0.0), ("10 m down", 10.0 * kz))):
        y0 = -210 + row * 300
        D.text(ctx, lab, 0, y0 - 70, 38, INK)
        for i, (c, k) in enumerate(zip(SPEC, KAB)):
            h = 170 * math.exp(-k * z)
            D.rrect(ctx, -330 + i * 95, y0 + 170 - h, 80, max(h, 4), 12); ctx.set_source_rgb(*c); ctx.fill()
    kr = ease(prog(t, _wt(("why", "red"), s("why") + 2.4) - 0.2, _wt(("why", "red"), s("why") + 2.4) + 0.3))
    if kr > 0.05:
        D.label(ctx, "WHAT'S LEFT LOOKS BLUE", 0, 320, size=40, fg=WHITE, bg=(0.10, 0.35, 0.75), alpha=kr)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    compare_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    depth_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("wow") - 0.1, s("wow") + 0.2))))
    spectrum_card(ctx, t, tl, ease_out_back(prog(t, s("wow"), s("wow") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.1, s("loop") + 0.2))))
    compare_card(ctx, t, tl, ease_out_back(prog(t, s("loop"), s("loop") + 0.35)) * (1 - ease(prog(t, s("loop") + 2.4, s("loop") + 2.7))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
