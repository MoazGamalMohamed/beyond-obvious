"""BO-M33 (6-7 s micro, March 2027): a lightning bolt is about five times hotter than the Sun's surface.

Fact: a lightning channel heats the air to about 27,000 degrees C (50,000 degrees F); the visible surface of the
Sun (photosphere) is about 5,500 degrees C, so lightning is roughly five times hotter.
Source: NOAA National Weather Service, "Lightning Safety: Understanding Lightning" (air heated to about
50,000 degrees F, five times hotter than the surface of the Sun); NASA, "Sun: Facts" (surface about 5,500 C).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M33", hook="HOW HOT IS A\n*LIGHTNING* BOLT?", hook_out=1.6, hook_y=250, bpm=116, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "How hot is a bolt of lightning?", {"id": "q"}),
    ("pip", "About twenty-seven thousand degrees!", {"id": "a"}),
    ("pip", "That's five times hotter than the Sun's surface.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", -0.1), ("why", "ding", -0.05)]
SHAKES = [("a", 0.25, 9)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "twenty-seven"), K.seg(tl, "a")[0] + 0.3), WT.get(("why", "five"), K.seg(tl, "why")[0] + 0.4)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.16, 0.18, 0.32), (0.34, 0.36, 0.52), 0, H)


def back(ctx, t, tl):
    for i, (x, y, r) in enumerate(((220, 380, 130), (520, 330, 170), (860, 400, 140))):
        ctx.arc(x + 10 * math.sin(t + i), y, r, 0, 6.2832); ctx.set_source_rgba(0.5, 0.52, 0.66, 0.55); ctx.fill()


def bolt(ctx, x, y, s, a):
    pts = [(0, -260), (-70, -20), (10, -20), (-50, 250), (110, -70), (20, -70), (80, -260)]
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgba(1, 0.92, 0.35, a); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()


def bar(ctx, x, yb, h, col, label, k):
    if k < 0.03: return
    hh = h * k
    D.rrect(ctx, x - 70, yb - hh, 140, hh, 26); ctx.set_source_rgba(*col, 1); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke()
    D.label(ctx, label, x, yb + 50, 44, INK, WHITE)


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    ta = WT.get(("a", "twenty-seven"), a0 + 0.3); tf = WT.get(("why", "five"), w0 + 0.4)
    kw = ease(prog(t, w0 - 0.15, w0 + 0.3))
    flash = max(0.0, 1 - (t - ta) / 0.25) if t >= ta else 0.0
    if flash > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 0.9, 0.5 * flash * end); ctx.fill()
    K.glow(ctx, lerp(540, 250, kw), 700, 300, (1, 0.95, 0.5), 0.5 * end)
    bolt(ctx, lerp(540, 250, kw), 700, lerp(1.25, 0.95, kw), end)
    kn = ease_out_back(prog(t, ta - 0.1, ta + 0.25)) * end * (1 - kw)
    if kn > 0.03:
        v = K.count_up(t, ta - 0.1, ta + 0.6, 0, 27000)
        K.big_number(ctx, f"{K.fmt(v)}°C", 540, 1080, 140, kn, fg=YELLOW)
    if kw > 0.02:                                             # lightning vs the Sun's surface, to scale
        kb = ease(prog(t, w0, w0 + 0.7)) * end
        bar(ctx, 590, 1120, 600, (1, 0.92, 0.35), "LIGHTNING", kb)
        bar(ctx, 890, 1120, 600 * 5500 / 27000, (1, 0.62, 0.2), "SUN", kb)
        if kb > 0.5:
            B.emoji(ctx, "☀️", 890, 1120 - 600 * 5500 / 27000 * kb - 80, 120, alpha=end)
        k5 = ease_out_back(prog(t, tf - 0.1, tf + 0.25)) * end
        K.big_number(ctx, "5× HOTTER", 250, 1040, 84, k5, fg=YELLOW)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
