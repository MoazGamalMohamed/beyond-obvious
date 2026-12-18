"""BO-078 (Wed Feb 10 2027): why soap bubbles show rainbow colors, then go black just before they pop.

Claim: a soap bubble shimmers with shifting rainbow colors, and a moment before it bursts the top turns pure
black. The colors are thin-film interference: light reflects off both the front and back surfaces of the
ultra-thin soap film, and the two reflected waves interfere. Which color is reinforced depends on the film's
thickness, so as the film drains and thins the colors shift. When the film thins to less than about a
wavelength of light, the two reflections cancel (the front-surface reflection flips phase by half a wave), so
no color is reflected and the film looks black -- a sign it is only nanometres thick and about to pop.
Sources: thin-film interference, standard optics result; Newton's colour series for soap films.
Cover style: NOODLE holding a wand; a big bubble with rainbow bands and a black patch at the top (A1).
"""
import math, sys, os, colorsys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-078", hook="RAINBOW BUBBLE —\nTHEN *BLACK*?", hook_out=2.0, hook_y=250, bpm=110, peak="slam",
            cta_mark="why", comment="What color was your last bubble? 👇", cap_y=1330, cta_y=1200,
            next_tease="Drop a coin and a feather together in a vacuum and they land at the same instant. Why?")

SCRIPT = [
    ("noodle", "A soap bubble shimmers with rainbow colors.", {"id": "claim"}),
    ("pip", "And a moment before it pops, the top turns pure black.", {"id": "fact"}),
    ("noodle", "Black? Where do all the colors even go?", {"id": "shock"}),
    ("pip", "Light reflects off both surfaces of the thin soap film at once.", {"id": "test", "caption": "Two reflections, one film."}),
    ("pip", "The two reflections interfere, and the film's thickness picks which color survives.", {"id": "build"}),
    ("noodle", "So why would it ever turn black?", {"id": "ask"}),
    ("pip", "As the film drains it thins. Below a wavelength, the reflections cancel. No color.", {"id": "slam", "caption": "Too thin → cancels."}),
    ("noodle", "The film gets too thin to make any color?", {"id": "wow"}),
    ("pip", "Right. That black patch means the film is nanometres thick. That's thin-film interference.", {"id": "why"}),
    ("noodle", "So black means it's about to burst?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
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
    return [_wt(("test", "surfaces"), s("test") + 1.2), _wt(("build", "thickness"), s("build") + 2.2),
            _wt(("slam", "thins"), s("slam") + 0.8), _wt(("why", "interference"), s("why") + 2.0)]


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


# ---- thin-film colour from film thickness ----------------------------------------------------------
def _tf_color(th):
    """th: film thickness in arbitrary units. Thin -> black (reflections cancel); thicker -> Newton colours."""
    if th < 0.10:
        return (0.03, 0.03, 0.05)
    hue = (0.62 - th * 1.05) % 1.0                                             # thicker -> sweep hue through the series
    r, g, b = colorsys.hsv_to_rgb(hue, 0.55, 0.97)
    return (r, g, b)


# ---- the bubble card -------------------------------------------------------------------------------
def bubble_card(ctx, t, tl, a):
    """A soap film: iridescent bands set by thickness; it drains, thins, and a black cap grows before it pops."""
    if a < 0.03:
        return
    s = tl.s
    R = 250.0
    drain = ease(clamp(prog(t, s("slam") - 0.2, s("why") + 0.6), 0, 1))         # rich colour through build; thins to black at the payoff
    ctx.save(); ctx.translate(540, 630); ctx.scale(a, a)
    ctx.arc(0, 0, R + 10, 0, 2 * math.pi); ctx.set_source_rgba(0.75, 0.85, 0.95, 0.25); ctx.fill()  # rim glow
    ctx.save(); ctx.arc(0, 0, R, 0, 2 * math.pi); ctx.clip()
    for yy in range(int(-R), int(R), 5):                                       # horizontal thickness bands
        frac = (yy + R) / (2 * R)                                              # 0 top .. 1 bottom
        th = clamp((0.32 + 0.95 * frac) * (1.0 - 0.86 * drain) + 0.03 * math.sin(yy * 0.05 + t * 1.3), 0, 1.4)
        ctx.rectangle(-R, yy, 2 * R, 6); ctx.set_source_rgb(*_tf_color(th)); ctx.fill()
    ctx.arc(-R * 0.34, -R * 0.42, R * 0.26, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.22); ctx.fill()  # specular
    ctx.restore()
    ctx.arc(0, 0, R, 0, 2 * math.pi); ctx.set_source_rgba(0.9, 0.95, 1.0, 0.5); ctx.set_line_width(4); ctx.stroke()
    # the two reflecting rays (test beat)
    kr = min(1, prog(t, s("test") + 0.1, s("test") + 0.6))
    if s("test") < t < s("build") + 0.6 and kr > 0.03:
        ctx.save(); ctx.set_source_rgba(1, 0.95, 0.5, kr); ctx.set_line_width(5)
        ctx.move_to(-360, -300); ctx.line_to(-150, -120); ctx.stroke()                         # incoming
        ctx.move_to(-150, -120); ctx.line_to(-330, -40); ctx.stroke()                          # front reflection
        ctx.move_to(-150, -120); ctx.line_to(-110, -150); ctx.line_to(-280, -10); ctx.stroke() # back reflection
        ctx.restore()
        B.emoji(ctx, "☀", -380, -330, 46, alpha=kr) if hasattr(B, "emoji") else None
    ctx.restore()
    # labels
    D.label(ctx, "SOAP FILM", 540, 630 - R - 54, size=32, fg=INK, bg=WHITE, alpha=min(1, a))
    kt = min(1, prog(t, _wt(("test", "surfaces"), s("test") + 1.0), _wt(("test", "surfaces"), s("test") + 1.0) + 0.35))
    if s("test") < t < s("ask") and kt > 0.03:
        D.label(ctx, "TWO REFLECTIONS", 540, 630 + R + 46, size=34, fg=INK, bg=TEAL, alpha=kt)
    ks = min(1, prog(t, _wt(("slam", "thins"), s("slam") + 0.6), _wt(("slam", "thins"), s("slam") + 0.6) + 0.35))
    ks *= (1 - ease(clamp(prog(t, s("why"), s("why") + 0.3), 0, 1)))
    if t > s("slam") and ks > 0.03:
        D.label(ctx, "TOO THIN → BLACK", 540, 630 + R + 46, size=34, fg=INK, bg=CORAL, alpha=ks)
    kw = ease_out_back(prog(t, s("why") + 1.0, s("why") + 1.3))
    if kw > 0.03 and t > s("why"):
        D.label(ctx, "THIN-FILM INTERFERENCE", 540, 630 + R + 46, size=36, fg=INK, bg=GOLD, alpha=min(1, kw))


def screen(ctx, t, tl):
    s = tl.s
    bubble_card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.05, s("loop") + 0.2))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
