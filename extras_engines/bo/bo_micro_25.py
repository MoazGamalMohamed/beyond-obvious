"""BO-M25 (6-7 s micro, February 2027): a falling raindrop is not tear-shaped.

Fact: small raindrops (under about 1 mm) are spheres. Larger drops are pushed flat underneath by the air
they fall through and look like the top half of a hamburger bun; drops above about 4.5 mm break apart.
No falling raindrop has the classic teardrop shape.
Source: USGS Water Science School, "The Shape of a Raindrop"; Villermaux E. & Bossa B., "Single-drop
fragmentation determines size distribution of raindrops", Nature Physics 5, 697 (2009).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M25", hook="WHAT SHAPE IS A\n*RAINDROP*?", hook_out=1.6, hook_y=250, bpm=104, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "What shape is a falling raindrop?", {"id": "q"}),
    ("pip", "Not a teardrop at all!", {"id": "a"}),
    ("pip", "It looks like a tiny hamburger bun.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", -0.1), ("why", "ding", -0.05)]
SHAKES = [("a", 0.5, 7)]
WT = {}
BLUE = (0.25, 0.62, 0.95)


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "teardrop"), K.seg(tl, "a")[0] + 0.4), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.84, 0.92, 1.0), (0.70, 0.83, 0.98), 0, H)


def back(ctx, t, tl):
    for i in range(18):                                     # light rain streaks
        x = (80 + i * 173) % 1000 + 40; y = (300 + i * 257 + t * 900) % 1000 + 250
        ctx.move_to(x, y); ctx.line_to(x - 10, y + 50)
        ctx.set_source_rgba(*BLUE, 0.25); ctx.set_line_width(6); ctx.set_line_cap(1); ctx.stroke()


def bun_drop(ctx, x, y, r, k=1.0, alpha=1.0):
    """the real shape: round top, flattened (slightly dented) bottom"""
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.new_path()
    ctx.move_to(-r, 0)
    ctx.curve_to(-r, -r * 1.05, r, -r * 1.05, r, 0)                 # dome
    ctx.curve_to(r * 0.95, r * 0.32, r * 0.5, r * 0.30, 0, r * 0.18)  # flat, slightly dented base
    ctx.curve_to(-r * 0.5, r * 0.30, -r * 0.95, r * 0.32, -r, 0)
    ctx.close_path()
    ctx.set_source_rgba(*BLUE, alpha); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(9); ctx.stroke()
    ctx.move_to(-r * 0.45, -r * 0.55); ctx.curve_to(-r * 0.3, -r * 0.75, -r * 0.05, -r * 0.8, r * 0.1, -r * 0.78)
    ctx.set_source_rgba(1, 1, 1, 0.8 * alpha); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    kw = ease(prog(t, w0 - 0.15, w0 + 0.3))
    kt = (1 - kw) * end
    if kt > 0.02:                                            # the teardrop we all draw, then a red cross
        B.emoji(ctx, "💧", 540, 690 + 10 * math.sin(t * 3), 300, alpha=kt)
        ts = WT.get(("a", "teardrop"), a0 + 0.4)
        kx = ease_out_back(prog(t, ts - 0.15, ts + 0.2)) * kt
        if kx > 0.03:
            ctx.save(); ctx.translate(540, 700); ctx.scale(kx, kx)
            for col, lw in ((INK, 46), ((0.92, 0.15, 0.20), 30)):
                for sgn in (1, -1):
                    ctx.move_to(-130, -130 * sgn); ctx.line_to(130, 130 * sgn)
                ctx.set_source_rgba(*col, 1); ctx.set_line_width(lw); ctx.set_line_cap(1); ctx.stroke()
            ctx.restore()
            K.big_number(ctx, "NOT A TEARDROP", 540, 1040, 100, kx, fg=WHITE)
    if kw > 0.02:                                            # the real drop, with the air pushing up under it
        kd = kw * end
        kb = ease_out_back(prog(t, w0 - 0.1, w0 + 0.35))
        bun_drop(ctx, 400, 720 + 6 * math.sin(t * 3), 150, kb, kd)
        for i, dx in enumerate((-90, 0, 90)):                 # air rushing up
            yy = 960 - ((t * 420 + i * 60) % 120)
            K.arrow(ctx, 400 + dx, yy + 60, 400 + dx, yy - 20, col=(0.55, 0.65, 0.80), lw=8, head=20, alpha=0.8 * kd)
        kh = ease_out_back(prog(t, w0 + 0.45, w0 + 0.8)) * end
        if kh > 0.03:
            B.emoji(ctx, "🍔", 790, 720, int(210 * kh), alpha=end)
            D.text(ctx, "=", 610, 720, int(110 * kh), INK)
        kl = ease_out_back(prog(t, w0 + 0.6, w0 + 0.95)) * end
        if kl > 0.03:
            ctx.save(); ctx.translate(540, 1080); ctx.scale(kl, kl); ctx.rotate(-0.03)
            D.label(ctx, "AIR PUSHES IT FLAT", 0, 0, 60, INK, YELLOW)
            ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
