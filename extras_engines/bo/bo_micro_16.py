"""BO-M16 (6-7 s micro, January 2027): how many times your heart beats in a day.

Fact: a resting adult heart beats about 60-100 times a minute; at ~70 per minute that is
70 x 1,440 minutes = ~100,800 beats a day, roughly 100,000.
Source: American Heart Association, normal resting heart rate 60-100 bpm.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M16", hook="HOW MANY TIMES\nDOES YOUR *HEART*\nBEAT A DAY?", hook_out=1.8, hook_y=260, bpm=120, peak="a",
            cap_y=1330, nudge="", lead_in=0.25, tail=0.35)
SCRIPT = [
    ("noodle", "How many times does my heart beat a day?", {"id": "q"}),
    ("pip", "About 100,000 times.", {"id": "a"}),
    ("pip", "Seventy a minute, all day long.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "ding_hi", -0.12), ("why", "ding", -0.05)]
SHAKES = [("a", 0.45, 8)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "100,000"), K.seg(tl, "a")[0] + 0.5), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (1.0, 0.88, 0.88), (1.0, 0.76, 0.78), 0, H)


def beat(t, bpm=70):
    ph = (t * bpm / 60.0) % 1.0
    return math.exp(-((ph - 0.05) / 0.05) ** 2) + 0.55 * math.exp(-((ph - 0.25) / 0.05) ** 2)


def back(ctx, t, tl):
    # scrolling ECG trace across the scene
    ctx.new_path()
    for i in range(0, W + 10, 6):
        tt = t - (W - i) / 500.0
        ph = (tt * 70 / 60.0) % 1.0
        y = 0
        if 0.02 < ph < 0.10:
            y = -170 * math.sin((ph - 0.02) / 0.08 * math.pi) if ph < 0.06 else 90 * math.sin((ph - 0.06) / 0.04 * math.pi)
        elif 0.22 < ph < 0.32:
            y = -45 * math.sin((ph - 0.22) / 0.10 * math.pi)
        ctx.line_to(i, 980 + y)
    ctx.set_source_rgba(0.85, 0.15, 0.25, 0.35); ctx.set_line_width(7); ctx.set_line_join(1); ctx.stroke()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    p = beat(t)
    s = 1.0 + 0.12 * p
    K.glow(ctx, 540, 640, 330, col=(1.0, 0.45, 0.50), a=0.35 * p * end)
    B.emoji(ctx, "❤️", 540, 640, int(260 * s), alpha=end)
    tn = WT.get(("a", "100,000"), a0 + 0.5)
    k = ease_out_back(prog(t, tn - 0.2, tn + 0.2)) * end
    if k > 0.03:
        v = K.count_up(t, tn - 0.2, tn + 0.7, 0, 100000)
        K.big_number(ctx, K.fmt(v), 540, 1090, 150, k, fg=WHITE, sub="BEATS EVERY DAY")
    kk = ease_out_back(prog(t, w0 + 0.1, w0 + 0.45)) * end
    if kk > 0.03:
        ctx.save(); ctx.translate(540, 420); ctx.scale(kk, kk); ctx.rotate(0.03)
        D.label(ctx, "70 A MINUTE × 1,440 MINUTES", 0, 0, 46, INK, WHITE)
        ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
