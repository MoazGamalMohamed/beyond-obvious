"""BO-M21 (6-7 s micro, February 2027): cats can't taste sugar.

Fact: sweet taste needs the T1R2 + T1R3 receptor pair. In cats (and other felids) the Tas1r2 gene
carries a deletion that makes it a non-working pseudogene, so cats have no working sweet receptor
and show no preference for sugar.
Source: Li X. et al., "Pseudogenization of a sweet-receptor gene accounts for cats' indifference
toward sugar", PLoS Genetics 1(1): e3 (2005).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M21", hook="CAN CATS TASTE\n*SUGAR*?", hook_out=1.6, hook_y=250, bpm=110, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "Does my cat love sweet treats?", {"id": "q"}),
    ("pip", "Cats can't taste sugar at all.", {"id": "a"}),
    ("pip", "Their sweet taste gene is broken.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", -0.1), ("why", "ding", -0.05)]
SHAKES = [("a", 0.5, 7)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "sugar"), K.seg(tl, "a")[0] + 0.5), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("happy", "present"), a_pose=("shocked", "up"), w_pose=("worried", "chin"))


def background(ctx, t, tl):
    D.vgrad(ctx, (1.0, 0.93, 0.80), (1.0, 0.84, 0.70), 0, H)


def back(ctx, t, tl):
    for i in range(14):
        x = 80 + (i * 197) % 920; y = 300 + (i * 311) % 900
        B.emoji(ctx, "🐾", x, y, 46, rot=0.4 * math.sin(i), alpha=0.18)


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    kw = ease(prog(t, w0 - 0.1, w0 + 0.3))
    cx = lerp(370, 540, kw); cs = lerp(300, 240, kw)
    B.emoji(ctx, "🐱", cx, 650 + 8 * math.sin(t * 2.4), int(cs), alpha=end)
    kc = (1 - kw) * end
    if kc > 0.02:
        B.emoji(ctx, "🍰", 760, 700, 220, alpha=kc)
        ts = WT.get(("a", "sugar"), a0 + 0.5)
        kx = ease_out_back(prog(t, ts - 0.2, ts + 0.15)) * kc
        if kx > 0.03:                                        # big red cross over the cake
            ctx.save(); ctx.translate(760, 700); ctx.scale(kx, kx)
            for sgn in (1, -1):
                ctx.move_to(-120, -120 * sgn); ctx.line_to(120, 120 * sgn)
            ctx.set_source_rgba(*INK, 1); ctx.set_line_width(46); ctx.set_line_cap(1); ctx.stroke()
            for sgn in (1, -1):
                ctx.move_to(-120, -120 * sgn); ctx.line_to(120, 120 * sgn)
            ctx.set_source_rgba(0.92, 0.15, 0.20, 1); ctx.set_line_width(30); ctx.stroke()
            ctx.restore()
            K.big_number(ctx, "NO SWEET TASTE", 540, 1040, 104, kx, fg=WHITE)
    if kw > 0.02:                                            # a DNA strand with a break in it
        kd = kw * end
        for side in (-1, 1):
            ctx.new_path()
            for i in range(0, 261, 6):
                y = 940 + side * 0 + 55 * math.sin(i / 260.0 * 4 * math.pi + t * 3) * side
                x = 260 + i if side == -1 else 560 + i
                ctx.line_to(x, y)
            ctx.set_source_rgba(0.20, 0.45, 0.95, kd); ctx.set_line_width(12); ctx.stroke()
            ctx.new_path()
            for i in range(0, 261, 6):
                y = 940 - 55 * math.sin(i / 260.0 * 4 * math.pi + t * 3) * side
                x = 260 + i if side == -1 else 560 + i
                ctx.line_to(x, y)
            ctx.set_source_rgba(0.95, 0.35, 0.45, kd); ctx.set_line_width(12); ctx.stroke()
        gap = ease_out(prog(t, w0 + 0.2, w0 + 0.6))         # the strand snaps apart
        ctx.move_to(520 + 20 * gap, 880); ctx.line_to(545, 925); ctx.line_to(515, 960); ctx.line_to(540 - 20 * gap, 1000)
        ctx.set_source_rgba(*INK, kd); ctx.set_line_width(10); ctx.stroke()
        kk = ease_out_back(prog(t, w0 + 0.4, w0 + 0.75)) * end
        if kk > 0.03:
            ctx.save(); ctx.translate(540, 1130); ctx.scale(kk, kk); ctx.rotate(-0.03)
            D.label(ctx, "SWEET GENE: BROKEN", 0, 0, 54, INK, YELLOW)
            ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
