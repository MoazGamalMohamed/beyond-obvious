"""BO-097 (Mon Mar 1 2027): a rubber band gets warm when you stretch it (entropy elasticity, Gough-Joule effect).

Claim: stretch a rubber band quickly against your lip and it warms up by a few degrees; release it and it cools.
Reason: rubber is a mesh of long, tangled, constantly wiggling polymer chains. Stretching pulls them into
aligned, more ordered strands (lower entropy). Done quickly (no time to exchange heat), the energy of that ordering
appears as heat, so the band warms; on release the chains re-tangle and absorb heat, so it cools. The flip side:
heat a stretched band and it contracts (Gough 1805, Joule 1859).
Sources: J. Gough, Mem. Lit. Phil. Soc. Manchester 1, 288 (1805); J. P. Joule, Phil. Trans. R. Soc. 149, 91 (1859);
L. R. G. Treloar, The Physics of Rubber Elasticity (OUP, 1975). Typical warming a few degrees C.
Cover style: unfinished sentence + highlighted word, red arrow at the band (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-097", hook="STRETCHED RUBBER\nGETS *WARM*", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Try it on your lip. Did you feel it? 👇", cap_y=1330, cta_y=1200,
            next_tease="Ice floats. Almost every other solid sinks. Why?")

SCRIPT = [
    ("noodle", "I stretched a rubber band against my lip, and it got warm!", {"id": "claim"}),
    ("pip", "Stretch it fast and it heats up by a few degrees. Let it go, and it cools down.", {"id": "fact"}),
    ("noodle", "Heat, just from pulling on it?", {"id": "shock"}),
    ("pip", "Try it. Hold it to your lip, stretch it quickly, then let it relax.", {"id": "test"}),
    ("pip", "Rubber is made of long tangled chains, all wiggling around at random.", {"id": "build"}),
    ("noodle", "And stretching untangles them?", {"id": "ask"}),
    ("pip", "It pulls the chains into neat lines, and the energy of that tidying comes out as heat.", {"id": "slam"}),
    ("noodle", "It gets warm because it gets tidy!", {"id": "wow"}),
    ("pip", "It's called the Gough Joule effect. Heat a stretched band, and it actually shrinks.", {"id": "why", "caption": "It's called the Gough-Joule effect. Heat a stretched band, and it actually shrinks."}),
    ("noodle", "Wait. So my rubber band is a tiny heater?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
BAND = (0.95, 0.40, 0.35); TABLE = (0.98, 0.96, 0.92)


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("fact", "heats"), s("fact") + 1.0), _wt(("fact", "cools"), s("fact") + 4.0),
            _wt(("slam", "lines"), s("slam") + 1.4), _wt(("slam", "heat"), s("slam") + 4.0),
            _wt(("why", "shrinks"), s("why") + 4.2)]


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
    D.vgrad(ctx, (0.99, 0.88, 0.86), (1.0, 0.95, 0.93), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.99, 0.90, 0.88); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.80, 0.56, 0.52); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 760, 620, -2.4, t, L=95)


# ---- drawings -----------------------------------------------------------------------------------------
import random
_R = random.Random(97)
CH = [[(_R.uniform(-1, 1), _R.uniform(-1, 1)) for _ in range(14)] for _ in range(6)]


def _card(ctx, a, bg=TABLE):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, bg, lw=8)


def thermo(ctx, x, y, dT, label=True):
    """Small thermometer showing a rise of dT (0..4 C)."""
    D.rrect(ctx, x - 26, y - 220, 52, 240, 26); D.fill_stroke(ctx, WHITE, lw=6)
    h = 60 + 36 * dT
    D.rrect(ctx, x - 14, y - h, 28, h, 14); ctx.set_source_rgb(*RED); ctx.fill()
    ctx.arc(x, y + 30, 40, 0, 2 * math.pi); D.fill_stroke(ctx, RED, lw=6)
    if label:
        D.text(ctx, f"+{dT:.0f} °C" if dT >= 0.5 else "+0 °C", x, y - 250, 44, INK)


def band_card(ctx, t, tl, a, st, dT, label=None):
    """A rubber band held between two fingers; st = stretch 0..1."""
    if a < 0.03:
        return
    _card(ctx, a)
    L = lerp(150, 330, st); hh = lerp(70, 22, st)
    cx = -80
    for side in (-1, 1):
        ctx.arc(cx + side * L, 0, 44, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.82, 0.68), lw=7)
    ctx.move_to(cx - L, -hh); ctx.line_to(cx + L, -hh); ctx.move_to(cx - L, hh); ctx.line_to(cx + L, hh)
    ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(cx - L, -hh); ctx.line_to(cx + L, -hh); ctx.move_to(cx - L, hh); ctx.line_to(cx + L, hh)
    hot = clamp(dT / 3.0, 0, 1)
    ctx.set_source_rgb(lerp(BAND[0], 1.0, 0), lerp(BAND[1], 0.20, hot), lerp(BAND[2], 0.15, hot)); ctx.set_line_width(14); ctx.stroke()
    if hot > 0.2:
        for j in range(4):
            x = cx - L + 2 * L * (j + 0.5) / 4; ph = (t * 1.2 + j * 0.3) % 1
            ctx.move_to(x, -hh - 30 - 60 * ph)
            ctx.curve_to(x + 14, -hh - 45 - 60 * ph, x - 14, -hh - 60 - 60 * ph, x, -hh - 80 - 60 * ph)
            ctx.set_source_rgba(*RED, hot * (1 - ph)); ctx.set_line_width(6); ctx.stroke()
    thermo(ctx, 330, 120, dT)
    if label:
        D.label(ctx, label, 0, -300, size=38, fg=INK, bg=YELLOW)
    ctx.restore()


def chains_card(ctx, t, tl, a, k):
    """Tangled wiggling polymer chains (k=0) -> pulled into aligned lines (k=1), giving off heat."""
    if a < 0.03:
        return
    _card(ctx, a)
    for i, ch in enumerate(CH):
        y0 = -200 + 80 * i
        ctx.move_to(-330, y0)
        for j, (dx, dy) in enumerate(ch):
            x = -330 + 660 * (j + 1) / len(ch)
            wig = 1 - k
            ctx.line_to(x + 50 * dx * wig + 6 * math.sin(5 * t + i + j) * wig, y0 + 90 * dy * wig + 8 * math.cos(4 * t + j) * wig)
        ctx.set_source_rgb(*[BAND, (0.90, 0.55, 0.30), (0.80, 0.35, 0.45)][i % 3]); ctx.set_line_width(9)
        ctx.set_line_join(1); ctx.stroke()
    if k > 0.3:
        for j in range(6):
            x = -300 + 120 * j; ph = (t * 1.1 + j * 0.27) % 1
            ctx.move_to(x, -260 - 40 * ph); ctx.curve_to(x + 16, -280 - 40 * ph, x - 16, -300 - 40 * ph, x, -320 - 40 * ph)
            ctx.set_source_rgba(*RED, (k - 0.3) * (1 - ph)); ctx.set_line_width(6); ctx.stroke()
    D.label(ctx, "TANGLED CHAINS" if k < 0.5 else "LINED UP: HEAT OUT", 0, 290, size=38, fg=INK if k < 0.5 else WHITE,
            bg=WHITE if k < 0.5 else RED)
    ctx.restore()


def shrink_card(ctx, t, tl, a):
    """Heat a stretched band (hair dryer) and it contracts, lifting a weight."""
    if a < 0.03:
        return
    s = tl.s
    _card(ctx, a)
    ts = _wt(("why", "shrinks"), s("why") + 4.2)
    k = ease(prog(t, ts - 1.2, ts + 0.4))
    ctx.rectangle(-300, -300, 300, 24); ctx.set_source_rgb(*INK); ctx.fill()
    L = lerp(360, 250, k)
    ctx.move_to(-150, -276); ctx.line_to(-150, -276 + L); ctx.set_source_rgb(*INK); ctx.set_line_width(22); ctx.stroke()
    ctx.move_to(-150, -276); ctx.line_to(-150, -276 + L); ctx.set_source_rgb(*BAND); ctx.set_line_width(12); ctx.stroke()
    D.rrect(ctx, -210, -276 + L, 120, 100, 14); D.fill_stroke(ctx, (0.55, 0.58, 0.70), lw=7)
    D.text(ctx, "1 kg", -150, -276 + L + 64, 36, WHITE)
    for j in range(4):                                                            # warm air from the right
        ph = (t * 1.5 + j * 0.25) % 1
        y = -180 + 70 * j
        ctx.move_to(200 - 200 * ph, y); ctx.curve_to(170 - 200 * ph, y - 14, 140 - 200 * ph, y + 14, 110 - 200 * ph, y)
        ctx.set_source_rgba(*RED, 0.8 * (1 - ph)); ctx.set_line_width(7); ctx.stroke()
    D.label(ctx, "HEAT IT: IT SHRINKS", 160, 270, size=38, fg=WHITE, bg=RED, alpha=ease(prog(t, ts - 0.4, ts)))
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    th = _wt(("fact", "heats"), s("fact") + 1.0); tc = _wt(("fact", "cools"), s("fact") + 4.0)
    st = ease(prog(t, th - 0.8, th)) * (1 - ease(prog(t, tc - 0.8, tc)))
    dT = 3 * ease(prog(t, th - 0.4, th + 0.6)) * (1 - ease(prog(t, tc - 0.4, tc + 0.6)))
    band_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))), st, dT,
              label="STRETCH FAST: WARMER" if t < tc - 0.4 else "RELAX: COOLER")
    tl_ = _wt(("slam", "lines"), s("slam") + 1.4)
    chains_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("wow") - 0.1, s("wow") + 0.2))),
                ease(prog(t, tl_ - 1.0, tl_ + 0.4)))
    if s("wow") <= t < s("why"):
        band_card(ctx, t, tl, ease_out_back(prog(t, s("wow"), s("wow") + 0.35)), 1.0, 3.0, label="TIDY CHAINS = WARM BAND")
    shrink_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.1, s("loop") + 0.2))))
    if s("why") <= t < s("loop"):
        D.label(ctx, "GOUGH-JOULE EFFECT", 540, 190, size=48, fg=WHITE, bg=TEAL, alpha=ease(prog(t, s("why"), s("why") + 0.3)))
    if t >= s("loop"):
        band_card(ctx, t, tl, ease_out_back(prog(t, s("loop"), s("loop") + 0.35)), 1.0, 3.0)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
