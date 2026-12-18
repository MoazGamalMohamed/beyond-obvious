"""BO-112 (Tue Mar 16 2027): why a swing goes higher when you pump your legs.

Claim: with no push from outside, a rider who stands at the bottom of each arc and crouches at the top makes the
swing climb higher every cycle.
Reason: standing up at the bottom lifts the body's centre of mass against gravity PLUS the centripetal load, right
where the swing is fastest; crouching at the top lowers it where the swing is nearly stopped and only gravity
acts. The work put in at the bottom is larger than what is given back at the top, so each cycle adds energy.
Changing the pendulum's length twice per swing is parametric resonance (pumping a swing standing up).
Sources: Wirkus, Rand & Ruina, College Math. J. 29, 266 (1998) "How to pump a swing"; Case & Swanson, Am. J. Phys.
58, 463 (1990).
Cover: unfinished sentence + highlighted word + red arrow at the swing.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-112", hook="NOBODY PUSHES IT,\nIT STILL GOES *HIGHER*", hook_out=2.0, hook_y=250, bpm=114, peak="slam",
            cta_mark="why", comment="How did you learn to pump a swing? 👇", cap_y=1330, cta_y=1200,
            next_tease="Why is the sea blue when a glass of water is clear?")

SCRIPT = [
    ("noodle", "Nobody pushes my swing, but every time I pump my legs, it goes higher.", {"id": "claim"}),
    ("pip", "No push from outside. Yet each swing climbs higher than the last one.", {"id": "fact"}),
    ("noodle", "So where does the extra energy come from? Me?", {"id": "shock"}),
    ("pip", "Watch closely. Stand up at the bottom, crouch down at the top, every single swing.", {"id": "test"}),
    ("pip", "At the bottom you're fastest, so standing up there is hard work against a strong pull.", {"id": "build"}),
    ("noodle", "And crouching at the top?", {"id": "ask"}),
    ("pip", "Up there you're almost stopped, so dropping down gives back less. Every cycle, your legs add energy.", {"id": "slam"}),
    ("noodle", "I'm the engine of my own swing!", {"id": "wow"}),
    ("pip", "It's called parametric resonance. You change the swing's length twice per swing, perfectly in time.", {"id": "why", "caption": "Parametric resonance."}),
    ("noodle", "Wait. Could I pump all the way over the bar?", {"id": "loop"}),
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
    return [_wt(("fact", "higher"), s("fact") + 2.2), _wt(("test", "crouch"), s("test") + 2.0),
            _wt(("build", "standing"), s("build") + 1.6), _wt(("slam", "energy"), s("slam") + 4.6),
            _wt(("why", "parametric"), s("why") + 0.8)]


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
        nm, npo = "happy", "up"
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
    D.vgrad(ctx, (0.80, 0.91, 0.99), (0.95, 0.98, 1.00), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.66, 0.84, 0.58); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 700, 520, -2.4, t, L=95)


ROPE = (0.45, 0.32, 0.22)
SEAT = (0.93, 0.36, 0.30)
KID = (0.98, 0.78, 0.30)


def _frame(ctx):
    """A-frame swing set: top bar + two legs, inside a card (pivot at 0,-300)."""
    ctx.set_line_cap(1)
    for x0 in (-330, 330):
        ctx.move_to(x0, -300); ctx.line_to(x0 - 60 * (1 if x0 > 0 else -1) * -1, 300)
    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
    ctx.move_to(-360, -300); ctx.line_to(360, -300); ctx.set_line_width(18); ctx.stroke()


def _swing(ctx, th, L=440, stand=0.0, ghost=1.0):
    """Rider on a swing at angle th (rad) from vertical. stand 0 = crouched, 1 = standing (centre of mass higher)."""
    ctx.save(); ctx.translate(0, -300); ctx.rotate(-th)
    ctx.move_to(-46, 0); ctx.line_to(-46, L); ctx.move_to(46, 0); ctx.line_to(46, L)
    ctx.set_source_rgba(*ROPE, ghost); ctx.set_line_width(7); ctx.stroke()
    D.rrect(ctx, -70, L - 6, 140, 24, 10); ctx.set_source_rgba(*SEAT, ghost); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, ghost); ctx.set_line_width(5); ctx.stroke()
    h = lerp(70, 150, stand)                                   # body height above the seat
    D.rrect(ctx, -30, L - 6 - h, 60, h, 26); ctx.set_source_rgba(*KID, ghost); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, ghost); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(0, L - 6 - h - 34, 32, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.86, 0.72, ghost); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, ghost); ctx.stroke()
    ctx.arc(0, L - 6 - h * 0.55, 10, 0, 2 * math.pi); ctx.set_source_rgba(*RED, ghost); ctx.fill()   # centre of mass dot
    ctx.restore()


def climb_card(ctx, t, tl, a, t0):
    """The swing's arc grows each cycle: dashed traces of earlier peaks."""
    if a < 0.03:
        return
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    _frame(ctx)
    T = 1.4; u = max(0.0, t - t0)
    amp = math.radians(min(52, 14 + 9 * u / T))
    th = amp * math.sin(2 * math.pi * u / T)
    for k, A in enumerate((18, 30, 42)):
        if math.radians(A) < amp:
            ctx.save(); ctx.translate(0, -300)
            ctx.arc(0, 0, 450, math.pi / 2 - math.radians(A), math.pi / 2 + math.radians(A))
            ctx.set_source_rgba(0.2, 0.55, 0.85, 0.35 + 0.15 * k); ctx.set_line_width(6); ctx.set_dash([14, 12]); ctx.stroke(); ctx.set_dash([])
            ctx.restore()
    stand = 0.5 + 0.5 * math.cos(4 * math.pi * u / T)          # stands at the bottom, crouches at the ends
    _swing(ctx, th, stand=stand)
    D.label(ctx, "HIGHER EVERY SWING", 0, 300, size=40, fg=WHITE, bg=TEAL)
    ctx.restore()


def pump_card(ctx, t, tl, a):
    """Two snapshots: STAND at the bottom (fast, strong pull) vs CROUCH at the top (slow)."""
    if a < 0.03:
        return
    s = tl.s
    kb = ease(prog(t, _wt(("build", "standing"), s("build") + 1.6) - 0.2, _wt(("build", "standing"), s("build") + 1.6) + 0.3))
    kc = ease(prog(t, s("slam"), s("slam") + 0.4))
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    _frame(ctx)
    _swing(ctx, math.radians(-42), stand=0.0, ghost=0.35 + 0.65 * kc)
    _swing(ctx, 0.0, stand=kb)
    if kb > 0.05:
        B.wave_lines(ctx, 120, 80, t, n=3, s=0.9, col=CORAL, a=kb)
        D.label(ctx, "BOTTOM: STAND UP", 170, 300, size=36, fg=WHITE, bg=CORAL, alpha=kb)
    if kc > 0.05:
        D.label(ctx, "TOP: CROUCH", -210, -230, size=36, fg=INK, bg=YELLOW, alpha=kc)
    ctx.restore()


def energy_card(ctx, t, tl, a):
    """Energy bar gains a chunk every cycle, then the name."""
    if a < 0.03:
        return
    s = tl.s
    u = max(0.0, t - s("wow"))
    n = min(5, 1 + int(u / 0.7))
    kp = ease(prog(t, _wt(("why", "parametric"), s("why") + 0.8) - 0.2, _wt(("why", "parametric"), s("why") + 0.8) + 0.3))
    ctx.save(); ctx.translate(540, 660); ctx.scale(a, a)
    D.rrect(ctx, -440, -380, 880, 740, 40); D.fill_stroke(ctx, WHITE, lw=8)
    D.text(ctx, "swing energy", 0, -290, 40, INK)
    D.rrect(ctx, -330, -230, 660, 110, 24); D.fill_stroke(ctx, (0.94, 0.96, 1.0), lw=6)
    for i in range(n):
        D.rrect(ctx, -320 + i * 130, -220, 122, 90, 18); D.fill_stroke(ctx, GOLD if i else TEAL, lw=4)
    D.text(ctx, "+ a little every cycle", 0, -60, 36, INK)
    if kp > 0.05:
        D.label(ctx, "PARAMETRIC RESONANCE", 0, 80, size=44, fg=WHITE, bg=CORAL, alpha=kp)
        D.label(ctx, "2 pumps per swing", 0, 190, size=38, fg=INK, bg=YELLOW, alpha=kp)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    climb_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("test") - 0.1, s("test") + 0.2))), 0.0)
    pump_card(ctx, t, tl, ease_out_back(prog(t, s("test"), s("test") + 0.35)) * (1 - ease(prog(t, s("wow") - 0.1, s("wow") + 0.2))))
    energy_card(ctx, t, tl, ease_out_back(prog(t, s("wow"), s("wow") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.1, s("loop") + 0.2))))
    climb_card(ctx, t, tl, ease_out_back(prog(t, s("loop"), s("loop") + 0.35)) * (1 - ease(prog(t, s("loop") + 2.4, s("loop") + 2.7))), s("loop") - 3.0)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
