"""BO-M24 (6-7 s micro, February 2027): the Pacific is wider than five Moons.

Fact: at its widest (from Indonesia to near Colombia) the Pacific Ocean spans about 19,800 km.
The Moon is 3,474 km across, so more than five Moons (5.7) fit side by side across it. The Pacific
covers about 165 million km^2, close to a third of Earth's surface (510 million km^2).
Source: NOAA / Encyclopaedia Britannica, "Pacific Ocean" (greatest width ~19,800 km; area ~165 million km^2);
NASA Moon fact sheet (mean diameter 3,474.8 km).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M24", hook="THE PACIFIC IS\n*5 MOONS* WIDE", hook_out=1.6, hook_y=250, bpm=104, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "How wide is the Pacific Ocean?", {"id": "q"}),
    ("pip", "More than five Moons side by side.", {"id": "a"}),
    ("pip", "It covers a third of the whole planet.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", 0.3), ("why", "whoosh", -0.25)]
SHAKES = [("a", 0.6, 6)]
WT = {}
SEA = (0.10, 0.45, 0.85)


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "five"), K.seg(tl, "a")[0] + 0.4), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "up"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.85, 0.94, 1.00), (0.70, 0.85, 0.97), 0, H)


def back(ctx, t, tl):
    pass


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    kw = ease(prog(t, w0 - 0.1, w0 + 0.3))
    ko = (1 - kw) * end
    if ko > 0.02:                                            # the ocean as a band, coast to coast
        x0, x1, yc = 110, 970, 720
        D.rrect(ctx, x0, yc - 150, x1 - x0, 300, 40)
        ctx.set_source_rgba(*SEA, ko); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, ko); ctx.set_line_width(8); ctx.stroke()
        for i in range(4):                                   # little waves
            yy = yc - 90 + i * 60
            ctx.move_to(x0 + 30, yy)
            for x in range(x0 + 30, x1 - 30, 20):
                ctx.line_to(x, yy + 8 * math.sin(x / 30.0 + t * 3 + i))
            ctx.set_source_rgba(1, 1, 1, 0.25 * ko); ctx.set_line_width(5); ctx.stroke()
        D.text(ctx, "ASIA", x0 + 10, yc - 200, 44, INK, WHITE, sw=7, align="left", alpha=ko)
        D.text(ctx, "AMERICA", x1 - 10, yc - 200, 44, INK, WHITE, sw=7, align="right", alpha=ko)
        tf = WT.get(("a", "five"), a0 + 0.4)
        d = 860 * 3474.8 / 19800.0                            # Moons to scale with the band
        for i in range(6):
            frac = 1.0 if i < 5 else 0.7
            ki = ease_out_back(prog(t, tf - 0.1 + i * 0.13, tf + 0.15 + i * 0.13)) * ko
            if ki > 0.03:
                B.emoji(ctx, "🌕", x0 + d * (i + 0.5), yc, int(d * 0.98), k=ki, alpha=frac)
        k = ease_out_back(prog(t, tf + 0.5, tf + 0.85)) * ko
        if k > 0.03:
            K.big_number(ctx, "19,800 KM", 540, 1060, 120, k, fg=WHITE, sub="5.7 MOONS ACROSS")
    if kw > 0.02:
        B.emoji(ctx, "🌏", 540, 700, 420, alpha=kw * end)
        kk = ease_out_back(prog(t, w0 + 0.3, w0 + 0.65)) * end
        if kk > 0.03:
            K.big_number(ctx, "1/3", 540, 1040, 130, kk, fg=WHITE, sub="OF EARTH'S SURFACE")


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
