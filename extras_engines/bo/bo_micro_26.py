"""BO-M26 (6-7 s micro, February 2027): butterflies taste with their feet.

Fact: butterflies carry taste receptors (chemoreceptors) on their legs, especially on the tarsi of the
forelegs. A female drums a leaf with her front feet to "taste" whether it is the right plant to lay eggs on.
Source: Ozaki K. et al., "A gustatory receptor involved in host plant recognition for oviposition of a
swallowtail butterfly", Nature Communications 2, 542 (2011); Smithsonian Institution, "Butterflies".
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M26", hook="HOW DO BUTTERFLIES\n*TASTE* FOOD?", hook_out=1.6, hook_y=250, bpm=112, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "How does a butterfly taste its food?", {"id": "q"}),
    ("pip", "With its feet!", {"id": "a"}),
    ("pip", "It stands on a leaf to taste it first.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", -0.1), ("why", "ding", -0.05)]
SHAKES = [("a", 0.4, 7)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "feet"), K.seg(tl, "a")[0] + 0.3), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("happy", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.88, 0.97, 0.84), (0.74, 0.91, 0.70), 0, H)


def back(ctx, t, tl):
    for i in range(10):
        x = 90 + (i * 211) % 900; y = 320 + (i * 293) % 880
        B.emoji(ctx, "🌸", x, y, 52, rot=0.3 * math.sin(i + t), alpha=0.22)


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    tf = WT.get(("a", "feet"), a0 + 0.3)
    # the leaf it lands on
    B.emoji(ctx, "🌿", 540, 900, 300, alpha=end)
    land = ease_out(prog(t, a0 - 0.6, tf - 0.05))
    bx = lerp(300, 540, land); by = lerp(520, 770, land) + (1 - land) * 40 * math.sin(t * 9)
    flap = 1.0 if land < 0.99 else 0.92 + 0.08 * math.sin(t * 6)
    ctx.save(); ctx.translate(bx, by); ctx.scale(flap, 1.0)
    B.emoji(ctx, "🦋", 0, 0, 260, alpha=end)
    ctx.restore()
    if t >= tf - 0.1:                                       # sparkles where the feet touch the leaf
        kf = ease_out_back(prog(t, tf - 0.1, tf + 0.25)) * end
        for i, dx in enumerate((-55, -15, 25, 60)):
            r = 14 + 6 * math.sin(t * 10 + i)
            K.glow(ctx, 540 + dx, 880, 46 * kf, col=(1, 0.95, 0.5), a=0.7 * kf)
            ctx.arc(540 + dx, 880, r * kf, 0, 6.2832); ctx.set_source_rgba(1, 0.85, 0.2, kf); ctx.fill()
        K.big_number(ctx, "TASTES WITH ITS FEET", 540, 1150, 86, kf, fg=WHITE)
    kw = ease_out_back(prog(t, w0 + 0.3, w0 + 0.65)) * end
    if kw > 0.03:                                           # pointer + label on the feet
        K.arrow(ctx, 800, 700, 610, 860, col=INK, lw=10, head=30, alpha=kw)
        ctx.save(); ctx.translate(820, 640); ctx.scale(kw, kw); ctx.rotate(0.03)
        D.label(ctx, "TASTE SENSORS", 0, 0, 52, INK, YELLOW)
        ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
