"""BO-M36 (6-7 s micro, March 2027): sunsets on Mars are blue.

Fact: Mars' daytime sky is butterscotch, but around the setting Sun it turns blue. The fine dust in Mars'
atmosphere lets blue light pass through, scattered forward close to the Sun's direction, more efficiently than
longer (redder) wavelengths. NASA's Curiosity rover photographed it in Gale Crater in 2015.
Source: NASA/JPL, "Sunset in Mars' Gale Crater" (PIA19400, 2015); NASA Science, "Mars sunsets are blue".
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED
import cairo

META = dict(id="BO-M36", hook="WHAT COLOUR IS A\n*SUNSET ON MARS*?", hook_out=1.6, hook_y=250, bpm=92, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "What colour is a sunset on Mars?", {"id": "q"}),
    ("pip", "Blue!", {"id": "a"}),
    ("pip", "Its fine dust lets blue light through best.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", -0.1), ("why", "ding", -0.05)]
SHAKES = [("a", 0.15, 6)]
WT = {}
EARTH = ((0.98, 0.55, 0.25), (0.62, 0.22, 0.38))
MARS = ((0.86, 0.70, 0.50), (0.40, 0.48, 0.70))


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [K.seg(tl, "a")[0] + 0.1, K.seg(tl, "why")[0] + 0.4]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("happy", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def mix(a, b, k):
    return tuple(lerp(x, y, k) for x, y in zip(a, b))


def _k(tl, t):
    return ease(prog(t, K.seg(tl, "a")[0] - 0.15, K.seg(tl, "a")[0] + 0.45))


def background(ctx, t, tl):
    k = _k(tl, t)
    top = mix((0.30, 0.36, 0.62), MARS[0], k); bot = mix(EARTH[0], (0.80, 0.62, 0.45), k)
    D.vgrad(ctx, top, bot, 0, H)


def back(ctx, t, tl):
    k = _k(tl, t)
    sx, sy = 540, 770
    halo = mix((1.0, 0.70, 0.30), (0.45, 0.68, 1.0), k)    # the glow around the setting Sun
    g = cairo.RadialGradient(sx, sy, 20, sx, sy, 520)
    g.add_color_stop_rgba(0, *halo, 0.95); g.add_color_stop_rgba(0.45, *halo, 0.55); g.add_color_stop_rgba(1, *halo, 0)
    ctx.arc(sx, sy, 520, 0, 6.2832); ctx.set_source(g); ctx.fill()
    r = lerp(95, 62, k)                                       # the Sun looks smaller from Mars
    ctx.arc(sx, sy, r, 0, 6.2832); ctx.set_source_rgba(*mix((1, 0.9, 0.6), (0.95, 0.97, 1.0), k), 1); ctx.fill()
    ground = mix((0.18, 0.12, 0.18), (0.42, 0.20, 0.12), k)
    ctx.move_to(0, 880)
    for i in range(11):
        ctx.line_to(i * 108, 870 + 30 * math.sin(i * 1.7) + (k * 40 if i in (2, 3, 8) else 0) * -1)
    ctx.line_to(W, 1300); ctx.line_to(0, 1300); ctx.close_path(); ctx.set_source_rgba(*ground, 1); ctx.fill()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    k = _k(tl, t)
    ke = 1 - k
    if ke > 0.03:
        D.label(ctx, "EARTH", 540, 470, 58, INK, WHITE, alpha=ke * end)
    if k > 0.03:
        D.label(ctx, "MARS", 540, 470, 58, INK, WHITE, alpha=k * end)
        kb = ease_out_back(prog(t, a0, a0 + 0.35)) * end
        K.big_number(ctx, "BLUE!", 540, 650, 170, kb, fg=(0.55, 0.80, 1.0))
    kw = ease_out_back(prog(t, w0 + 0.3, w0 + 0.65)) * end
    if kw > 0.03:
        for i in range(18):                                   # fine dust drifting in the air
            x = (80 + i * 157 + t * 40) % 1000 + 40; y = 560 + (i * 97) % 320 + 12 * math.sin(t * 2 + i)
            ctx.arc(x, y, 9, 0, 6.2832); ctx.set_source_rgba(0.62, 0.36, 0.22, 0.8 * kw); ctx.fill()
        K.big_number(ctx, "FINE DUST", 540, 1090, 100, kw, fg=WHITE)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
