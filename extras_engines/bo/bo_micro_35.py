"""BO-M35 (6-7 s micro, March 2027): a gecko walks up glass with no glue, using millions of tiny hairs.

Fact: each gecko toe is covered in microscopic hairs (setae, around half a million per foot) that split into
billions of even tinier tips. They touch the surface so closely that weak attractions between molecules
(van der Waals forces) hold the gecko on, even upside down on glass. No glue and no suction.
Source: Autumn K. et al., "Adhesive force of a single gecko foot-hair", Nature 405, 681 (2000);
Autumn K. et al., "Evidence for van der Waals adhesion in gecko setae", PNAS 99, 12252 (2002).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M35", hook="HOW DOES A GECKO\nWALK UP *GLASS*?", hook_out=1.6, hook_y=250, bpm=108, peak="a",
            cap_y=1330, lead_in=0.25, **K.NUDGE)
SCRIPT = [
    ("noodle", "How can a gecko walk up glass?", {"id": "q"}),
    ("pip", "Millions of tiny hairs on its toes!", {"id": "a"}),
    ("pip", "No glue, just a tiny pull between molecules.", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "pop", -0.1), ("why", "ding", -0.05)]
SHAKES = [("a", 0.3, 6)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [WT.get(("a", "hairs"), K.seg(tl, "a")[0] + 0.5), WT.get(("why", "glue"), K.seg(tl, "why")[0] + 0.2)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.92, 0.95, 1.0), (0.80, 0.88, 0.98), 0, H)


def back(ctx, t, tl):
    D.rrect(ctx, 150, 330, 380, 690, 18); ctx.set_source_rgba(0.75, 0.90, 1.0, 0.55); ctx.fill_preserve()
    ctx.set_source_rgba(0.45, 0.62, 0.80, 1); ctx.set_line_width(8); ctx.stroke()
    for i in range(3):                                        # glass glints
        x = 200 + i * 110
        ctx.move_to(x, 420 + i * 40); ctx.line_to(x + 70, 350 + i * 40)
        ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(10); ctx.set_line_cap(1); ctx.stroke()


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    th = WT.get(("a", "hairs"), a0 + 0.5); tg = WT.get(("why", "glue"), w0 + 0.2)
    climb = (t * 60) % 200 if t < th else 0
    gy = 880 - min(t, th) * 80
    B.emoji(ctx, "🦎", 340, gy, 300, rot=-1.57, alpha=end)
    km = ease_out_back(prog(t, th - 0.2, th + 0.2)) * end
    if km > 0.03:                                             # magnifier on one toe: hairs with split tips
        mx, my, r = 790, 720, 200
        ctx.move_to(440, gy - 40); ctx.line_to(mx - r * 0.95, my + 20)
        ctx.set_source_rgba(*INK, 0.6 * km); ctx.set_line_width(5); ctx.stroke()
        ctx.save(); ctx.translate(mx, my); ctx.scale(km, km)
        ctx.arc(0, 0, r, 0, 6.2832); ctx.save(); ctx.clip()
        ctx.rectangle(-r, -r, 2 * r, 2 * r); ctx.set_source_rgba(0.97, 0.99, 1.0, 1); ctx.fill()
        ctx.rectangle(-r, r * 0.45, 2 * r, r); ctx.set_source_rgba(0.75, 0.90, 1.0, 1); ctx.fill()
        for i in range(13):
            x = -r * 0.9 + i * r * 0.15
            ctx.move_to(x, -r * 0.6); ctx.curve_to(x + 12, -r * 0.1, x - 10, r * 0.2, x + 4, r * 0.42)
            ctx.set_source_rgba(0.25, 0.55, 0.25, 1); ctx.set_line_width(7); ctx.stroke()
            for d in (-12, 0, 12):
                ctx.move_to(x + 4, r * 0.42); ctx.line_to(x + 4 + d, r * 0.45)
                ctx.set_source_rgba(0.25, 0.55, 0.25, 1); ctx.set_line_width(3); ctx.stroke()
        if t > tg:                                            # the pull: tiny arrows at the contact line
            ka = ease(prog(t, tg, tg + 0.3))
            for i in range(6):
                x = -r * 0.8 + i * r * 0.32
                K.arrow(ctx, x, r * 0.62, x, r * 0.50, col=RED, lw=5, head=14, alpha=ka)
        ctx.restore()
        ctx.arc(0, 0, r, 0, 6.2832); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(14); ctx.stroke()
        ctx.restore()
        if t < tg:
            K.big_number(ctx, "MILLIONS OF HAIRS", 540, 1080, 92, km, fg=WHITE)
    kn = ease_out_back(prog(t, tg - 0.1, tg + 0.25)) * end
    K.big_number(ctx, "NO GLUE!", 540, 1080, 120, kn, fg=YELLOW)


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
