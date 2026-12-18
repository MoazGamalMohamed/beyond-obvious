"""BO-111 (Mon Mar 15 2027): the Leidenfrost effect. Flick water on a very hot pan and the drops skate around for
up to a minute; on a merely hot pan they boil off in about a second.

Claim: a water drop survives far LONGER on a pan above ~200 C than on a ~150 C pan.
Reason: above the Leidenfrost point the underside of the drop vaporises at once and the drop levitates on a thin
(~0.1 mm) cushion of its own steam. Steam conducts heat about 25x worse than liquid water, so the cushion insulates
the drop and it evaporates slowly; with no contact it also glides with almost no friction. Below that point the
drop wets the metal and boils violently (nucleate boiling), which removes heat fastest.
Described by J. G. Leidenfrost (1756). Lifetime-vs-temperature curve: Gottfried, Lee & Bell, Int. J. Heat Mass
Transfer 9, 1167 (1966). Review: Quere, Annu. Rev. Fluid Mech. 45, 197 (2013); Biance, Clanet & Quere,
Phys. Fluids 15, 1632 (2003).
Cover style: contradiction claim + highlighted word + red arrow at the floating drop (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-111", hook="HOTTER PAN,\nWATER LASTS *LONGER*", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Have you seen water dance on a pan? 👇", cap_y=1330, cta_y=1200,
            next_tease="How does a swing climb higher when nobody pushes it?")

SCRIPT = [
    ("noodle", "I flicked water on a hot pan, and it didn't boil. It danced around!", {"id": "claim"}),
    ("pip", "On a really hot pan, a drop can last a whole minute. On a cooler pan, it's gone in a second.", {"id": "fact"}),
    ("noodle", "Hotter pan, slower boiling? That's backwards!", {"id": "shock"}),
    ("pip", "Look closely. The drop isn't touching the pan at all. It's floating.", {"id": "test"}),
    ("pip", "The bottom of the drop boils instantly and makes a thin cushion of steam underneath.", {"id": "build"}),
    ("noodle", "So it rides on its own steam, like a tiny hovercraft?", {"id": "ask"}),
    ("pip", "Exactly. And steam carries heat badly, so the cushion shields the drop from the pan.", {"id": "slam"}),
    ("noodle", "The steam is a heat shield made of water!", {"id": "wow"}),
    ("pip", "It's called the Leidenfrost effect. It kicks in above about two hundred degrees Celsius.", {"id": "why", "caption": "The Leidenfrost effect."}),
    ("noodle", "Wait. So the hotter my pan, the longer my water survives?", {"id": "loop"}),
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
    return [_wt(("fact", "minute"), s("fact") + 1.6), _wt(("test", "floating"), s("test") + 3.2),
            _wt(("build", "cushion"), s("build") + 3.2), _wt(("slam", "badly"), s("slam") + 1.8),
            _wt(("why", "leidenfrost"), s("why") + 0.8)]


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
    D.vgrad(ctx, (0.99, 0.93, 0.85), (1.0, 0.97, 0.92), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.86, 0.72, 0.56); ctx.fill()


def front(ctx, t, tl):
    pass


STEEL = (0.55, 0.58, 0.64)
WATER = (0.35, 0.65, 0.95)
STEAM = (0.80, 0.86, 0.92)
HOT = (1.0, 0.45, 0.20)


def _flame(ctx, x, y, t, s=1.0):
    for i, dx in enumerate((-40, 0, 40)):
        h = (46 + 10 * math.sin(t * 13 + i * 2.1)) * s
        ctx.move_to(x + dx * s - 16 * s, y); ctx.curve_to(x + dx * s - 18 * s, y - h * 0.5, x + dx * s, y - h * 0.8, x + dx * s, y - h)
        ctx.curve_to(x + dx * s, y - h * 0.8, x + dx * s + 18 * s, y - h * 0.5, x + dx * s + 16 * s, y); ctx.close_path()
        ctx.set_source_rgb(*HOT); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()


def _pan(ctx, x, y, w, t, temp, hot=1.0):
    """side view of a pan, cooking surface at height y, centred at x; temp label below"""
    D.rrect(ctx, x - w / 2, y, w, 34, 10); D.fill_stroke(ctx, STEEL, lw=6)
    ctx.move_to(x + w / 2, y + 12); ctx.line_to(x + w / 2 + 110, y - 6); ctx.set_line_width(22); ctx.set_source_rgb(*INK)
    ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(x - w / 2 + 12, y + 34); ctx.line_to(x + w / 2 - 12, y + 34); ctx.set_line_width(6)
    ctx.set_source_rgba(*HOT, 0.5 + 0.5 * hot); ctx.stroke()
    _flame(ctx, x, y + 120, t, 0.9)
    D.label(ctx, temp, x, y + 170, size=40, fg=WHITE, bg=CORAL if hot > 0.5 else GOLD)


def _drop(ctx, x, yb, r, squash=0.0, a=1.0):
    """a water bead whose bottom sits at yb; squash flattens it into a puddle"""
    rx, ry = r * (1 + 0.9 * squash), r * (1 - 0.55 * squash)
    ctx.save(); ctx.translate(x, yb - ry); ctx.scale(rx / r, ry / r); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*WATER, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(x - rx * 0.35, yb - ry * 1.35, r * 0.18, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8 * a); ctx.fill()


def _puff(ctx, x, y, t, i):
    k = (t * 1.3 + i * 0.37) % 1.0
    ctx.arc(x + 14 * math.sin(i * 2.3 + t * 3), y - 90 * k, 10 + 14 * k, 0, 2 * math.pi)
    ctx.set_source_rgba(*STEAM, 0.85 * (1 - k)); ctx.fill()


def pans_card(ctx, t, tl, a):
    """two pans: ~150 C drop flat and boiling (gone in ~1 s); ~250 C drop round and hovering (lasts ~1 min)"""
    if a < 0.03:
        return
    s = tl.s
    tm = _wt(("fact", "minute"), s("fact") + 1.6)
    tsec = _wt(("fact", "second"), s("fact") + 4.0)
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, WHITE, lw=8)
    ctx.move_to(0, -320); ctx.line_to(0, 330); ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(4); ctx.stroke()
    # left: about 150 C, the drop wets the pan and boils away
    _pan(ctx, -220, 60, 300, t, "≈150 °C", hot=0.0)
    _drop(ctx, -220, 60, 46, squash=0.85)
    for i in range(5):
        _puff(ctx, -260 + 20 * i, 20, t, i)
    # right: about 250 C, the drop sits on a gap and skates
    hx = 220 + 50 * math.sin(t * 2.6)
    _pan(ctx, 220, 60, 300, t, "≈250 °C", hot=1.0)
    _drop(ctx, hx, 46, 46, squash=0.05)
    k1 = ease(prog(t, tsec - 0.2, tsec + 0.2)); k2 = ease(prog(t, tm - 0.2, tm + 0.2))
    if k1 > 0.05:
        D.label(ctx, "GONE IN ~1 s", -220, -230, size=40, fg=INK, bg=YELLOW, alpha=k1)
    if k2 > 0.05:
        D.label(ctx, "LASTS ~1 min", 220, -230, size=40, fg=WHITE, bg=TEAL, alpha=k2)
    ctx.restore()


def cushion_card(ctx, t, tl, a):
    """close-up: the drop floats on a thin steam layer; the steam escapes sideways"""
    if a < 0.03:
        return
    s = tl.s
    tf = _wt(("test", "floating"), s("test") + 3.2)
    tc = _wt(("build", "cushion"), s("build") + 3.2)
    ctx.save(); ctx.translate(540, 680); ctx.scale(a, a)
    D.rrect(ctx, -440, -400, 880, 720, 40); D.fill_stroke(ctx, WHITE, lw=8)
    D.rrect(ctx, -400, 150, 800, 70, 14); D.fill_stroke(ctx, STEEL, lw=6)
    D.text(ctx, "HOT PAN", 0, 196, 36, WHITE)
    lift = 34 * ease(prog(t, tf - 0.3, tf + 0.3))
    ks = ease(prog(t, tc - 0.4, tc + 0.3))
    if ks > 0.03:                                            # steam layer + sideways jets
        ctx.rectangle(-230, 150 - lift, 460, lift); ctx.set_source_rgba(*STEAM, 0.9 * ks); ctx.fill()
        for side in (-1, 1):
            for j in range(3):
                ph = (t * 1.6 + j / 3) % 1.0
                xx = side * (240 + 130 * ph)
                ctx.arc(xx, 150 - lift * 0.5 - 6 * j, 8 + 10 * ph, 0, 2 * math.pi); ctx.set_source_rgba(*STEAM, ks * (1 - ph)); ctx.fill()
    ctx.save(); ctx.translate(0, 150 - lift); ctx.scale(1.0, 0.82)
    ctx.arc(0, -200, 220, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*WATER); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.arc(-80, 150 - lift - 280, 34, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    if lift > 4:
        D.label(ctx, "NOT TOUCHING", 0, -340, size=40, fg=WHITE, bg=CORAL, alpha=ease(prog(t, tf - 0.1, tf + 0.3)))
    if ks > 0.05:
        D.label(ctx, "STEAM CUSHION ~0.1 mm", 0, 270, size=38, fg=INK, bg=YELLOW, alpha=ks)
    ctx.restore()


def shield_card(ctx, t, tl, a):
    """heat arrows rise from the pan and stall in the steam layer"""
    if a < 0.03:
        return
    s = tl.s
    tb = _wt(("slam", "badly"), s("slam") + 1.8)
    kb = ease(prog(t, tb - 0.3, tb + 0.3))
    ctx.save(); ctx.translate(540, 680); ctx.scale(a, a)
    D.rrect(ctx, -440, -400, 880, 720, 40); D.fill_stroke(ctx, WHITE, lw=8)
    D.rrect(ctx, -400, 150, 800, 70, 14); D.fill_stroke(ctx, STEEL, lw=6)
    ctx.rectangle(-230, 116, 460, 34); ctx.set_source_rgba(*STEAM, 0.95); ctx.fill()
    ctx.save(); ctx.translate(0, 116); ctx.scale(1.0, 0.82); ctx.arc(0, -200, 220, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*WATER); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    for i, x in enumerate((-160, -60, 40, 140)):              # heat arrows: full length outside, cut short under the drop
        ph = (t * 1.4 + i * 0.27) % 1.0
        top = 150 - lerp(10, 40, kb) * 1.0 - (1 - kb) * 160 * ph
        ctx.move_to(x, 230); ctx.line_to(x, max(top, 120))
        ctx.set_source_rgba(*HOT, 0.9); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()
        if kb > 0.3:
            ctx.move_to(x - 16, 140); ctx.line_to(x + 16, 108); ctx.move_to(x + 16, 140); ctx.line_to(x - 16, 108)
            ctx.set_source_rgba(*RED, kb); ctx.set_line_width(6); ctx.stroke()
    if kb > 0.05:
        D.label(ctx, "STEAM BLOCKS HEAT", 0, -340, size=42, fg=WHITE, bg=CORAL, alpha=kb)
        D.label(ctx, "DROP STAYS ~100 °C", 0, 280, size=38, fg=INK, bg=YELLOW, alpha=kb)
    ctx.restore()


def curve_card(ctx, t, tl, a):
    """drop lifetime vs pan temperature: falls to a minimum, then jumps up past the Leidenfrost point"""
    if a < 0.03:
        return
    s = tl.s
    tl_ = _wt(("why", "leidenfrost"), s("why") + 0.8)
    k = ease(prog(t, s("why"), tl_ + 1.2))
    kp = ease(prog(t, tl_ + 0.8, tl_ + 1.3))
    ctx.save(); ctx.translate(540, 680); ctx.scale(a, a)
    D.rrect(ctx, -440, -400, 880, 720, 40); D.fill_stroke(ctx, WHITE, lw=8)
    x0, x1, y0, y1 = -330, 380, 200, -260                     # plot box
    ctx.move_to(x0, y1); ctx.line_to(x0, y0); ctx.line_to(x1, y0); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    D.text(ctx, "pan temperature (°C)", (x0 + x1) / 2, y0 + 78, 34, INK)
    ctx.save(); ctx.translate(x0 - 50, (y0 + y1) / 2); ctx.rotate(-math.pi / 2); D.text(ctx, "drop lifetime", 0, 0, 34, INK); ctx.restore()
    for T, lab in ((100, "100"), (200, "200"), (300, "300")):
        X = lerp(x0, x1, (T - 60) / 270.0)
        ctx.move_to(X, y0); ctx.line_to(X, y0 + 14); ctx.stroke(); D.text(ctx, lab, X, y0 + 38, 30, INK)

    def life(T):                                              # schematic shape after Gottfried et al. (1966)
        if T < 100: return 0.95
        if T < 150: return lerp(0.95, 0.04, ((T - 100) / 50) ** 0.7)
        if T < 200: return lerp(0.04, 0.85, ((T - 150) / 50) ** 2)
        return 0.85 - 0.25 * (T - 200) / 130
    n = 120; m = int(n * k)
    for i in range(m + 1):
        T = 60 + 270 * i / n; X = lerp(x0, x1, (T - 60) / 270.0); Y = lerp(y0, y1, life(T))
        (ctx.move_to if i == 0 else ctx.line_to)(X, Y)
    ctx.set_source_rgb(*TEAL); ctx.set_line_width(9); ctx.stroke()
    if kp > 0.05:
        X = lerp(x0, x1, (200 - 60) / 270.0)
        ctx.move_to(X, y0); ctx.line_to(X, y1 + 10); ctx.set_dash([14, 10]); ctx.set_source_rgba(*CORAL, kp); ctx.set_line_width(5); ctx.stroke(); ctx.set_dash([])
        D.label(ctx, "LEIDENFROST POINT ≈200 °C", 40, -340, size=38, fg=WHITE, bg=CORAL, alpha=kp)
        D.label(ctx, "boils fastest", lerp(x0, x1, 90 / 270.0), 130, size=28, fg=INK, bg=YELLOW, alpha=kp)
        D.label(ctx, "floats", lerp(x0, x1, 230 / 270.0), -240, size=28, fg=WHITE, bg=TEAL, alpha=kp)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    pans_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("test") - 0.1, s("test") + 0.2))))
    cushion_card(ctx, t, tl, ease_out_back(prog(t, s("test"), s("test") + 0.35)) * (1 - ease(prog(t, s("slam") - 0.1, s("slam") + 0.2))))
    shield_card(ctx, t, tl, ease_out_back(prog(t, s("slam"), s("slam") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    curve_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.5, s("loop") + 0.8))))
    if t < 2.0:                                               # cover arrow at the floating drop (screen coords, over the card)
        B.red_arrow(ctx, 760 + 50 * math.sin(t * 2.6), 530, -1.15, t, L=110)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
