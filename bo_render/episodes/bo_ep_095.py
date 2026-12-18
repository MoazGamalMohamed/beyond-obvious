"""BO-095 (Sat Feb 27 2027): the pop when you crack a knuckle is a bubble forming in the joint (cavitation).

Claim: the crack is the sound of a gas bubble suddenly forming inside the joint fluid.
Reason: a finger joint sits in a capsule of synovial fluid with dissolved gas. Pulling the joint surfaces apart drops
the pressure in the fluid until a gas cavity forms abruptly (tribonucleation / cavitation); that event is the crack.
The bubble then lingers and the gas slowly redissolves, so the same knuckle can't crack again for ~20 minutes.
Sources: Kawchuk et al., PLoS ONE 10, e0119470 (2015), real-time MRI of joint cracking; Unsworth et al., Ann.
Rheum. Dis. 30, 348 (1971) (~20 min refractory period).
Cover style: unfinished sentence + highlighted word, red arrow at the knuckle (A1).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, clamp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-095", hook="THE KNUCKLE CRACK\nIS A *BUBBLE*", hook_out=2.0, hook_y=250, bpm=110, peak="slam",
            cta_mark="why", comment="Are you a knuckle cracker? 👇", cap_y=1330, cta_y=1200,
            next_tease="Why do your ears pop on a plane?")

SCRIPT = [
    ("noodle", "When I crack my knuckles, what is that pop?", {"id": "claim"}),
    ("pip", "It's a bubble, suddenly forming inside your joint.", {"id": "fact"}),
    ("noodle", "There's a bubble in my finger?", {"id": "shock"}),
    ("pip", "Crack one knuckle, then try it again right away. Nothing.", {"id": "test"}),
    ("pip", "Your joint is wrapped in a slippery fluid, with gas dissolved in it.", {"id": "build"}),
    ("noodle", "So where does the bubble come from?", {"id": "ask"}),
    ("pip", "Pull the joint apart, the pressure drops, and the gas snaps into a bubble. That's the crack.", {"id": "slam"}),
    ("noodle", "My knuckles are making bubbles!", {"id": "wow"}),
    ("pip", "Scientists filmed it inside an MRI scanner. The gas takes about twenty minutes to dissolve again.", {"id": "why", "caption": "Scientists filmed it inside an MRI scanner. The gas takes about 20 minutes to dissolve again."}),
    ("noodle", "Wait. So that's why I can't crack it twice in a row?", {"id": "loop"}),
]
SFX = [("fact", "pop"), ("shock", "pop"), ("test", "pop"), ("build", "whoosh"), ("ask", "pop"),
       ("slam", "ding_hi", 0.4), ("wow", "pop"), ("why", "whoosh"), ("loop", "ding")]
SHAKES = [("shock", 0.35, 11), ("slam", 0.3, 10)]

NX, PX, NS, PS = 330, 800, 0.72, 0.70
WT = {}
SKIN = (1.0, 0.80, 0.66); BONE = (0.98, 0.95, 0.86); FLUID = (0.70, 0.88, 1.0); TABLE = (0.98, 0.96, 0.92)


def setup(tl):
    for ln in tl.lines:
        for w in ln.words:
            WT.setdefault((ln.opts.get("id"), w[0].strip(".,!?:'").lower()), w[1])


def _wt(key, fb):
    return WT.get(key, fb)


def events(tl):
    s = tl.s
    return [_wt(("fact", "bubble"), s("fact") + 0.8), _wt(("test", "nothing"), s("test") + 3.6),
            _wt(("slam", "apart"), s("slam") + 0.6), _wt(("slam", "bubble"), s("slam") + 3.0),
            _wt(("why", "twenty"), s("why") + 3.8)]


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
    D.vgrad(ctx, (0.88, 0.88, 0.99), (0.96, 0.96, 1.0), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(-400, -200, 1900, B.FEET + 200); ctx.set_source_rgb(0.93, 0.92, 0.99); ctx.fill()
    ctx.rectangle(-400, B.FEET - 16, 1900, 900); ctx.set_source_rgb(0.62, 0.62, 0.80); ctx.fill()


def front(ctx, t, tl):
    if t < 2.0:
        B.red_arrow(ctx, 760, 620, -2.4, t, L=95)


# ---- drawings -----------------------------------------------------------------------------------------
def _card(ctx, a, bg=TABLE):
    ctx.save(); ctx.translate(540, 640); ctx.scale(a, a)
    D.rrect(ctx, -440, -360, 880, 720, 40); D.fill_stroke(ctx, bg, lw=8)


def joint(ctx, gap, bub, t, s=1.0):
    """Cross-section of a finger joint: two bone ends in a fluid capsule; gap = separation (px), bub = bubble 0..1."""
    ctx.save(); ctx.scale(s, s)
    D.rrect(ctx, -380, -150, 760, 300, 150); D.fill_stroke(ctx, SKIN, lw=8)          # the finger
    ctx.save(); ctx.scale(1.0, 0.62); ctx.arc(0, 0, 120 + gap * 0.6, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*FLUID); ctx.fill_preserve(); ctx.set_source_rgb(0.35, 0.55, 0.85); ctx.set_line_width(5); ctx.stroke()
    g = gap / 2.0
    # left bone: rounded head (convex), right bone: cupped base (concave)
    ctx.move_to(-360, -55); ctx.line_to(-90 - g, -55)
    ctx.curve_to(-30 - g, -55, -20 - g, 55, -90 - g, 55); ctx.line_to(-360, 55); ctx.close_path()
    D.fill_stroke(ctx, BONE, lw=7)
    ctx.move_to(360, -60); ctx.line_to(-10 + g, -60)
    ctx.curve_to(-40 + g, -30, -40 + g, 30, -10 + g, 60); ctx.line_to(360, 60); ctx.close_path()
    D.fill_stroke(ctx, BONE, lw=7)
    for j in range(7):                                                              # dissolved gas specks
        ph = j * 0.9 + t * 0.7
        x = -40 + 40 * math.sin(ph) + (g * 0.5) * math.cos(j); y = -50 + 16 * j
        ctx.arc(x, y * 0.9, 4, 0, 2 * math.pi); ctx.set_source_rgba(0.25, 0.45, 0.80, 0.7 * (1 - bub)); ctx.fill()
    if bub > 0.01:
        r = 12 + 40 * bub
        ctx.arc(-35, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill_preserve()
        ctx.set_source_rgb(0.25, 0.45, 0.80); ctx.set_line_width(5); ctx.stroke()
        ctx.arc(-35 - r * 0.35, -r * 0.35, r * 0.18, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()


def pop_card(ctx, t, tl, a, t0, label_top=None):
    """Joint pulled apart; at t0 the bubble snaps into existence with a POP."""
    if a < 0.03:
        return
    _card(ctx, a)
    gap = 70 * ease(prog(t, t0 - 1.2, t0))
    bub = ease_out_back(prog(t, t0, t0 + 0.25))
    ctx.save(); ctx.translate(0, -20)
    joint(ctx, gap, bub, t, 1.0)
    if gap > 5:
        for side in (-1, 1):
            ctx.move_to(side * 250, -210); ctx.line_to(side * 360, -210)
            ctx.set_source_rgb(*RED); ctx.set_line_width(10); ctx.stroke()
            ctx.move_to(side * 380, -210); ctx.line_to(side * 350, -230); ctx.line_to(side * 350, -190); ctx.close_path(); ctx.fill()
    ctx.restore()
    if t >= t0:
        B.burst(ctx, -35, -20, t, t0, YELLOW, R=170, n=18, dur=0.8)
        D.label(ctx, "POP!", 170, -270, size=58, fg=WHITE, bg=RED, alpha=1 - ease(prog(t, t0 + 1.5, t0 + 2.0)))
    if label_top:
        D.label(ctx, label_top, 0, 280, size=38, fg=INK, bg=YELLOW)
    ctx.restore()


def fluid_card(ctx, t, tl, a):
    if a < 0.03:
        return
    s = tl.s
    _card(ctx, a)
    ctx.save(); ctx.translate(0, -20); joint(ctx, 0, 0, t, 1.0); ctx.restore()
    tf = _wt(("build", "fluid"), s("build") + 2.6); tg = _wt(("build", "gas"), s("build") + 3.6)
    D.label(ctx, "JOINT FLUID", -180, -250, size=38, fg=WHITE, bg=(0.35, 0.55, 0.85), alpha=ease(prog(t, tf - 0.2, tf + 0.2)))
    D.label(ctx, "DISSOLVED GAS", 180, 250, size=38, fg=INK, bg=WHITE, alpha=ease(prog(t, tg - 0.2, tg + 0.2)))
    ctx.restore()


def timer_card(ctx, t, tl, a):
    """~20 minutes for the gas to dissolve back before the knuckle can crack again."""
    if a < 0.03:
        return
    s = tl.s
    _card(ctx, a)
    tw = _wt(("why", "twenty"), s("why") + 3.8)
    k = ease(prog(t, tw - 0.3, tw + 2.0))
    ctx.save(); ctx.translate(-150, -10)
    ctx.arc(0, 0, 170, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=8)
    ctx.move_to(0, 0); ctx.arc(0, 0, 150, -math.pi / 2, -math.pi / 2 + 2 * math.pi * k * 0.333); ctx.close_path()
    ctx.set_source_rgba(*TEAL, 0.6); ctx.fill()
    ctx.move_to(0, 0); ctx.line_to(140 * math.sin(2 * math.pi * k * 0.333), -140 * math.cos(2 * math.pi * k * 0.333))
    ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()
    D.text(ctx, "~20 min", -150, 250, 60, INK)
    r = 12 + 40 * (1 - k)
    ctx.arc(230, -10, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgb(0.25, 0.45, 0.80); ctx.set_line_width(5); ctx.stroke()
    D.text(ctx, "bubble fades", 230, 250, 36, (0.30, 0.33, 0.48))
    D.label(ctx, "MRI SAW IT FORM", 0, -300, size=38, fg=WHITE, bg=TEAL)
    ctx.restore()


def screen(ctx, t, tl):
    s = tl.s
    tb = _wt(("fact", "bubble"), s("fact") + 0.8)
    pop_card(ctx, t, tl, ease_out_back(prog(t, 0.0, 0.35)) * (1 - ease(prog(t, s("test") - 0.1, s("test") + 0.2))), tb, label_top="INSIDE A KNUCKLE JOINT")
    if s("test") <= t < s("build"):
        a = ease_out_back(prog(t, s("test"), s("test") + 0.35))
        tn = _wt(("test", "nothing"), s("test") + 3.6)
        _card(ctx, a)
        ctx.save(); ctx.translate(0, -20); joint(ctx, 70, 0.5, t, 1.0); ctx.restore()
        D.label(ctx, "TRY AGAIN: NO POP", 0, 270, size=42, fg=WHITE, bg=RED, alpha=ease(prog(t, tn - 0.2, tn + 0.2)))
        ctx.restore()
    fluid_card(ctx, t, tl, ease_out_back(prog(t, s("build"), s("build") + 0.35)) * (1 - ease(prog(t, s("slam") - 0.1, s("slam") + 0.2))))
    tsb = _wt(("slam", "bubble"), s("slam") + 3.0)
    pop_card(ctx, t, tl, ease_out_back(prog(t, s("slam"), s("slam") + 0.35)) * (1 - ease(prog(t, s("why") - 0.1, s("why") + 0.2))), tsb,
             label_top="PRESSURE DROPS: GAS FORMS A BUBBLE")
    timer_card(ctx, t, tl, ease_out_back(prog(t, s("why"), s("why") + 0.35)) * (1 - ease(prog(t, s("loop") - 0.1, s("loop") + 0.2))))
    if t >= s("loop"):
        a = ease_out_back(prog(t, s("loop"), s("loop") + 0.35))
        _card(ctx, a)
        ctx.save(); ctx.translate(0, -20); joint(ctx, 0, 0.6, t, 1.0); ctx.restore()
        ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
