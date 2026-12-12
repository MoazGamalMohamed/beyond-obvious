"""BO-M18 (6-7 s micro, February 2027): the Moon is slowly drifting away.

Fact: lunar laser ranging (reflectors left by Apollo 11, 14, 15) shows the Moon receding from
Earth by about 3.8 cm per year, driven by tidal friction. Fingernails grow ~3.5 mm a month
(~4 cm a year), so the two rates are about the same.
Source: NASA, "Apollo 11 Laser Ranging Retroreflector" / Williams & Boggs, lunar laser ranging (3.8 cm/yr);
Yaemsiri et al., J. Eur. Acad. Dermatol. Venereol. 24, 420 (2010): fingernails ~3.5 mm/month.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M18", hook="THE MOON IS\n*LEAVING* US", hook_out=1.6, hook_y=250, bpm=100, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "Is the Moon drifting away from us?", {"id": "q"}),
    ("pip", "Yes, a little every year.", {"id": "a"}),
    ("pip", "About as fast as your fingernails grow.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "whoosh", -0.15), ("why", "ding", -0.05)]
SHAKES = [("a", 0.4, 6)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "year"), K.seg(tl, "a")[0] + 0.5), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "up"), a_pose=("shocked", "chin"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.03, 0.04, 0.14), (0.12, 0.10, 0.30), 0, H)


def back(ctx, t, tl):
    for i in range(80):
        x = (i * 137.5) % W; y = (i * 263.1) % 1300
        ctx.arc(x, y, 2 + (i % 3), 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.35 + 0.35 * math.sin(t * 2 + i)); ctx.fill()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    drift = ease(prog(t, a0, a1 + 0.3))
    mx = lerp(700, 860, drift)
    K.glow(ctx, 240, 700, 260, col=(0.4, 0.7, 1.0), a=0.35 * end)
    B.emoji(ctx, "🌍", 240, 700, 250, alpha=end)
    B.emoji(ctx, "🌕", mx, 680, 130, alpha=end)
    if t >= a0 - 0.1:                                        # the gap, measured
        ka = ease(prog(t, a0 - 0.1, a0 + 0.3)) * end
        ctx.set_dash([18, 14]); ctx.move_to(380, 820); ctx.line_to(mx, 820)
        ctx.set_source_rgba(1, 1, 1, 0.8 * ka); ctx.set_line_width(6); ctx.stroke(); ctx.set_dash([])
        K.arrow(ctx, mx - 60, 820, mx + 60, 820, col=YELLOW, lw=10, head=28, alpha=ka)
    tn = WT.get(("a", "year"), a1 - 0.3)
    k = ease_out_back(prog(t, tn - 0.25, tn + 0.15)) * end
    if k > 0.03:
        K.big_number(ctx, "+3.8 CM", 540, 1010, 140, k, fg=WHITE, sub="EVERY YEAR")
    if t >= w0:
        kk = ease_out_back(prog(t, w0 + 0.1, w0 + 0.45)) * end
        B.emoji(ctx, "💅", 820, 440, 130, k=kk)
        if kk > 0.03:
            ctx.save(); ctx.translate(470, 440); ctx.scale(kk, kk); ctx.rotate(0.03)
            D.label(ctx, "NAILS: ~4 CM A YEAR", 0, 0, 50, INK, YELLOW)
            ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
