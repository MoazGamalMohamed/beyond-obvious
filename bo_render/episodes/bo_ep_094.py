"""BO-094 (Fri Feb 26 2027): toast falling off a table lands butter-side down most of the time (rotational dynamics).

Claim: it isn't bad luck; from ordinary table height toast usually lands butter-side down.
Reason: as the slice slides over the edge, the edge acts as a pivot and gravity sets it rotating. The spin rate it
leaves with is roughly fixed, so in a ~0.75 m fall (~0.4 s) it turns only about half a turn: butter up becomes
butter down. The turn grows with the fall time, i.e. with sqrt(height), so a full turn would need a table ~4x
higher, about 3 m.
Sources: R. A. J. Matthews, Eur. J. Phys. 16, 172 (1995), "Tumbling toast, Murphy's Law and the fundamental
constants" (Ig Nobel 1996); Bacon et al., Am. J. Phys. 69, 38 (2001).
Cover style: unfinished sentence + highlighted word, red arrow at the falling toast (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-094", hook="WHY TOAST LANDS\nBUTTER *DOWN*", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Butter-side down: luck or physics? 👇", cap_y=1330, cta_y=1200,
            next_tease="What's the pop when you crack your knuckles?")

SCRIPT = [
    ("noodle", "My toast fell off the table and landed butter side down. Again!", {"id": "claim"}),
    ("pip", "That's not bad luck. From table height, toast usually lands butter down.", {"id": "fact"}),
    ("noodle", "So the universe just hates my breakfast?", {"id": "shock"}),
    ("pip", "Slide a slice off the edge of a table. Watch it tip as it goes.", {"id": "test"}),
    ("pip", "As it slides off, the table edge acts like a hinge, and the toast starts to spin.", {"id": "build"}),
    ("noodle", "How much can it spin in such a short fall?", {"id": "ask"}),
    ("pip", "About half a turn before it hits the floor. Butter up becomes butter down.", {"id": "slam"}),
    ("noodle", "The table is just the wrong height!", {"id": "wow"}),
    ("pip", "A physicist worked it out in nineteen ninety five. For a full turn, you'd need a table about three metres tall.", {"id": "why", "caption": "A physicist worked it out in 1995. For a full turn, you'd need a table about 3 metres tall."}),
    ("noodle", "Wait. So my toast was doomed before it even fell?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
TOAST = (0.86, 0.60, 0.30); CRUST = (0.62, 0.38, 0.16); BUTTER = (1.0, 0.86, 0.25); WOOD = (0.62, 0.42, 0.26); TABLE = (0.98, 0.96, 0.92)


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("fact", "butter"), s("fact") + 3.0), _wt(("build", "hinge"), s("build") + 2.6),
            _wt(("slam", "half"), s("slam") + 0.5), _wt(("slam", "becomes"), s("slam") + 3.4),
            _wt(("why", "full"), s("why") + 3.4)]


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
    D.vgrad(ctx, (1.0, 0.93, 0.80), (1.0, 0.97, 0.90), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.99, 0.92, 0.80); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.78, 0.60, 0.44); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 760, 620, -2.4, t, L=95)


# ---- drawings -----------------------------------------------------------------------------------------
def _card(ctx, a, bg=TABLE):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, bg, lw=8)


def toast(ctx, x, y, ang, s=1.0, alpha=1.0):
    """Side view of a slice: butter layer on the local 'up' side. ang = rotation (rad)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.push_group()
    D.rrect(ctx, -80, -10, 160, 26, 8); D.fill_stroke(ctx, TOAST, ink=CRUST, lw=6)
    D.rrect(ctx, -74, -22, 148, 14, 6); D.fill_stroke(ctx, BUTTER, lw=4)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    ctx.restore()


def _table(ctx, x_edge, ytop, h):
    ctx.rectangle(-440, ytop, x_edge + 440, 26); ctx.set_source_rgb(*WOOD); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(x_edge - 40, ytop + 26, 22, h - 26); ctx.set_source_rgb(*WOOD); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.stroke()


def _path(u, x_edge, ytop, yfloor, turns):
    """Toast centre + angle along the fall, u in 0..1: tip over the edge, then a ballistic tumble."""
    if u < 0.25:
        k = u / 0.25
        return x_edge - 40 + 70 * k, ytop - 14 + 10 * k * k, 0.55 * k * k
    k = (u - 0.25) / 0.75
    return x_edge + 30 + 90 * k, lerp(ytop - 4, yfloor - 22, k * k), 0.55 + (turns * 2 * math.pi - 0.55) * k


def fall_card(ctx, t, tl, a, t0, t1, ghosts=False, label=None):
    if a < 0.03:
        return
    _card(ctx, a)
    x_edge, ytop, yfloor = -40, -120, 300
    ctx.rectangle(-440, yfloor, 880, 60); ctx.set_source_rgb(0.80, 0.62, 0.46); ctx.fill()
    _table(ctx, x_edge, ytop, yfloor - ytop)
    u = clamp(prog(t, t0, t1), 0, 1)
    if ghosts:
        for g in range(1, 6):
            ug = g / 6.0
            if ug < u:
                gx, gy, ga = _path(ug, x_edge, ytop, yfloor, 0.5)
                toast(ctx, gx, gy, ga, 1.0, 0.25)
    x, y, ang = _path(u, x_edge, ytop, yfloor, 0.5)
    toast(ctx, x, y, ang, 1.0)
    if u >= 1.0:
        D.label(ctx, "BUTTER DOWN", 150, 210, size=38, fg=WHITE, bg=RED)
    if label:
        D.label(ctx, label, 0, -310, size=38, fg=INK, bg=YELLOW)
    ctx.restore()


def hinge_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    _card(ctx, a)
    x_edge, ytop = -40, 40
    _table(ctx, x_edge, ytop, 300)
    th = _wt(("build", "hinge"), s("build") + 2.6)
    k = ease(prog(t, th - 0.6, th + 1.4))
    ang = 0.9 * k
    toast(ctx, x_edge + 40 * math.cos(ang) - 10, ytop - 14 + 40 * math.sin(ang), ang, 1.4)
    ah = ease(prog(t, th - 0.2, th + 0.2))
    ctx.arc(x_edge - 18, ytop, 16, 0, 2 * math.pi); ctx.set_source_rgba(*RED, ah); ctx.fill()
    if ah > 0.05:
        D.label(ctx, "EDGE = HINGE", x_edge - 140, ytop - 140, size=40, fg=WHITE, bg=RED, alpha=ah)
        ctx.arc(x_edge + 10, ytop - 10, 150, -0.9, 0.9); ctx.set_source_rgba(0.20, 0.45, 0.90, ah); ctx.set_line_width(9); ctx.stroke()
        D.label(ctx, "STARTS TO SPIN", 230, 230, size=38, fg=WHITE, bg=(0.20, 0.45, 0.90), alpha=ease(prog(t, th + 0.6, th + 1.0)))
    ctx.restore()


def tall_card(ctx, t, tl, a):
    """Normal table: half a turn. 3 m table: a full turn, butter up (turn grows with sqrt(height))."""
    if a < 0.03:
        return
    s = tl.s
    _card(ctx, a)
    tf = _wt(("why", "full"), s("why") + 3.4)
    yfloor = 310
    for j, (h, turns, nm) in enumerate(((150, 0.5, "0.75 m"), (600, 1.0, "~3 m"))):
        xe = -230 + 400 * j
        ytop = yfloor - h
        ctx.rectangle(xe - 160, ytop, 160, 18); ctx.set_source_rgb(*WOOD); ctx.fill()
        ctx.rectangle(xe - 30, ytop + 18, 16, h - 18); ctx.fill()
        u = clamp(prog(t, tf - 0.2 + 0.3 * j, tf + 1.6 + 0.6 * j), 0, 1)
        x, y, ang = _path(u, xe + 10, ytop, yfloor, turns)
        toast(ctx, x - 40, y, ang, 0.7)
        D.text(ctx, nm, xe - 80, ytop - 26, 34, INK)
        if u >= 1:
            D.label(ctx, "BUTTER DOWN" if j == 0 else "BUTTER UP", xe + 70, yfloor - 90, size=30, fg=WHITE, bg=RED if j == 0 else TEAL)
    ctx.rectangle(-440, yfloor + 10, 880, 10); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    tb = _wt(("fact", "butter"), s("fact") + 3.0)
    fall_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))), tb - 1.4, tb)
    hinge_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("slam") - 0.1, s("slam") + 0.2))))
    th = _wt(("slam", "half"), s("slam") + 0.5)
    fall_card(ctx, t, tl, ease_out_back(prog(t, s("slam"), s("slam") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))),
              th - 0.2, th + 2.2, ghosts=True, label="ABOUT HALF A TURN")
    tall_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.1, s("loop") + 0.2))))
    if t >= s("loop"):
        fall_card(ctx, t, tl, ease_out_back(prog(t, s("loop"), s("loop") + 0.35)), s("loop"), s("loop") + 1.4)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
