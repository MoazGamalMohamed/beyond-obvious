"""BO-081 (Sat Feb 13 2027): why a magnet stops working when it gets hot (the Curie temperature).

Claim: heat a fridge magnet past a certain temperature and its pull simply vanishes -- then returns when it
cools. A ferromagnet is magnetic because its atoms act like tiny magnets whose spins all line up the same way
inside magnetic domains. Heat makes the atoms jiggle; the hotter it gets, the harder that thermal agitation
fights the alignment. At the Curie temperature T_C the jiggling wins and the aligned order collapses, so the
material loses its permanent magnetism and becomes paramagnetic. For iron T_C is about 770 degrees C (1043 K).
Above T_C the paramagnetic susceptibility follows the Curie-Weiss law, chi = C/(T - T_C). Cool it back below
T_C and the domains realign.
Sources: P. Curie (1895), magnetic phase transition; Curie temperature / Curie-Weiss law, standard
ferromagnetism result (iron T_C ~ 770 C).
Cover style: NOODLE heating a magnet with a torch as a paperclip drops off it (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-081", hook="HEAT TURNS A\nMAGNET *OFF*?", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Would a magnet work on the Sun? 👇", cap_y=1330, cta_y=1200,
            next_tease="Water alone can't wash grease off your hands, but soap does it instantly. How?")

SCRIPT = [
    ("noodle", "Heat a fridge magnet with a torch and its pull just dies.", {"id": "claim"}),
    ("pip", "Past a certain temperature, a magnet simply stops being magnetic.", {"id": "fact"}),
    ("noodle", "Heat erases magnetism? And it comes back when it cools?", {"id": "shock"}),
    ("pip", "A magnet is magnetic because its atoms act like tiny compass needles, all aligned.", {"id": "test", "caption": "Atoms aligned like needles."}),
    ("pip", "Heat makes those atoms jiggle. Enough heat and the alignment is shaken apart.", {"id": "build"}),
    ("noodle", "Is there an exact point where it quits?", {"id": "ask"}),
    ("pip", "Yes, the Curie temperature. For iron it's 770 degrees. Above it, no magnetism.", {"id": "slam", "caption": "Curie point: iron 770°C."}),
    ("noodle", "One temperature flips it off?", {"id": "wow"}),
    ("pip", "Below it the atoms align, above it heat wins. That is the Curie temperature.", {"id": "why"}),
    ("noodle", "So every magnet has a temperature that kills it?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "whoosh"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

EQS = {"curie": r"$\chi = \dfrac{C}{T - T_C}$"}

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
_RNG = __import__("random").Random(81)
_JIT = [_RNG.uniform(-1, 1) for _ in range(40)]                                # fixed per-domain scramble directions


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("test", "aligned"), s("test") + 1.6), _wt(("build", "jiggle"), s("build") + 1.0),
            _wt(("slam", "curie"), s("slam") + 0.8), _wt(("why", "align"), s("why") + 1.4)]


def cam(tl):
    s = tl.s
    return B.fill_b2([(0.0, 1.45, 540, 1040),
            (s("claim") + 0.9, 1.9, NX + 40, 1075),
            (s("fact"), 1.22, 540, 600),
            (s("shock"), 2.0, NX + 40, 1075),
            (s("test"), 1.22, 540, 600),
            (s("build"), 1.26, 540, 600),
            (s("ask"), 2.0, NX + 40, 1075),
            (s("slam"), 1.22, 540, 600),
            (s("wow"), 2.0, NX + 40, 1075),
            (s("why"), 1.20, 540, 620),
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


def _arrow(ctx, x, y, ang, L, col):
    dx, dy = math.sin(ang) * L, -math.cos(ang) * L
    ctx.move_to(x - dx / 2, y - dy / 2); ctx.line_to(x + dx / 2, y + dy / 2)
    ctx.set_source_rgb(*col); ctx.set_line_width(5); ctx.stroke()
    hx, hy = x + dx / 2, y + dy / 2
    for da in (2.5, -2.5):
        ctx.move_to(hx, hy); ctx.line_to(hx - 10 * math.sin(ang + da), hy + 10 * math.cos(ang + da)); ctx.stroke()


# ---- the magnet + heat card ------------------------------------------------------------------------
def magnet_card(ctx, t, tl, a):
    """A ferromagnet's domains stay aligned until heat passes the Curie point, then scramble and the clip drops."""
    if a < 0.03:
        return
    s = tl.s
    heat = ease(clamp(prog(t, s("test") + 0.2, s("slam") + 1.4), 0, 1))        # temperature rises
    tc = 0.66                                                                  # Curie point as a fraction of the gauge
    scr = clamp((heat - tc) / 0.22, 0, 1)                                      # order collapses above T_C
    ctx.save(); ctx.translate(540, 650); ctx.scale(a, a)
    D.rrect(ctx, -470, -360, 940, 720, 40)
    ctx.save(); D.rrect(ctx, -470, -360, 940, 720, 40); ctx.clip()
    ctx.rectangle(-470, -360, 940, 720); ctx.set_source_rgb(0.15, 0.23, 0.31); ctx.fill()
    # the magnet body with domain arrows
    mx, my, mw, mh = -140, -20, 300, 250
    glow = 0.5 * heat
    D.rrect(ctx, mx - mw / 2, my - mh / 2, mw, mh, 20)
    ctx.set_source_rgb(0.30 + 0.55 * glow, 0.30 + 0.10 * glow, 0.34 - 0.10 * glow); ctx.fill()
    ctx.rectangle(mx - mw / 2, my - mh / 2, mw / 2, mh); ctx.set_source_rgba(0.80, 0.25, 0.25, 0.5); ctx.fill()  # N
    ctx.rectangle(mx, my - mh / 2, mw / 2, mh); ctx.set_source_rgba(0.30, 0.45, 0.85, 0.5); ctx.fill()           # S
    D.rrect(ctx, mx - mw / 2, my - mh / 2, mw, mh, 20); ctx.set_source_rgb(*WHITE); ctx.set_line_width(5); ctx.stroke()
    k = 0
    for r in range(3):
        for c in range(4):
            ax = mx - mw / 2 + 44 + c * 70
            ay = my - mh / 2 + 52 + r * 72
            ang = 0.0 + scr * _JIT[k] * 3.0
            _arrow(ctx, ax, ay, ang, 46, (0.98, 0.95, 0.80))
            k += 1
    # paperclip on the magnet's bottom, drops once order collapses
    drop = ease(clamp((scr - 0.35) / 0.4, 0, 1))
    clipx, clipy = mx, my + mh / 2 + 24 + drop * 320
    ctx.save(); ctx.translate(clipx, clipy + 14 * (1 - min(1, drop)) * 0)
    D.rrect(ctx, -16, -34, 32, 68, 16); ctx.set_source_rgba(0, 0, 0, 0); ctx.set_line_width(6); ctx.set_source_rgb(0.80, 0.84, 0.88); ctx.stroke()
    D.rrect(ctx, -9, -34, 18, 48, 9); ctx.set_source_rgb(0.80, 0.84, 0.88); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    # thermometer gauge
    gx, gy, gw, gh = 250, -170, 44, 340
    D.rrect(ctx, gx, gy, gw, gh, 22); ctx.set_source_rgba(1, 1, 1, 0.14); ctx.fill()
    D.rrect(ctx, gx, gy + gh * (1 - heat), gw, gh * heat, 22)
    ctx.set_source_rgb(lerp(0.3, 0.95, heat), lerp(0.55, 0.25, heat), lerp(0.85, 0.2, heat)); ctx.fill()
    ctx.move_to(gx - 14, gy + gh * (1 - tc)); ctx.line_to(gx + gw + 14, gy + gh * (1 - tc))
    ctx.set_source_rgb(*GOLD); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    D.rrect(ctx, -470, -360, 940, 720, 40); ctx.set_source_rgb(*WHITE); ctx.set_line_width(8); ctx.stroke()
    D.label(ctx, "CURIE 770°C", 272, -210, size=27, fg=INK, bg=GOLD, alpha=min(1, a))
    lab, bg = ("ALIGNED", TEAL) if scr < 0.5 else ("SCRAMBLED", CORAL)
    D.label(ctx, lab, -140, -300, size=36, fg=INK, bg=bg, alpha=min(1, a))
    kc = min(1, prog(t, _wt(("slam", "curie"), s("slam") + 0.6), _wt(("slam", "curie"), s("slam") + 0.6) + 0.35))
    kc *= (1 - ease(clamp(prog(t, s("why"), s("why") + 0.3), 0, 1)))
    if t > s("slam") and kc > 0.03:
        D.label(ctx, "HEAT BEATS ALIGNMENT", -140, 300, size=30, fg=INK, bg=CORAL, alpha=kc)
    kw = ease_out_back(prog(t, _wt(("why", "align"), s("why") + 1.2), _wt(("why", "align"), s("why") + 1.2) + 0.3))
    if kw > 0.03 and t > s("why"):
        D.label(ctx, "CURIE TEMPERATURE", -140, 300, size=34, fg=INK, bg=GOLD, alpha=min(1, kw))
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    magnet_card(ctx, t, tl, ease_out_back(prog(t, s("fact"), s("fact") + 0.35)) * (1 - ease(prog(t, s("why") + 0.15, s("why") + 0.5))))
    B.eq_card(ctx, t, s("why") + 0.3, s("loop") - 0.1, B.EQ["curie"], cy=600, maxw=430, sub="Curie–Weiss law above the Curie point")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
