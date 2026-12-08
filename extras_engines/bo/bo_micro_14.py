"""BO-M14 (6-7 s micro, January 2027): how cold deep space is.

Fact: far from any star, space is filled only by the cosmic microwave background, at 2.725 K
= about -270 C, under 3 degrees above absolute zero (0 K = -273.15 C), the coldest possible.
Source: D. J. Fixsen, "The Temperature of the Cosmic Microwave Background", ApJ 707, 916 (2009):
T = 2.72548 +/- 0.00057 K.
"""
import math, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M14", hook="HOW COLD IS\n*DEEP SPACE*?", hook_out=1.6, hook_y=250, bpm=100, peak="a",
            cap_y=1330, nudge="", lead_in=0.25, tail=0.35)
SCRIPT = [
    ("noodle", "How cold is deep space?", {"id": "q"}),
    ("pip", "About minus 270 degrees.", {"id": "a"}),
    ("pip", "Just three degrees above the coldest possible.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "whoosh", -0.15), ("why", "ding", -0.1)]
SHAKES = [("a", 0.45, 8)]
WT = {}
_RNG = random.Random(14)
STARS = [(_RNG.uniform(0, W), _RNG.uniform(0, 1400), _RNG.uniform(1.5, 4.5), _RNG.uniform(0, 6.3)) for _ in range(140)]


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "270"), K.seg(tl, "a")[0] + 0.6), K.seg(tl, "why")[0] + 0.4]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("shocked", "chin"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.05, 0.06, 0.18), (0.16, 0.12, 0.34), 0, H)


def back(ctx, t, tl):
    for x, y, r, ph in STARS:
        a = 0.55 + 0.45 * math.sin(t * 2.2 + ph)
        ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    K.glow(ctx, 860, 300, 260, col=(0.55, 0.45, 1.0), a=0.25)


def scale_bar(ctx, t, k_mark, alpha):
    """Vertical temperature scale from 0 C (top) to absolute zero (bottom)."""
    x, top, bot = 930, 540, 1180
    def y_of(c):
        return lerp(bot, top, (c + 273.15) / 273.15)
    D.rrect(ctx, x - 30, top - 20, 60, bot - top + 40, 30)
    ctx.set_source_rgba(1, 1, 1, 0.92 * alpha); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(6); ctx.stroke()
    yk = lerp(y_of(0), y_of(-270.4), k_mark)                       # the marker slides down
    D.rrect(ctx, x - 18, top, 36, yk - top, 18); ctx.set_source_rgba(0.45, 0.80, 1.0, 0.6 * alpha); ctx.fill()
    for c, lab in ((0, "ICE 0 °C"), (-273.15, "ABSOLUTE ZERO")):
        yy = y_of(c)
        ctx.move_to(x - 44, yy); ctx.line_to(x + 44, yy)
        ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(6); ctx.stroke()
        D.text(ctx, lab, x - 60, yy, 38, WHITE, INK, sw=7, align="right", alpha=alpha)
    ctx.arc(x, yk, 32, 0, 2 * math.pi); ctx.set_source_rgba(0.45, 0.80, 1.0, alpha); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(6); ctx.stroke()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    B.emoji(ctx, "🛰️", 330 + 30 * math.sin(t * 0.9), 600 + 18 * math.sin(t * 1.3), 200, rot=0.15 * math.sin(t * 0.7), alpha=end)
    t270 = WT.get(("a", "270"), a0 + 0.6)
    km = ease(prog(t, a0, t270 + 0.3))
    scale_bar(ctx, t, km, end)
    k = ease_out_back(prog(t, t270 - 0.2, t270 + 0.2)) * end
    if k > 0.03:
        v = K.count_up(t, t270 - 0.2, t270 + 0.4, 0, 270)
        K.big_number(ctx, f"-{int(round(v))} °C", 420, 840, 150, k, fg=(0.55, 0.85, 1.0), sub="DEEP SPACE")
    kk = ease_out_back(prog(t, w0 + 0.35, w0 + 0.7)) * end
    if kk > 0.03:
        ctx.save(); ctx.translate(540, 420); ctx.scale(kk, kk); ctx.rotate(0.03)
        D.label(ctx, "ONLY 3° ABOVE ABSOLUTE ZERO", 0, 0, 46, INK, WHITE)
        ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
