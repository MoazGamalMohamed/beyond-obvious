"""BO-108 (Fri Mar 12 2027): self-experiment. Circle your right foot clockwise, then draw a 6 with your right
hand: the foot reverses (ipsilateral hand-foot coupling).

Claim: you can't keep your right foot circling clockwise while your right hand draws a 6.
Reason: drawing a 6 is a counterclockwise loop. The right hand and right foot are both driven from the left
motor cortex, and the motor system strongly prefers to move same-side limbs in the same direction ("isodirectional"
coupling); moving them in opposite directions is unstable, so the foot gets pulled round to match the hand.
With slow practice some people can hold it, which shows it's a coordination preference, not a hard wire.
Sources: Baldissera, Cavallari & Civaschi, Neurosci. Lett. 34, 95 (1982) (preferential coupling of hand and foot
movements); Swinnen, Nat. Rev. Neurosci. 3, 348 (2002) (intermanual coordination).
Cover style: unfinished sentence + highlighted word + red arrow at the circling foot (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-108", hook="YOUR FOOT WILL\n*BETRAY* YOU", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Did your foot switch direction? 👇", cap_y=1330, cta_y=1200,
            next_tease="How does a pressure cooker cook food in half the time?")

SCRIPT = [
    ("noodle", "Sit down, and circle your right foot clockwise.", {"id": "claim"}),
    ("pip", "Now draw a six in the air with your right hand. Watch your foot.", {"id": "fact"}),
    ("noodle", "It flipped! My foot changed direction all by itself!", {"id": "shock"}),
    ("pip", "Try it again, slowly. Your foot still wants to follow your hand.", {"id": "test"}),
    ("pip", "Drawing a six means circling your hand the other way, counterclockwise.", {"id": "build"}),
    ("noodle", "So my hand and my foot are fighting?", {"id": "ask"}),
    ("pip", "The same side of your brain runs both, and it loves to keep them in sync. The hand wins.", {"id": "slam"}),
    ("noodle", "My own brain betrayed my foot!", {"id": "wow"}),
    ("pip", "It's called limb coupling. A hand and foot on the same side want to turn the same way.", {"id": "why", "caption": "Limb coupling: same-side hand and foot turn together."}),
    ("noodle", "Wait. Let me try it one more time.", {"id": "loop"}),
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
    return [_wt(("fact", "six"), s("fact") + 1.6), _wt(("shock", "flipped"), s("shock") + 0.6),
            _wt(("build", "counterclockwise"), s("build") + 3.0), _wt(("slam", "sync"), s("slam") + 4.0),
            _wt(("why", "coupling"), s("why") + 1.6)]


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
    D.vgrad(ctx, (0.98, 0.94, 0.82), (1.00, 0.98, 0.92), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.80, 0.70, 0.56); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 690, 610, -2.4, t, L=95)


SKIN = (1.0, 0.82, 0.68)


def _circ_arrow(ctx, x, y, r, phase, cw, col, lw=10):
    """A 300-degree circular arrow; cw=True turns clockwise (screen), rotating with phase."""
    sgn = 1 if cw else -1
    a0 = phase * sgn; a1 = a0 + sgn * 5.2
    if cw:
        ctx.arc(x, y, r, a0, a1)
    else:
        ctx.arc_negative(x, y, r, a0, a1)
    ctx.set_source_rgb(*col); ctx.set_line_width(lw); ctx.set_line_cap(1); ctx.stroke()
    hx, hy = x + r * math.cos(a1), y + r * math.sin(a1)
    tang = a1 + sgn * math.pi / 2
    ctx.move_to(hx + 26 * math.cos(tang), hy + 26 * math.sin(tang))
    ctx.line_to(hx + 18 * math.cos(tang + 2.3), hy + 18 * math.sin(tang + 2.3))
    ctx.line_to(hx + 18 * math.cos(tang - 2.3), hy + 18 * math.sin(tang - 2.3)); ctx.close_path(); ctx.fill()


def _foot(ctx, x, y, s, ang):
    """A bare foot seen from above, toes up, rotating a little with the circle."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.25 * math.sin(ang)); ctx.scale(s, s)
    ctx.save(); ctx.scale(0.62, 1.0); ctx.arc(0, 20, 80, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, SKIN, lw=6)
    for j, (dx, r) in enumerate([(-34, 17), (-12, 13), (8, 12), (26, 11), (42, 10)]):
        ctx.arc(dx, -70 + abs(dx) * 0.25, r, 0, 2 * math.pi); D.fill_stroke(ctx, SKIN, lw=5)
    ctx.restore()


def _hand(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -30, -10, 60, 70, 24); D.fill_stroke(ctx, SKIN, lw=5)
    ctx.move_to(0, -8); ctx.line_to(0, -70); ctx.set_source_rgb(*INK); ctx.set_line_width(24); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(0, -8); ctx.line_to(0, -70); ctx.set_source_rgb(*SKIN); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()


def _six_path(u):
    """Point on a hand-drawn '6' at fraction u (top stroke down, then the CCW loop)."""
    if u < 0.35:
        v = u / 0.35
        return (lerp(40, -60, v) + 30 * math.sin(v * 3.0), lerp(-180, 20, v))
    v = (u - 0.35) / 0.65
    a = math.pi - v * 2 * math.pi                                             # counterclockwise loop on screen
    return (-10 + 70 * math.cos(a), 60 - 70 * math.sin(a))


def foot_card(ctx, t, tl, a):
    """Foot circling clockwise; once the hand starts its 6, the foot's circle reverses."""
    if a < 0.03:
        return
    s = tl.s
    tf = _wt(("shock", "flipped"), s("shock") + 0.6) - 0.5
    hand_on = t >= _wt(("fact", "six"), s("fact") + 1.6)
    flipped = t >= tf
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, WHITE, lw=8)
    ph = t * 3.0
    fx = -180 if hand_on else 0
    _circ_arrow(ctx, fx, 120, 150, ph, not flipped, CORAL if flipped else TEAL)
    _foot(ctx, fx + 30 * math.cos(ph * (-1 if flipped else 1)), 120 + 30 * math.sin(ph * (-1 if flipped else 1)), 1.0, ph)
    D.label(ctx, "FOOT: " + ("FLIPPED!" if flipped else "CLOCKWISE"), fx, -290 if not hand_on else 330,
            size=38, fg=WHITE, bg=CORAL if flipped else TEAL)
    if hand_on:
        u = ((t - _wt(("fact", "six"), s("fact") + 1.6)) / 1.6) % 1.0
        ctx.save(); ctx.translate(220, 0)
        n = 40
        for i in range(n):                                                     # the 6, traced so far
            p0 = _six_path(i / n); p1 = _six_path((i + 1) / n)
            if (i + 1) / n > u:
                break
            ctx.move_to(*p0); ctx.line_to(*p1); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.set_line_cap(1); ctx.stroke()
        hx, hy = _six_path(u); _hand(ctx, hx + 10, hy + 60, 0.9)
        ctx.restore()
        D.label(ctx, "HAND: DRAW A 6", 220, -290, size=38, fg=INK, bg=YELLOW)
    ctx.restore()


def clash_card(ctx, t, tl, a):
    """The 6 is a counterclockwise loop; the foot is going clockwise: opposite turns."""
    if a < 0.03:
        return
    ph = t * 3.0
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, WHITE, lw=8)
    _circ_arrow(ctx, -200, 0, 140, ph, False, (0.55, 0.30, 0.80))
    D.text(ctx, "6", -200, 30, 140, (0.55, 0.30, 0.80))
    D.text(ctx, "hand: counterclockwise", -200, 220, 34, INK)
    _circ_arrow(ctx, 200, 0, 140, ph, True, TEAL)
    _foot(ctx, 200, 10, 0.8, ph)
    D.text(ctx, "foot: clockwise", 200, 220, 34, INK)
    D.label(ctx, "OPPOSITE TURNS", 0, -290, size=42, fg=WHITE, bg=CORAL)
    ctx.restore()


def _brain(ctx, x, y, s, hl):
    """Brain seen from above: two hemispheres with folds; hl = highlight on the LEFT hemisphere."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for side in (-1, 1):
        ctx.save(); ctx.translate(side * 62, 0); ctx.scale(0.55, 0.8); ctx.arc(0, 0, 110, 0, 2 * math.pi); ctx.restore()
        col = (0.98, 0.55, 0.62) if (side < 0 and hl > 0.5) else (0.97, 0.78, 0.80)
        D.fill_stroke(ctx, col, lw=6)
        for j in range(4):
            yy = -60 + 40 * j
            ctx.move_to(side * 20, yy); ctx.curve_to(side * 50, yy - 20, side * 80, yy + 20, side * 110, yy - 5)
            ctx.set_source_rgba(0.75, 0.40, 0.45, 0.8); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def brain_card(ctx, t, tl, a):
    """The left motor cortex drives BOTH right hand and right foot -> it keeps them turning together."""
    if a < 0.03:
        return
    s = tl.s
    ks = ease(prog(t, _wt(("slam", "sync"), s("slam") + 4.0) - 0.4, _wt(("slam", "sync"), s("slam") + 4.0) + 0.2))
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, WHITE, lw=8)
    _brain(ctx, 0, -160, 1.0, 1.0)
    D.text(ctx, "left side", -70, -10, 30, (0.75, 0.30, 0.40))
    for (tx, ty, lab) in ((-230, 170, "right hand"), (230, 170, "right foot")):
        ctx.move_to(-62, -100); ctx.curve_to(-62, 40, tx * 0.5, 60, tx, ty - 90)
        ctx.set_source_rgb(0.85, 0.35, 0.45); ctx.set_line_width(7); ctx.set_dash([14, 10]); ctx.stroke(); ctx.set_dash([])
        _circ_arrow(ctx, tx, ty, 70, t * 3.0, ks < 0.5 if tx > 0 else False, (0.55, 0.30, 0.80) if tx < 0 else (TEAL if ks < 0.5 else (0.55, 0.30, 0.80)), lw=8)
        D.text(ctx, lab, tx, ty + 120, 32, INK)
    D.label(ctx, "SAME SIDE: KEPT IN SYNC", 0, -315, size=36, fg=INK, bg=YELLOW, alpha=ks)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    foot_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    clash_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("slam") - 0.1, s("slam") + 0.2))))
    brain_card(ctx, t, tl, ease_out_back(prog(t, s("slam"), s("slam") + 0.35)) * (1 - ease(prog(t, s("loop") + 0.5, s("loop") + 0.8))))


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
