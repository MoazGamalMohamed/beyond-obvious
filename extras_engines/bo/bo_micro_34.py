"""BO-M34 (6-7 s micro, March 2027): a sloth climbs down from its tree about once a week, just to poop.

Fact: sloths digest very slowly and come down to the ground roughly once a week to defecate, usually in the same
spot at the base of their tree, which is the most dangerous trip in their week.
Source: Smithsonian's National Zoo & Conservation Biology Institute, "Two-toed sloth" (descends about once a week
to defecate); Pauli J. N. et al., "A syndrome of mutualism reinforces the lifestyle of a sloth",
Proceedings of the Royal Society B 281, 20133006 (2014).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M34", hook="WHY DOES A SLOTH\nLEAVE ITS *TREE*?", hook_out=1.6, hook_y=250, bpm=96, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "Why does a sloth ever leave its tree?", {"id": "q"}),
    ("pip", "To poop! About once a week.", {"id": "a"}),
    ("pip", "It climbs all the way down, every time.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", -0.1), ("why", "ding", -0.05)]
SHAKES = [("a", 0.2, 6)]
WT = {}
DAYS = ["M", "T", "W", "T", "F", "S", "S"]


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "poop"), K.seg(tl, "a")[0] + 0.2), WT.get(("a", "week"), K.seg(tl, "a")[0] + 1.0)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("happy", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.80, 0.93, 0.82), (0.62, 0.82, 0.66), 0, H)


def back(ctx, t, tl):
    ctx.rectangle(170, 300, 70, 860); ctx.set_source_rgba(0.55, 0.38, 0.22, 1); ctx.fill()
    ctx.arc(205, 330, 170, 0, 6.2832); ctx.set_source_rgba(0.30, 0.62, 0.32, 0.9); ctx.fill()
    ctx.move_to(205, 470); ctx.line_to(620, 470); ctx.set_source_rgba(0.55, 0.38, 0.22, 1); ctx.set_line_width(26); ctx.stroke()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    tp = WT.get(("a", "poop"), a0 + 0.2); tw = WT.get(("a", "week"), a0 + 1.0)
    down = ease(prog(t, tp - 0.1, tp + 1.6))                 # the slow trip down the trunk
    sx = lerp(470, 270, ease(prog(t, tp - 0.1, tp + 0.4))); sy = lerp(560, 1080, down)
    B.emoji(ctx, "🦥", sx, sy, 230, rot=0.06 * math.sin(t * 1.5), alpha=end)
    kp = ease_out_back(prog(t, tp + 1.3, tp + 1.6)) * end
    if kp > 0.03:
        B.emoji(ctx, "💩", 420, 1150, 110, k=kp)
    kc = ease_out_back(prog(t, tw - 0.25, tw + 0.15)) * end
    if kc > 0.03:                                             # one week, one trip
        ctx.save(); ctx.translate(720, 720); ctx.scale(kc, kc)
        K.panel(ctx, 0, 0, 470, 250, r=30)
        for i, d in enumerate(DAYS):
            x = -186 + i * 62
            D.text(ctx, d, x, -50, 44, INK)
            ctx.arc(x, 30, 24, 0, 6.2832)
            ctx.set_source_rgba(*((1.0, 0.82, 0.3) if i == 6 else (0.92, 0.92, 0.92)), 1); ctx.fill()
        ctx.restore()
        B.emoji(ctx, "💩", 720 - 186 + 6 * 62, 750, 60, k=kc)
        K.big_number(ctx, "ONCE A WEEK", 720, 950, 90, kc, fg=WHITE)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
