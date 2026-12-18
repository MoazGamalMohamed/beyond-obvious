"""BO-116 (Sat Mar 20 2027): SEQUEL to BO-011 (ice floats). Why a steel paperclip can float on water.

Claim: steel (~7.8 g/cm3, ~8x water) sinks, yet a paperclip laid gently flat rests on the surface.
Reason: water molecules attract each other (cohesion); at the surface they have no partners above, so the surface
behaves like a stretched skin (surface tension, gamma ~0.072 N/m at 20 C). The light clip dents the surface and the
tension along the dent supports its weight. Soap lowers gamma and the clip sinks at once.
Sources: CRC Handbook (water surface tension 72.8 mN/m at 20 C; steel density ~7.85 g/cm3); de Gennes, Brochard-Wyart
& Quere, Capillarity and Wetting Phenomena (2004).
Cover: unfinished sentence + highlighted word + red arrow at the clip.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-116", hook="STEEL SINKS,\nTHIS CLIP *FLOATS*", hook_out=2.0, hook_y=250, bpm=110, peak="slam",
            cta_mark="why", comment="Try floating a paperclip tonight 👇", cap_y=1330, cta_y=1200,
            next_tease="Why does a boomerang come back to your hand?")

SCRIPT = [
    ("noodle", "Steel sinks. So why is this steel paperclip sitting on top of the water?", {"id": "claim"}),
    ("pip", "Lay it down gently, and the water holds it up. And steel is about eight times denser than water.", {"id": "fact"}),
    ("noodle", "Eight times heavier, and it floats?", {"id": "shock"}),
    ("pip", "Try it. Rest a paperclip on a fork, and lower it flat onto the water.", {"id": "test"}),
    ("pip", "Water molecules pull hard on each other. At the top, they form a stretchy skin.", {"id": "build"}),
    ("noodle", "A skin? Strong enough for metal?", {"id": "ask"}),
    ("pip", "For a light clip, yes. The skin dents under it, like a trampoline, and pushes back up.", {"id": "slam"}),
    ("noodle", "The water is wearing a trampoline!", {"id": "wow"}),
    ("pip", "It's surface tension. Add one drop of soap, and the skin breaks. The clip sinks instantly.", {"id": "why", "caption": "Surface tension."}),
    ("noodle", "Wait. So why does my spoon still sink?", {"id": "loop"}),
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
    return [_wt(("fact", "denser"), s("fact") + 3.4), _wt(("test", "flat"), s("test") + 3.0),
            _wt(("build", "skin"), s("build") + 3.4), _wt(("slam", "trampoline"), s("slam") + 3.0),
            _wt(("why", "soap"), s("why") + 2.6)]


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
    D.vgrad(ctx, (0.88, 0.95, 0.99), (0.97, 0.99, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.70, 0.80, 0.88); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 640, 560, -2.4, t, L=95)


EQS = {"g": r"$\gamma \approx 0.072\ \mathrm{N/m}$"}
WATER = (0.45, 0.72, 0.95)
STEEL = (0.55, 0.58, 0.64)


def _clip(ctx, x, y, s=1.0, alpha=1.0):
    """Paperclip seen from the side-top: a double loop of wire."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s * 0.8)
    ctx.move_to(-70, 18); ctx.line_to(60, 18); ctx.arc(60, 0, 18, math.pi / 2, -math.pi / 2)
    ctx.line_to(-80, -18); ctx.arc_negative(-80, -2, 16, -math.pi / 2, math.pi / 2); ctx.line_to(45, 14)
    ctx.restore()
    ctx.set_source_rgba(*STEEL, alpha); ctx.set_line_width(7 * s); ctx.stroke()


def _tank(ctx, dent=0.0, sink=0.0, soap=0.0):
    """Side view of a water tank; surface dents under the clip; clip sinks if sink>0."""
    D.rrect(ctx, -380, -160, 760, 420, 30); D.fill_stroke(ctx, (0.96, 0.98, 1.0), lw=7)
    ctx.move_to(-372, -60)
    for i in range(101):
        x = -372 + 744 * i / 100
        y = -60 + dent * 34 * math.exp(-(x / 90) ** 2)
        ctx.line_to(x, y)
    ctx.line_to(372, 250); ctx.line_to(-372, 250); ctx.close_path()
    ctx.set_source_rgba(*WATER, 0.75); ctx.fill()
    _clip(ctx, 0, -60 + dent * 30 - 12 + sink * 260, 2.2)
    if soap > 0.02:
        B.emoji(ctx, "\U0001F9FC", 230, -130, 80, alpha=soap)


def float_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    kd = ease(prog(t, _wt(("fact", "denser"), s("fact") + 3.4) - 0.2, _wt(("fact", "denser"), s("fact") + 3.4) + 0.3))
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    _tank(ctx, dent=0.7)
    D.label(ctx, "STEEL ON WATER", 0, -300, size=46, fg=WHITE, bg=CORAL)
    if kd > 0.05:
        D.label(ctx, "steel: ~8x denser than water", 0, 310, size=36, fg=INK, bg=YELLOW, alpha=kd)
    ctx.restore()


def skin_card(ctx, t, tl, a):
    """Molecules: inside ones pulled every way, surface ones pulled down and sideways -> a skin."""
    if a < 0.03:
        return
    s = tl.s
    ks = ease(prog(t, _wt(("build", "skin"), s("build") + 3.4) - 0.2, _wt(("build", "skin"), s("build") + 3.4) + 0.3))
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    ctx.rectangle(-400, -180, 800, 460); ctx.set_source_rgba(*WATER, 0.35); ctx.fill()
    for r in range(4):
        for c in range(7):
            x = -300 + c * 100; y = -180 + r * 110
            ctx.arc(x, y, 26, 0, 2 * math.pi); ctx.set_source_rgb(*WATER); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    def arrow(x, y, dx, dy, col):
        ctx.move_to(x, y); ctx.line_to(x + dx, y + dy); ctx.set_source_rgb(*col); ctx.set_line_width(7); ctx.stroke()
        ang = math.atan2(dy, dx)
        ctx.move_to(x + dx, y + dy); ctx.line_to(x + dx - 18 * math.cos(ang - 0.5), y + dy - 18 * math.sin(ang - 0.5))
        ctx.line_to(x + dx - 18 * math.cos(ang + 0.5), y + dy - 18 * math.sin(ang + 0.5)); ctx.close_path(); ctx.fill()
    for dx, dy in ((60, 0), (-60, 0), (0, 60), (0, -60)):
        arrow(0, 150, dx, dy, TEAL)
    for dx, dy in ((60, 0), (-60, 0), (0, 60)):
        arrow(0, -180, dx, dy, CORAL)
    if ks > 0.05:
        ctx.move_to(-400, -180); ctx.line_to(400, -180); ctx.set_source_rgba(*CORAL, ks); ctx.set_line_width(12); ctx.stroke()
        D.label(ctx, "SURFACE SKIN", 0, -300, size=46, fg=WHITE, bg=CORAL, alpha=ks)
    ctx.restore()


def tramp_card(ctx, t, tl, a):
    """The skin dents like a trampoline; soap breaks it and the clip sinks."""
    if a < 0.03:
        return
    s = tl.s
    kd = ease(prog(t, s("slam"), s("slam") + 2.0))
    ksoap = ease(prog(t, _wt(("why", "soap"), s("why") + 2.6) - 0.3, _wt(("why", "soap"), s("why") + 2.6)))
    ksink = ease(prog(t, _wt(("why", "sinks"), s("why") + 4.4) - 0.3, _wt(("why", "sinks"), s("why") + 4.4) + 0.5))
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    _tank(ctx, dent=kd * (1 - ksink), sink=ksink, soap=ksoap)
    if kd > 0.3 and ksink < 0.1:
        for x in (-60, 60):
            ctx.move_to(x, 40); ctx.line_to(x, -10); ctx.set_source_rgb(*TEAL); ctx.set_line_width(8); ctx.stroke()
        D.label(ctx, "SKIN PUSHES BACK UP", 0, -300, size=42, fg=WHITE, bg=TEAL, alpha=kd)
    if ksink > 0.1:
        D.label(ctx, "SOAP: SKIN BREAKS", 0, -300, size=42, fg=WHITE, bg=CORAL, alpha=ksink)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    float_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    skin_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("slam") - 0.1, s("slam") + 0.2))))
    hide = ease(prog(t, s("wow") - 0.1, s("wow") + 0.2)) * (1 - ease(prog(t, s("why") + 1.7, s("why") + 2.0)))
    tramp_card(ctx, t, tl, ease_out_back(prog(t, s("slam"), s("slam") + 0.35)) * (1 - hide) * (1 - ease(prog(t, s("loop") - 0.1, s("loop") + 0.2))))
    B.eq_card(ctx, t, s("wow") + 0.1, s("why") + 1.8, B.EQ["g"], cy=560, maxw=560, sub="water's surface tension")
    float_card(ctx, t, tl, ease_out_back(prog(t, s("loop"), s("loop") + 0.35)) * (1 - ease(prog(t, s("loop") + 2.4, s("loop") + 2.7))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
