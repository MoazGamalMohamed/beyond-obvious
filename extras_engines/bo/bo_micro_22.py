"""BO-M22 (6-7 s micro, February 2027): bamboo grows almost a metre a day.

Fact: certain bamboo species are the fastest-growing plants, growing up to 91 cm (35 in) in a single
day, about 3.8 cm every hour.
Source: Guinness World Records, "Fastest growing plant" (certain species of bamboo, up to 91 cm per day).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M22", hook="THIS PLANT GROWS\n*1 METRE* A DAY", hook_out=1.6, hook_y=250, bpm=112, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "What's the fastest growing plant?", {"id": "q"}),
    ("pip", "Bamboo! Almost a metre in one day.", {"id": "a"}),
    ("pip", "That's four centimetres every hour.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "riser", 0.0), ("why", "ding_hi", -0.05)]
SHAKES = [("a", 0.6, 7)]
WT = {}
GREEN = (0.30, 0.72, 0.30)


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "metre"), K.seg(tl, "a")[0] + 0.6), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "up"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.80, 0.95, 0.85), (0.62, 0.86, 0.66), 0, H)


def back(ctx, t, tl):
    for i in range(6):                                       # a faint bamboo grove behind
        x = 90 + i * 185
        ctx.rectangle(x, 0, 26, 1300); ctx.set_source_rgba(*GREEN, 0.12); ctx.fill()


def stalk(ctx, x, base, hgt, alpha):
    seg = 120
    n = int(hgt // seg) + 1
    for i in range(n):
        y1 = base - i * seg; y0 = max(base - hgt, y1 - seg + 8)
        if y0 >= y1:
            break
        D.rrect(ctx, x - 30, y0, 60, y1 - y0, 14)
        ctx.set_source_rgba(*GREEN, alpha); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(6); ctx.stroke()
    top = base - hgt                                         # leaves at the growing tip
    for s in (-1, 1):
        ctx.move_to(x, top + 30); ctx.curve_to(x + s * 60, top - 10, x + s * 110, top + 10, x + s * 140, top + 40)
        ctx.curve_to(x + s * 90, top + 40, x + s * 40, top + 50, x, top + 30)
        ctx.set_source_rgba(0.18, 0.60, 0.20, alpha); ctx.fill()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    g = ease_out(prog(t, a0, a1 + 0.2))
    base = 1230; full = 760                                   # 91 cm drawn as 760 px
    stalk(ctx, 600, base, 90 + full * g, end)
    # ruler on the left
    D.rrect(ctx, 250, base - full - 20, 90, full + 20, 12)
    ctx.set_source_rgba(1.0, 0.92, 0.55, end); ctx.fill_preserve(); ctx.set_source_rgba(*INK, end); ctx.set_line_width(6); ctx.stroke()
    for i in range(10):
        y = base - full * i / 9.1
        ctx.move_to(340, y); ctx.line_to(300 if i % 5 else 270, y)
        ctx.set_source_rgba(*INK, end); ctx.set_line_width(5); ctx.stroke()
    tm = WT.get(("a", "metre"), a0 + 0.6)
    k = ease_out_back(prog(t, tm - 0.2, tm + 0.2)) * end
    if k > 0.03:
        v = K.count_up(t, tm - 0.2, a1 + 0.2, 0, 91)
        K.big_number(ctx, f"{int(round(v))} CM", 820, 560, 110, k, fg=WHITE, sub="IN ONE DAY", rot=0.03)
    if t >= w0:
        kk = ease_out_back(prog(t, w0 + 0.1, w0 + 0.45)) * end
        B.emoji(ctx, "⏱️", 830, 830, 130, k=kk)
        if kk > 0.03:
            ctx.save(); ctx.translate(820, 980); ctx.scale(kk, kk); ctx.rotate(-0.03)
            D.label(ctx, "~4 CM AN HOUR", 0, 0, 50, INK, YELLOW)
            ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
