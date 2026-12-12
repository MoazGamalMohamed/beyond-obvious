"""BO-M23 (6-7 s micro, February 2027): dolphins sleep with half their brain.

Fact: bottlenose dolphins show unihemispheric slow-wave sleep: one half of the brain sleeps while the
other stays awake (often with the opposite eye open), then they swap. The awake half keeps them
surfacing to breathe, because their breathing is voluntary, and watching for danger.
Source: Mukhametov L. M. et al., Brain Research 134, 581 (1977); Rattenborg N. C., Amlaner C. J. &
Lima S. L., Neurosci. Biobehav. Rev. 24, 817 (2000).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M23", hook="DOLPHINS SLEEP\n*HALF* AWAKE", hook_out=1.6, hook_y=250, bpm=96, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "How do dolphins sleep without drowning?", {"id": "q"}),
    ("pip", "Only half their brain sleeps at a time.", {"id": "a"}),
    ("pip", "The other half keeps them breathing.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "whoosh", -0.2), ("why", "ding", -0.05)]
SHAKES = [("a", 0.5, 6)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "half"), K.seg(tl, "a")[0] + 0.3), K.seg(tl, "why")[0] + 0.3]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.15, 0.45, 0.80), (0.05, 0.20, 0.45), 0, H)


def back(ctx, t, tl):
    for i in range(12):                                      # rising bubbles
        ph = (t * 0.25 + i / 12.0) % 1.0
        ctx.arc(80 + (i * 173) % 920, 1250 - ph * 1100, 6 + i % 4 * 3, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.25 * (1 - ph)); ctx.fill()


def brain(ctx, x, y, r, left_on, right_on, alpha):
    for side, on in ((-1, left_on), (1, right_on)):
        col = tuple(lerp(c0, c1, on) for c0, c1 in zip((0.35, 0.38, 0.55), (1.0, 0.62, 0.72)))
        ctx.save(); ctx.translate(x + side * r * 0.52, y); ctx.scale(0.5, 0.62)
        ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(*col, alpha); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(7); ctx.stroke()
        if on < 0.5:
            D.text(ctx, "Zz", x + side * r * 0.52, y + 10, 64, WHITE, INK, sw=8, alpha=alpha)
        else:
            K.glow(ctx, x + side * r * 0.52, y, r * 0.7, col=(1.0, 0.9, 0.5), a=0.5 * alpha * on)


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    B.emoji(ctx, "🐬", 540 + 30 * math.sin(t * 1.1), 980 + 14 * math.sin(t * 2.2), 300,
            rot=0.08 * math.sin(t * 1.1), alpha=end)
    kb = ease_out_back(prog(t, a0 - 0.1, a0 + 0.3)) * end
    if kb > 0.03:
        ctx.save(); ctx.translate(540, 600); ctx.scale(kb, kb); ctx.translate(-540, -600)
        sw = ease(prog(t, w0 + 0.6, w0 + 1.0))               # halves swap later on
        brain(ctx, 540, 600, 230, sw, 1 - sw, 1.0)
        ctx.restore()
        th = WT.get(("a", "half"), a0 + 0.3)
        k = ease_out_back(prog(t, th - 0.15, th + 0.2)) * (1 - ease(prog(t, w0 - 0.05, w0 + 0.2))) * end
        if k > 0.03:
            ctx.save(); ctx.translate(540, 340); ctx.scale(k, k); ctx.rotate(-0.03)
            D.label(ctx, "HALF ASLEEP", 0, 0, 60, INK, YELLOW)
            ctx.restore()
    if t >= w0:
        kk = ease_out_back(prog(t, w0 + 0.1, w0 + 0.45)) * end
        if kk > 0.03:
            ctx.save(); ctx.translate(540, 340); ctx.scale(kk, kk); ctx.rotate(0.03)
            D.label(ctx, "HALF AWAKE TO BREATHE", 0, 0, 56, INK, YELLOW)
            ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
