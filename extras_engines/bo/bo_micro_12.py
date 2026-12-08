"""BO-M12 (6-7 s micro, January 2027): why we salt icy roads.

Fact: salt dissolves into the thin film of water on ice and lowers its freezing point. Salt water
(sodium chloride brine) can stay liquid down to about -21 C (the NaCl-water eutectic, -21.1 C),
so the ice melts even when the air is below 0 C.
Source: CRC Handbook of Chemistry and Physics (NaCl-H2O eutectic -21.1 C, 23.3 wt% NaCl).
"""
import math, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M12", hook="WHY DO WE SALT\n*ICY* ROADS?", hook_out=1.7, hook_y=250, bpm=108, peak="a",
            cap_y=1330, nudge="", lead_in=0.25, tail=0.35)
SCRIPT = [
    ("noodle", "Why do we salt icy roads?", {"id": "q"}),
    ("pip", "Salt water stays liquid to minus 21.", {"id": "a"}),
    ("pip", "So ice melts, even below zero.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "ding_hi", -0.12), ("why", "ding", -0.2)]
SHAKES = [("a", 0.5, 6)]
WT = {}
_RNG = random.Random(12)
GRAINS = [(_RNG.uniform(120, 960), _RNG.uniform(0, 1), _RNG.uniform(0.7, 1.3)) for _ in range(46)]


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "21"), K.seg(tl, "a")[0] + 1.0), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.70, 0.84, 0.97), (0.92, 0.96, 1.0), 0, H)


def back(ctx, t, tl):
    for i in range(26):                                           # light snowfall
        x = (i * 137.0 + 30 * math.sin(t * 0.8 + i)) % W
        y = (i * 211.0 + t * 90) % 1300
        ctx.arc(x, y, 5 + (i % 3) * 2, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()


def road(ctx, t, melt, alpha):
    """Asphalt slab with an ice sheet whose cover shrinks as `melt` goes 0 -> 1."""
    x0, y0, w, h = 70, 780, 800, 170
    D.rrect(ctx, x0, y0, w, h, 30); ctx.set_source_rgba(0.30, 0.32, 0.37, alpha); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(8); ctx.stroke()
    for i in range(4):                                            # lane dashes
        D.rrect(ctx, x0 + 50 + i * 190, y0 + h / 2 - 8, 100, 16, 8)
        ctx.set_source_rgba(1.0, 0.85, 0.2, alpha); ctx.fill()
    for i in range(6):                                            # ice tiles shrink into puddles
        cx = x0 + 72 + i * 131; cy = y0 + h / 2
        s = 1.0 - 0.75 * ease(prog(melt, i * 0.08, 0.55 + i * 0.08))
        D.rrect(ctx, cx - 64 * s, cy - 58 * s, 128 * s, 116 * s, 22 * s)
        ctx.set_source_rgba(0.82, 0.94, 1.0, 0.92 * alpha); ctx.fill_preserve()
        ctx.set_source_rgba(1, 1, 1, alpha); ctx.set_line_width(4); ctx.stroke()
        if melt > 0.15:                                           # liquid sheen around it
            ctx.save(); ctx.translate(cx, cy + 40); ctx.scale(1.0, 0.28)
            ctx.arc(0, 0, 80 * (1.1 - s * 0.4), 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgba(0.45, 0.70, 0.95, 0.55 * alpha * min(1, melt * 2)); ctx.fill()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    # salt shaker shakes over the road from the start; grains fall onto the ice
    sx = 540 + 220 * math.sin(t * 1.6)
    shake = 0.25 * math.sin(t * 18)
    melt = ease(prog(t, w0 - 0.2, w1))
    sa = end * (1 - ease(prog(t, w0, w0 + 0.3)))
    road(ctx, t, melt, end)
    for gx, ph, sc in GRAINS:
        tt = (t * 0.9 + ph) % 1.0
        x = sx + (gx - 540) * 0.25 * tt
        y = 560 + 250 * tt
        ctx.rectangle(x - 5 * sc, y - 5 * sc, 10 * sc, 10 * sc); ctx.set_source_rgba(1, 1, 1, 0.95 * sa); ctx.fill()
        ctx.rectangle(x - 5 * sc, y - 5 * sc, 10 * sc, 10 * sc); ctx.set_source_rgba(*INK, 0.35 * sa)
        ctx.set_line_width(2); ctx.stroke()
    B.emoji(ctx, "🧂", sx, 470 - 200 * (1 - sa), 170, rot=math.pi + shake, alpha=sa)
    # thermometer on the right dips down to -21 C
    t21 = WT.get(("a", "21"), a0 + 1.0)
    kt = ease_out_back(prog(t, a0 - 0.05, a0 + 0.3)) * end
    if kt > 0.03:
        frac = lerp(0.62, 0.06, ease(prog(t, a0 + 0.2, t21 + 0.2)))
        ctx.save(); ctx.translate(965, 900); ctx.scale(kt, kt); ctx.translate(-965, -900)
        K.thermo(ctx, 965, 900, 380, frac, col=(0.25, 0.55, 0.95))
        ctx.restore()
    k = ease_out_back(prog(t, t21 - 0.2, t21 + 0.2)) * end
    if k > 0.03:
        v = K.count_up(t, t21 - 0.2, t21 + 0.35, 0, 21)
        K.big_number(ctx, f"-{int(round(v))} °C", 470, 1080, 140, k, fg=(0.55, 0.85, 1.0),
                     sub="SALT WATER STAYS LIQUID")
    kk = ease_out_back(prog(t, w0 + 0.3, w0 + 0.65)) * end
    if kk > 0.03:
        ctx.save(); ctx.translate(540, 420); ctx.scale(kk, kk); ctx.rotate(0.03)
        D.label(ctx, "ICE MELTS BELOW 0 °C", 0, 0, 54, INK, WHITE)
        ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
