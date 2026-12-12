"""BO-M17 (6-7 s micro, February 2027): how heavy a cloud is.

Fact: a fair-weather cumulus about 1 km across holds roughly 0.5 g of liquid water per cubic metre:
1e9 m^3 x 0.5 g = 5e8 g = ~500 tonnes, about the weight of 100 elephants (~5 t each).
Source: USGS Water Science School, "How much does a cloud weigh?" (~1.1 million pounds);
UCAR/NCAR (Peggy LeMone): a typical cumulus weighs about as much as 100 elephants.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M17", hook="HOW HEAVY\nIS A *CLOUD*?", hook_out=1.6, hook_y=250, bpm=108, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "How heavy is a cloud?", {"id": "q"}),
    ("pip", "About 500 tonnes.", {"id": "a"}),
    ("pip", "As heavy as a hundred elephants.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "ding_hi", -0.12), ("why", "pop", -0.05)]
SHAKES = [("a", 0.45, 8)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "500"), K.seg(tl, "a")[0] + 0.3), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "up"), a_pose=("shocked", "chin"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.45, 0.70, 0.98), (0.85, 0.93, 1.00), 0, H)


def back(ctx, t, tl):
    for i, (x, y, s) in enumerate(((150, 420, 120), (930, 520, 100), (820, 1150, 90))):
        B.emoji(ctx, "☁️", x + 25 * math.sin(t * 0.6 + i), y, s, alpha=0.45)


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    kw = ease(prog(t, w0 - 0.1, w0 + 0.35))
    cy = lerp(660, 400, kw); cs = lerp(430, 230, kw)
    B.emoji(ctx, "☁️", 540, cy + 12 * math.sin(t * 1.8), int(cs), alpha=end)
    tn = WT.get(("a", "500"), a0 + 0.3)
    k = ease_out_back(prog(t, tn - 0.2, tn + 0.2)) * (1 - ease(prog(t, w0 - 0.05, w0 + 0.25))) * end
    if k > 0.03:
        v = K.count_up(t, tn - 0.2, tn + 0.6, 0, 500)
        K.big_number(ctx, K.fmt(v) + " TONNES", 540, 1060, 130, k, fg=WHITE, sub="ONE FLUFFY CLOUD")
    if t >= w0:
        for i in range(100):                                   # 100 elephants pop in row by row
            r, c = divmod(i, 10)
            ki = ease_out_back(prog(t, w0 + 0.05 + i * 0.011, w0 + 0.25 + i * 0.011)) * end
            B.emoji(ctx, "🐘", 225 + c * 70, 570 + r * 62, 64, k=ki)
        kk = ease_out_back(prog(t, w0 + 0.5, w0 + 0.85)) * end
        if kk > 0.03:
            ctx.save(); ctx.translate(540, 1215); ctx.scale(kk, kk); ctx.rotate(-0.03)
            D.label(ctx, "= 100 ELEPHANTS", 0, 0, 52, INK, YELLOW)
            ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
