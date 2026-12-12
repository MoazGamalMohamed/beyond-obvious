"""BO-M20 (6-7 s micro, February 2027): why ice floats.

Fact: water expands by about 9% when it freezes (ice ~0.917 g/cm^3 vs liquid water ~1.000 g/cm^3),
because hydrogen bonds lock the molecules into an open hexagonal lattice. Same mass, more volume,
so ice is less dense and floats, with about 90% of it under the surface.
Source: CRC Handbook of Chemistry and Physics (density of ice Ih at 0 degC = 0.9167 g/cm^3).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M20", hook="WHY DOES ICE\n*FLOAT*?", hook_out=1.6, hook_y=250, bpm=104, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "Why does ice float on water?", {"id": "q"}),
    ("pip", "Water gets bigger when it freezes.", {"id": "a"}),
    ("pip", "Nine percent bigger, but no heavier.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "whoosh", -0.2), ("why", "ding_hi", -0.05)]
SHAKES = [("a", 0.5, 6)]
WT = {}
WATER = (0.30, 0.62, 0.98)


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "bigger"), K.seg(tl, "a")[0] + 0.5), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.86, 0.95, 1.00), (0.70, 0.86, 0.98), 0, H)


def back(ctx, t, tl):
    pass


def glass(ctx, t, alpha, ice_k):
    x0, y0, w, h = 330, 520, 420, 560
    wl = y0 + 150                                            # water line
    D.rrect(ctx, x0, wl, w, y0 + h - wl, 30); ctx.set_source_rgba(*WATER, 0.55 * alpha); ctx.fill()
    for i in range(3):                                       # bubbles
        ph = (t * 0.5 + i / 3.0) % 1.0
        ctx.arc(x0 + 90 + i * 120, y0 + h - 40 - ph * 300, 10, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.6 * alpha * (1 - ph)); ctx.fill()
    if ice_k > 0.02:                                         # ~90 % of the cube sits under the line
        s = 190; bob = 6 * math.sin(t * 2.2)
        B.emoji(ctx, "🧊", 540, wl + s * 0.52 + bob, s, k=ice_k, alpha=alpha)
        D.rrect(ctx, x0, wl, w, y0 + h - wl, 30); ctx.set_source_rgba(*WATER, 0.30 * alpha * ice_k); ctx.fill()
    D.rrect(ctx, x0, y0, w, h, 30)
    ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(9); ctx.stroke()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    kg = 1 - ease(prog(t, a0 - 0.1, a0 + 0.25)) + ease(prog(t, w0 + 0.6, w0 + 0.9))
    kg = min(1.0, kg)
    if kg > 0.02:
        glass(ctx, t, kg * end, 1.0)
    kc = ease(prog(t, a0 - 0.1, a0 + 0.25)) * (1 - ease(prog(t, w0 + 0.5, w0 + 0.8))) * end
    if kc > 0.02:                                            # a cube of water grows 9 % as it freezes
        tb = WT.get(("a", "bigger"), a0 + 0.5)
        g = ease_out(prog(t, tb - 0.1, tb + 0.6))
        side = 300 * (1 + 0.09 * g) ** (1 / 3.0) * (1 + 0.25 * g)   # exaggerated so the growth reads
        col = tuple(lerp(c0, c1, g) for c0, c1 in zip(WATER, (0.85, 0.96, 1.0)))
        D.rrect(ctx, 540 - side / 2, 700 - side / 2, side, side, 28)
        ctx.set_source_rgba(*col, kc); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, kc); ctx.set_line_width(9); ctx.stroke()
        D.text(ctx, "WATER" if g < 0.5 else "ICE", 540, 715, 70, WHITE, INK, sw=10, alpha=kc)
        k = ease_out_back(prog(t, tb - 0.1, tb + 0.3)) * kc
        if k > 0.03:
            K.big_number(ctx, "+" + str(int(round(9 * g))) + "%", 540, 1080, 140, k, fg=WHITE, sub="MORE SPACE")
    kk = ease_out_back(prog(t, w0 + 0.7, w0 + 1.05)) * end
    if kk > 0.03:
        ctx.save(); ctx.translate(540, 1170); ctx.scale(kk, kk); ctx.rotate(-0.03)
        D.label(ctx, "SAME WEIGHT, MORE SPACE = FLOATS", 0, 0, 44, INK, YELLOW)
        ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
