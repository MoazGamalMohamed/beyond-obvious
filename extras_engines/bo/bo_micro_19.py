"""BO-M19 (6-7 s micro, February 2027): how long your blood vessels are.

Fact: laid end to end, an adult's arteries, veins and capillaries add up to roughly 100,000 km
(often quoted as ~60,000 miles), about 2.5 times Earth's equator (40,075 km). Most of it is capillaries.
Source: The Franklin Institute, "The Heart: Blood Vessels" (~60,000 miles of blood vessels in an adult).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M19", hook="HOW LONG ARE YOUR\n*BLOOD VESSELS*?", hook_out=1.6, hook_y=250, bpm=112, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "How long are all my blood vessels?", {"id": "q"}),
    ("pip", "About 100,000 kilometres.", {"id": "a"}),
    ("pip", "Enough to wrap the Earth more than twice.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "ding_hi", -0.12), ("why", "whoosh", -0.25)]
SHAKES = [("a", 0.45, 8)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "100,000"), K.seg(tl, "a")[0] + 0.4), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (1.0, 0.90, 0.90), (1.0, 0.80, 0.82), 0, H)


def back(ctx, t, tl):
    for i in range(7):                                       # branching vessels in the background
        y0 = 180 + i * 170
        ctx.move_to(-20, y0)
        for x in range(0, W + 40, 40):
            ctx.line_to(x, y0 + 40 * math.sin(x / 160.0 + i))
        ctx.set_source_rgba(0.85, 0.15, 0.25, 0.10); ctx.set_line_width(14); ctx.stroke()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    kw = ease(prog(t, w0 - 0.1, w0 + 0.3))
    if kw < 0.99:                                            # a heart pumping first
        p = math.exp(-((((t * 75 / 60.0) % 1.0) - 0.08) / 0.07) ** 2)
        B.emoji(ctx, "❤️", 540, 640, int(270 * (1 + 0.1 * p)), alpha=(1 - kw) * end)
    tn = WT.get(("a", "100,000"), a0 + 0.4)
    k = ease_out_back(prog(t, tn - 0.2, tn + 0.2)) * (1 - kw) * end
    if k > 0.03:
        v = K.count_up(t, tn - 0.2, tn + 0.7, 0, 100000)
        K.big_number(ctx, K.fmt(v) + " KM", 540, 1060, 130, k, fg=WHITE, sub="OF BLOOD VESSELS")
    if kw > 0.01:                                            # a red thread wraps the globe 2.5 times
        B.emoji(ctx, "🌍", 540, 700, 360, alpha=kw * end)
        wrap = ease_out(prog(t, w0 + 0.1, w0 + 1.4)) * 2.5
        ctx.new_path()
        n = int(wrap * 120)
        for j in range(n + 1):
            u = j / 120.0
            ang = u * 2 * math.pi
            x = 540 + 215 * math.cos(ang); y = 700 + 60 * math.sin(ang) + (u - 1.25) * 70
            ctx.line_to(x, y)
        ctx.set_source_rgba(0.90, 0.10, 0.20, 0.95 * kw * end); ctx.set_line_width(12); ctx.set_line_cap(1); ctx.stroke()
        kk = ease_out_back(prog(t, w0 + 0.6, w0 + 0.95)) * end
        if kk > 0.03:
            ctx.save(); ctx.translate(540, 1050); ctx.scale(kk, kk); ctx.rotate(-0.03)
            D.label(ctx, "2.5 TIMES AROUND EARTH", 0, 0, 54, INK, YELLOW)
            ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
