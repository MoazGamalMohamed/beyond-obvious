"""BO-100 (Thu Mar 4 2027): a spinning skater speeds up just by pulling her arms in (conservation of angular momentum).

Claim: a figure skater in a spin pulls her arms in and suddenly spins much faster, with no push from anything.
Reason: with no outside twist (torque), a spinning body keeps its angular momentum L = I*omega. The moment of
inertia I measures how far the mass sits from the spin axis (I = sum of m r^2). Pulling the arms in shrinks I,
so the spin rate omega must rise to keep L the same. Real skaters go from about 2 to 6 revolutions per second.
Same law: a diver tucking, a collapsing star becoming a fast pulsar, a spinning office chair with weights.
Sources: conservation of angular momentum (any intro mechanics text, e.g. Halliday/Resnick/Walker ch. 11);
skater spin rates ~ up to 6 rev/s (biomechanics of figure-skating spins).
Cover style: unfinished sentence with the highlighted word + red arrow at the spinning skater (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-100", hook="WHY A SKATER SPINS\n*FASTER* ARMS IN", hook_out=2.0, hook_y=250, bpm=112, peak="slam",
            cta_mark="why", comment="Try it on a spinning chair 👇", cap_y=1330, cta_y=1200,
            next_tease="A bike with no rider stays up. How?")

SCRIPT = [
    ("noodle", "A spinning skater pulls her arms in, and suddenly spins way faster.", {"id": "claim"}),
    ("pip", "Nobody pushed her. She just moved her arms closer to her body.", {"id": "fact"}),
    ("noodle", "Faster from hugging herself? Where did the speed come from?", {"id": "shock"}),
    ("pip", "Try it on a spinning chair. Arms out, then pull them in.", {"id": "test"}),
    ("pip", "A spinning thing keeps its angular momentum, unless something twists it.", {"id": "build"}),
    ("noodle", "So the spin can't just disappear?", {"id": "ask"}),
    ("pip", "Bring the mass closer to the middle, and it has to spin faster to keep the same amount.", {"id": "slam"}),
    ("noodle", "Arms in, and she whips around like a top!", {"id": "wow"}),
    ("pip", "L equals I times omega stays fixed. Smaller I, bigger omega.", {"id": "why", "caption": "L = I x omega stays fixed. Smaller I, bigger omega."}),
    ("noodle", "Wait. So I spin faster just by hugging myself?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]
EQS = {"L": r"$L = I\,\omega$"}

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
    return [_wt(("fact", "closer"), s("fact") + 2.0), _wt(("test", "in"), s("test") + 2.4),
            _wt(("slam", "faster"), s("slam") + 2.6), _wt(("wow", "whips"), s("wow") + 0.9),
            _wt(("why", "smaller"), s("why") + 2.2)]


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
    D.vgrad(ctx, (0.62, 0.80, 0.94), (0.86, 0.94, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.80, 0.90, 0.98); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.90, 0.96, 1.00); ctx.fill()   # the ice
    for j in range(6):
        ctx.move_to(-300 + 260 * j, B.FEET + 60); ctx.line_to(-120 + 260 * j, B.FEET + 30)
        ctx.set_source_rgba(0.70, 0.82, 0.95, 0.8); ctx.set_line_width(5); ctx.stroke()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 700, 600, -2.4, t, L=95)


# ---- the spin ---------------------------------------------------------------------------------------
R_OUT, R_IN = 1.0, 0.32               # arm reach (relative)
I_BODY, M_ARM = 1.0, 1.0              # I = I_BODY + 2 * M_ARM * r^2  ->  I_out = 3.0, I_in ~ 1.2


def _reach(t, tl):
    """Arm reach r(t): out, pulled in on 'closer', out again on 'test', in again on 'in', stays in."""
    s = tl.s
    a1 = _wt(("fact", "closer"), s("fact") + 2.0)
    a2 = s("test") + 0.3
    a3 = _wt(("test", "in"), s("test") + 2.4)
    k = ease(prog(t, a1 - 0.25, a1 + 0.35)) - ease(prog(t, a2, a2 + 0.5)) + ease(prog(t, a3 - 0.2, a3 + 0.4))
    return lerp(R_OUT, R_IN, clamp(k, 0, 1))


def _I(r):
    return I_BODY + 2 * M_ARM * r * r


W0 = 2 * math.pi * 1.0                # 1 rev/s with arms out (slowed for the eye; ratio is what matters)
L0 = _I(R_OUT) * W0


def _angle(t, tl):
    """Spin angle = integral of omega = L0 / I(r(t)) dt (L conserved)."""
    n = max(1, int(t * 30)); dt = t / n; a = 0.0
    for i in range(n):
        a += L0 / _I(_reach((i + 0.5) * dt, tl)) * dt
    return a


def _skater(ctx, ang, r, s=1.0):
    """Front view of a spinning skater: arm length foreshortened by cos(angle) reads as a spin."""
    ctx.save(); ctx.scale(s, s)
    # skate blade + leg
    ctx.move_to(-8, 170); ctx.line_to(-8, 60); ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
    ctx.move_to(-60, 178); ctx.line_to(48, 178); ctx.set_line_width(8); ctx.stroke()
    # dress
    ctx.move_to(-26, -40); ctx.line_to(26, -40); ctx.line_to(78, 70); ctx.line_to(-78, 70); ctx.close_path()
    D.fill_stroke(ctx, (0.93, 0.30, 0.48), lw=7)
    # arms (shoulders at y=-60): reach r, foreshortened by the spin
    sh = 0.35 + 0.65 * abs(math.cos(ang))
    L = 150 * r
    for side in (-1, 1):
        x1 = side * (22 + L * sh); y1 = -58 + (1 - r) * 40
        ctx.move_to(side * 22, -60); ctx.line_to(x1, y1)
        ctx.set_source_rgb(*INK); ctx.set_line_width(13); ctx.set_line_cap(1); ctx.stroke()
        ctx.arc(x1, y1, 12, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.85, 0.70), lw=5)
    # body + head
    D.rrect(ctx, -26, -80, 52, 50, 16); D.fill_stroke(ctx, (0.93, 0.30, 0.48), lw=7)
    ctx.arc(0, -118, 34, 0, 2 * math.pi); D.fill_stroke(ctx, (1.0, 0.85, 0.70), lw=7)
    ctx.arc(-8 * math.sin(ang), -150, 20, 0, 2 * math.pi); ctx.set_source_rgb(0.35, 0.20, 0.12); ctx.fill()  # bun
    ctx.restore()


def spin_card(ctx, t, tl, a):
    if a < 0.03:
        return
    r = _reach(t, tl); ang = _angle(t, tl); om = L0 / _I(r) / (2 * math.pi)
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (0.93, 0.97, 1.00), lw=8)
    ctx.save(); ctx.translate(0, 40)
    k = clamp((om - 1.0) / 1.5, 0, 1)                                         # motion arcs grow with spin rate
    for j in range(3):
        ctx.save(); ctx.scale(1, 0.28)
        ctx.arc(0, -200, 200 + 30 * j, ang % (2 * math.pi), ang % (2 * math.pi) + 0.9 + 1.2 * k)
        ctx.set_source_rgba(0.35, 0.60, 0.95, 0.25 + 0.45 * k); ctx.set_line_width(9); ctx.stroke(); ctx.restore()
    _skater(ctx, ang, r, 1.25)
    ctx.restore()
    D.label(ctx, "ARMS OUT" if r > 0.66 else "ARMS IN", -240, -300, size=40, fg=INK,
            bg=YELLOW if r <= 0.66 else WHITE)
    D.label(ctx, f"{om:.1f} spins per second", 160, 290, size=40, fg=WHITE, bg=CORAL if om > 1.5 else TEAL)
    ctx.restore()


def bars_card(ctx, t, tl, a):
    """L stays the same height; I (spread of mass) shrinks while omega (spin rate) grows."""
    if a < 0.03:
        return
    s = tl.s
    kk = ease(prog(t, s("slam") + 0.4, _wt(("slam", "faster"), s("slam") + 2.6) + 0.4))
    I = lerp(_I(R_OUT), _I(R_IN), kk); om = L0 / I
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, (0.93, 0.97, 1.00), lw=8)
    base, top = 230, -220
    hmax = base - top
    bars = [("L", "angular momentum", 0.62, TEAL),
            ("I", "mass spread", I / _I(R_OUT) * 0.62, YELLOW),
            ("ω", "spin rate", om / (L0 / _I(R_IN)) * 0.95, CORAL)]
    for j, (nm, sub, f, col) in enumerate(bars):
        x = -260 + 260 * j
        h = hmax * f
        D.rrect(ctx, x - 70, base - h, 140, h, 18); D.fill_stroke(ctx, col, lw=7)
        D.text(ctx, nm, x, base + 70, 64, INK)
        D.text(ctx, sub, x, base + 112, 30, (0.30, 0.33, 0.48))
    D.label(ctx, "STAYS THE SAME", -260, top - 40, size=34, fg=WHITE, bg=TEAL, alpha=clamp(kk * 3, 0, 1))
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    spin_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("build") - 0.1, s("build") + 0.2))))
    bars_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("wow") - 0.1, s("wow") + 0.2))))
    # the payoff: back to the skater, arms in, whipping round
    spin_card(ctx, t, tl, ease_out_back(prog(t, s("wow"), s("wow") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))))
    B.eq_card(ctx, t, s("why") + 0.2, s("loop") - 0.1, B.EQ["L"], cy=560, maxw=430, sub="arms in: smaller I, bigger ω")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
