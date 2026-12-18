"""BO-093 (Thu Feb 25 2027): a dropped cat turns upright with nothing to push on (the falling-cat problem).

Claim: a cat dropped upside down rights itself in mid-air and lands on its feet.
Reason: it starts with zero angular momentum and, with nothing to push on, must keep zero total. It bends at the
waist and turns its front half one way while the back half turns a little the other way (front legs tucked =
small moment of inertia, back legs out = large), then swaps (back legs tucked, front out). The two twists cancel
in the angular-momentum budget, yet the body ends up rotated ~180 degrees.
Sources: Kane & Scher, Int. J. Solids Struct. 5, 663 (1969), "A dynamical explanation of the falling cat
phenomenon"; Montgomery (1993) gauge-theory view; Marey's 1894 chronophotographs.
Cover style: unfinished sentence + highlighted word, red arrow at the falling cat (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-093", hook="HOW A CAT FLIPS\nWITH *NOTHING*", hook_out=2.0, hook_y=250, bpm=114, peak="slam",
            cta_mark="why", comment="Does a cat really always land right? 👇", cap_y=1330, cta_y=1200,
            next_tease="Toast lands butter-side down. Bad luck?")

SCRIPT = [
    ("noodle", "Drop a cat upside down, and it still lands on its feet.", {"id": "claim"}),
    ("pip", "It flips over in mid-air, with nothing to push against.", {"id": "fact"}),
    ("noodle", "But you can't turn without pushing on something!", {"id": "shock"}),
    ("pip", "Sit on a spinning chair, feet up. Twist your top half, and your legs swing the other way.", {"id": "test"}),
    ("pip", "A falling cat starts with zero spin, and the total has to stay zero.", {"id": "build"}),
    ("noodle", "Then how does it ever turn over?", {"id": "ask"}),
    ("pip", "It bends in the middle, turns its front half, then its back half, and the twists cancel out.", {"id": "slam"}),
    ("noodle", "It flips over without spinning at all!", {"id": "wow"}),
    ("pip", "It's the falling cat problem. Total angular momentum stays zero the whole way down.", {"id": "why"}),
    ("noodle", "Wait. So a cat can turn over with nothing to push on?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
FUR = (0.98, 0.62, 0.25); BELLY = (1.0, 0.90, 0.78); TABLE = (0.95, 0.97, 1.0)
EQS = {"L": r"$L_{\mathrm{total}} = 0$"}


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("fact", "flips"), s("fact") + 0.6), _wt(("test", "twist"), s("test") + 3.0),
            _wt(("slam", "front"), s("slam") + 2.0), _wt(("slam", "back"), s("slam") + 3.2),
            _wt(("wow", "flips"), s("wow") + 0.5)]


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
    D.vgrad(ctx, (0.70, 0.86, 0.98), (0.90, 0.96, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.84, 0.92, 0.99); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.55, 0.78, 0.45); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 760, 620, -2.4, t, L=95)


# ---- drawings -----------------------------------------------------------------------------------------
def _card(ctx, a, bg=TABLE):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, bg, lw=8)


def _half(ctx, cx, phi, front):
    """One half of the cat (side view). phi = roll angle: 0 = feet down, pi = feet up."""
    c = math.cos(phi)
    # legs (drawn first, on the 'down' side when c>0)
    for dx in (-24, 24):
        ctx.move_to(cx + dx, 22 * c); ctx.line_to(cx + dx + (10 if front else -10), 118 * c)
        ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.set_line_cap(1); ctx.stroke()
        ctx.move_to(cx + dx, 22 * c); ctx.line_to(cx + dx + (10 if front else -10), 118 * c)
        ctx.set_source_rgb(*FUR); ctx.set_line_width(14); ctx.stroke()
    ctx.save(); ctx.translate(cx, 0); ctx.scale(1, max(0.55, abs(c)) )
    ctx.arc(0, 0, 70, 0, 2 * math.pi); ctx.restore()
    D.fill_stroke(ctx, FUR, lw=7)
    # belly patch on the leg side
    ctx.save(); ctx.translate(cx, 26 * c); ctx.scale(1, 0.35)
    ctx.arc(0, 0, 50, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*BELLY, 0.95 * abs(c)); ctx.fill()
    # stripes on the back side
    for dx in (-30, 0, 30):
        ctx.move_to(cx + dx - 8, -44 * c); ctx.line_to(cx + dx + 8, -20 * c)
        ctx.set_source_rgba(0.75, 0.38, 0.10, abs(c)); ctx.set_line_width(8); ctx.stroke()
    if front:
        hx, hy = cx + 88, -18 * c
        for e in (-1, 1):                                                       # ears point away from the feet
            ctx.move_to(hx + 26 * e - 14, hy - 24 * c); ctx.line_to(hx + 34 * e, hy - 64 * c); ctx.line_to(hx + 26 * e + 14, hy - 24 * c)
            ctx.close_path(); D.fill_stroke(ctx, FUR, lw=6)
        ctx.arc(hx, hy, 44, 0, 2 * math.pi); D.fill_stroke(ctx, FUR, lw=7)
        for e in (-1, 1):
            ctx.arc(hx + 16 * e, hy - 6 * c, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    else:
        tx = cx - 70
        ctx.move_to(tx, 0); ctx.curve_to(tx - 60, -10 * c, tx - 90, -70 * c, tx - 60, -110 * c)
        ctx.set_source_rgb(*INK); ctx.set_line_width(24); ctx.stroke()
        ctx.move_to(tx, 0); ctx.curve_to(tx - 60, -10 * c, tx - 90, -70 * c, tx - 60, -110 * c)
        ctx.set_source_rgb(*FUR); ctx.set_line_width(12); ctx.stroke()


def cat(ctx, x, y, pf, pb, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _half(ctx, -55, pb, False); _half(ctx, 55, pf, True)
    ctx.restore()


def _flip(u):
    """Front half turns first, then the back half: (phi_front, phi_back) for u in 0..1."""
    pf = math.pi * (1 - ease(prog(u, 0.0, 0.5)))
    pb = math.pi * (1 - ease(prog(u, 0.45, 1.0))) + 0.35 * math.sin(math.pi * prog(u, 0.0, 0.5))
    return pf, pb


def fall_card(ctx, t, tl, a, t0, t1):
    if a < 0.03:
        return
    _card(ctx, a)
    u = prog(t, t0, t1)
    pf, pb = _flip(u)
    y = lerp(-220, 170, u * u)
    for j in range(4):                                                          # speed lines
        ctx.move_to(-200 + 130 * j, y - 160); ctx.line_to(-200 + 130 * j, y - 250)
        ctx.set_source_rgba(0.55, 0.70, 0.90, 0.6 * u); ctx.set_line_width(6); ctx.stroke()
    cat(ctx, 0, y, pf, pb, 1.1)
    ctx.rectangle(-440, 300, 880, 60); ctx.set_source_rgb(0.55, 0.78, 0.45); ctx.fill()
    ctx.restore()


def _dial(ctx, x, y, ang, label, col, on):
    ctx.arc(x, y, 62, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=6)
    ctx.move_to(x, y); ctx.line_to(x + 50 * math.sin(ang), y - 50 * math.cos(ang))
    ctx.set_source_rgb(*col); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()
    D.text(ctx, label, x, y + 100, 32, INK if on else (0.55, 0.58, 0.70))


def steps_card(ctx, t, tl, a):
    """Front half turns (back counter-turns a little), then back half turns: total spin stays zero."""
    if a < 0.03:
        return
    s = tl.s
    _card(ctx, a)
    tF = _wt(("slam", "front"), s("slam") + 2.0); tB = _wt(("slam", "back"), s("slam") + 3.2)
    u = 0.5 * ease(prog(t, tF - 0.2, tF + 0.6)) + 0.5 * ease(prog(t, tB - 0.2, tB + 0.6))
    pf, pb = _flip(u)
    ctx.save(); ctx.translate(0, -60)
    ctx.move_to(0, -170); ctx.line_to(0, 150); ctx.set_source_rgba(*RED, 0.6); ctx.set_line_width(5)
    ctx.set_dash([14, 10]); ctx.stroke(); ctx.set_dash([])                     # the bend
    cat(ctx, 0, 0, pf, pb, 1.2)
    ctx.restore()
    _dial(ctx, 200, 200, math.pi - pf, "FRONT", CORAL, u < 0.55)
    _dial(ctx, -200, 200, math.pi - pb, "BACK", TEAL, u >= 0.45)
    D.label(ctx, "BEND IN THE MIDDLE", 0, -310, size=38, fg=INK, bg=YELLOW)
    ctx.restore()


def chair_card(ctx, t, tl, a):
    """Spinning-chair test: twist the top half one way, the legs swing the other way."""
    if a < 0.03:
        return
    s = tl.s
    _card(ctx, a)
    tw = _wt(("test", "twist"), s("test") + 3.0)
    k = ease(prog(t, tw - 0.2, tw + 1.0))
    ctx.move_to(-120, 230); ctx.line_to(120, 230); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(0, 230); ctx.line_to(0, 110); ctx.stroke()
    D.rrect(ctx, -110, 80, 220, 40, 16); D.fill_stroke(ctx, (0.40, 0.45, 0.60), lw=6)
    ctx.save(); ctx.translate(0, -40); ctx.scale(math.cos(0.9 * k) * 0.6 + 0.4, 1)  # top half turning
    D.rrect(ctx, -70, -120, 140, 170, 30); D.fill_stroke(ctx, CORAL, lw=7)
    ctx.restore()
    ctx.arc(0, -210, 50, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.85, 0.70), lw=7)
    for side in (-1, 1):                                                        # legs swinging the other way
        ex = side * 70 - 60 * k
        ctx.move_to(side * 30, 90); ctx.line_to(ex, 60); ctx.line_to(ex - 30 * k, 20)
        ctx.set_source_rgb(0.30, 0.40, 0.70); ctx.set_line_width(26); ctx.set_line_cap(1); ctx.stroke()
    if k > 0.05:
        for (yy, d, col) in ((-60, 1, CORAL), (60, -1, (0.30, 0.40, 0.70))):
            ctx.arc_negative(0, yy, 200, -0.3, -2.0) if d > 0 else ctx.arc(0, yy, 200, 0.3 + math.pi, 2.0 + math.pi)
            ctx.set_source_rgba(*col, k); ctx.set_line_width(10); ctx.stroke()
        D.label(ctx, "TOP ONE WAY", 250, -160, size=32, fg=WHITE, bg=CORAL, alpha=k)
        D.label(ctx, "LEGS THE OTHER", -230, 160, size=32, fg=WHITE, bg=(0.30, 0.40, 0.70), alpha=k)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    fall_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("test") - 0.1, s("test") + 0.2))),
              _wt(("fact", "flips"), s("fact") + 0.6) - 0.3, s("shock") + 0.6)
    chair_card(ctx, t, tl, ease_out_back(prog(t, s("test"), s("test") + 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    if s("build") <= t < s("slam"):
        a = ease_out_back(prog(t, s("build"), s("build") + 0.35))
        _card(ctx, a)
        cat(ctx, 0, -40, math.pi, math.pi, 1.2)
        D.label(ctx, "SPIN AT THE START: 0", 0, 230, size=42, fg=WHITE, bg=TEAL)
        ctx.restore()
    steps_card(ctx, t, tl, ease_out_back(prog(t, s("slam"), s("slam") + 0.35)) * (1 - ease(prog(t, s("wow") - 0.1, s("wow") + 0.2))))
    tw = _wt(("wow", "flips"), s("wow") + 0.5)
    fall_card(ctx, t, tl, ease_out_back(prog(t, s("wow"), s("wow") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))),
              tw - 0.3, s("why") - 0.2)
    B.eq_card(ctx, t, s("why") + 0.2, s("loop") - 0.1, B.EQ["L"], cy=560, maxw=430, sub="the two twists cancel")
    if t >= s("loop"):
        a = ease_out_back(prog(t, s("loop"), s("loop") + 0.35))
        _card(ctx, a)
        cat(ctx, 0, 40, 0.0, 0.0, 1.3)
        ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
