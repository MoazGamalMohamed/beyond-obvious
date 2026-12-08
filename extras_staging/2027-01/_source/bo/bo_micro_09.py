"""BO-M09 (6-7 s micro, January 2027): why your ears pop on a plane.

Fact: airliner cabins are pressurised only to the air pressure of roughly a 2,400 m (8,000 ft)
mountain. As the plane climbs, the air trapped behind your eardrum is at higher pressure than the
cabin and pushes the drum outward until the Eustachian tube opens and lets it out: the "pop".
Source: US FAA, 14 CFR 25.841 (cabin pressure altitude not more than 8,000 ft at max cruise).
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bo_nb as B
import bo_micro_kit as K
from bo_nb import D, W, H, prog, ease, ease_out, ease_out_back, lerp, INK, WHITE, GOLD, TEAL, CORAL, YELLOW, RED

META = dict(id="BO-M09", hook="WHY DO EARS\n*POP* ON PLANES?", hook_out=1.7, hook_y=250, bpm=108, peak="a",
            cap_y=1330, nudge="", lead_in=0.25, tail=0.35)
SCRIPT = [
    ("noodle", "Why do my ears pop on planes?", {"id": "q"}),
    ("pip", "The cabin feels like a mountaintop.", {"id": "a"}),
    ("pip", "Air in your ear pushes out. Pop!", {"id": "why"}),
]
SFX = [("q", "pop", -0.22), ("a", "whoosh", -0.25), ("why", "pop", 1.05)]
SHAKES = [("why", 1.1, 9)]
WT = {}


def setup(tl):
    WT.update(K.words(tl))


def events(tl):
    return [K.seg(tl, "a")[0] + 0.5, WT.get(("why", "pop"), K.seg(tl, "why")[1] - 0.3)]


def cam(tl):
    return K.std_cam(tl, events(tl))


def cast(t, tl):
    return K.std_cast(t, tl, q_pose=("worried", "chin"), a_pose=("shocked", "up"), w_pose=("happy", "present"))


def background(ctx, t, tl):
    D.vgrad(ctx, (0.62, 0.82, 1.0), (0.90, 0.96, 1.0), 0, H)


def back(ctx, t, tl):
    for i in range(3):                                            # drifting clouds
        x = (i * 420 - t * 40) % 1500 - 200
        y = 520 + i * 260
        for dx, dy, r in ((-70, 10, 50), (0, -16, 70), (75, 6, 56)):
            ctx.arc(x + dx, y + dy, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()


def ear(ctx, x, y, k_bulge, alpha=1.0):
    """Cross-section: ear canal (left, cabin air) | eardrum | middle ear (right, trapped air)."""
    K.panel(ctx, x, y, 620, 330, alpha=alpha)
    D.text(ctx, "CABIN AIR", x - 170, y - 110, 34, INK, alpha=alpha)
    D.text(ctx, "AIR IN YOUR EAR", x + 150, y - 110, 34, INK, alpha=alpha)
    bulge = 70 * k_bulge
    ctx.move_to(x, y - 90); ctx.curve_to(x - bulge, y - 40, x - bulge, y + 40, x, y + 90)
    ctx.set_source_rgba(*CORAL, alpha); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()
    for i in range(3):                                            # trapped air pushing out
        yy = y - 50 + i * 50
        K.arrow(ctx, x + 200, yy, x + 40 - bulge * 0.4, yy, col=TEAL, lw=7, head=20, alpha=alpha * (0.4 + 0.6 * k_bulge))


def screen(ctx, t, tl):
    a0, a1 = K.seg(tl, "a"); w0, w1 = K.seg(tl, "why")
    end = K.fade_out_end(t, tl)
    tp = WT.get(("why", "pop"), w1 - 0.3)
    # plane climbing past a mountain-height gauge
    climb = ease(prog(t, 0.0, a0 + 1.2))
    px = lerp(220, 760, climb); py = lerp(980, 560, climb)
    if t < w0:
        # mountain silhouette + altitude marker
        ctx.move_to(80, 1180); ctx.line_to(360, 700); ctx.line_to(520, 900); ctx.line_to(700, 640); ctx.line_to(1000, 1180)
        ctx.close_path(); ctx.set_source_rgba(0.45, 0.55, 0.70, 0.55 * end); ctx.fill()
        ctx.move_to(700, 640); ctx.line_to(640, 700); ctx.line_to(760, 700); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.9 * end); ctx.fill()
        B.emoji(ctx, "✈️", px, py, 190, rot=-0.35)
        k = ease_out_back(prog(t, a0 + 0.3, a0 + 0.7)) * end
        K.big_number(ctx, "2,400 M", 540, 1080, 120, k, fg=YELLOW, sub="CABIN AIR = A MOUNTAINTOP")
    else:
        kin = ease_out_back(prog(t, w0 - 0.1, w0 + 0.3)) * end
        ctx.save(); ctx.translate(540, K.CY + 60); ctx.scale(kin, kin); ctx.translate(-540, -(K.CY + 60))
        bul = ease(prog(t, w0, tp - 0.05)) * (1 - ease(prog(t, tp, tp + 0.12)))
        ear(ctx, 540, K.CY + 60, bul)
        ctx.restore()
        kp = ease_out_back(prog(t, tp - 0.02, tp + 0.25)) * end
        if kp > 0.03:
            B.burst(ctx, 540, K.CY + 60, t, tp, YELLOW, R=200, n=18, dur=0.9)
            ctx.save(); ctx.translate(540, 1080); ctx.scale(kp, kp); ctx.rotate(-0.05)
            D.label(ctx, "POP!", 0, 0, 110, INK, YELLOW)
            ctx.restore()


def hud(ctx, t, tl):
    pass


if __name__ == "__main__":
    B.main(sys.modules[__name__])
